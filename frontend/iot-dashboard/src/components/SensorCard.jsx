import DeviceCard from "./DeviceCard";

import { FaThermometerHalf } from "react-icons/fa";

import {
    ResponsiveContainer,
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip
} from "recharts";

export default function SensorCard({
    id,
    d
}) {
    return (
        <DeviceCard
            title={id}
            status={d.status}
            icon={<FaThermometerHalf size={40}/>}
        >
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

            <p>
                Temperature:
                {" "}
                {d.temperature}
            </p>

            <p>
                Humidity:
                {" "}
                {d.humidity}
            </p>
        </DeviceCard>
    );
}