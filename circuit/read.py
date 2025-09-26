import paho.mqtt.client as mqtt
from gpiozero import LED
from time import sleep

def on_connect(client, userdata, flags, rc):
    print("Connected with result code "+str(rc))

    # Here you can subscribe to whatever topics you like
    # use '#' for a 'wildcard' - subscribe to any messages
    client.subscribe("glblcd/akwa-philipa-space")

led = LED(17)

def on_message(client, userdata, msg):
    if led.is_lit : 
        led.off()
    else:
        led.on()
    print(msg.topic + " \n " + msg.payload.decode("utf-8") + " \n ")

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message


client.connect("197.255.72.230", 1883, 60)
client.loop_forever()