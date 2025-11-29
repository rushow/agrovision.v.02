"""
Farming Knowledge Page - Chatbot for agricultural questions
"""

import sys
from pathlib import Path
import streamlit as st
from agno.agent import Agent
from agno.exceptions import ModelProviderError

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.ai_factory import get_ai_model, get_provider_info
from utils.ui_components import display_logo
import config

# ====== PAGE CONFIGURATION ======
st.set_page_config(
    page_title="Farming Knowledge - AgroVision",
    page_icon="📚",
    layout="wide"
)

# ====== STYLING ======
st.markdown("""
    <style>
        .chat-container {
            max-width: 900px;
            margin: 0 auto;
        }
    </style>
""", unsafe_allow_html=True)

# ====== AGENT SETUP ======
@st.cache_resource
def get_farming_agent():
    """Create an Agno agent for farming knowledge."""
    agent = Agent(
        model=get_ai_model(),
        instructions=config.FARMING_AGENT_INSTRUCTIONS,
        markdown=True,
    )
    return agent


# ====== PAGE CONTENT ======
def farming_knowledge_page():
    # Display logo at the top
    display_logo(width=100)
    
    st.markdown("<h1 style='text-align: center;'>📚 Farming Knowledge Center</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Ask any questions about farming, agriculture, crop management, and more!</p>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Initialize chat history
    if "farming_chat_history" not in st.session_state:
        st.session_state.farming_chat_history = []
    
    # Display chat history
    st.subheader("💬 Chat History")
    chat_container = st.container()
    
    with chat_container:
        for i, message in enumerate(st.session_state.farming_chat_history):
            if message["role"] == "user":
                st.chat_message("user").write(message["content"])
            else:
                st.chat_message("assistant").write(message["content"])
    
    st.markdown("---")
    
    # Input area
    col1, col2 = st.columns([5, 1])
    
    with col1:
        user_input = st.text_area(
            "Your question:",
            placeholder="Ask about farming techniques, crop management, soil health, etc.",
            label_visibility="collapsed",
            height=100
        )
    
    with col2:
        send_button = st.button("Send", use_container_width=True, key="send_farming")
    
    # Process user input
    if send_button and user_input.strip():
        # Add user message to history
        st.session_state.farming_chat_history.append({
            "role": "user",
            "content": user_input
        })
        
        # Get response from agent
        with st.spinner("Thinking..."):
            agent = get_farming_agent()
            try:
                response = agent.run(user_input)
                response_text = response.content
            except ModelProviderError as e:
                st.error("Primary model failed: " + str(e))
                # Suggest fallback guidance
                st.info("You can switch provider by editing .env (AI_PROVIDER=ollama for local, or AI_PROVIDER=openai if you have credits).")
                response_text = "Model error. Please check your provider configuration in .env file."
        
        # Add assistant response to history
        st.session_state.farming_chat_history.append({
            "role": "assistant",
            "content": response_text
        })
        
        # Rerun to display updated chat
        st.rerun()
    
    elif send_button and not user_input.strip():
        st.warning("Please enter a question first!")
    
    # Helpful tips sidebar
    with st.sidebar:
        if st.button("Clear Chat History", key="clear_farming_chat"):
            st.session_state.farming_chat_history = []
            st.success("Chat history cleared!")
            st.rerun()


if __name__ == "__main__":
    farming_knowledge_page()
