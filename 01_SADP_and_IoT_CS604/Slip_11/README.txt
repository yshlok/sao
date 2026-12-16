Q.1 Java: javac Q1_HeartToBeatAdapter.java && java Q1_HeartToBeatAdapter

Q.2 IoT (Raspberry Pi GPIO: LED & Switches)
-------------------------------------------
Files to open: Q2_a_light_led.py, Q2_b_two_switches_leds.py, Q2_c_flash_led_from_file.py, blink_times.txt
Hardware     : Raspberry Pi, Breadboard, 2 LEDs, 2x 220-ohm resistors, 2 Push Switches, Jumper wires
Software     : Thonny Python IDE OR Raspberry Pi Terminal

Wiring (BCM GPIO Numbers -> Physical Board Pin Numbers):
- LED 1 (+): GPIO 17 (Physical Pin 11) via 220-ohm resistor | (-) -> GND (Pin 6)
- LED 2 (+): GPIO 27 (Physical Pin 13) via 220-ohm resistor | (-) -> GND (Pin 9)
- Switch 1 : One side -> GPIO 23 (Physical Pin 16) | Other side -> GND (Pin 14)
- Switch 2 : One side -> GPIO 24 (Physical Pin 18) | Other side -> GND (Pin 20)

Steps to Run:
1. Build circuit with Raspberry Pi powered off, then power on.
2. Keep blink_times.txt (contains "1.0 0.5") in the same folder for part (c).
3. Run in Terminal (or Thonny):
   python3 Q2_a_light_led.py
   python3 Q2_b_two_switches_leds.py  (press switches to light LEDs; Ctrl+C to stop)
   python3 Q2_c_flash_led_from_file.py (Ctrl+C to stop)
