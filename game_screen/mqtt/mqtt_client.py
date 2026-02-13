import paho.mqtt.client as mqtt
from datetime import datetime
import json

# MQTT Broker init
broker = "localhost"
port = 1883
username = ""
password = ""
topic_subscribe = "pacman/control/+"

connected = False


# checking for connection
def on_connect(client, userdata, flags, rc):
    global connected
    if rc == 0:
        connected = True
        print("connected to MQTT Broker!")
    else:
        connected = False
        print("failed to connect, return code", rc)

# function to regain connection to the broker
def on_disconnect(client, userdata, rc):
    global connected
    if rc != 0:
        print("MQTT game client suddenly got disconnected, trying to connect again...")
        connected = False
        try:
            client.reconnect()
        except Exception as e:
            print(f"Failed to reconnect: {e}")
    else:
        print("MQTT rightfully disconnected")
        connected = False

# function to subscribe to topics
def subscribe_to_topic(client, topic):
        client.subscribe(topic_subscribe)
        print(f"subscribed to topic: {topic}")

# handling incoming messages
def on_message(client, userdata, msg):
    print(f"Received message on topic {msg.topic}: {msg.payload.decode()}")

def send_join_status(client, player_id):
    topic = "pacman/join"
    message = {"player_id_joined" : player_id, "timestamp": datetime.now().isoformat()[:-3]}
    client.publish(topic, json.dumps(message), qos=2)

def send_game_status(client, state):
    topic = "pacman/state"
    message = {"state" : state, "timestamp": datetime.now().isoformat()[:-3]}
    client.publish(topic, json.dumps(message), qos=1)

def send_life_status_per_player(client, player_id, lives):
    topic = f"pacman/lives/{player_id}"
    message = {"lives": f" {lives} remaining for {player_id}", "timestamp": datetime.now().isoformat()[:-3]}
    client.publish(topic, json.dumps(message), qos=2)


client = mqtt.Client()
client.username_pw_set(username, password)
client.on_connect = on_connect
client.on_message = on_message

def connect_game_screen_mqtt():
    try:
        client.connect(broker, port, 60)
        subscribe_to_topic(client, topic_subscribe)
        client.loop_start()
    except Exception as e:
        print(f"Can't connect {e}")


