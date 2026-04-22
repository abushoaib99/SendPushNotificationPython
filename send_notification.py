import json
import paho.mqtt.client as mqtt

BROKER = "192.168.0.104" # This is my PC IP
PORT = 1883
TOPIC = "test/topic"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT, 60)

def send_notification(title, body):
    message = {
        "title": title,
        "body": body
    }

    client.publish(TOPIC, json.dumps(message), qos=1)
    print("Sent!")

send_notification("Hello", "MQTT is working new 2")

client.disconnect()