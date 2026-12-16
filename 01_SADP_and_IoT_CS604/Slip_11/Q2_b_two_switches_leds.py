import RPi.GPIO as GPIO
import time

SW1, SW2 = 23, 24
LED1, LED2 = 17, 27

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(SW1, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(SW2, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(LED1, GPIO.OUT)
GPIO.setup(LED2, GPIO.OUT)

try:
    while True:
        GPIO.output(LED1, GPIO.HIGH if GPIO.input(SW1) == GPIO.LOW else GPIO.LOW)
        GPIO.output(LED2, GPIO.HIGH if GPIO.input(SW2) == GPIO.LOW else GPIO.LOW)
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
