FROM python:3.11-slim

WORKDIR /app

COPY sensor_simulator.py .

RUN pip install paho-mqtt

CMD ["python", "-u", "sensor_simulator.py"]

