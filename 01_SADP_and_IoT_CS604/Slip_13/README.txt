Q.1 Java: javac Q1_MobileChargerClassAdapter.java && java Q1_MobileChargerClassAdapter

Q.2 IoT (Ultrasonic Distance Sensor + LED Blink)
------------------------------------------------
File to open: Q2_UltrasonicLED.ino
Hardware    : Arduino Uno, HC-SR04 Ultrasonic Sensor (4 pins), LED, 220-ohm resistor, Breadboard
Software    : Arduino IDE (real board) OR Tinkercad Circuits (tinkercad.com -> Code -> Text)

Wiring Connections:
- Ultrasonic VCC  -> Arduino 5V
- Ultrasonic GND  -> Arduino GND
- Ultrasonic TRIG -> Arduino Digital Pin 9
- Ultrasonic ECHO -> Arduino Digital Pin 10
- LED long leg (+)-> Digital Pin 13 (through 220-ohm resistor)
- LED short leg(-)-> Arduino GND

Steps to Run:
1. Build the circuit above (or open Tinkercad -> search "PVGCOCS" under People tab).
2. In Arduino IDE: Tools > Board > Arduino Uno -> Tools > Port > COM port -> Upload.
   In Tinkercad : Click "Code" -> change "Blocks" to "Text" -> paste code -> "Start Simulation".
3. Open Serial Monitor -> set baud rate to 9600.
Result: Prints distance in cm. Move hand/object closer than 20 cm -> LED blinks!
