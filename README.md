# IoT Device Management Platform

A real-time IoT Device Management Platform built using MQTT, Docker, Python, and React.

This project simulates multiple IoT devices communicating through an MQTT broker while providing a live dashboard for monitoring device status, telemetry, and remote control.

---

## Features

### Device Simulation

Simulated IoT devices:

- Air Conditioner
- Smart Light
- Smart Lock
- Temperature Sensor
- Security Camera

Each device:

- Registers itself automatically
- Publishes telemetry
- Sends heartbeat messages
- Receives commands
- Publishes command acknowledgements

---

### MQTT Communication

Communication is handled through MQTT topics.

#### Registration

devices/{deviceId}/register

#### Telemetry

devices/{deviceId}/telemetry

#### Heartbeat

devices/{deviceId}/heartbeat

#### Commands

devices/{deviceId}/commands

#### Command Acknowledgements

devices/{deviceId}/ack

#### Unified Device State

devices/{deviceId}/state

---

### Device State Publisher

A backend aggregation service subscribes to:

- Registration topics
- Telemetry topics
- Heartbeat topics

and publishes a unified state topic:

devices/{deviceId}/state

This provides a single source of truth for the frontend.

---

### React Dashboard

The dashboard provides:

- Real-time device monitoring
- Online / Offline indicators
- Live telemetry updates
- Historical charts
- Device-specific controls
- Command acknowledgements

---

## Architecture

```

┌─────────────────────┐
│ React Dashboard │
└──────────┬──────────┘
│
devices/+/state
│
▼

┌─────────────────────┐
│ Device State │
│ Publisher │
└──────────┬──────────┘
│
├──────── devices/+/register
├──────── devices/+/telemetry
└──────── devices/+/heartbeat

▼

┌─────────────────────┐
│ MQTT Broker │
│ Mosquitto │
└──────────┬──────────┘
│
├──── AC Simulator
├──── Light Simulator
├──── Lock Simulator
├──── Sensor Simulator
└──── Camera Simulator

```

---

## Technology Stack

---

### Backend

- Python 3.11
- Paho MQTT

---

### Frontend

- React
- Vite
- MQTT.js
- Recharts
- React Icons

---

### Infrastructure

- Docker
- Docker Compose
- Eclipse Mosquitto

---


---

## Prerequisites

Install:

- Docker Desktop
- Node.js 18+
- Python 3.11+

---


---

## Running the Project

---

### Start MQTT Broker and Simualted Devices

```

docker compose up --build

```

This starts:
- Mosquitto MQTT Broker
- AC Simulator
- Smart Light Simulator
- Smart Lock Simulator
- Temperature Sensor Simulator
- Security Camera Simulator

---

### Start Device State Publisher

From the project root:

```

python -u backend/device_state_publisher.py

```

---

### Start React Dashboard

----

Navigate to frontend:

```

cd frontend

```

Install Dependencies

```

npm install

```

Run:

```

npm run dev

```

Open:

http://localhost:5173

---