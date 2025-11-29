# 🌾 AgroVision - Agricultural AI Assistant

A multi-page Streamlit application for agricultural knowledge and crop disease identification using deep learning and AI-powered chatbots.

## 📋 Project Structure

```
agrovision.v.02/
├── app.py                             # Main entry point (Home page)
├── config.py                          # Centralized configuration
├── .env                               # Environment variables (API keys, provider settings)
├── pages/
│   ├── 01_farming_knowledge.py       # Farming Knowledge chatbot page
│   └── 02_disease_identification.py  # Disease prediction page
├── utils/
│   ├── __init__.py                   # Package initialization
│   ├── model_utils.py                # CNN model loading and prediction
│   ├── ai_factory.py                 # AI provider abstraction (OpenAI/Groq/Ollama)
│   └── env_config.py                 # Environment configuration loader
├── models/
│   └── cnn_model.h5                  # Pre-trained CNN model (place here)
├── images/
│   └── logo.png                      # AgroVision logo (place here)
├── requirements.txt                   # Python dependencies
├── setup-provider.sh                  # Interactive AI provider setup script
└── README_SETUP.md                    # This file
```

## 🚀 Features

### 🏠 Home Page
- Centered AgroVision logo display
- Two main navigation buttons
- Clean, professional UI with centered branding

### 📚 Farming Knowledge Page
- Interactive chatbot powered by Agno framework
- Flexible AI provider support (OpenAI/Groq/Ollama)
- Ask questions about:
  - Crop selection and management
  - Soil health and preparation
  - Pest and disease control
  - Irrigation and water management
  - Seasonal farming practices
  - Weather and climate adaptation
- Chat history maintained during session
- Clear chat button for fresh start
- Error handling with provider fallback guidance

### 🔬 Disease Identification Page
- Upload plant/leaf images (PNG, JPG, JPEG, BMP)
- Pre-trained CNN model for potato disease classification
- Displays:
  - Predicted disease class (Early Blight, Late Blight, Healthy)
  - Confidence score with color-coded indicators
- Detailed disease information:
  - Symptoms description
  - Treatment solutions
  - Prevention tips
- Image preview with optimal sizing
- Configurable class names via `config.py`

## 📦 Requirements

Install dependencies using the `requirements.txt`:

```bash
pip install -r requirements.txt
```

**Key dependencies:**
- `streamlit` - Web application framework
- `agno` - AI agent framework
- `openai` - OpenAI API client (optional)
- `groq` - Groq API client (optional)
- `tensorflow` or `torch` - Deep learning framework
- `pillow` - Image processing
- `python-dotenv` - Environment variable management
- `requests` - HTTP client for Ollama health checks

## 🔧 Setup Instructions

### 1. Configure AI Provider
Create a `.env` file in the project root:

```bash
# Choose one provider: openai, groq, or ollama
AI_PROVIDER=openai

# If using OpenAI (paid)
OPENAI_API_KEY=sk-your-key-here

# If using Groq (free, requires signup)
GROQ_API_KEY=gsk-your-key-here
GROQ_MODEL=llama-3-8b-8192

# If using Ollama (free, local)
OLLAMA_MODEL=mistral
OLLAMA_BASE_URL=http://localhost:11434
```

**Provider Options:**
- **OpenAI**: Paid, high quality, requires API key from https://platform.openai.com
- **Groq**: Free with signup, fast, requires API key from https://console.groq.com
- **Ollama**: Free, runs locally, requires installation from https://ollama.ai

### 2. Prepare Your Model
- Place your trained CNN model in the `models/` folder
- Name it `cnn_model.h5` (for Keras/TensorFlow) or `cnn_model.pth` (for PyTorch)
- Current model expects 256x256 RGB images

### 3. Add Your Logo
- Place your `logo.png` file in the `images/` folder
- Supported formats: PNG, JPG, JPEG

### 4. Configure Application Settings
Edit `config.py` to customize:

```python
# Model settings
IMG_SIZE = (256, 256)
NUM_CLASSES = 3  # Currently: Early Blight, Late Blight, Healthy
USE_TORCH = False

# Class names for predictions
CLASS_NAMES = {
    0: "Potato___Early_blight",
    1: "Potato___Late_blight", 
    2: "Potato___healthy",
}

# Agent instructions, UI settings, etc.
```

## 🎯 Running the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📱 Navigation Flow

