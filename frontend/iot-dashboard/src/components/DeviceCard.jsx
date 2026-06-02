import { useState } from "react";

export default function DeviceCard({
    title,
    icon,
    children,
    status
}) {

    const [expanded, setExpanded] = useState(true);

    return (
        <div
            style={{
                background: "#111",
                color: "white",
                borderRadius: 16,
                padding: 20,
                boxShadow: "0 4px 12px rgba(0,0,0,.3)",
                marginBottom: 20
            }}
        >
            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    cursor: "pointer"
                }}
                onClick={() => setExpanded(!expanded)}
            >
                <div
                    style={{
                        display: "flex",
                        alignItems: "center",
                        gap: 12
                    }}
                >
                    {icon}
                    <h3>{title}</h3>
                </div>

                <span
                    style={{
                        background:
                            status === "Online"
                                ? "#22c55e"
                                : "#ef4444",
                        color: "black",
                        padding: "4px 10px",
                        borderRadius: 20,
                        fontWeight: "bold"
                    }}
                >
                    {status}
                </span>
            </div>

            {expanded && (
                <div style={{ marginTop: 20 }}>
                    {children}
                </div>
            )}
        </div>
    );
}