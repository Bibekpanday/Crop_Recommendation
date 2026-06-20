import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("crop_recommendation_model.pkl")

# App title
st.title("🌱 Crop Recommendation System")

# =========================
# Input Section
# =========================

N = st.number_input("Nitrogen (N)", min_value=0.0)
P = st.number_input("Phosphorus (P)", min_value=0.0)
K = st.number_input("Potassium (K)", min_value=0.0)
temperature = st.number_input("Temperature (°C)")
humidity = st.number_input("Humidity (%)")
ph = st.number_input("pH")
rainfall = st.number_input("Rainfall (mm)")
soil_texture = st.number_input("Soil Texture")

# =========================
# Prediction Section
# =========================

if st.button("Predict Crop"):

    data = np.array([[
        N,
        P,
        K,
        temperature,
        humidity,
        ph,
        rainfall,
        soil_texture
    ]])

    prediction = model.predict(data)

    st.success(f"🌾 Recommended Crop: {prediction[0]}")