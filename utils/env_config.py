"""
Environment configuration loader
Loads variables from .env file and selects AI provider
"""

import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env file from project root
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)

# AI Provider Selection
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

# Provider-specific configurations
# These are set to None by default and only populated if the provider is active
OPENAI_API_KEY = None
OLLAMA_MODEL = None
OLLAMA_BASE_URL = None

if AI_PROVIDER == "openai":
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    if not OPENAI_API_KEY:
        raise ValueError(
            "OPENAI_API_KEY not found in .env file. "
            "Please add your OpenAI API key to the .env file."
        )

elif AI_PROVIDER == "ollama":
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    # Note: Ollama doesn't require an API key

else:
    raise ValueError(
        f"Unknown AI_PROVIDER: {AI_PROVIDER}. "
        f"Supported: openai, ollama"
    )

