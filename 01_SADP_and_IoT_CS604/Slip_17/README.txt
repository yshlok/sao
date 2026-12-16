Q.1 Java: javac Q1_ShapeAbstractFactory.java && java Q1_ShapeAbstractFactory

Q.2 IoT (Temperature Notification)
----------------------------------
File to open: Q2_TempNotification.ino
Hardware    : Arduino Uno, LM35 Temperature Sensor (or TMP36 in Tinkercad), LED/Buzzer, 220-ohm resistor
Software    : Arduino IDE (real board) OR Tinkercad Circuits (Code -> Text)

Wiring Connections (LM35 flat face towards you):
- Left pin  (VCC) -> Arduino 5V
- Middle pin(OUT) -> Arduino Analog Pin A0
- Right pin (GND) -> Arduino GND
- LED/Buzzer (+)  -> Digital Pin 13 (via 220-ohm resistor)
- LED/Buzzer (-)  -> Arduino GND

Steps to Run:
1. Connect wires as shown above.
2. Arduino IDE: Tools > Board > Arduino Uno -> select Port -> Upload.
   Tinkercad  : Code > Text > paste code -> Start Simulation (click sensor to drag temperature slider).
3. Open Serial Monitor at 9600 baud.
Result: Prints temperature in C. Above 30 C -> prints "High Temperature Alert!" and turns LED/Buzzer ON.
