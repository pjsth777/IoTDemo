import json
import time
import random
import paho.mqtt.client as mqtt

BROKER = "mqtt-broker"
PORT = 1883

DEVICE_ID = "AC-01"

TOPIC_REGISTER = f"devices/{DEVICE_ID}/register"
TOPIC_TELEMETRY = f"devices/{DEVICE_ID}/telemetry"
TOPIC_HEARTBEAT = f"devices/{DEVICE_ID}/heartbeat"
TOPIC_COMMANDS = f"devices/{DEVICE_ID}/commands"

power = False
temperature = 26
target_temperature = 22
mode = "cool"

def on_connect(client, userdata, flags, rc, properties=None):
    print("AC Connected")
    client.subscribe(TOPIC_COMMANDS)

def on_message(client, userdata, msg):
    global power, target_temperature, mode

    payload = json.loads(msg.payload.decode())

    command = payload.get("command")
    value = payload.get("value")

    if command == "power":
        power = value

    elif command == "setTemperature":
        target_temperature = value
    
    elif command == "setMode":
        mode = value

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

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_start()

registration_payload = {
    "deviceId": DEVICE_ID,
    "deviceType": "AirConditioner",
    "firmwareVersion": "1.0.0"
}

client.publish(
    TOPIC_REGISTER,
    json.dumps(registration_payload),
    retain=True
)

time.sleep(1)


while True:

    if power:
        if temperature > target_temperature:
            temperature -= 1        
        elif temperature < target_temperature:
            temperature += 1

    telemetry = {
        "deviceId": DEVICE_ID,
        "power": power,
        "temperature": temperature,
        "targetTemperature": target_temperature,
        "mode": mode,
        "energyUsage": round(random.uniform(0.5, 2.0), 2)
    }

    heartbeat = {
        "deviceId": DEVICE_ID,
        "timestamp": time.time()
    }

    client.publish(TOPIC_TELEMETRY, json.dumps(telemetry), retain=True)
    client.publish(TOPIC_HEARTBEAT, json.dumps(heartbeat))

    time.sleep(3)