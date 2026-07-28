# ``python
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import time
from charts import (
    nutrient_bar_chart,
    nutrient_pie_chart,
    radar_chart,
    confidence_gauge
)
from database import (
    create_table,
    insert_prediction,
    load_history
)

# Load model and encoder
model = joblib.load("crop_recommendation_model.pkl")
crop_encoder = joblib.load("label_encoder.pkl")
create_table()

# Page Configuration
st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌱",
    layout="wide"
)
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)




# Sidebar
st.sidebar.title("🌿 Project Info")
st.sidebar.success("Machine Learning Project")
st.sidebar.info("Crop Recommendation System")
st.sidebar.markdown("---")
st.sidebar.write("Enter soil values and get crop recommendations.")

# Title
# Title

st.markdown("""
<div class="hero">

<h1>🌱 Crop Recommendation System</h1>

<p>
AI Powered Smart Agriculture using Machine Learning
</p>

</div>
""", unsafe_allow_html=True)

st.divider()


# Input Fields
st.markdown('<div class="input-card">', unsafe_allow_html=True)

st.markdown("## 🌿 Enter Soil Parameters")

col1, col2 = st.columns(2)

with col1:

   N = st.number_input("🟢 Nitrogen (N)")
   P = st.number_input("🟠 Phosphorus (P)")
   K = st.number_input("🟣 Potassium (K)")
    
    

with col2:

    rainfall =  st.number_input("🌧 Rainfall (mm)")

    soil_texture = st.number_input("🌍 Soil Texture")

predict = st.button("🚀 Predict Crop")

st.markdown("</div>", unsafe_allow_html=True)

# Prediction Button
# Prediction Button
if predict:

    progress = st.progress(0)

    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    with st.spinner("🌱 Analyzing Soil Data..."):

        input_data = pd.DataFrame(
            [[N, P, K, rainfall, soil_texture]],
            columns=[
                'N',
                'P',
                'K',
                'rainfall',
                'soil_texture'
            ]
        )

        prediction = model.predict(input_data)

        crop_name = crop_encoder.inverse_transform(prediction)

        insert_prediction(
            N,
            P,
            K,
            rainfall,
            soil_texture,
            crop_name[0]
        )

    # Crop Icons
    crop_icons = {
        "Rice": "🌾",
        "Wheat": "🌽",
        "Maize": "🌱",
        "Sugarcane": "🎋",
        "Cotton": "☁️",
        "Barley": "🌿"
    }

    icon = crop_icons.get(crop_name[0], "🌱")

    # Result Card
    st.markdown(f"""
    <div class="result-card">

    <h1>{icon}</h1>

    <h2>Recommended Crop</h2>

    <h1>{crop_name[0]}</h1>

    <p>
    Prediction completed successfully using the trained XGBoost model.
    </p>

    </div>
    """, unsafe_allow_html=True)

    # ==============================
    # Analytics Dashboard
    # ==============================

    st.divider()

    st.markdown("""
<h2 style="
    color:#1B5E20;
    font-weight:700;
    margin-bottom:20px;
">
📊 Soil Analytics Dashboard
</h2>
""", unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Nitrogen", f"{N:.1f}")
    m2.metric("Phosphorus", f"{P:.1f}")
    m3.metric("Potassium", f"{K:.1f}")
    m4.metric("Rainfall", f"{rainfall:.1f} mm")

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            nutrient_bar_chart(N, P, K, rainfall),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            nutrient_pie_chart(N, P, K),
            use_container_width=True
        )

    st.plotly_chart(
        radar_chart(
            N,
            P,
            K,
            rainfall,
            soil_texture
        ),
        use_container_width=True
    )

    try:
        probabilities = model.predict_proba(input_data)
        confidence = probabilities.max() * 100

        st.plotly_chart(
            confidence_gauge(confidence),
            use_container_width=True
        )

    except:
        st.info("Confidence score is not available for this model.")

    st.balloons()
    st.snow()

    with st.expander("📊 View Input Data"):
        st.dataframe(input_data)
    # ======================================================
# Prediction History
# ======================================================

st.divider()

st.markdown("""
<h2 style="
color:#1B5E20;
font-weight:700;
margin-bottom:20px;
">
📜 Prediction History
</h2>
""", unsafe_allow_html=True)

history = load_history()

if history.empty:
    st.info("No predictions available yet.")

else:

    # ==========================================
    # STEP 7 - Dashboard Statistics
    # ==========================================

    st.markdown("""
<h2 style="
color:#1B5E20;
font-weight:700;
margin-bottom:20px;
">
📈 Prediction Statistics
</h2>
""", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Predictions",
        len(history)
    )

    col2.metric(
        "Unique Crops",
        history["predicted_crop"].nunique()
    )

    col3.metric(
        "Latest Crop",
        history.iloc[0]["predicted_crop"]
    )

    st.write("")

    # ==========================================
    # Prediction History Table
    # ==========================================

    st.dataframe(
        history,
        use_container_width=True,
        hide_index=True
    )

    # ==========================================
    # STEP 6 - Download CSV
    # ==========================================

    csv = history.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Prediction History",
        csv,
        "prediction_history.csv",
        "text/csv"
    )

    st.write("")

    # ==========================================
    # STEP 8 - Most Recommended Crops Chart
    # ==========================================

    import plotly.express as px

    crop_count = (
        history["predicted_crop"]
        .value_counts()
        .reset_index()
    )

    crop_count.columns = ["Crop", "Count"]

    fig = px.bar(
        crop_count,
        x="Crop",
        y="Count",
        title="🌾 Most Recommended Crops",
        color="Count",
        color_continuous_scale="Greens"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Crop",
        yaxis_title="Number of Recommendations"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ======================================================
# Footer
# ======================================================

st.divider()

st.markdown("""
---
<div style='text-align:center; color:gray;'>

### 🌱 Smart Crop Recommendation System

Developed using **Python • Streamlit • XGBoost • Random forest • Plotly**

© 2026 Bibek Kumar Sah Bibek Panday Buddhiraj Sah Shivam Kumar sah Everest Engineering College

</div>
""", unsafe_allow_html=True)


