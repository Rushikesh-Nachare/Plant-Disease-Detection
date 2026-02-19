import streamlit as st

# Set page config
st.set_page_config(
    page_title="Plant Disease Recognition",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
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
    .feature-container {
        display: flex;
        justify-content: space-between;
        margin-top: 1rem;
    }
    .feature-card {
        background-color: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-right: 1rem;
    }
    .center-image {
        display: block;
        margin-left: auto;
        margin-right: auto;
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Customize sidebar
st.sidebar.title("🌿 Navigation")
st.sidebar.info("Explore our plant disease recognition system using the pages listed above.")

# Main header with improved styling
st.markdown("<h1 class='main-header'>PLANT DISEASE RECOGNITION SYSTEM</h1>", unsafe_allow_html=True)

# Main image with improved styling
image_path = "home_page.jpeg"
st.image(image_path, use_column_width=True, caption="Healthy plants for a better world", output_format="JPEG", clamp=True)

# Introduction section
st.markdown("<h2 class='sub-header'>Welcome to our Plant Disease Recognition System</h2>", unsafe_allow_html=True)

st.markdown("<div class='info-box'>", unsafe_allow_html=True)
st.markdown("""
Our mission is to help farmers and gardeners identify plant diseases efficiently through AI technology. 
Upload an image of a plant, and our system will analyze it to detect signs of diseases, providing detailed information and treatment recommendations.
""")
st.markdown("</div>", unsafe_allow_html=True)

# Features section with improved layout
st.markdown("<h2 class='sub-header'>Key Features</h2>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Disease Detection")
    st.success("""
    • Advanced image recognition for 38 different diseases
    • Instant analysis and results
    • Over 95% accuracy on validation data
    """)
    
    st.markdown("### Treatment Recommendations")
    st.success("""
    • Detailed treatment options
    • Prevention methods
    • Best practices for plant health
    """)

with col2:
    st.markdown("### Plant Information")
    st.success("""
    • Comprehensive database of plants
    • Scientific and common names
    • Growing conditions and care tips
    """)
    
    st.markdown("### User-Friendly Interface")
    st.success("""
    • Easy to use image upload
    • Intuitive navigation
    • Responsive design for all devices
    """)

# How it works section
st.markdown("<h2 class='sub-header'>How It Works</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.info("### 1. Upload")
    st.markdown("Go to the **Disease Recognition** page and upload a clear image of the plant leaf or affected area.")

with col2:
    st.info("### 2. Analysis")
    st.markdown("Our AI model processes the image using deep learning techniques to identify any diseases present.")

with col3:
    st.info("### 3. Results")
    st.markdown("Review the diagnosis, detailed disease information, and recommended treatments.")

# Get started section
st.markdown("<h2 class='sub-header'>Get Started</h2>", unsafe_allow_html=True)
st.markdown("""
1. Navigate through the pages using the sidebar menu
2. Explore the "About Project" page to learn about our technology
3. Check the "Plant Information" page to browse our plant database
4. Use the "Disease Recognition" page to upload and analyze plant images

Ready to protect your plants? Start by selecting a page from the sidebar!
""")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.9rem;">
© 2023 Plant Disease Recognition System | Made with ❤️ for healthy plants
</div>
""", unsafe_allow_html=True) 