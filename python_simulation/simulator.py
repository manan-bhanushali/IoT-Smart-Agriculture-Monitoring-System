import random
import pandas as pd
import datetime
import os
import requests

API_KEY = "N4RVAMNEU3E8HY0C"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_FILE = os.path.join(BASE_DIR, "data", "sensor_data.csv")

os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

def send_to_thingspeak(data):
    try:
        url = (
            f"https://api.thingspeak.com/update?"
            f"api_key={API_KEY}"
            f"&field1={data['temperature']}"
            f"&field2={data['humidity']}"
            f"&field3={data['soil_moisture']}"
            f"&field4={data['water_level']}"
        )
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print("ThingSpeak updated successfully")
        else:
            print(f"ThingSpeak update returned status code: {response.status_code}")
    except Exception as e:
        print(f"Failed to update ThingSpeak: {e}")


def generate_sensor_data():

    return {
        "timestamp": datetime.datetime.now(),

        "temperature": round(random.uniform(20, 42), 2),

        "humidity": round(random.uniform(35, 90), 2),

        "soil_moisture": random.randint(10, 100),

        "light_intensity": random.randint(20, 100),

        "water_level": random.randint(10, 100)
    }

def pump_logic(data):

    alerts = []

    pump_status = "OFF"

    if data["soil_moisture"] < 40:

        if data["water_level"] > 20:
            pump_status = "ON"
            alerts.append("Dry Soil - Pump Activated")
        else:
            alerts.append("Low Water Level")

    if data["temperature"] > 35:
        alerts.append("High Temperature")

    return pump_status, alerts


def save_data(data, pump_status, alerts):

    data["pump_status"] = pump_status
    data["alerts"] = ", ".join(alerts)

    df = pd.DataFrame([data])

    if os.path.exists(OUTPUT_FILE):
        df.to_csv(
            OUTPUT_FILE,
            mode="a",
            header=False,
            index=False
        )
    else:
        df.to_csv(
            OUTPUT_FILE,
            index=False
        )


if __name__ == "__main__":

    sensor_data = generate_sensor_data()

    pump_status, alerts = pump_logic(sensor_data)

    save_data(sensor_data, pump_status, alerts)

    send_to_thingspeak(sensor_data)

    print("\nSMART AGRICULTURE REPORT")
    print("-" * 40)

    for key, value in sensor_data.items():
        print(f"{key}: {value}")

    print(f"\nPump Status: {pump_status}")

    print("Alerts:")

    if alerts:
        for alert in alerts:
            print(f"- {alert}")
    else:
        print("No Alerts")