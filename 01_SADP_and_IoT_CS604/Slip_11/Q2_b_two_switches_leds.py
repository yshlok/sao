# Q.2 (b) Get input from two switches and switch on corresponding LEDs
# Wiring:
#   Switch 1 -> GPIO 23 (Pin 16) & GND | LED 1 -> GPIO 17 (Pin 11) & GND
#   Switch 2 -> GPIO 24 (Pin 18) & GND | LED 2 -> GPIO 27 (Pin 13) & GND

import RPi.GPIO as GPIO
import time

SW1, SW2 = 23, 24
LED1, LED2 = 17, 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(SW1, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(SW2, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LED1, GPIO.OUT)
GPIO.setup(LED2, GPIO.OUT)

print("Press switches to control LEDs (Ctrl+C to exit)...")
try:
    while True:
        # With pull_up_down=PUD_UP, pressed switch reads LOW
        GPIO.output(LED1, GPIO.HIGH if GPIO.input(SW1) == GPIO.LOW else GPIO.LOW)
        GPIO.output(LED2, GPIO.HIGH if GPIO.input(SW2) == GPIO.LOW else GPIO.LOW)
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nExiting...")
finally:
    GPIO.cleanup()
