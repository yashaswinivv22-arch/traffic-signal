import streamlit as st
import joblib
import pandas as pd

idle_model = joblib.load("idle_prediction_model.pkl")
co2_model = joblib.load("co2_prediction_model.pkl")

st.title("Smart Green City - Idle Emission Predictor")

vehicle_count = st.slider("Vehicle Count", 10, 150, 50)
signal_duration = st.slider("Signal Duration (seconds)", 30, 180, 60)
wait_time = st.slider("Average Wait Time", 20, 150, 40)
temperature = st.slider("Temperature", 20, 45, 30)
aqi = st.slider("AQI", 50, 300, 100)

input_data = pd.DataFrame({
    "vehicle_count":[vehicle_count],
    "signal_duration":[signal_duration],
    "avg_wait_time":[wait_time],
    "temperature":[temperature],
    "aqi":[aqi]
})

if st.button("Predict"):
    idle = idle_model.predict(input_data)
    co2 = co2_model.predict(input_data[["vehicle_count","signal_duration","avg_wait_time","aqi"]])

    if idle[0] == 1:
        st.error("⚠ High Idle Probability!")
    else:
        st.success("Traffic Condition Normal")

    st.write("Estimated CO2 Emission:", round(co2[0],2))