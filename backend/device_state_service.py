import json
import threading
import time
from datetime import datetime, timezone

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

REGISTER_TOPIC = "devices/+/register"
HEARTBEAT_TOPIC = "devices/+/heartbeat"
TELEMETRY_TOPIC = "devices/+/telemetry"

devices = {}
lock = threading.Lock()


def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to MQTT Broker")

    client.subscribe(REGISTER_TOPIC)
    client.subscribe(HEARTBEAT_TOPIC)
    client.subscribe(TELEMETRY_TOPIC)

    print("Subscribed to all device topics")

def on_message(client, userdata, msg):

    topic = msg.topic
    payload = json.loads(msg.payload.decode())
    device_id = payload["deviceId"]

    with lock:

        if topic == REGISTER_TOPIC:

            devices[device_id] = {
                "deviceType": payload["deviceType"],
                "firmwareVersion": payload["firmwareVersion"],
                "registeredAt": datetime.now(timezone.utc),
                "lastSeen": datetime.now(timezone.utc),

                "status": "Onilne",

                "power": False,
                "temperature": None,
                "targetTemperature": None,
                "mode": None
            }

        elif topic.endswith("/heartbeat"):

            if device_id in devices:
                devices[device_id]["lastSeen"] = datetime.now(timezone.utc)

        elif topic.endswith("/telemetry"):

            if device_id in devices:
                devices[device_id]["power"] = payload["power"]
                devices[device_id]["temperature"] = payload["temperature"]
                devices[device_id]["targetTemperature"] = payload["targetTemperature"]
                devices[device_id]["mode"] = payload["mode"]
    
    print_state()


def monitor_devices():

    while True:

        now = datetime.now(timezone.utc)

        with lock:

            for device in devices.values():

                seconds = (now - device["lastSeen"]).total_seconds()

                new_status = "Offline" if seconds > 10 else "Online"

                device["status"] = new_status

        time.sleep(2)

def print_state():

    print("\n=========== DEVICE STATE ===========")

    for id, d in devices.items():

        print(
            f"{d} | {d['status']} | "
            f"PWR={d['power']} | "
            f"T={d['temperature']} | "
            f"Target={d['targetTemperature']} | "
            f"Mode={d['mode']}"
        )

    print("====================================\n")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT)

try:
    print("Starting Device State Service.....")

    threading.Thread(target=monitor_devices, daemon=True).start()

    client.loop_forever()

except KeyboardInterrupt:
    print("Stopped")

