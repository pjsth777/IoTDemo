FROM python:3.11-slim

WORKDIR /app

COPY camera_simulator.py .

RUN pip install paho-mqtt

CMD ["python", "-u", "camera_simulator.py"]