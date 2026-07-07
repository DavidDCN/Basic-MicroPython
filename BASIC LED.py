import machine, neopixel
import time

# Setup the Button on Pin 15 (Internal Pull-Up)
button = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_UP)

# Setup the NeoPixel on Pin 48 (Common for S3 N16R8)
pixel = neopixel.NeoPixel(machine.Pin(48), 1)

print("System Ready: Press the button on Pin 15 to light the NeoPixel Blue.")

while True:
    if button.value() == 0:     # Button is pressed (connected to GND)
        pixel[0] = (0, 0, 100)  # Set color to Blue (R, G, B)
        pixel.write()
    else:                       # Button is released
        pixel[0] = (0, 0, 0)    # Turn LED off
        pixel.write()
    
    # Small delay to prevent "flicker" and save CPU cycles
    time.sleep(0.01)