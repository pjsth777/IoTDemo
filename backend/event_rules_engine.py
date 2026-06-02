import json
import threading
import time

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

STATE_TOPIC = "devices/+/state"
ALERT_TOPIC = "devices/alerts"

alerts_lock = threading.Lock()

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

def publish_alert(device_id, level, message, data):
    print("comest to publish alert")
    alert = {
        "deviceId": device_id,
        "level": level,
        "message": message,
        "data": data,
        "timestamp": time.time()
    }

    client.publish(ALERT_TOPIC, json.dumps(alert))
    print("ALERT:", alert)

def evaluate_rules(device):

    print(device)

    device_id = device.get("deviceId")

    if device.get("temperature", 0) > 30:
        publish_alert(
            device_id,
            "CRITICAL",
            "Temperature too high",
            {"temperature": device["temperature"]}
        )

    if device.get("status") == "Offline":
        publish_alert(
            device_id,
            "CRITICAL",
            "Device is offline",
            {}
        )

    if device.get("power") and device.get("temperature", 0) > 20:
        publish_alert(
            device_id,
            "WARNING",
            "Device running inefficiently",
            {
                "power": device["power"],
                "temperature": device["temperature"]
            }
        )

def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Rules Engine Connected")
    client.subscribe(STATE_TOPIC)

def on_message(client, userdata, msg):
    try:
        device = json.loads(msg.payload.decode())
        evaluate_rules(device)
    except Exception as e:
        print("Rule error:", e)


client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

try:   
    print("Event Rules Engine Running...")
    client.loop_forever()
except KeyboardInterrupt:
    print("User cancelled.")