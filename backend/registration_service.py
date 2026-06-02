import json
import threading
import time

from datetime import datetime, timezone

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

REGISTER_TOPIC = "devices/+/register"
HEARTBEAT_TOPIC = "devices/+/heartbeat"

devices = {}

lock = threading.Lock()

def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to MQTT Broker")

    client.subscribe(REGISTER_TOPIC)
    client.subscribe(HEARTBEAT_TOPIC)

    print(f"Subscribed to {REGISTER_TOPIC}")

def on_message(client, userdata, msg):

    topic = msg.topic

    if topic.endswith("/heartbeat"):
        
        payload = json.loads(msg.payload.decode())

        device_id = payload["deviceId"]

        print("HEARTBEAT RECEIVED:", device_id)

        with lock:

            if device_id not in devices:
                return
            
            devices[device_id]["lastSeen"] = datetime.now(timezone.utc)

        return

    payload = json.loads(msg.payload.decode())

    device_id = payload["deviceId"]

    with lock:
        devices[device_id] = {
            "deviceType": payload["deviceType"],
            "firmwareVersion": payload["firmwareVersion"],
            "registeredAt": datetime.now(timezone.utc),
            "lastSeen": datetime.now(timezone.utc),
            "status": "Unkown"
        }

    print("\n========= DEVICE REGISTRY =========")

    for id, device in devices.items():

        print(
            f"{id} | "
            f"{device['deviceType']} | "
            f"{device['firmwareVersion']}"
        )

    print("====================================\n")

def monitor_devices():

    while True:

        now = datetime.now(timezone.utc)

        with lock:
            for device in devices.values():

                seconds_since_seen = (
                    now - device["lastSeen"]
                ).total_seconds()

                new_status = (
                    "Offline"
                    if seconds_since_seen > 10
                    else "Online"
                )

                if device["status"] != new_status:
                    device["status"] = new_status
                    print_registry()

        time.sleep(2)

def print_registry():

    print("\n========= DEVICE REGISTRY =========")


    for id, device in devices.items():

        print(
            f"{id} | "
            f"{device['status']} | "
            f"{device['deviceType']}"
        )

    print("====================================\n")


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

try:
    print("Starting MQTT service....")  
    threading.Thread(
        target=monitor_devices,
        daemon=True
    ).start()
    client.loop_forever()
except KeyboardInterrupt:
    print("\nService Stopped by user. Cleaning up....")
except Exception as e:
    print(f"\nAn unexpected error ocurred: {e}")