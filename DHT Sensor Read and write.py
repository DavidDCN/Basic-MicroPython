import dht
import machine
from machine import Pin
import time

# 1. Fixed 'Pin' casing and 'machine' import
# 2. Capitalized 'Pin' inside the constructor
sensor = dht.DHT11(Pin(13))

while True:
    try:
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        
        # 3. Changed semicolon to colon for cleaner output
        print("Temperature:", temp, "°C")
        print("Humidity:", hum, "%")
        
        # 4. Corrected time.sleep()
        time.sleep(2) 
        
    except OSError as e:
        print("Failed to read sensor.")