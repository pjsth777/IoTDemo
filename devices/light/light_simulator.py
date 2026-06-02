import json
import time
import random
import paho.mqtt.client as mqtt

BROKER = "mqtt-broker"
PORT = 1883

DEVICE_ID = "LIGHT-01"

TOPIC_REGISTER = f"devices/{DEVICE_ID}/register"
TOPIC_TELEMETRY = f"devices/{DEVICE_ID}/telemetry"
TOPIC_HEARTBEAT = f"devices/{DEVICE_ID}/heartbeat"
TOPIC_COMMANDS = f"devices/{DEVICE_ID}/commands"


power = False
brightness = 50
mode = "warm"

def on_connect(client, userdata, flags, rc, properties=None):
    client.subscribe(TOPIC_COMMANDS)

def on_message(client, userdata, msg):
    global power, brightness, mode

    cmd = json.loads(msg.payload.decode())

    if cmd["command"] == "power":
        power = cmd["value"]
    
    elif cmd["command"] == "brightness":
        brightness = cmd["value"]

    elif cmd["command"] == "setMode":
        mode = cmd["value"]

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2);
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_start()


client.publish(TOPIC_REGISTER, json.dumps({
    "deviceId": DEVICE_ID,
    "deviceType": "SmartLight",
    "firmwareVersion": "1.0.0"
}), retain=True)

while True:

    telemetry = {
        "deviceId": DEVICE_ID,
        "power": power,
        "brightness": brightness,
        "mode": mode
    }

    client.publish(TOPIC_TELEMETRY, json.dumps(telemetry))
    client.publish(TOPIC_HEARTBEAT, json.dumps({ "deviceId": DEVICE_ID }))

    time.sleep(3)


