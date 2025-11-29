"""
AI Model Factory - setup AI model
"""

from agno.models.openai import OpenAIChat
from agno.models.ollama import Ollama

from .env_config import (
    AI_PROVIDER,
    OPENAI_API_KEY,
    OLLAMA_MODEL,
    OLLAMA_BASE_URL,
)

import requests



def get_ai_model(model_name=None):
    """
    Get the AI model based on configured provider
    
    Args:
        model_name: Override model name (optional)
    
    Returns:
        Model instance for use with Agno Agent
    """
    if AI_PROVIDER == "openai":
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in .env file")
        return OpenAIChat(
            id=model_name or "gpt-4o-mini",
            api_key=OPENAI_API_KEY
        )
    
    elif AI_PROVIDER == "ollama":
        # Some versions of agno Ollama model do not accept base_url; it uses default local daemon.
        return Ollama(
            id=model_name or OLLAMA_MODEL,
        )
    
    else:
        raise ValueError(f"Unknown provider: {AI_PROVIDER}")


def get_provider_info():
    """Get current provider information"""
    providers_info = {
        "openai": {
            "name": "OpenAI GPT",
            "cost": "Paid",
            "speed": "Fast",
            "requires": "API Key"
        },
        "ollama": {
            "name": "Ollama (Local)",
            "cost": "Free",
            "speed": "Medium (depends on hardware)",
            "requires": "Local installation"
        }
    }
    return providers_info.get(AI_PROVIDER, {})


def check_ollama_health(model_name=None):
    """Return (ok: bool, info: str) for Ollama daemon & model presence."""
    base = OLLAMA_BASE_URL or "http://localhost:11434"
    tags_url = f"{base}/api/tags"
    try:
        r = requests.get(tags_url, timeout=2)
        if r.status_code != 200:
            return False, f"Ollama HTTP {r.status_code} at /api/tags"
        data = r.json().get("models", [])
        want = (model_name or OLLAMA_MODEL)
        have_models = [m.get("name") for m in data]
        if want in have_models:
            return True, f"Daemon OK. Model '{want}' available."
        return False, f"Daemon OK but model '{want}' not pulled. Pulled: {have_models}"
    except requests.exceptions.ConnectionError:
        return False, "Cannot connect to Ollama daemon (is 'ollama serve' running?)"
    except Exception as e:
        return False, f"Ollama check error: {e}"\


def get_ai_model_with_fallback(order=None):
    """Attempt providers in order list; return first working model or raise.
    Example order: ["ollama", "openai"]
    """
    sequence = order or [AI_PROVIDER]
    last_error = []
    for provider in sequence:
        try:
            if provider == "ollama":
                ok, info = check_ollama_health()
                if not ok:
                    last_error.append(info)
                    continue
                return Ollama(id=OLLAMA_MODEL)
            if provider == "openai":
                if not OPENAI_API_KEY:
                    last_error.append("Missing OPENAI_API_KEY")
                    continue
                return OpenAIChat(id="gpt-4o-mini", api_key=OPENAI_API_KEY)
            last_error.append(f"Unknown provider '{provider}'")
        except Exception as e:
            last_error.append(f"{provider} error: {e}")
            continue
    raise RuntimeError("No provider available. Errors: " + "; ".join(last_error))
