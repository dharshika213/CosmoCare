# CosmoCare

CosmoCare is a Streamlit-based skincare assistant that predicts skin type from an uploaded image and provides basic skincare, makeup, diet, and remedy suggestions.

## Features
- Skin type prediction using a trained TensorFlow/Keras model
- Personalized skincare recommendations
- Makeup and diet suggestions
- Simple interactive UI built with Streamlit

## Run locally

1. Create and activate a virtual environment
   ```bash
   python3 -m venv venv311
   source venv311/bin/activate
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Start the app
   ```bash
   streamlit run app.py
   ```

## Project files
- app.py: main Streamlit app
- recommender.py: recommendation logic
- train_model.py: model training script
- dataset/: training images for skin types
- skin_model.h5: trained model
