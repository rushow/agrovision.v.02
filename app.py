import streamlit as st
from pathlib import Path

# ====== PAGE CONFIGURATION ======
st.set_page_config(
    page_title="Home - AgroVision AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ====== CUSTOM STYLING ======
st.markdown("""
    <style>
        .home-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 40px 20px;
        }
        .logo-container {
            margin-bottom: 30px;
        }
        .logo-container img {
            max-width: 300px;
            height: auto;
        }
        .button-container {
            display: flex;
            gap: 20px;
            justify-content: center;
            flex-wrap: wrap;
            margin-top: 40px;
        }
    </style>
""", unsafe_allow_html=True)

# ====== HOME PAGE ======
def home_page():
    st.markdown('<div class="home-container">', unsafe_allow_html=True)
    
    # Logo - centered
    logo_path = Path("images/logo.png")
    if logo_path.exists():
        st.markdown(f"""
            <div style='text-align: center; margin-bottom: 20px;'>
                <img src='data:image/png;base64,{{}}' width='250' style='margin: 0 auto;'>
            </div>
        """.format(__import__('base64').b64encode(logo_path.read_bytes()).decode()), unsafe_allow_html=True)
    else:
        st.info("📁 Logo not found. Please place 'logo.png' in the 'images' folder.")
    
    # Title and Description - centered
    st.markdown("""
        <h1 style='text-align: center; margin-top: 0;'>🌾 AgroVision AI</h1>
        <h3 style='text-align: center;'>Welcome to AgroVision AI</h3>
        <p style='text-align: center;'>Your intelligent agricultural companion for farming knowledge and disease identification.</p>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Navigation Buttons
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📚 Farming Knowledge", use_container_width=True, key="btn_farming"):
            st.switch_page("pages/01_farming_knowledge.py")
    
    with col2:
        if st.button("🔬 Disease Identification", use_container_width=True, key="btn_disease"):
            st.switch_page("pages/02_disease_identification.py")
    
    st.markdown('</div>', unsafe_allow_html=True)

# ====== MAIN ======
if __name__ == "__main__":
    home_page()
