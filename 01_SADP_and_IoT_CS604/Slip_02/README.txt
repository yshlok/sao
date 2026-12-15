SLIP 2 - SADP & IoT (CS-604-MJP)
================================

Q.1 Write a Java Program to implement Singleton pattern for multithreading. [13 M]
File: Q1_MultithreadedSingleton.java
How to run:
  javac Q1_MultithreadedSingleton.java
  java Q1_MultithreadedSingleton
Simple Explanation:
  Uses private constructor, volatile static instance, and synchronized block (double-checked locking) so all 3 threads get the exact same hashCode.

Q.2 Write a program to measure the distance using ultrasonic sensor and make LED blink using Arduino. [13 M]
File: Q2_UltrasonicLED.ino
Wiring: TRIG -> Pin 9, ECHO -> Pin 10, LED -> Pin 13, VCC -> 5V, GND -> GND.
Serial Monitor: 9600 baud.
Formula: distance (cm) = (duration * 0.034) / 2.
