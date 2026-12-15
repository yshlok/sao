# Q.2 (a) Light an LED through Python program on Raspberry Pi
# Wiring: LED (+) -> GPIO 17 (Physical Pin 11) via 220 ohm resistor, LED (-) -> GND (Pin 6)

import RPi.GPIO as GPIO
import time

LED_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

try:
    print("Turning LED ON for 5 seconds...")
    GPIO.output(LED_PIN, GPIO.HIGH)
    time.sleep(5)
    print("Turning LED OFF.")
    GPIO.output(LED_PIN, GPIO.LOW)
finally:
    GPIO.cleanup()
