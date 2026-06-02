FROM python:3.11-slim

WORKDIR /app

COPY light_simulator.py .

RUN pip install paho-mqtt

CMD ["python", "-u", "light_simulator.py"]

