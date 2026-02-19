from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np
import json
import os
import tempfile
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load Plant_Info.json
with open('Plant_Info.json', 'r') as f:
    plant_info = json.load(f)

# Load the trained model
model = tf.keras.models.load_model('trained_model.keras')

# Class names
class_names = ['Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Blueberry___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy']

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    # Create a proper temporary file that handles cleanup better
    temp_name = None
    
    try:
        # Create a temporary file and get its path
        with tempfile.NamedTemporaryFile(delete=False) as temp:
            temp_name = temp.name
            file.save(temp_name)
            # File is automatically closed here
        
        # Load and preprocess the image
        image = tf.keras.preprocessing.image.load_img(temp_name, target_size=(128, 128))
        input_arr = tf.keras.preprocessing.image.img_to_array(image)
        input_arr = np.array([input_arr])  # Convert single image to a batch
        
        # Make prediction
        prediction = model.predict(input_arr)
        result_index = np.argmax(prediction)
        
        # Get predicted class name
        predicted_class = class_names[result_index]
        
        # Get disease information from Plant_Info.json
        plant, disease = predicted_class.split('___')
        disease_info = None
        
        for info in plant_info['diseases']:
            if info.get('plant') == plant and (info.get('disease') == disease or 
                                          (disease == 'healthy' and 'disease' not in info)):
                disease_info = info
                break
        
        # Prepare response
        response = {
            'class': predicted_class,
            'plant': plant,
            'disease': disease,
            'disease_info': disease_info
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
    finally:
        # Clean up the temporary file in the finally block to ensure it happens
        if temp_name and os.path.exists(temp_name):
            try:
                os.unlink(temp_name)
            except OSError:
                # If we can't delete it now, ignore the error (Windows often has this issue)
                pass

@app.route('/plant_info', methods=['GET'])
def get_plant_info():
    plant_name = request.args.get('plant', '')
    
    if not plant_name:
        return jsonify({'error': 'Plant name is required'}), 400
    
    # Filter plant information based on the provided plant name
    filtered_info = [info for info in plant_info['diseases'] 
                    if info.get('plant') == plant_name or 
                    info.get('plant_scientific_name') == plant_name]
    
    if not filtered_info:
        return jsonify({'error': 'Plant not found'}), 404
    
    return jsonify(filtered_info)

@app.route('/plants', methods=['GET'])
def get_plants():
    # Get unique plant names
    plant_names = set()
    for info in plant_info['diseases']:
        if 'plant' in info:
            plant_names.add(info['plant'])
        elif 'plant_scientific_name' in info:
            plant_names.add(info['plant_scientific_name'])
    
    return jsonify(list(plant_names))

if __name__ == '__main__':
    app.run(debug=True, port=5000) 