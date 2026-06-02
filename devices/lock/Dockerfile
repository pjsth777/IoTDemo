FROM python:3.11-slim

WORKDIR /app

COPY lock_simulator.py .

RUN pip install paho-mqtt

CMD ["python", "-u", "lock_simulator.py"]

