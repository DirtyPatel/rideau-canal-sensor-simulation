import json
import time
import random
from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv
import os
import datetime
import threading

load_dotenv()

# Read interval
SEND_INTERVAL = int(os.getenv("SEND_INTERVAL", 10))

# Device connection strings
CONNECTION_STRINGS = {
    "Dow's Lake": os.getenv("DOWS_LAKE_CONNECTION_STRING"),
    "Fifth Avenue": os.getenv("FIFTH_AVENUE_CONNECTION_STRING"),
    "NAC": os.getenv("NAC_CONNECTION_STRING")
}

def simulate_sensor_data(location_name):
    """
    Generates mock sensor readings for:
    - Ice thickness (cm)
    - Surface temperature (°C)
    - Snow accumulation (cm)
    - External temperature (°C)
    """

    return {
        "location": location_name,
        "timestamp": datetime.datetime.utcnow().isoformat(),

        "iceThickness": round(random.uniform(20, 40), 2),
        "surfaceTemp": round(random.uniform(-15, 3), 2),
        "snowAccumulation": round(random.uniform(0, 15), 2),
        "externalTemp": round(random.uniform(-20, 5), 2)
    }

def start_device_client(location_name, connection_string):
    """Creates a device client for each simulated sensor."""
    try:
        client = IoTHubDeviceClient.create_from_connection_string(connection_string)
        print(f"[OK] Connected device: {location_name}")
    except Exception as e:
        print(f"[ERROR] Failed to connect device {location_name}: {e}")
        return None
    return client

def send_data_loop(location_name, connection_string):
    """Continuously sends sensor data every SEND_INTERVAL seconds."""
    client = start_device_client(location_name, connection_string)

    if not client:
        return

    while True:
        data = simulate_sensor_data(location_name)
        msg = Message(json.dumps(data))
        msg.content_encoding = "utf-8"
        msg.content_type = "application/json"

        try:
            client.send_message(msg)
            print(f"[SENT] {location_name} → {data}")
        except Exception as e:
            print(f"[ERROR] Sending from {location_name}: {e}")

        time.sleep(SEND_INTERVAL)

if __name__ == "__main__":
    print("Starting Rideau Canal Sensor Simulator...\n")

    threads = []

    for location, conn_str in CONNECTION_STRINGS.items():
        if conn_str:
            t = threading.Thread(target=send_data_loop, args=(location, conn_str))
            t.start()
            threads.append(t)
        else:
            print(f"[WARNING] Missing connection string for: {location}")

    for t in threads:
        t.join()
