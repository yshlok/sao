Q.1 Java: javac Q1_PizzaFactoryMethod.java && java Q1_PizzaFactoryMethod

Q.2 IoT (Sense Finger Placed on Board/Sensor)
---------------------------------------------
File to open: Q2_FingerSensor.ino
Hardware    : Arduino Uno, TTP223 Capacitive Touch Sensor (or Pushbutton in Tinkercad), LED, resistor
Software    : Arduino IDE (real board) OR Tinkercad Circuits (Code -> Text)

Wiring Connections:
- Touch Sensor VCC -> Arduino 5V
- Touch Sensor GND -> Arduino GND
- Touch Sensor SIG -> Arduino Digital Pin 2
- LED long leg (+) -> Digital Pin 13 (via 220-ohm resistor)
- LED short leg (-)-> Arduino GND

Steps to Run:
1. Connect wires as shown above.
2. Arduino IDE: Tools > Board > Arduino Uno -> select Port -> Upload.
   Tinkercad  : Code > Text > paste code -> Start Simulation.
3. Open Serial Monitor at 9600 baud.
Result: Place finger on touch pad -> Serial Monitor prints "Finger Detected on Sensor!" and LED turns ON.
