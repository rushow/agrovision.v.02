"""
Shared UI components for the application
"""

import streamlit as st
from pathlib import Path
import base64


def display_logo(width=150):
    """
    Display the AgroVision logo centered at the top of the page.
    
    Args:
        width: Width of the logo in pixels (default: 150)
    """
    logo_path = Path(__file__).parent.parent / "images" / "logo.png"
    
    if logo_path.exists():
        logo_base64 = base64.b64encode(logo_path.read_bytes()).decode()
        st.markdown(f"""
            <div style='text-align: center; margin-bottom: 20px;'>
                <img src='data:image/png;base64,{logo_base64}' width='{width}' style='margin: 0 auto;'>
            </div>
        """, unsafe_allow_html=True)
    else:
        # Fallback: show emoji if logo not found
        st.markdown("""
            <div style='text-align: center; margin-bottom: 20px; font-size: 80px;'>
                🌾
            </div>
        """, unsafe_allow_html=True)
