# Rideau Canal Sensor Simulation

This repository contains the IoT sensor simulator for the Rideau Canal real-time monitoring system.  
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

- Multi-threaded (each sensor runs independently)
- Integrates with Azure IoT Hub using Device SDK
- Easy to configure via `.env`


Data is sent using the Azure IoT Device SDK for Python.

This acts as the "sensor layer" for the full monitoring pipeline.

 Setup Instructions
1. Install dependencies
pip install -r requirements.txt

2. Configure Azure IoT Hub connection

Copy .env.example → .env and set:

IOTHUB_DEVICE_CONNECTION_STRING="your-device-connection-string"

3. Run the simulation
python sensor_simulator.py


And then  see real-time messages being uploaded to IoT Hub.