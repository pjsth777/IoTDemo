import { useEffect, useState } from "react";
import { client, sendCommand } from "./mqttClient";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer
} from "recharts"
import AirConditionerCard from "./components/AirConditionerCard";
import SmartLightCard from "./components/SmartLightCard";
import LockCard from "./components/LockCard";
import SensorCard from "./components/SensorCard";
import CameraCard from "./components/CameraCard";
import './App.css'

function App() {

  const [devices, setDevices] = useState({});
  const [lastAck, setLastAck] = useState({});

  useEffect(() => {

    client.subscribe("devices/+/state");
    client.subscribe("devices/+/ack");
    client.subscribe("devices/alerts");

    client.on("message", (topic, message) => {

      const data = JSON.parse(message.toString());

      const deviceId = data.deviceId;

      if (topic.includes("state"))
      {
        setDevices(prev => {
          const updated = { ...prev };
  
          const existing = updated[deviceId] || {};
  
          updated[deviceId] = {
            ...existing,
            ...data
          };
  
          const history = existing.history || [];
  
          updated[deviceId].history = [
            ...history,
            {
              time: Date.now(),
              ...data
            },
          ].slice(-20);
  
          return updated;
        })
      }

      if (topic.includes("ack"))
      {
        setLastAck(prev => ({
          ...prev,
          [deviceId]: data
        }));
      }

      if (topic.includes("alerts"))
      {
        console.log("ALERT:", data);
      }


    });
  }, []);

  return (
    <div
        style={{
          padding: 20,
          background: "#000000",
          minHeight: "100vh"
        }}
      >
        
      <h1>IoT Dashboard</h1>
      <br />

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(auto-fit,minmax(350px,1fr))",
          gap: "20px"
        }}
      >

        {Object.entries(devices).map(([id, d]) => {

          switch (d.deviceType) {

            case "AirConditioner":
              return (
                <AirConditionerCard
                  key={id}
                  id={id}
                  d={d}
                  lastAck={lastAck[id]}
                />
              );

            case "SmartLight":
              return (
                <SmartLightCard 
                  key={id}
                  id={id}
                  d={d}
                />
              );
            
            case "Lock":
              return (
                <LockCard 
                  key={id}
                  id={id}
                  d={d}
                />
              );

            case "Sensor":
              return (
                <SensorCard 
                  key={id}
                  id={id}
                  d={d}
                />
              );

            case "Camera":
              return (
                <CameraCard 
                  key={id}
                  id={id}
                  d={d}
                />
              );

            default:
              return null;
          }
        })}
      </div>
    </div>
  );
}

export default App;