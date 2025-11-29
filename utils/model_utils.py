"""
Shared utility functions for model loading, preprocessing, and prediction.
"""

import os
import streamlit as st
import numpy as np
from PIL import Image

# ====== CHOOSE DL FRAMEWORK ======
USE_TORCH = False  # Set True if your notebook used PyTorch

if USE_TORCH:
    import torch
    import torch.nn as nn
else:
    from tensorflow import keras

# ====== MODEL CONFIG ======
IMG_SIZE = (256, 256)  # change input size
NUM_CLASSES = 10       # change according to your dataset


def build_model():
    """
    Recreate the same architecture you used in the notebook,
    but WITHOUT training here.
    """
    if USE_TORCH:
        # --------- PYTORCH VERSION (EXAMPLE, REPLACE WITH YOURS) ----------
        class ShallowCNN(nn.Module):
            def __init__(self):
                super().__init__()
                self.conv = nn.Sequential(
                    nn.Conv2d(3, 32, kernel_size=3, padding=1),
                    nn.ReLU(),
                    nn.MaxPool2d(2),
                    nn.Conv2d(32, 64, kernel_size=3, padding=1),
                    nn.ReLU(),
                    nn.MaxPool2d(2),
                )
                self.fc = nn.Sequential(
                    nn.Flatten(),
                    nn.Linear(64 * (IMG_SIZE[0] // 4) * (IMG_SIZE[1] // 4), 128),
                    nn.ReLU(),
                    nn.Linear(128, NUM_CLASSES),
                )

            def forward(self, x):
                x = self.conv(x)
                x = self.fc(x)
                return x

        return ShallowCNN()

    else:
        # --------- KERAS/TENSORFLOW VERSION ----------
        inputs = keras.Input(shape=(IMG_SIZE[0], IMG_SIZE[1], 3))
        x = keras.layers.Conv2D(32, (3, 3), activation="relu", padding="same")(inputs)
        x = keras.layers.MaxPooling2D()(x)
        x = keras.layers.Conv2D(64, (3, 3), activation="relu", padding="same")(x)
        x = keras.layers.MaxPooling2D()(x)
        x = keras.layers.Flatten()(x)
        x = keras.layers.Dense(128, activation="relu")(x)
        outputs = keras.layers.Dense(NUM_CLASSES, activation="softmax")(x)
        model = keras.Model(inputs, outputs)
        return model


@st.cache_resource
def load_model():
    """
    Load the pre-trained weights.
    Make sure cnn_model.h5 or cnn_model.pth is in the models folder.
    """
    model = build_model()

    if USE_TORCH:
        weights_path = "models/cnn_model.pth"
        if not os.path.exists(weights_path):
            raise FileNotFoundError(f"{weights_path} not found")
        state_dict = torch.load(weights_path, map_location="cpu")
        model.load_state_dict(state_dict)
        model.eval()
    else:
        weights_path = "models/cnn_model.h5"
        if not os.path.exists(weights_path):
            raise FileNotFoundError(f"{weights_path} not found")
        
        model = keras.models.load_model(weights_path)

    return model


def preprocess_image(image: Image.Image) -> np.ndarray:
    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)

    x = np.array(image, dtype=np.float32)

    # Example: scale to [0,1], adapt if you did something different
    x = x / 255.0

    if USE_TORCH:
        # to NCHW
        x = np.transpose(x, (2, 0, 1))  # HWC -> CHW
        x = np.expand_dims(x, axis=0)   # add batch
    else:
        # Keras expects NHWC
        x = np.expand_dims(x, axis=0)

    return x


def predict(model, x: np.ndarray):
    """
    Run a forward pass and return (predicted_class_index, probabilities_array)
    """
    if USE_TORCH:
        x_tensor = torch.from_numpy(x)
        with torch.no_grad():
            logits = model(x_tensor)
            probs = torch.softmax(logits, dim=1).numpy()[0]
        pred_idx = int(np.argmax(probs))
        return pred_idx, probs
    else:
        probs = model.predict(x, verbose=0)[0]
        pred_idx = int(np.argmax(probs))
        return pred_idx, probs
