import network
import socket
import dht
from machine import Pin
import math

ssid = "vivo V23e 5G"
password = "Nevlous123"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid,password)

while not wifi.isconnected():
    pass

print("Connected:",wifi.ifconfig())

sensor = dht.DHT11(Pin(4))

w_temp = 0.32
w_hum = 0.18
bias = -12.7

def sigmoid(x):
    return 1/(1+math.exp(-x))

def predict(temp,hum):

    z = (w_temp * temp) + (w_hum * hum) + bias
    probability = sigmoid(z)

    if probability > 0.5:
        return "Hot/Humid"
    else:
        return "Comfortable"

addr = socket.getaddrinfo('0.0.0.0',80)[0][-1]

server = socket.socket()
server.bind(addr)
server.listen(1)

print("Web server running...")

while True:

    client, addr = server.accept()

    request = client.recv(1024)

    sensor.measure()

    temp = sensor.temperature()
    hum = sensor.humidity()

    prediction = predict(temp,hum)

    html = f"""
    <html>
    <head>
    <title>ESP32 Environmental Monitor</title>
    </head>
    <body>
    <h2>Environmental Monitoring System</h2>
    <p>Temperature: {temp} °C</p>
    <p>Humidity: {hum} %</p>
    <p>Prediction: {prediction}</p>
    </body>
    </html>
    """

    client.send("HTTP/1.1 200 OK\n")
    client.send("Content-Type: text/html\n\n")
    client.sendall(html)

    client.close()
