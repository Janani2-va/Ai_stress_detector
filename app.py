import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model

# Load your trained AI model
model = load_model("my_model.h5")

# Function to predict stress and classify it
def predict_stress(features):
    # Model prediction (assuming it outputs 0-100 scale)
    stress_score = model.predict(np.array([features]))[0][0]
    
    # Convert numeric score to category
    if stress_score <= 30:
        category = "Normal"
    elif stress_score <= 60:
        category = "Moderate"
    else:
        category = "High"
    
    return stress_score, category

# Streamlit App UI
st.title("AI Stress Detector")

# Input sliders (replace with your actual inputs or sensor readings)
baseline = st.slider("Baseline Feature", 0, 100, 25)
stroop = st.slider("Stroop Feature", 0, 100, 25)
first_rest = st.slider("First Rest Feature", 0, 100, 25)
tmct = st.slider("TMCT Feature", 0, 100, 25)
second_rest = st.slider("Second Rest Feature", 0, 100, 25)
real_opinion = st.slider("Real Opinion Feature", 0, 100, 25)

# Combine all features
features = [baseline, stroop, first_rest, tmct, second_rest, real_opinion]

# Button to run prediction
if st.button("Detect Stress"):
    score, category = predict_stress(features)
    st.write(f"*Stress Score:* {score:.2f}")
    st.write(f"*Stress Level:* {category}")