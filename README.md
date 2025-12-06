# Rideau Canal Sensor Simulation

This repository contains the IoT sensor simulator for the Rideau Canal real-time monitoring system.  
It generates realistic sensor data and sends it to **Azure IoT Hub** every 10 seconds.

## Features
- Simulates 3 sensor locations:
  - Dow's Lake  
  - Fifth Avenue  
  - NAC
- Sends JSON messages every 10 seconds
- Multi-threaded (each sensor runs independently)
- Integrates with Azure IoT Hub using Device SDK
- Easy to configure via `.env`

