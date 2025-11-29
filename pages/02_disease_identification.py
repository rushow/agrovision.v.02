"""
Disease Identification Page - Model prediction and testing
"""

import streamlit as st
from PIL import Image
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.model_utils import load_model, preprocess_image, predict
from utils.severity_utils import compute_severity_for_image
from utils.ui_components import display_logo
import config

# ====== PAGE CONFIGURATION ======
st.set_page_config(
    page_title="Disease Identification - AgroVision",
    page_icon="🔬",
    layout="wide"
)

# ====== STYLING ======
st.markdown("""
    <style>
        .prediction-box {
            padding: 20px;
            border-radius: 10px;
            background-color: #f0f2f6;
            margin: 10px 0;
        }
        .high-confidence {
            background-color: #d4edda;
            border-left: 4px solid #28a745;
        }
        .low-confidence {
            background-color: #fff3cd;
            border-left: 4px solid #ffc107;
        }
    </style>
""", unsafe_allow_html=True)

# ====== PAGE CONTENT ======
def disease_identification_page():
    # Display logo at the top
    display_logo(width=100)
    
    st.markdown("<h1 style='text-align: center;'>🔬 Disease Identification</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Upload a plant/leaf image to identify diseases using our trained CNN model.</p>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Initialize session state
    if "last_prediction" not in st.session_state:
        st.session_state.last_prediction = None
    if "last_image" not in st.session_state:
        st.session_state.last_image = None
    
    # ====== Image Upload & Prediction ======
    st.subheader("📸 Step 1: Upload Image")
    
    uploaded_file = st.file_uploader(
        "Choose a plant/leaf image",
        type=["png", "jpg", "jpeg", "bmp"],
        key="disease_image_uploader"
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image(image, caption="Uploaded Image", width=400)
        st.session_state.last_image = image
        
        st.subheader("🤖 Step 2: Run Prediction")
        
        if st.button("Predict Disease", use_container_width=True, key="predict_btn"):
            with st.spinner("Loading model and analyzing image..."):
                try:
                    # Load model and run prediction
                    model = load_model()
                    x = preprocess_image(image)
                    pred_idx, probs = predict(model, x)
                    
                    # Compute severity analysis
                    severity_info = None
                    try:
                        severity_info = compute_severity_for_image(
                            image_pil=image,
                            model=model,
                            pred_idx=int(pred_idx),
                            healthy_index=2  # "Potato___healthy" is at index 2
                        )
                    except Exception as e:
                        st.warning(f"⚠️ Could not compute severity analysis: {e}")
                    
                    # Store prediction and severity
                    st.session_state.last_prediction = {
                        "pred_idx": int(pred_idx),
                        "probs": probs.tolist(),
                        "severity": severity_info
                    }
                    
                except FileNotFoundError as e:
                    st.error(f"❌ Model file not found: {e}")
                    st.info("Make sure 'cnn_model.h5' or 'cnn_model.pth' is in the 'models' folder")
                except Exception as e:
                    st.error(f"❌ Error during prediction: {e}")
        
        # Display prediction results
        if st.session_state.last_prediction is not None:
            st.markdown("---")
            st.subheader("📊 Prediction Results")
            
            pred_data = st.session_state.last_prediction
            pred_idx = pred_data["pred_idx"]
            probs = pred_data["probs"]
            
            # Get confidence
            confidence = probs[pred_idx]
            
            # Display main prediction
            st.markdown(f"""
            **Predicted Class:** {config.CLASS_NAMES.get(pred_idx, f'Class {pred_idx}')}
            """)
            
            st.markdown(f"""
            **Confidence:** {confidence:.2%}
            """)
            
            # Confidence indicator
            if confidence > 0.7:
                st.success(f"✅ High Confidence Prediction")
            elif confidence > 0.5:
                st.warning(f"⚠️ Moderate Confidence Prediction")
            else:
                st.error(f"❌ Low Confidence Prediction")
            
            # Display severity analysis if available
            if pred_data.get("severity") is not None:
                severity_info = pred_data["severity"]
                
                st.markdown("---")
                st.subheader("🔬 Disease Severity Analysis")
                
                # Create columns for severity metrics
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric(
                        label="Severity Level",
                        value=f"{severity_info['level']}/5"
                    )
                
                with col2:
                    st.metric(
                        label="Severity Label",
                        value=severity_info['label']
                    )
                
                with col3:
                    st.metric(
                        label="Disease Coverage",
                        value=f"{severity_info['percentage']:.1f}%"
                    )
                
                # Severity progress bar
                severity_pct = severity_info['percentage'] / 100
                
                # Color-code the progress bar based on severity level
                if severity_info['level'] <= 2:
                    bar_color = "🟢"  # Minimal/Mild
                    bar_style = "background-color: #90EE90;"
                elif severity_info['level'] <= 3:
                    bar_color = "🟡"  # Moderate
                    bar_style = "background-color: #FFD700;"
                elif severity_info['level'] <= 4:
                    bar_color = "🟠"  # Severe
                    bar_style = "background-color: #FFA500;"
                else:
                    bar_color = "🔴"  # Critical
                    bar_style = "background-color: #FF6347;"
                
                st.markdown(f"{bar_color} **Severity Indicator**")
                st.progress(severity_pct)
                
                # Show analysis details
                with st.expander("📊 Analysis Details"):
                    st.write(f"- Total leaf patches analyzed: {severity_info['leaf_patches']}")
                    st.write(f"- Diseased patches detected: {severity_info['diseased_patches']}")
                    st.write(f"- Percentage of leaf affected: {severity_info['percentage']:.2f}%")
                    st.write(f"- Severity classification: Level {severity_info['level']} - {severity_info['label']}")
                    
                    st.info("""
                    **Analysis Method:** Sliding window patch-based analysis  
                    - Patches: 80×80 pixels with 40px stride  
                    - Only leaf tissue analyzed (background filtered using HSV color space)  
                    - Disease threshold: 75% confidence per patch
                    """)
            
            # Display symptoms and solutions based on prediction
            st.markdown("---")
            st.subheader("📋 Disease Information")
            
            disease_name = config.CLASS_NAMES.get(pred_idx, f'Class {pred_idx}')
            
            if "Late_blight" in disease_name or pred_idx == 1:
                st.markdown("""
                ### 🦠 Late Blight (Phytophthora infestans)
                
                *This is the famous "Irish famine" disease and the most destructive one.*
                
                #### Symptoms
                - Dark brown/black patches on leaves
                - White mold on leaf undersides (in humidity)
                - Leaves collapse quickly
                - Spreads fast in cool, wet weather
                
                #### Solution
                - Remove and destroy infected leaves immediately
                - Improve airflow between plants
                - Avoid overhead watering
                - Apply copper-based fungicide
                - Use resistant varieties (e.g., Russet Burbank, Shepody)
                """)
                
                if st.button("🛒 Instant Order", key="order_late_blight", use_container_width=True):
                    st.info("Order functionality coming soon!")
            
            elif "Early_blight" in disease_name or pred_idx == 0:
                st.markdown("""
                ### 🦠 Early Blight (Alternaria)
                
                *Very common and mistaken for nutrient deficiency.*
                
                #### Symptoms
                - Brown spots with concentric rings ("target-like")
                - Yellowing around the spots
                - Starts on older, lower leaves
                
                #### Solution
                - Remove infected leaves
                - Use fungicides like chlorothalonil or mancozeb
                - Avoid wetting leaves when watering
                - Rotate crops—don't plant potatoes in the same place every year
                """)
                
                if st.button("🛒 Instant Order", key="order_early_blight", use_container_width=True):
                    st.info("Order functionality coming soon!")
            
            elif "healthy" in disease_name or pred_idx == 2:
                st.markdown("""
                ### ✅ Healthy Plant
                
                Your plant appears to be healthy! Here are some tips to keep it that way:
                
                #### Prevention Tips
                - Maintain proper spacing for air circulation
                - Water at soil level, avoid wetting leaves
                - Monitor regularly for early signs of disease
                - Practice crop rotation
                - Keep the area around plants clean and weed-free
                """)
    
    else:
        st.info("👆 Upload an image to get started")


if __name__ == "__main__":
    disease_identification_page()
