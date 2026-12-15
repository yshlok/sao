SLIP 1 - SADP & IoT (CS-604-MJP)
================================

Q.1 Write a Java Program to implement I/O Decorator for converting uppercase letters to lower case letters. [13 M]
File: Q1_IODecorator.java
How to run (Windows 10 CMD / PowerShell):
  javac Q1_IODecorator.java
  java Q1_IODecorator
Simple Explanation:
  LowerCaseInputStream extends FilterInputStream and overrides read() to convert each byte/char using Character.toLowerCase().

Q.2 Write a program to sense the available networks using Arduino. [13 M]
File: Q2_ScanNetworks.ino
How to run (Arduino IDE):
  1. Connect ESP8266 (NodeMCU) or ESP32 via USB.
  2. Tools > Board > NodeMCU 1.0 (for ESP32, change #include <ESP8266WiFi.h> to <WiFi.h>).
  3. Upload and open Serial Monitor at 115200 baud.
Simple Explanation:
  WiFi.scanNetworks() scans nearby Wi-Fi routers and prints each SSID and signal strength (RSSI).
