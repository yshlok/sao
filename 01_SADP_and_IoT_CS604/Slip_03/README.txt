Q.1 Java: javac Q1_WeatherStationObservable.java && java Q1_WeatherStationObservable

Q.2 IoT (Detect Vibration of an Object)
---------------------------------------
File to open: Q2_VibrationSensor.ino
Hardware    : Arduino Uno, SW-420 Vibration Sensor (or Piezo/Tilt in Tinkercad), LED, 220-ohm resistor
Software    : Arduino IDE (real board) OR Tinkercad Circuits (Code -> Text)

Wiring Connections:
- Vibration Sensor VCC -> Arduino 5V
- Vibration Sensor GND -> Arduino GND
- Vibration Sensor DO  -> Arduino Digital Pin 2
- LED long leg (+)     -> Digital Pin 13 (via 220-ohm resistor)
- LED short leg (-)    -> Arduino GND

Steps to Run:
1. Connect wires as shown above.
2. Arduino IDE: Tools > Board > Arduino Uno -> select Port -> Upload.
   Tinkercad  : Code > Text > paste code -> Start Simulation.
3. Open Serial Monitor at 9600 baud.
Result: Tap/shake the sensor -> Serial Monitor prints "Vibration Detected!" and LED turns ON.
