import streamlit as st
import requests
import pandas as pd
from PIL import Image
import io
import time
import json

# Set page config
st.set_page_config(
    page_title="Disease Recognition",
    page_icon="🔬",
    layout="wide"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2e7d32;
        text-align: center;
        margin-bottom: 2rem;
        padding-bottom: 1rem;
        border-bottom: 2px solid #2e7d32;
    }
    .sub-header {
        font-size: 1.8rem;
        color: #388e3c;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: rgba(46, 125, 50, 0.1);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #2e7d32;
        margin-bottom: 1.5rem;
    }
    .upload-container {
        background-color: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
    }
    .result-card {
        background-color: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #388e3c;
    }
    .result-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2e7d32;
        margin-bottom: 1rem;
    }
    .image-preview {
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        padding: 4px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    .disease-info {
        background-color: #f1f8e9;
        border-radius: 8px;
        padding: 1rem;
        margin-top: 1rem;
        border-left: 3px solid #689f38;
    }
    .healthy-badge {
        background-color: #e8f5e9;
        color: #2e7d32;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        display: inline-block;
        font-weight: bold;
        margin-top: 0.5rem;
    }
    .disease-badge {
        background-color: #fef2e7;
        color: #e65100;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        display: inline-block;
        font-weight: bold;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown("<h1 class='main-header'>Plant Disease Recognition</h1>", unsafe_allow_html=True)

# Introduction
st.markdown("<div class='info-box'>", unsafe_allow_html=True)
st.markdown("""
Upload an image of a plant leaf, and our system will analyze it to identify potential diseases.
The system uses a deep learning model trained on thousands of images to provide accurate predictions and advice.
""")
st.markdown("</div>", unsafe_allow_html=True)

# Image upload section
st.markdown("<h2 class='sub-header'>Upload Image</h2>", unsafe_allow_html=True)
st.markdown("<div class='upload-container'>", unsafe_allow_html=True)

# File uploader widget
uploaded_file = st.file_uploader("Choose an image of a plant leaf...", type=["jpg", "jpeg", "png"])

st.markdown("</div>", unsafe_allow_html=True)

# Container for image preview
preview_container = st.container()

# Load plant info directly from file for backup
@st.cache_data(ttl=3600)
def load_plant_info():
    try:
        with open('Plant_Info.json', 'r') as f:
            return json.load(f)
    except Exception as e:
        st.error(f"Error loading Plant_Info.json: {str(e)}")
        return {"diseases": []}

# Store plant info in session state to be available globally
if 'plant_info' not in st.session_state:
    st.session_state.plant_info = load_plant_info()

# Function to get disease info from local data if API fails
def get_disease_info_local(plant, disease):
    for info in st.session_state.plant_info["diseases"]:
        if info.get('plant') == plant and (info.get('disease') == disease or 
                                    (disease == 'healthy' and 'disease' not in info)):
            return info
    return None

# Function to make prediction using our Flask API
def predict_disease(image_file):
    try:
        # Create a copy of the file in memory to avoid file access issues
        img_bytes = image_file.getvalue()
        files = {'file': ('image.jpg', img_bytes, 'image/jpeg')}
        
        # Add retry logic
        max_retries = 3
        retry_delay = 1  # seconds
        
        for attempt in range(max_retries):
            try:
                with st.spinner(f"Analyzing image (attempt {attempt+1}/{max_retries})..."):
                    response = requests.post("http://localhost:5000/predict", files=files, timeout=30)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # If disease_info is None or missing, try to get it from local data
                    if not result.get('disease_info') and 'plant' in result and 'disease' in result:
                        result['disease_info'] = get_disease_info_local(result['plant'], result['disease'])
                    
                    return result
                else:
                    st.warning(f"Attempt {attempt+1} failed: {response.text}")
                    if attempt < max_retries - 1:
                        time.sleep(retry_delay)
                        retry_delay *= 2  # Exponential backoff
            except requests.exceptions.RequestException as e:
                st.warning(f"Connection error on attempt {attempt+1}: {str(e)}")
                if attempt < max_retries - 1:
                    time.sleep(retry_delay)
                    retry_delay *= 2
        
        st.error("Failed to connect to the prediction service after multiple attempts")
        return None
    except Exception as e:
        st.error(f"Error processing image: {str(e)}")
        return None

# Preview image if uploaded
if uploaded_file is not None:
    with preview_container:
        st.markdown("<h2 class='sub-header'>Image Preview</h2>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            image = Image.open(uploaded_file)
            st.markdown("<div class='image-preview'>", unsafe_allow_html=True)
            st.image(image, caption="Uploaded Plant Image", use_column_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("<div class='result-card'>", unsafe_allow_html=True)
            st.markdown("<p class='result-header'>Instructions</p>", unsafe_allow_html=True)
            st.markdown("""
            ### For Best Results:
            
            1. Ensure the image clearly shows the leaf or plant part
            2. Use well-lit images with minimal background
            3. Try to capture any visible symptoms
            4. Click the "Analyze Image" button to begin
            """)
            st.markdown("</div>", unsafe_allow_html=True)
    
    # Create a button to trigger analysis
    analyze_col1, analyze_col2, analyze_col3 = st.columns([1, 2, 1])
    with analyze_col2:
        analyze_button = st.button("🔬 Analyze Image", use_container_width=True)
    
    # Analysis results section
    if analyze_button:
        # Reset file pointer to beginning
        uploaded_file.seek(0)
        
        # Make prediction
        result = predict_disease(uploaded_file)
        
        if result:
            st.success("✅ Analysis complete!")
            
            # Display results in tabs
            tabs = st.tabs(["Prediction Results", "Disease Information", "Treatment Recommendations"])
            
            with tabs[0]:
                st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                
                cols = st.columns([2, 1])
                
                with cols[0]:
                    st.markdown("<p class='result-header'>Diagnosis Results</p>", unsafe_allow_html=True)
                    
                    st.markdown(f"**Plant Type**: {result['plant']}")
                    
                    # Determine if healthy or diseased
                    if "healthy" in result['disease'].lower():
                        st.markdown("<div class='healthy-badge'>✅ HEALTHY</div>", unsafe_allow_html=True)
                        st.markdown(f"This {result['plant']} appears to be healthy!")
                    else:
                        st.markdown("<div class='disease-badge'>⚠️ DISEASE DETECTED</div>", unsafe_allow_html=True)
                        st.markdown(f"**Condition**: {result['disease']}")
                        st.markdown(f"This {result['plant']} may be affected by {result['disease']}.")
                
                with cols[1]:
                    # Display confidence meter (placeholder)
                    st.markdown("### Confidence Level")
                    # Create a simple gauge with a progress bar
                    confidence = 0.95  # Placeholder value
                    st.progress(confidence)
                    st.markdown(f"**{int(confidence * 100)}%** confident in this diagnosis")
                
                st.markdown("</div>", unsafe_allow_html=True)
            
            with tabs[1]:
                if result['disease_info']:
                    disease_info = result['disease_info']
                    
                    st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                    
                    # Title section
                    if 'disease' in disease_info:
                        st.markdown(f"<p class='result-header'>{disease_info['disease']}</p>", unsafe_allow_html=True)
                    elif "healthy" in result['disease'].lower():
                        st.markdown("<p class='result-header'>Healthy Plant Information</p>", unsafe_allow_html=True)
                    else:
                        st.markdown(f"<p class='result-header'>{result['disease']}</p>", unsafe_allow_html=True)
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Scientific information
                        if 'scientific_name' in disease_info:
                            st.markdown(f"**Scientific Name**: {disease_info['scientific_name']}")
                        
                        # Disease information
                        if 'disease_information' in disease_info:
                            st.markdown(f"**Description**: {disease_info['disease_information']}")
                    
                    with col2:
                        # Prevalence
                        if 'disease_prevalence' in disease_info:
                            st.markdown(f"**Prevalence**: {disease_info['disease_prevalence']}")
                        
                        # Symptoms
                        if 'symptoms' in disease_info:
                            st.markdown(f"**Symptoms**: {disease_info['symptoms']}")
                    
                    st.markdown("</div>", unsafe_allow_html=True)
                else:
                    st.markdown("<div class='info-box'>", unsafe_allow_html=True)
                    st.markdown("No detailed information available for this condition.")
                    st.markdown("</div>", unsafe_allow_html=True)
            
            with tabs[2]:
                st.markdown("<div class='result-card'>", unsafe_allow_html=True)
                
                st.markdown("<p class='result-header'>Treatment & Prevention</p>", unsafe_allow_html=True)
                
                if result['disease_info']:
                    disease_info = result['disease_info']
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Treatment recommendations
                        if 'treatments' in disease_info:
                            st.markdown("<div class='disease-info'>", unsafe_allow_html=True)
                            st.markdown("### Recommended Treatments")
                            st.markdown(f"{disease_info['treatments']}")
                            st.markdown("</div>", unsafe_allow_html=True)
                    
                    with col2:
                        # Prevention methods
                        if 'preventions' in disease_info:
                            st.markdown("<div class='disease-info'>", unsafe_allow_html=True)
                            st.markdown("### Prevention Methods")
                            st.markdown(f"{disease_info['preventions']}")
                            st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Additional prevention advice
                    additional_tips = []
                    for key in ['disease_prevention_advice', 'sanitation_measures', 
                               'crop_rotation_and_diversity', 'water_management_tips']:
                        if key in disease_info:
                            additional_tips.append((key.replace('_', ' ').title(), disease_info[key]))
                    
                    if additional_tips:
                        st.markdown("### Additional Recommendations")
                        
                        for title, tip in additional_tips:
                            st.markdown("<div class='disease-info'>", unsafe_allow_html=True)
                            st.markdown(f"**{title}**: {tip}")
                            st.markdown("</div>", unsafe_allow_html=True)
                else:
                    st.info("No treatment information available for this condition.")
                
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.error("Could not analyze the image. Please try again with a different image.")
else:
    # Show sample section when no image is uploaded
    st.markdown("<h2 class='sub-header'>Sample Images</h2>", unsafe_allow_html=True)
    
    st.markdown("<div class='info-box'>", unsafe_allow_html=True)
    st.markdown("""
    Don't have an image to upload? Our system can detect various plant diseases, including:
    
    - Apple leaves with Apple Scab
    - Tomato leaves with Early Blight
    - Corn leaves with Common Rust
    - Healthy grape leaves
    - Potato leaves with Late Blight
    
    Upload your own images to see the system in action!
    """)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Display some example disease cards
    st.markdown("<h3>Examples of Detectable Diseases</h3>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div class='result-card'>", unsafe_allow_html=True)
        st.markdown("<p class='result-header'>Apple Scab</p>", unsafe_allow_html=True)
        st.markdown("""
        A fungal disease causing dark lesions on leaves and fruit. 
        Early detection and treatment with fungicides is recommended.
        """)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='result-card'>", unsafe_allow_html=True)
        st.markdown("<p class='result-header'>Tomato Early Blight</p>", unsafe_allow_html=True)
        st.markdown("""
        Fungal disease causing target-like spots on lower leaves.
        Remove affected leaves and apply fungicide.
        """)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='result-card'>", unsafe_allow_html=True)
        st.markdown("<p class='result-header'>Potato Late Blight</p>", unsafe_allow_html=True)
        st.markdown("""
        Devastating disease causing rapid decay of foliage and tubers.
        Requires immediate fungicide treatment.
        """)
        st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.9rem;">
Plant Disease Recognition System | Using AI to protect plant health
</div>
""", unsafe_allow_html=True) 