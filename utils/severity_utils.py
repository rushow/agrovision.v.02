"""
Severity computation utilities for plant disease assessment
Based on patch-wise analysis and leaf segmentation
"""

import numpy as np
import tensorflow as tf
from PIL import Image


def get_leaf_mask(img):
    """
    Rough leaf-only mask using HSV color.
    
    Args:
        img: RGB image in [0,1] or [0,255], shape (H, W, 3)
    
    Returns:
        boolean mask (H, W) where True = leaf
    """
    img_norm = img.astype("float32")
    if img_norm.max() > 1.0:
        img_norm /= 255.0

    hsv = tf.image.rgb_to_hsv(img_norm).numpy()
    h = hsv[..., 0]
    s = hsv[..., 1]
    v = hsv[..., 2]

    # Broad green/yellow/brown range for leaves (tunable)
    leaf_mask = (
        (h > 0.08) & (h < 0.50) &   # hue: green-ish to yellow-ish
        (s > 0.20) &                # avoid gray background
        (v > 0.20)                  # avoid very dark areas
    )

    return leaf_mask


def severity_level_from_percent(p):
    """
    Map severity percentage to discrete levels:
    
    0–20   -> Level 1 (Minimal)
    21–50  -> Level 2 (Mild)
    51–70  -> Level 3 (Moderate)
    71–90  -> Level 4 (Severe)
    91+    -> Level 5 (Critical)
    
    Args:
        p: severity percentage (0-100)
    
    Returns:
        severity level (1-5)
    """
    if p <= 20:
        return 1
    elif p <= 50:
        return 2
    elif p <= 70:
        return 3
    elif p <= 90:
        return 4
    else:
        return 5


def get_severity_label(level):
    """Get human-readable label for severity level"""
    labels = {
        1: "Minimal",
        2: "Mild",
        3: "Moderate",
        4: "Severe",
        5: "Critical"
    }
    return labels.get(level, "Unknown")


def compute_severity_from_patches(
    img,
    model,
    healthy_index,
    pred_idx,
    patch_size=80,
    stride=40,
    prob_thresh=0.75
):
    """
    Patch-wise severity estimation.
    
    Args:
        img: Input image as numpy array
        model: Trained CNN model
        healthy_index: Index of healthy class in model output
        pred_idx: Predicted class index from full image
        patch_size: Size of sliding window patches
        stride: Stride for sliding window
        prob_thresh: Confidence threshold for diseased patch
    
    Returns:
        tuple: (severity_percentage, stats_dict)
    """
    # If whole-image prediction is Healthy => no severity
    if pred_idx == healthy_index:
        return 0.0, {"leaf_patches": 0, "diseased_patches": 0}

    img = img.astype("float32")
    H, W, _ = img.shape

    leaf_mask = get_leaf_mask(img)

    # Model input spatial size
    input_h = model.input_shape[1]
    input_w = model.input_shape[2]

    leaf_patches = 0
    diseased_patches = 0

    for y in range(0, H - patch_size + 1, stride):
        for x in range(0, W - patch_size + 1, stride):
            patch = img[y:y + patch_size, x:x + patch_size, :]

            # Skip incomplete patches at borders
            if patch.shape[0] < patch_size or patch.shape[1] < patch_size:
                continue

            # Check how much of this patch is leaf
            patch_leaf_area = leaf_mask[y:y + patch_size, x:x + patch_size]
            if patch_leaf_area.mean() < 0.3:
                # Less than 30% leaf → mostly background → skip
                continue

            leaf_patches += 1

            # Resize patch to model input size
            patch_resized = tf.image.resize(patch, (input_h, input_w)).numpy()
            patch_input = np.expand_dims(patch_resized, axis=0).astype("float32")

            preds = model.predict(patch_input, verbose=0)[0]
            patch_pred_idx = np.argmax(preds)
            patch_pred_prob = preds[patch_pred_idx]

            # Patch is diseased if NOT healthy and confident enough
            if patch_pred_idx != healthy_index and patch_pred_prob >= prob_thresh:
                diseased_patches += 1

    if leaf_patches == 0:
        return 0.0, {"leaf_patches": 0, "diseased_patches": 0}

    severity = (diseased_patches / leaf_patches) * 100.0

    stats = {
        "leaf_patches": leaf_patches,
        "diseased_patches": diseased_patches
    }

    return severity, stats


def compute_severity_for_image(image_pil, model, pred_idx, healthy_index=2):
    """
    Convenience function to compute severity from PIL Image.
    
    Args:
        image_pil: PIL Image object
        model: Trained CNN model
        pred_idx: Predicted class index
        healthy_index: Index of healthy class (default 2 for Potato___healthy)
    
    Returns:
        dict with severity info
    """
    # Convert PIL to numpy array
    img_array = np.array(image_pil)
    
    # Compute severity
    severity_percent, stats = compute_severity_from_patches(
        img_array,
        model,
        healthy_index,
        pred_idx,
        patch_size=80,
        stride=40,
        prob_thresh=0.75
    )
    
    # Get severity level
    severity_level = severity_level_from_percent(severity_percent)
    severity_label = get_severity_label(severity_level)
    
    return {
        "percentage": severity_percent,
        "level": severity_level,
        "label": severity_label,
        "leaf_patches": stats["leaf_patches"],
        "diseased_patches": stats["diseased_patches"]
    }
