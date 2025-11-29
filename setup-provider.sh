#!/bin/bash
# Quick setup script for switching AI providers

echo "🤖 AgroVision AI Provider Setup"
echo "================================"
echo ""
echo "Which AI provider would you like to use?"
echo "1) Groq (FREE, Fast) - Recommended"
echo "2) Ollama (FREE, Local)"
echo "3) OpenAI (Paid, Accurate)"
echo ""
read -p "Enter your choice (1-3): " choice

if [ "$choice" = "1" ]; then
    echo ""
    echo "Setting up Groq..."
    echo "1. Go to: https://console.groq.com/keys"
    echo "2. Sign up (no credit card needed)"
    echo "3. Copy your API key"
    read -p "Enter your Groq API key: " groq_key
    
    # Update .env
    {
        echo "# AI Model Provider Selection"
        echo "AI_PROVIDER=groq"
        echo ""
        echo "# Groq API Configuration (FREE)"
        echo "GROQ_API_KEY=$groq_key"
        echo ""
        echo "# Optional settings..."
    } > .env
    
    echo "✅ Groq setup complete!"
    echo "Run: streamlit run app.py"

elif [ "$choice" = "2" ]; then
    echo ""
    echo "Setting up Ollama..."
    echo "1. Install Ollama from: https://ollama.ai"
    echo "2. Run in terminal: ollama serve"
    echo "3. In another terminal: ollama pull mistral"
    echo ""
    read -p "Enter Ollama model name (default: mistral): " model
    model=${model:-mistral}
    
    # Update .env
    {
        echo "# AI Model Provider Selection"
        echo "AI_PROVIDER=ollama"
        echo ""
        echo "# Ollama Configuration (FREE, Local)"
        echo "OLLAMA_MODEL=$model"
        echo "OLLAMA_BASE_URL=http://localhost:11434"
    } > .env
    
    echo "✅ Ollama setup complete!"
    echo "Make sure Ollama is running: ollama serve"
    echo "Run: streamlit run app.py"

elif [ "$choice" = "3" ]; then
    echo ""
    echo "Setting up OpenAI..."
    echo "1. Get API key from: https://platform.openai.com/api-keys"
    echo "2. Make sure you have credits in your account"
    echo ""
    read -p "Enter your OpenAI API key: " openai_key
    
    # Update .env
    {
        echo "# AI Model Provider Selection"
        echo "AI_PROVIDER=openai"
        echo ""
        echo "# OpenAI API Configuration"
        echo "OPENAI_API_KEY=$openai_key"
    } > .env
    
    echo "✅ OpenAI setup complete!"
    echo "Run: streamlit run app.py"

else
    echo "Invalid choice. Please run the script again."
    exit 1
fi

echo ""
echo "To change provider later, edit the .env file"
