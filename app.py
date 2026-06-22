import streamlit as st
import pandas as pd
import joblib

# Load model and encoder
model = joblib.load("crop_recommendation_model.pkl")
crop_encoder = joblib.load("label_encoder.pkl")

# Page Config
st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌱",
    layout="centered"
)

# Title
st.title("🌱 Crop Recommendation System")
st.markdown("Enter soil and nutrient values to get the recommended crop.")

st.divider()

# Input Fields
N = st.number_input(
    "Nitrogen (N)",
    min_value=0.0,
    value=0.0
)

P = st.number_input(
    "Phosphorus (P)",
    min_value=0.0,
    value=0.0
)

K = st.number_input(
    "Potassium (K)",
    min_value=0.0,
    value=0.0
)

rainfall = st.number_input(
    "Rainfall",
    min_value=0.0,
    value=0.0
)

soil_texture = st.number_input(
    "Soil Texture",
    value=0.0
)   

# Prediction Button
if st.button("Predict Crop"):

    input_data = pd.DataFrame(
        [[N, P, K, rainfall, soil_texture]],
        columns=['N', 'P', 'K', 'rainfall', 'soil_texture']
    )

    st.write("Input Data:")
    st.write(input_data)

    prediction = model.predict(input_data)

    st.write("Encoded Prediction:", prediction)

    crop_name = crop_encoder.inverse_transform(prediction)

    st.success(f"Recommended Crop: {crop_name[0]}")
    

    st.balloons()

# Footer
st.divider()
st.caption("Crop Recommendation System using Machine Learning")