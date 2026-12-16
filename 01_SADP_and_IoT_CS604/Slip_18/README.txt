Q.1 Java: javac Q1_WeatherStationObservable.java && java Q1_WeatherStationObservable

Q.2 IoT (LDR to Vary Light Intensity of LED)
--------------------------------------------
File to open: Q2_LDR_LED_Intensity.ino
Hardware    : Arduino Uno, LDR (Photoresistor), 10k-ohm resistor, LED, 220-ohm resistor, Breadboard
Software    : Arduino IDE (real board) OR Tinkercad Circuits (Code -> Text)

Wiring Connections:
- LDR leg 1 -> Arduino 5V
- LDR leg 2 -> Arduino Analog Pin A0 AND one leg of 10k-ohm resistor
- Other leg of 10k-ohm resistor -> Arduino GND
- LED long leg (+)  -> Arduino PWM Pin 9 (~9) through 220-ohm resistor
- LED short leg (-) -> Arduino GND

Steps to Run:
1. Connect wires as shown above (important: LED must be on PWM pin 9, not 13).
2. Arduino IDE: Tools > Board > Arduino Uno -> select Port -> Upload.
   Tinkercad  : Code > Text > paste code -> Start Simulation (click LDR to change light slider).
3. Open Serial Monitor at 9600 baud.
Result: Cover LDR (dark) -> LED glows brighter; shine light -> LED dims.
