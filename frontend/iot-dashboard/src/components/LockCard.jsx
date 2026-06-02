import { sendCommand } from "../mqttClient";
import DeviceCard from "./DeviceCard";

import {
    FaLock,
    FaLockOpen
} from "react-icons/fa";

export default function LockCard({
    id,
    d
}) {
    return (
        <DeviceCard
            title={id}
            status={d.status}
            icon={
                d.locked
                    ? <FaLock size={40}/>
                    : <FaLockOpen size={40}/>
            }
        >
            <p>
                Locked:
                {" "}
                {String(d.locked)}
            </p>

            <p>
                Battery:
                {" "}
                {d.battery}%
            </p>

            <div
                style={{
                    width: "100%",
                    height: 12,
                    background: "#333",
                    borderRadius: 20
                }}
            >
                <div
                    style={{
                        width: `${d.battery}%`,
                        height: "100%",
                        background: "#22c55e",
                        borderRadius: 20
                    }}
                />
            </div>

            <br />

            <button
                onClick={() =>
                    sendCommand(
                        id,
                        "locked",
                        !d.locked
                    )
                }
            >
                {d.locked
                    ? "Unlock"
                    : "Lock"}
            </button>
        </DeviceCard>
    );
}