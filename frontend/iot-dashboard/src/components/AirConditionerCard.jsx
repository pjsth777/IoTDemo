import { sendCommand } from "../mqttClient";
import DeviceCard from "./DeviceCard";

import { FaSnowflake } from "react-icons/fa";

import {
    ResponsiveContainer,
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip
} from "recharts";

export default function AirConditionerCard({
    id,
    d,
    lastAck
}) {
    return (
        <DeviceCard
            title={id}
            status={d.status}
            icon={<FaSnowflake size={30} color="#3b82f6" />}
        >
            {lastAck && (
                <p style={{ color: "#22c55e" }}>
                    Last Command:
                    {" "}
                    {lastAck.command}
                    {" = "}
                    {String(lastAck.value)}
                </p>
            )}

            <div style={{ height: 200 }}>
                <ResponsiveContainer>
                    <LineChart data={d.history || []}>
                        <XAxis hide />
                        <YAxis />
                        <Tooltip />
                        <Line
                            dataKey="temperature"
                            dot={false}
                        />
                    </LineChart>
                </ResponsiveContainer>
            </div>

            <h1>{d.temperature}°C</h1>

            <p>Power: {String(d.power)}</p>
            <p>Target: {d.targetTemperature}</p>
            <p>Mode: {d.mode}</p>
            <p>⚡ {d.energyUsage} kWh</p>

            <button
                onClick={() =>
                    sendCommand(
                        id,
                        "power",
                        !d.power
                    )
                }
            >
                {d.power ? "Turn Off" : "Turn On"}
            </button>

            <button
                onClick={() =>
                    sendCommand(
                        id,
                        "setTemperature",
                        d.targetTemperature - 1
                    )
                }
            >
                -
            </button>

            <button
                onClick={() =>
                    sendCommand(
                        id,
                        "setTemperature",
                        d.targetTemperature + 1
                    )
                }
            >
                +
            </button>
        </DeviceCard>
    );
}