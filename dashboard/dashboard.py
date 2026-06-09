import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    layout="wide"
)

st.title("🌱 IoT Smart Agriculture Monitoring Dashboard")

try:

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(BASE_DIR, "data", "sensor_data.csv")
    df = pd.read_csv(data_path)


    st.subheader("Latest Sensor Reading")

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperature",
        f"{latest['temperature']} °C"
    )

    col2.metric(
        "Humidity",
        f"{latest['humidity']} %"
    )

    col3.metric(
        "Soil Moisture",
        f"{latest['soil_moisture']} %"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Light Intensity",
        f"{latest['light_intensity']} %"
    )

    col2.metric(
        "Water Level",
        f"{latest['water_level']} %"
    )

    col3.metric(
        "Pump Status",
        latest['pump_status']
    )

    st.subheader("Sensor Trends")

    st.line_chart(
        df[
            [
                "temperature",
                "humidity",
                "soil_moisture",
                "water_level"
            ]
        ]
    )

    st.subheader("Recent Alerts")

    alerts = df[
        df["alerts"] != ""
    ][["timestamp", "alerts"]]

    st.dataframe(alerts.tail(10))

    st.subheader("Complete Dataset")

    st.dataframe(df)

except FileNotFoundError:

    st.warning(
        "No sensor data found. Run simulator.py first."
    )