import streamlit as st
import requests
import pandas as pd

# Set page config
st.set_page_config(
    page_title="Plant Information",
    page_icon="🌱",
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
    .search-container {
        background-color: white;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
    }
    .plant-card {
        background-color: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
        border-left: 4px solid #388e3c;
    }
    .disease-card {
        background-color: #f1f8e9;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1rem;
        border-left: 3px solid #689f38;
    }
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown("<h1 class='main-header'>Plant Information</h1>", unsafe_allow_html=True)

# Introduction
st.markdown("<div class='info-box'>", unsafe_allow_html=True)
st.markdown("""
Search our comprehensive database for detailed information about various plants and their common diseases. 
This tool provides agricultural professionals, gardeners, and plant enthusiasts with valuable insights on plant characteristics, 
disease symptoms, treatments, and prevention methods.
""")
st.markdown("</div>", unsafe_allow_html=True)

# Function to fetch plant list from our Flask API
@st.cache_data(ttl=3600)
def get_plant_list():
    try:
        response = requests.get("http://localhost:5000/plants")
        if response.status_code == 200:
            return sorted(response.json())
        else:
            st.error(f"Error fetching plant list: {response.text}")
            return []
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return []

# Function to fetch plant information from our Flask API
def get_plant_info(plant_name):
    try:
        response = requests.get(f"http://localhost:5000/plant_info?plant={plant_name}")
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error fetching plant information: {response.text}")
            return []
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return []

# Trefle API integration for additional plant information
def get_trefle_info(plant_name):
    api_key = 'zK71d8_rRJ-mdJ-UpkPPQX3UXVjoLGedQ6Pjdc75XSE'
    try:
        response = requests.get(
            f"https://trefle.io/api/v1/plants/search?token={api_key}&q={plant_name}"
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.warning(f"Could not fetch additional plant information from Trefle API")
            return None
    except Exception as e:
        st.warning(f"Error connecting to Trefle API: {str(e)}")
        return None

# Get plant list
plant_list = get_plant_list()

# Search section with improved styling
st.markdown("<h2 class='sub-header'>Plant Search</h2>", unsafe_allow_html=True)
st.markdown("<div class='search-container'>", unsafe_allow_html=True)

if plant_list:
    col1, col2 = st.columns([3, 1])
    
    with col1:
        selected_plant = st.selectbox(
            "Select a plant to learn more:", 
            plant_list,
            help="Choose a plant from our database to see detailed information"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Add some spacing
        search_button = st.button("🔍 Get Information", use_container_width=True)
else:
    st.warning("⚠️ Could not load plant list. Please make sure the backend server is running.")
    
    # Fallback - direct input
    selected_plant = st.text_input("Enter plant name manually:")
    search_button = st.button("🔍 Search")

st.markdown("</div>", unsafe_allow_html=True)

# Display results section
if 'selected_plant' in locals() and search_button:
    with st.spinner(f"Fetching information about {selected_plant}..."):
        # Get plant information from our database
        plant_info = get_plant_info(selected_plant)
        
        if plant_info:
            st.success(f"✅ Found information about {selected_plant}")
            
            # Try to get additional info from Trefle API
            trefle_info = get_trefle_info(selected_plant)
            
            # Display plant information in tabs with improved styling
            tabs = st.tabs(["Overview", "Diseases", "Prevention", "Data Table"])
            
            with tabs[0]:
                st.markdown(f"<h2 class='sub-header'>{selected_plant} Overview</h2>", unsafe_allow_html=True)
                
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    # Show plant image if available from Trefle API
                    if trefle_info and 'data' in trefle_info and len(trefle_info['data']) > 0:
                        plant_data = trefle_info['data'][0]
                        
                        if 'image_url' in plant_data and plant_data['image_url']:
                            st.image(plant_data['image_url'], width=300, caption=f"{selected_plant}")
                        else:
                            # Placeholder image
                            st.image("https://via.placeholder.com/300x400?text=No+Image+Available", width=300, caption="No image available")
                    else:
                        # Placeholder image
                        st.image("https://via.placeholder.com/300x400?text=No+Image+Available", width=300, caption="No image available")
                
                with col2:
                    st.markdown("<div class='plant-card'>", unsafe_allow_html=True)
                    st.markdown(f"### About {selected_plant}")
                    
                    # Botanical info
                    if trefle_info and 'data' in trefle_info and len(trefle_info['data']) > 0:
                        plant_data = trefle_info['data'][0]
                        
                        # Display available information
                        st.markdown("#### Botanical Information")
                        
                        botanical_info = []
                        if 'family' in plant_data and plant_data['family']:
                            botanical_info.append(f"**Family:** {plant_data['family']}")
                        if 'genus' in plant_data and plant_data['genus']:
                            botanical_info.append(f"**Genus:** {plant_data['genus']}")
                        if 'scientific_name' in plant_data and plant_data['scientific_name']:
                            botanical_info.append(f"**Scientific Name:** {plant_data['scientific_name']}")
                        if 'common_name' in plant_data and plant_data['common_name']:
                            botanical_info.append(f"**Common Name:** {plant_data['common_name']}")
                        
                        if botanical_info:
                            st.markdown("\n".join(botanical_info))
                        else:
                            st.info("Limited botanical information available.")
                    else:
                        st.info(f"No additional botanical information available for {selected_plant}")
                    
                    # General cultivation info
                    st.markdown("#### Cultivation")
                    
                    # Extract cultivation tips from our own data
                    cultivation_tips = []
                    for info in plant_info:
                        if 'water_management_tips' in info:
                            cultivation_tips.append(f"**Water Management:** {info['water_management_tips']}")
                        if 'crop_rotation_and_diversity' in info:
                            cultivation_tips.append(f"**Crop Rotation:** {info['crop_rotation_and_diversity']}")
                    
                    if cultivation_tips:
                        st.markdown("\n".join(cultivation_tips))
                    else:
                        st.info("No cultivation information available.")
                        
                    st.markdown("</div>", unsafe_allow_html=True)
            
            with tabs[1]:
                st.markdown(f"<h2 class='sub-header'>{selected_plant} Disease Information</h2>", unsafe_allow_html=True)
                
                # Filter for actual disease entries (not just plant metadata)
                disease_entries = [info for info in plant_info if 'disease' in info]
                
                if disease_entries:
                    # Display disease information in cards
                    for info in disease_entries:
                        st.markdown("<div class='disease-card'>", unsafe_allow_html=True)
                        
                        disease_name = info['disease']
                        st.markdown(f"### {disease_name}")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            if 'scientific_name' in info:
                                st.markdown(f"**Scientific Name:** {info['scientific_name']}")
                            
                            if 'disease_information' in info:
                                st.markdown(f"**Description:** {info['disease_information']}")
                        
                        with col2:
                            if 'symptoms' in info:
                                st.markdown(f"**Symptoms:** {info['symptoms']}")
                            
                            if 'disease_prevalence' in info:
                                st.markdown(f"**Prevalence:** {info['disease_prevalence']}")
                        
                        st.markdown("</div>", unsafe_allow_html=True)
                else:
                    st.info(f"No specific disease information available for {selected_plant}")
            
            with tabs[2]:
                st.markdown(f"<h2 class='sub-header'>{selected_plant} Prevention & Treatment</h2>", unsafe_allow_html=True)
                
                # Find prevention information
                prevention_info = None
                for info in plant_info:
                    if 'disease_prevention_advice' in info:
                        prevention_info = info
                        break
                
                # Find disease treatment information
                treatment_entries = [info for info in plant_info if 'treatments' in info or 'preventions' in info]
                
                if prevention_info or treatment_entries:
                    # General prevention advice
                    if prevention_info:
                        st.markdown("<div class='plant-card'>", unsafe_allow_html=True)
                        st.markdown("### General Prevention Advice")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            if 'disease_prevention_advice' in prevention_info:
                                st.success(f"**Disease Prevention:** {prevention_info['disease_prevention_advice']}")
                            
                            if 'sanitation_measures' in prevention_info:
                                st.success(f"**Sanitation Measures:** {prevention_info['sanitation_measures']}")
                        
                        with col2:
                            if 'crop_rotation_and_diversity' in prevention_info:
                                st.success(f"**Crop Rotation & Diversity:** {prevention_info['crop_rotation_and_diversity']}")
                            
                            if 'water_management_tips' in prevention_info:
                                st.success(f"**Water Management:** {prevention_info['water_management_tips']}")
                        
                        st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Specific disease treatments
                    if treatment_entries:
                        st.markdown("### Disease-Specific Treatments")
                        
                        for info in treatment_entries:
                            if 'disease' in info:
                                st.markdown("<div class='disease-card'>", unsafe_allow_html=True)
                                st.markdown(f"#### For {info['disease']}")
                                
                                if 'treatments' in info:
                                    st.markdown(f"**Treatment:** {info['treatments']}")
                                
                                if 'preventions' in info:
                                    st.markdown(f"**Prevention:** {info['preventions']}")
                                
                                st.markdown("</div>", unsafe_allow_html=True)
                else:
                    st.info(f"No specific prevention or treatment information available for {selected_plant}")
            
            with tabs[3]:
                st.markdown("<h2 class='sub-header'>Data Table View</h2>", unsafe_allow_html=True)
                
                # Convert to dataframe for table view
                data = []
                for info in plant_info:
                    row = {}
                    for k, v in info.items():
                        if k not in ['plant', 'plant_scientific_name']:
                            row[k] = v
                    data.append(row)
                
                if data:
                    df = pd.DataFrame(data)
                    
                    # Use standard dataframe display instead of data_editor
                    st.dataframe(
                        df,
                        use_container_width=True,
                    )
                else:
                    st.info("No detailed data available for table view.")
        else:
            st.error(f"⚠️ No information found for {selected_plant}")

# Add guidance for users when nothing is selected
else:
    st.markdown("<div class='info-box'>", unsafe_allow_html=True)
    st.markdown("""
    ### How to use this tool:
    
    1. Select a plant from the dropdown menu above
    2. Click the "Get Information" button to view details
    3. Browse through the tabs to explore different aspects of the plant:
       - **Overview**: General information and cultivation tips
       - **Diseases**: Common diseases affecting this plant
       - **Prevention**: Methods to prevent and treat diseases
       - **Data Table**: Structured view of all available data
    
    Our database includes information on plant characteristics, common diseases, symptoms, treatment methods, and prevention strategies.
    """)
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.9rem;">
Data sourced from PlantVillage and Trefle API | Updated regularly with the latest plant health information
</div>
""", unsafe_allow_html=True) 