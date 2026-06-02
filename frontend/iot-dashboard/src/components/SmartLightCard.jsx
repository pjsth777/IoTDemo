import { sendCommand } from "../mqttClient";
import DeviceCard from "./DeviceCard";

import { FaLightbulb } from "react-icons/fa";

import {
    ResponsiveContainer,
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip
} from "recharts";

export default function SmartLightCard({
    id,
    d
}) {
    return (
        <DeviceCard
            title={id}
            status={d.status}
            icon={
                <FaLightbulb
                    size={40}
                    color={
                        d.power
                            ? "#facc15"
                            : "#9ca3af"
                    }
                />
            }
        >
            <div style={{ height: 200 }}>
                <ResponsiveContainer>
                    <LineChart data={d.history || []}>
                        <XAxis hide />
                        <YAxis />
                        <Tooltip />
                        <Line
                            dataKey="brightness"
                            dot={false}
                        />
                    </LineChart>
                </ResponsiveContainer>
            </div>

            <p>Power: {String(d.power)}</p>
            <p>Brightness: {d.brightness}%</p>
            <p>Mode: {d.mode}</p>

            <button
                onClick={() =>
                    sendCommand(
                        id,
                        "power",
                        !d.power
                    )
                }
            >
                Toggle
            </button>

            <input
                type="range"
                min="0"
                max="100"
                value={d.brightness}
                onChange={(e) =>
                    sendCommand(
                        id,
                        "brightness",
                        Number(e.target.value)
                    )
                }
            />
        </DeviceCard>
    );
}