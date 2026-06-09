# System Architecture

## Overview

The IoT-Enabled Smart Agriculture Monitoring System monitors environmental conditions and assists in irrigation decisions using sensor data analysis, dashboard visualization, and cloud integration.

## Architecture Diagram

```text
+--------------------+
| Virtual Sensors    |
|--------------------|
| DHT22              |
| Soil Moisture      |
| LDR                |
| Water Level        |
+---------+----------+
          |
          v
+--------------------+
| ESP32 / Simulation |
|--------------------|
| Sensor Processing  |
| Threshold Checking |
| Pump Logic         |
| Alert Generation   |
+---------+----------+
          |
          +------------------+
          |                  |
          v                  v
+----------------+   +------------------+
| ThingSpeak     |   | CSV Data Logging |
| Cloud Platform |   | Local Storage    |
+--------+-------+   +---------+--------+
         |                     |
         +----------+----------+
                    |
                    v
         +----------------------+
         | Streamlit Dashboard  |
         |----------------------|
         | Sensor Visualization |
         | Alerts Display       |
         | Pump Status          |
         +----------------------+
```

## Workflow

1. Sensor values are generated through simulation.
2. Environmental parameters are analyzed.
3. Threshold conditions are evaluated.
4. Irrigation decisions are made automatically.
5. Alerts are generated when abnormal conditions occur.
6. Data is logged into CSV files.
7. Sensor readings are uploaded to ThingSpeak.
8. Streamlit dashboard visualizes the collected data.

## Threshold Conditions

* Soil Moisture < 40% → Pump ON
* Water Level < 20% → Low Water Alert
* Temperature > 35°C → High Temperature Alert

## Outputs

* Pump Status (ON/OFF)
* Environmental Alerts
* CSV Reports
* ThingSpeak Cloud Updates
* Dashboard Visualization
