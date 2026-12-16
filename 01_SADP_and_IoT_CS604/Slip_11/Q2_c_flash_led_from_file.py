import RPi.GPIO as GPIO
import time

LED_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(LED_PIN, GPIO.OUT)

with open("blink_times.txt", "r") as f:
    parts = f.read().strip().split()
    on_time = float(parts[0])
    off_time = float(parts[1])

try:
    while True:
        GPIO.output(LED_PIN, GPIO.HIGH)
        time.sleep(on_time)
        GPIO.output(LED_PIN, GPIO.LOW)
        time.sleep(off_time)
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
