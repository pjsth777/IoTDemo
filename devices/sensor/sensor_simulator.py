import json
import time
import random
import paho.mqtt.client as mqtt

BROKER = "mqtt-broker"
PORT = 1883

DEVICE_ID = "TEMP-01"

TOPIC_REGISTER = f"devices/{DEVICE_ID}/register"
TOPIC_TELEMETRY = f"devices/{DEVICE_ID}/telemetry"
TOPIC_HEARTBEAT = f"devices/{DEVICE_ID}/heartbeat"
TOPIC_COMMANDS = f"devices/{DEVICE_ID}/commands"

temperature = 20 + random.random() * 10
humidity = random.randint(30, 70)

def on_connect(client, userdata, flags, rc, properties=None):
    client.subscribe(TOPIC_COMMANDS)

def on_message(client, userdata, msg):
    global temperature, humidity

    payload = json.loads(msg.payload.decode())

    command = payload.get("command")
    value = payload.get("value")

    if command == "temperature":
        temperature = value
    
    elif command == "humidity":
        humidity = value

    ack = {
        "deviceId": DEVICE_ID,
        "command": command,
        "value": value,
        "status": "success",
        "timestamp": time.time()
    }

    client.publish(
        f"devices/{DEVICE_ID}/ack",
        json.dumps(ack)
    )

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2);
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_start()

registration_payload = {
    "deviceId": DEVICE_ID,
    "deviceType": "Sensor",
    "firmwareVersion": "1.0.0"
}

client.publish(
    TOPIC_REGISTER, 
    json.dumps(registration_payload),
    retain=True
)

while True:

    telemetry = {
        "deviceId": DEVICE_ID,
        "temperature": temperature,
        "humidity": humidity
    }

    client.publish(TOPIC_TELEMETRY, json.dumps(telemetry))
    client.publish(TOPIC_HEARTBEAT, json.dumps({ "deviceId": DEVICE_ID }))

    time.sleep(3)


