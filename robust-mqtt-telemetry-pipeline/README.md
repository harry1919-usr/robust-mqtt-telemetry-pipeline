# Robust MQTT Telemetry Pipeline

A lightweight, error-resilient Python script that simulates IoT telemetry data ingestion using the MQTT protocol. This project demonstrates network fault tolerance, background looping, and graceful disconnection handling.

## Features
- **Async Connection Loop:** Uses `connect_async` to keep trying to connect even if the internet is completely down when the script starts.
- **Automatic Reconnection:** Uses background network looping to auto-reconnect the moment internet connectivity drops and comes back.
- **Production-Grade Callbacks:** Utilizes explicit MQTT connection and disconnection logs to track state changes.

## Tech Stack
- Python 3
- Eclipse Paho-MQTT Client
- HiveMQ Public Broker

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/harry1919-usr/robust-mqtt-telemetry-pipeline.git](https://github.com/harry1919-usr/robust-mqtt-telemetry-pipeline.git)
   cd robust-mqtt-telemetry-pipeline

2. Install dependencies:
     pip install paho-mqtt

3. Run the applcation:
     python mqtt_sender.py