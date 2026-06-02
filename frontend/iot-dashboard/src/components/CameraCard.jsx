import { sendCommand } from "../mqttClient";
import DeviceCard from "./DeviceCard";

import { FaCamera } from "react-icons/fa";

export default function CameraCard({
    id,
    d
}) {
    return (
        <DeviceCard
            title={id}
            status={d.status}
            icon={
                <FaCamera
                    size={40}
                    color={
                        d.recording
                            ? "red"
                            : "gray"
                    }
                />
            }
        >
            <p>
                Recording:
                {" "}
                {String(d.recording)}
            </p>

            <p>
                Motion:
                {" "}
                {String(d.motionDetected)}
            </p>

            <button
                onClick={() =>
                    sendCommand(
                        id,
                        "recording",
                        !d.recording
                    )
                }
            >
                Toggle Recording
            </button>
        </DeviceCard>
    );
}