# Rideau Canal Sensor Simulation

This repository contains the Python-based IoT sensor simulator for the Rideau Canal real-time monitoring system.  
It generates realistic sensor data and sends it to Azure IoT Hub every 10 seconds.

## Features
- Simulates 3 sensor locations:
  - Dow's Lake  
  - Fifth Avenue  
  - NAC
- Sends JSON messages every 10 seconds
    
    {
  "location": "DowsLake",
  "iceThickness": 34.2,
  "surfaceTemp": -6.1,
  "externalTemp": -12.4,
  "snowAccumulation": 9.8
}

- Sends data at a fixed interval (e.g., every 10 seconds)

- Each location can run independently

- Integrates with Azure IoT Hub using the Azure IoT Device SDK for Python

- Fully configurable using environment variables in .env

 ## Setup Instructions
1. Install dependencies
pip install -r requirements.txt

2. Configure Azure IoT Hub connection

Copy .env.example → .env and set:

IOTHUB_DEVICE_CONNECTION_STRING="your-device-connection-string"

3. Run the simulation
python sensor_simulator.py


This simulator pretends to be three real sensors placed around the Rideau Canal. It continuously sends environmental readings to IoT Hub so the rest of the pipeline (Stream Analytics, Cosmos DB, Blob Storage, Dashboard) can process and display the data in real time.