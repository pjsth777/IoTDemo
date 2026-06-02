import json
import sys
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883

def publish_command(device_id: str, command: str, value):

    topic = f"devices/{device_id.lower()}/commands"

    payload = {
        "deviceId": device_id,
        "command": command,
        "value": value
    }

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(BROKER, PORT)

    client.publish(topic, json.dumps(payload))

    print(f"Sent -> {topic}")
    print(payload)

    client.disconnect()


def parse_value(val: str):

    if val.lower() == "true":
        return True
    if val.lower() == "false":
        return False
    
    try:
        if "." in val:
            return float(val)
        return int(val)
    except:
        return val
    

if __name__ == "__main__":

    if len(sys.argv) < 4:
        print("Usage:")
        print("  python command_service.py <deviceId> <command> <value>")
        print("\nExamples:")
        print("  python command_service.py AC01 power true")
        print("  python command_service.py AC01 setTemperature 18")
        print("  python command_service.py AC01 setMode cool")
        sys.exit(1)

    device_id = sys.argv[1]
    command = sys.argv[2]
    value = parse_value(sys.argv[3])

    publish_command(device_id, command, value)