1. **Home Page** → Start here
   - Click "📚 Farming Knowledge" → Farming chatbot
   - Click "🔬 Disease Identification" → Disease detector
   - Use sidebar to navigate between pages

2. **Farming Knowledge**
   - Ask questions about agricultural practices
   - Get instant expert advice from AI
   - Clear chat history anytime

3. **Disease Identification**
   - Upload plant images
   - Get disease predictions with confidence scores
   - Ask AI assistant for diagnosis and treatment

## 🛠️ Customization

### Adding More Disease Classes
1. Update `NUM_CLASSES` in `config.py`
2. Update `CLASS_NAMES` dictionary in `config.py`
3. Add symptoms/solutions in `pages/02_disease_identification.py`
4. Retrain your model with new classes

### Changing AI Model/Provider
1. Edit `.env` to switch `AI_PROVIDER` (openai/groq/ollama)
2. Add corresponding API key if needed
3. Update `FARMING_AGENT_INSTRUCTIONS` or `DISEASE_AGENT_INSTRUCTIONS` in `config.py`

### Adjusting Image Preprocessing
- Edit `preprocess_image()` in `utils/model_utils.py`
- Update `IMG_SIZE` in `config.py` to match your model's training

### Modifying UI Styling
- Update `config.py` for app-wide settings (colors, thresholds, etc.)
- Edit CSS in `<style>` tags in page files for custom styling
- Adjust logo size via `LOGO_WIDTH` in `config.py`

### Adding New Providers
1. Add configuration in `utils/env_config.py`
2. Add provider case in `utils/ai_factory.py` `get_ai_model()`
3. Update `.env` with new provider option

## 📝 Important Notes

- **AI Provider**: Free options (Groq, Ollama) available if OpenAI quota exceeded
- **Model Files**: Ensure model architecture matches training (H5 for TensorFlow, PTH for PyTorch)
- **Image Size**: Model expects 256x256 images (auto-resized during preprocessing)
- **Session State**: Chat histories persist only during current browser session
- **Configuration**: All major settings centralized in `config.py` for easy customization
- **Security**: Never commit `.env` file with real API keys to version control

## 🐛 Troubleshooting

### Model Not Found Error
- Check that `cnn_model.h5` (or `.pth`) exists in `models/` folder
- Verify the file path in `config.py`: `MODEL_PATH_H5` or `MODEL_PATH_PTH`

### Logo Not Displaying
- Ensure `logo.png` is in the `images/` folder
- Check image format (PNG, JPG, JPEG)
- Verify file permissions

### AI Provider Errors

**OpenAI - "Quota Exceeded" (429 Error)**
- Your API key has no credits or free trial expired
- Add payment method at https://platform.openai.com/account/billing
- Or switch to free alternatives (Groq or Ollama) in `.env`

**OpenAI - "Invalid API Key" (401 Error)**
- Verify API key format (starts with `sk-proj-` or `sk-`)
- Check for extra spaces or line breaks in `.env`
- Regenerate key at https://platform.openai.com/api-keys

**Ollama - "Connection Refused" Error**
- Ensure Ollama daemon is running: `ollama serve`
- Check if model is pulled: `ollama pull mistral`
- Verify `OLLAMA_BASE_URL` in `.env` matches your setup

### Import Errors
- Install all packages: `pip install -r requirements.txt`
- Ensure you're in the correct project directory
- Check Python version (3.8+ recommended)

### Image Upload Issues
- Keep image size under 10MB
- Supported formats: PNG, JPG, JPEG, BMP
- Try resizing large images before upload

## 📚 References

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Agno Framework](https://docs.agno.com/)
- [OpenAI API](https://platform.openai.com/docs)
- [Ollama](https://ollama.ai/)
- [TensorFlow/Keras](https://www.tensorflow.org/api_docs)
- [PyTorch](https://pytorch.org/docs/stable/index.html)

## 📄 License

This project is for educational purposes.

## ✨ Current Features Implemented

- ✅ Multi-page Streamlit architecture
- ✅ AI provider abstraction (OpenAI/Groq/Ollama)
- ✅ Centralized configuration via `config.py`
- ✅ Environment-based settings via `.env`
- ✅ Potato disease classification (3 classes)
- ✅ Disease symptoms and treatment information
- ✅ Chat-based farming knowledge assistant
- ✅ Error handling with provider fallback guidance
- ✅ Health checks for Ollama connectivity


