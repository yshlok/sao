Q.1 Java: javac Q1_NumberConversionObserver.java && java Q1_NumberConversionObserver

Q.2 IoT (Connect to Available Wi-Fi)
------------------------------------
File to open: Q2_ConnectWiFi.ino
Hardware    : NodeMCU (ESP8266) + USB cable + Phone Hotspot or Lab Wi-Fi
Software    : Arduino IDE on Windows 10

Steps to Run:
1. Open Q2_ConnectWiFi.ino in Arduino IDE.
2. Replace "YOUR_WIFI_NAME" and "YOUR_WIFI_PASSWORD" with your hotspot/Wi-Fi details.
3. Tools > Board > NodeMCU 1.0 (ESP-12E Module).
4. Tools > Port > select your COM port.
5. Click Upload (right-arrow button).
6. Open Serial Monitor -> set baud rate to 115200.
Result: Prints dots "...." while connecting, then shows "Wi-Fi Connected!" and IP address.
