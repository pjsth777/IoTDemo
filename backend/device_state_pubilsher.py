import json
import threading
import time

from datetime import datetime, timezone

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

REGISTER_TOPIC = "devices/+/register"
TELEMETRY_TOPIC = "devices/+/telemetry"
HEARTBEAT_TOPIC = "devices/+/heartbeat"

devices = {}


lock = threading.Lock()

def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to MQTT Broker")

    client.subscribe(REGISTER_TOPIC)
    client.subscribe(TELEMETRY_TOPIC)
    client.subscribe(HEARTBEAT_TOPIC)

    print(f"Subscribed to {REGISTER_TOPIC}")
    print(f"Subscribed to {TELEMETRY_TOPIC}")
    print(f"Subscribed to {HEARTBEAT_TOPIC}")


def handle_registration(payload):

    device_id = payload["deviceId"]

    if device_id not in devices:
        devices[device_id] = {}

    devices[device_id].update({
        "deviceId": device_id,
        "deviceType": payload["deviceType"],
        "firmwareVersion": payload["firmwareVersion"],
        "registeredAt": datetime.now(timezone.utc).isoformat(),
        "status": "Online"
    })


def handle_telemetry(payload):

    device_id = payload["deviceId"]

    if device_id not in devices:
        devices[device_id] = {}

    devices[device_id].update(payload)


def handle_heartbeat(payload):

    device_id = payload["deviceId"]

    if device_id not in devices:
        devices[device_id] = {}

    devices[device_id]["lastSeen"] = datetime.now(timezone.utc)

def on_message(client, userdata, msg):

    payload = json.loads(
        msg.payload.decode()
    )

    topic = msg.topic

    with lock:

        if topic.endswith("/register"):
            handle_registration(payload)

        elif topic.endswith("/telemetry"):
            handle_telemetry(payload)

        elif topic.endswith("/heartbeat"):
            handle_heartbeat(payload)


def publish_device_states():

    while True:

        with lock:

            now = datetime.now(timezone.utc)

            for device_id, device in devices.items():

                last_seen = device.get("lastSeen")

                if last_seen:

                    seconds_since_seen = (now - last_seen).total_seconds()

                    device["status"] = (
                        "Offline"
                        if seconds_since_seen > 10
                        else "Online"
                    )
                
                topic = (
                    f"devices/{device_id.lower()}/state"
                )

                publish_payload = {
                    key: value
                    for key, value in device.items()
                    if key != "lastSeen"
                }

                result = client.publish(
                    topic,
                    json.dumps(
                        publish_payload,
                        default=str
                    )
                )

                print(
                    "Published state:",
                    topic,
                    result.rc,
                    publish_payload
                )

        time.sleep(2)


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

try:

    print("Starting MQTT service....")

    threading.Thread(
        target=publish_device_states,
        daemon=True
    ).start()

    client.loop_forever()

except KeyboardInterrupt:
    print("\nService stopped by user. Cleaning up...")
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")