import json

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

TELEMETRY_TOPIC = "devices/+/telemetry"

device_states = {}

def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to MQTT Broker")

    client.subscribe(TELEMETRY_TOPIC)

    print(f"Subscribed to {TELEMETRY_TOPIC}")


def on_message(cilent, userdata, msg):

    payload = json.loads(msg.payload.decode())

    device_id = payload["deviceId"]

    device_states[device_id] = payload

    print_device_states()

def print_device_states():

    print("\n========== DEVICE STATES ==========")

    for device_id, state in device_states.items():

        print(
            f"{device_id} | "
            f"Power={state['power']} | "
            f"Temp={state['temperature']} | "
            f"Target={state['targetTemperature']} | "
            f"Mode={state['mode']}"
        )
    
    print("====================================\n")


client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

try:
    print("Starting Telemetry Service....")
    client.loop_forever()
except KeyboardInterrupt:
    print("\nTelemetry Service Stopped")
