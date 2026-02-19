# Plant Disease Recognition System

A comprehensive system for identifying plant diseases from leaf images and providing treatment recommendations.

## Features

- **Disease Recognition**: Upload plant leaf images to detect diseases
- **Plant Information**: Search for information about specific plants
- **Dataset Information**: Learn about the dataset used to train the model
- **Treatment Recommendations**: Get advice on how to treat detected diseases

## Tech Stack

- **Frontend**: Streamlit
- **Backend**: Flask
- **ML Model**: TensorFlow/Keras CNN
- **External APIs**: Trefle API for additional plant information

## Project Structure

```
PDD_V2/
├── app.py                 # Flask backend API
├── streamlit_app.py       # Main Streamlit application
├── pages/                 # Streamlit pages
│   ├── 1_Dataset_Info.py
│   ├── 2_Plant_Information.py
│   └── 3_Disease_Recognition.py
├── Plant_Info.json        # Plant disease information database
├── trained_model.keras    # Trained ML model
├── home_page.jpeg         # Home page image
└── requirements.txt       # Project dependencies
```

## Setup and Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd PDD_V2
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Flask backend:

```bash
python app.py
```

4. In a separate terminal, run the Streamlit frontend:

```bash
streamlit run streamlit_app.py
```

5. Open your browser and navigate to:

```
http://localhost:8501
```

## Usage

### Home Page

- Overview of the system and how to use it

### Dataset Info

- Information about the dataset used to train the model

### Plant Information

- Search for information about specific plants
- View disease, symptoms, and treatment information

### Disease Recognition

1. Upload an image of a plant leaf
2. Preview the image
3. Click "Analyze Image" to get disease prediction
4. View detailed information about the detected disease
5. Get treatment recommendations

## API Endpoints

The Flask backend provides the following API endpoints:

- `POST /predict`: Upload an image for disease prediction
- `GET /plant_info?plant=<plant_name>`: Get information about a specific plant
- `GET /plants`: Get a list of all plants in the database

## Dependencies

- streamlit==1.22.0
- tensorflow==2.12.0
- numpy==1.23.5
- pandas==1.5.3
- flask==2.3.2
- flask-cors==3.0.10
- pillow==9.5.0
- requests==2.29.0

## License

[Add appropriate license information here]

## Credits

- Plant images dataset: [PlantVillage Dataset](https://github.com/spMohanty/PlantVillage-Dataset)
- Trefle API for plant information: [Trefle.io](https://trefle.io/)
