# 🌱 IoT-Enabled Smart Agriculture Monitoring System

## 📌 Project Overview

The IoT-Enabled Smart Agriculture Monitoring System is designed to monitor critical agricultural parameters such as temperature, humidity, soil moisture, light intensity, and water level. Based on sensor readings, the system automatically determines irrigation requirements and generates alerts to support efficient farming practices.

This project demonstrates the practical implementation of IoT concepts using ESP32 simulation, cloud integration, data logging, and dashboard visualization.

---

## 🚨 Problem Statement

Traditional farming methods often rely on manual observation, leading to:

* Over-irrigation or under-irrigation
* Water wastage
* Delayed responses to environmental changes
* Reduced crop productivity

This system addresses these challenges through continuous monitoring and automated decision-making.

---

## 🎯 Objectives

* Monitor environmental conditions in real time.
* Simulate IoT sensor integration using ESP32.
* Automate irrigation decisions based on soil conditions.
* Generate alerts for abnormal situations.
* Upload sensor readings to ThingSpeak.
* Visualize agricultural data using Streamlit.

---

## 🛠️ Technologies Used

### Hardware / Simulation

* ESP32
* DHT22 Sensor
* Soil Moisture Sensor (Simulated)
* LDR Sensor
* Water Level Sensor (Simulated)
* Relay/Pump Logic (Simulated)
* Wokwi Simulator

### Software

* Arduino IDE
* Python 3.x
* Streamlit
* Pandas
* ThingSpeak Cloud Platform

---

## 🏗️ System Architecture

```text
Sensors → ESP32/Simulation → Threshold Logic
        → ThingSpeak → CSV Logging
        → Streamlit Dashboard → Alerts
```

Detailed architecture documentation is available in:

```text
docs/architecture.md
```

---

## ✨ Features

* Real-time sensor monitoring
* Automated irrigation logic
* Pump ON/OFF decision making
* High temperature alerts
* Low water level alerts
* Soil moisture monitoring
* ThingSpeak cloud integration
* CSV data logging
* Interactive Streamlit dashboard
* Wokwi-based circuit simulation

---

## 📂 Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/
│   └── smart_agriculture/
│       └── smart_agriculture.ino
│
├── python_simulation/
│   └── simulator.py
│
├── dashboard/
│   └── dashboard.py
│
├── images/
│
├── docs/
│   └── architecture.md
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/IoT-Smart-Agriculture-Monitoring-System.git

cd IoT-Smart-Agriculture-Monitoring-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Project

### 1. Run Python Simulation

```bash
python python_simulation/simulator.py
```

### 2. Launch Dashboard

```bash
streamlit run dashboard/dashboard.py
```

---

## 📊 Sample Output

```text
SMART AGRICULTURE REPORT

Temperature: 26.11 °C
Humidity: 65.93 %
Soil Moisture: 66 %
Light Intensity: 77 %
Water Level: 44 %

Pump Status: OFF

Alerts:
No Alerts
```

---

## ☁️ ThingSpeak Integration

Sensor readings are uploaded to ThingSpeak for cloud-based monitoring and storage.

**Note:** API keys are excluded from the repository for security purposes.

---


## 📈 Learning Outcomes

Through this project, I gained experience in:

* IoT system design
* ESP32 programming
* Sensor integration concepts
* Smart irrigation logic
* Dashboard development
* Cloud platform integration
* Data logging and analysis
* GitHub project documentation

---

## 🔮 Future Enhancements

* Real ESP32 hardware deployment
* MQTT integration
* Mobile application support
* Predictive analytics using Machine Learning
* SMS/Email alert notifications


