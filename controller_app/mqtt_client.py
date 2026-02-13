import paho.mqtt.client as mqtt
import json
from datetime import datetime
# MQTT Broker init
broker = "localhost"
port = 1883
username = ""
password = ""

connected = False


# checking for connection
def on_connect(client, userdata, flags, rc):
    global connected
    if rc == 0:
        print("connected to MQTT Broker!")
        connected = True
    else:
        print("failed to connect, return code", rc)
        connected = False
        
# function to regain connection to the broker
def on_disconnect(client, userdata, rc):
    global connected
    if rc != 0:
        print("MQTT controller client suddenly got disconnected, trying to connect again...")
        connected = False
        try:
            client.reconnect()
        except Exception as e:
            print(f"Failed to reconnect: {e}")
    else:
        print("MQTT rightfully disconnected")
        connected = False



# publish controller status
def send_controller_status(client, player_id, action):
    if not connected:
        print("Can't send")
        return

    topic = f"pacman/control/{player_id}"
    message = {"action": action, "timestamp": datetime.now().isoformat()[:-3]}
    client.publish(topic, json.dumps(message), qos=0)


client = mqtt.Client()
client.username_pw_set(username, password)
client.on_connect = on_connect

def connect_controller_mqtt_client():
    try:
        client.connect(broker, port, 60)
        client.loop_start()
    except Exception as e:
        print("MQTT NOT CONNECTED",e)

