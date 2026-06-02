import mqtt from "mqtt";

const MQTT_URL = "ws://localhost:9001";

export const client = mqtt.connect(MQTT_URL);

client.on("connect", () => {
    console.log("Connected to MQTT broker (WebSocket)");
});

export const sendCommand = (deviceId, command, value) => {
    client.publish(
        `devices/${deviceId}/commands`,
        JSON.stringify({
            command,
            value
        })
    );
};