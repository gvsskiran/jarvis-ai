import streamlit as st
import pandas as pd
from model import predict_rain, accuracy

st.set_page_config(page_title="Rainfall AI", layout="centered")

st.title("🌧️ Rainfall Prediction AI")

# Inputs
temp = st.slider("🌡️ Temperature (°C)", 0, 50, 25)
hum = st.slider("💧 Humidity (%)", 0, 100, 50)
wind = st.slider("🌬️ Wind Speed (km/h)", 0, 50, 10)

# Show accuracy
st.info(f"Model Accuracy: {round(accuracy*100, 2)}%")

# Predict button
if st.button("Predict"):
    result = predict_rain(temp, hum, wind)
    st.success(result)

# ================= GRAPH SECTION =================

st.subheader("📊 Data Visualization")

# Load data
data = pd.read_csv("rain_data.csv")

# Line chart
st.line_chart(data[["temperature", "humidity", "wind"]])

# Bar