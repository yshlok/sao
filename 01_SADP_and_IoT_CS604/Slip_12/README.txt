Q.1 Java: javac Q1_CarDecorator.java && java Q1_CarDecorator

Q.2 IoT (Sense Available Wi-Fi Networks)
----------------------------------------
File to open: Q2_ScanNetworks.ino
Hardware    : NodeMCU (ESP8266) + USB cable (no extra wiring needed)
Software    : Arduino IDE on Windows 10 (Tinkercad does not support ESP8266 Wi-Fi)

Steps to Run:
1. Connect NodeMCU ESP8266 to PC via USB.
2. Open Arduino IDE -> File > New -> paste code from Q2_ScanNetworks.ino.
3. Select Board: Tools > Board > ESP8266 Boards > NodeMCU 1.0 (ESP-12E Module).
   (If using ESP32, change #include <ESP8266WiFi.h> to #include <WiFi.h>).
4. Select Port : Tools > Port > select the COM port shown.
5. Click Upload (top-left right-arrow button).
6. Open Serial Monitor (top-right magnifying glass) -> set baud rate to 115200.
Result: Lists all nearby Wi-Fi names, signal strength (dBm), and Open/Encrypted.
