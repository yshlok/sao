# Q.2 (c) Flash an LED at on-time and off-time cycle read from a file
# Reads blink_times.txt containing two numbers: on_time off_time (e.g., 1.0 0.5)

import RPi.GPIO as GPIO
import time

LED_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

with open("blink_times.txt", "r") as f:
    parts = f.read().strip().split()
    on_time = float(parts[0])
    off_time = float(parts[1])

print(f"Blinking LED: ON={on_time}s, OFF={off_time}s (Ctrl+C to stop)")
try:
    while True:
        GPIO.output(LED_PIN, GPIO.HIGH)
        time.sleep(on_time)
        GPIO.output(LED_PIN, GPIO.LOW)
        time.sleep(off_time)
except KeyboardInterrupt:
    print("\nStopped.")
finally:
    GPIO.cleanup()
