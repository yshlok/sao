import RPi.GPIO as GPIO
import time

LED_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(LED_PIN, GPIO.OUT)

try:
    print("LED ON")
    GPIO.output(LED_PIN, GPIO.HIGH)
    time.sleep(5)
    print("LED OFF")
    GPIO.output(LED_PIN, GPIO.LOW)
finally:
    GPIO.cleanup()
