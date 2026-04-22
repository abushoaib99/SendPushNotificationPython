# Send Push Notification

A simple Python script to send push notifications via MQTT.

## Requirements

- install mosquitto (ubuntu dependency `sudo apt install mosquitto mosquitto-clients -y
`)
- Python 3.11+
- paho-mqtt >= 2.1.0

## Installation

```bash
uv sync
```


## Usage

```python
from send_notification import send_notification

send_notification("Title", "Message body")
```

## Configuration

Edit `send_notification.py` to customize:

| Variable | Description | Default |
|----------|-------------|---------|
| `BROKER` | MQTT broker IP address | `192.168.0.104` |
| `PORT` | MQTT broker port | `1883` |
| `TOPIC` | MQTT topic to publish to | `test/topic` |

## Run

```bash
python send_notification.py
```

## How It Works

1. Connects to the MQTT broker
2. Publishes a JSON message with `title` and `body` fields
3. Disconnects from the broker
