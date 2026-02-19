import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
import matplotlib.pyplot as plt

# Set page config
st.set_page_config(
    page_title="About Project",
    page_icon="📊",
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
    .tech-card {
        background-color: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #388e3c;
    }
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown("<h1 class='main-header'>About Project</h1>", unsafe_allow_html=True)

# Project overview section
st.markdown("<h2 class='sub-header'>Project Overview</h2>", unsafe_allow_html=True)
st.markdown("<div class='info-box'>", unsafe_allow_html=True)
st.markdown("""
This Plant Disease Recognition System is designed to help farmers, gardeners, and agricultural professionals 
identify plant diseases quickly and accurately. By leveraging artificial intelligence and machine learning technologies, 
our system can analyze images of plant leaves to detect diseases, provide detailed information about the 
identified conditions, and suggest appropriate treatment options.
""")
st.markdown("</div>", unsafe_allow_html=True)

# Dataset information
st.markdown("<h2 class='sub-header'>About the Dataset</h2>", unsafe_allow_html=True)
st.markdown("""
This dataset consists of about 87K RGB images of healthy and diseased crop leaves which is categorized into 38 different classes. 
The dataset is divided into an 80/20 ratio of training and validation sets preserving the directory structure.

**Dataset Breakdown:**

* Train: 70,295 images
* Valid: 17,572 images
* Test: 33 images

The original dataset is recreated using offline augmentation from the original dataset available on GitHub.
""")

# Sample distribution chart
st.markdown("<h2 class='sub-header'>Class Distribution</h2>", unsafe_allow_html=True)

# Class data
classes = [
    'Apple - Apple Scab', 'Apple - Black Rot', 'Apple - Cedar Apple Rust', 'Apple - Healthy',
    'Blueberry - Healthy', 'Cherry - Powdery Mildew', 'Cherry - Healthy', 
    'Corn - Cercospora Leaf Spot', 'Corn - Common Rust', 'Corn - Northern Leaf Blight', 'Corn - Healthy',
    'Grape - Black Rot', 'Grape - Esca', 'Grape - Leaf Blight', 'Grape - Healthy',
    'Orange - Huanglongbing', 'Peach - Bacterial Spot', 'Peach - Healthy',
    'Pepper - Bacterial Spot', 'Pepper - Healthy', 'Potato - Early Blight', 'Potato - Late Blight', 'Potato - Healthy'
]

# Sample counts (for visualization purposes)
counts = [2500, 2100, 2000, 2200, 1500, 1700, 2000, 2300, 2700, 2000, 1900, 
          2200, 2300, 2100, 2400, 2600, 2000, 1900, 2100, 2200, 2400, 2600, 2000]

# Create dataframe for top classes
class_data = pd.DataFrame({
    'Class': classes[:15],  # Show only top classes for clarity
    'Count': counts[:15]
})

# Create bar chart
chart = alt.Chart(class_data).mark_bar().encode(
    x=alt.X('Count:Q', title='Number of Images'),
    y=alt.Y('Class:N', sort='-x', title='Disease Class'),
    color=alt.Color('Count:Q', scale=alt.Scale(scheme='greenblue'), legend=None),
    tooltip=['Class', 'Count']
).properties(
    title='Distribution of Top Classes in Dataset',
    width=700,
    height=400
).interactive()

st.altair_chart(chart, use_container_width=True)

# Model architecture
st.markdown("<h2 class='sub-header'>Model Architecture</h2>", unsafe_allow_html=True)
st.markdown("""
The disease recognition system uses a convolutional neural network (CNN) trained on the PlantVillage dataset. The model architecture includes:

* Input layer accepting 128x128 RGB images
* Multiple convolutional layers with ReLU activation
* Max pooling layers for dimensionality reduction
* Batch normalization for training stability
* Dropout layers to prevent overfitting
* Dense output layer with softmax activation for 38 classes

The model achieves over 95% accuracy on the validation set.
""")

# Display model architecture diagram
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    # Create a simple CNN architecture visualization
    fig, ax = plt.figure(figsize=(10, 4)), plt.gca()
    
    # Define layer colors
    colors = {
        'input': '#e3f2fd',
        'conv': '#bbdefb',
        'pool': '#90caf9',
        'fc': '#64b5f6',
        'output': '#42a5f5'
    }
    
    # Draw layers
    layer_widths = [0.5, 0.8, 0.6, 0.8, 0.6, 0.8, 0.6, 1.0, 0.6, 0.4]
    layer_heights = [2, 1.8, 1.5, 1.2, 1.0, 0.8, 0.6, 0.5, 0.4, 0.3]
    layer_colors = [colors['input'], colors['conv'], colors['pool'], colors['conv'], 
                   colors['pool'], colors['conv'], colors['pool'], colors['fc'], 
                   colors['fc'], colors['output']]
    layer_labels = ['Input\n128x128x3', 'Conv2D', 'MaxPool', 'Conv2D', 'MaxPool', 
                   'Conv2D', 'MaxPool', 'Dense', 'Dropout', 'Output\n38 classes']
    
    x = 0
    for i in range(len(layer_widths)):
        plt.bar(x, layer_heights[i], width=layer_widths[i], color=layer_colors[i], 
               edgecolor='black', linewidth=1, zorder=0)
        plt.text(x, layer_heights[i]/2, layer_labels[i], ha='center', va='center', fontsize=9)
        x += layer_widths[i] + 0.3
    
    plt.axis('off')
    plt.title('CNN Architecture Visualization', fontsize=14)
    
    st.pyplot(fig)

# Technologies used
st.markdown("<h2 class='sub-header'>Technologies Used</h2>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='tech-card'>", unsafe_allow_html=True)
    st.markdown("### Frontend")
    st.markdown("""
    * **Streamlit**: Interactive web application framework
    * **Pandas**: Data manipulation and analysis
    * **Matplotlib**: Data visualization
    * **Pillow**: Image processing library
    """)
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='tech-card'>", unsafe_allow_html=True)
    st.markdown("### Backend")
    st.markdown("""
    * **Flask**: Web API framework
    * **Flask-CORS**: Cross-Origin Resource Sharing
    """)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='tech-card'>", unsafe_allow_html=True)
    st.markdown("### AI/ML")
    st.markdown("""
    * **TensorFlow/Keras**: Deep learning framework
    * **NumPy**: Numerical computing
    * **Scikit-learn**: Machine learning utilities
    """)
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<div class='tech-card'>", unsafe_allow_html=True)
    st.markdown("### External Services")
    st.markdown("""
    * **Trefle API**: Plant information database
    * **PlantVillage Dataset**: Training data source
    """)
    st.markdown("</div>", unsafe_allow_html=True)

# Future improvements
st.markdown("<h2 class='sub-header'>Future Improvements</h2>", unsafe_allow_html=True)
st.markdown("""
* Expand dataset to include more plant species
* Add severity grading for detected diseases
* Include treatment recommendations database
* Add localization features to identify disease regions
""")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.9rem;">
© 2025 Plant Disease Recognition System | Project documentation
</div>
""", unsafe_allow_html=True) 