"""
Configuration file for AgroVision
Customize model and app settings here
"""

# ====== MODEL CONFIGURATION ======
# Image input size for the model
IMG_SIZE = (256, 256)

# Number of disease classes
NUM_CLASSES = 10

# Framework selection
USE_TORCH = False  # Set to True if using PyTorch, False for TensorFlow/Keras

# Model paths
MODEL_PATH_H5 = "models/cnn_model.h5"
MODEL_PATH_PTH = "models/cnn_model.pth"

# ====== APP CONFIGURATION ======
# App title and branding
APP_TITLE = "🌾 AgroVision"
APP_DESCRIPTION = "Your intelligent agricultural companion for farming knowledge and disease identification."

# Logo settings
LOGO_PATH = "images/logo.png"
LOGO_WIDTH = 300

# ====== AGENT CONFIGURATION ======
# OpenAI Model
OPENAI_MODEL = "gpt-4o-mini"

# Farming Knowledge Agent
FARMING_AGENT_INSTRUCTIONS = """
You are an expert agricultural advisor with deep knowledge in:
- Crop management and cultivation techniques
- Soil health and fertilization
- Pest and disease control
- Irrigation and water management
- Seasonal farming practices
- Climate adaptation strategies
- Sustainable farming methods

Provide practical, actionable advice tailored to farmers. Be clear, concise, and use examples.
"""

# Disease Model Description
DISEASE_MODEL_DESCRIPTION = """
This is a Shallow CNN (Convolutional Neural Network) trained for plant disease identification.
The model analyzes leaf images and predicts the disease class with confidence scores.
It uses convolutional layers for feature extraction and fully connected layers for classification.
"""

# ====== IMAGE PREPROCESSING ======
# Image normalization
NORMALIZE_TO_RANGE = (0, 1)  # Normalize to 0-1 or (-1, 1)

# ====== UI CONFIGURATION ======
# Page layout
PAGE_LAYOUT = "wide"  # "wide" or "centered"

# Sidebar state
SIDEBAR_STATE = "expanded"  # "expanded" or "collapsed"

# Chat history max length (None for unlimited)
CHAT_HISTORY_MAX = None

# ====== FILE EXTENSIONS ======
# Allowed image formats
ALLOWED_IMAGE_FORMATS = ["png", "jpg", "jpeg", "bmp"]

# Model formats
KERAS_FORMAT = ".h5"
PYTORCH_FORMAT = ".pth"

# ====== STYLING ======
# Color scheme (you can extend this)
COLORS = {
    "primary": "#1f77b4",
    "success": "#2ca02c",
    "warning": "#ff7f0e",
    "error": "#d62728",
    "info": "#17becf",
}

# Class names (update these to match your disease classes)
CLASS_NAMES = {
    0: "Potato___Early_blight",
    1: "Potato___Late_blight",
    2: "Potato___healthy",
}

# Confidence thresholds
HIGH_CONFIDENCE_THRESHOLD = 0.7
MODERATE_CONFIDENCE_THRESHOLD = 0.5

