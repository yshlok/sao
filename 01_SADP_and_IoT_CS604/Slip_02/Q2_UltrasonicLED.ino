// Slip 2 & 13 - Q.2: Measure distance using Ultrasonic Sensor (HC-SR04) and blink LED
// Connections on Arduino Uno:
//   HC-SR04 VCC -> 5V, GND -> GND, TRIG -> Pin 9, ECHO -> Pin 10
//   LED (+) -> Pin 13 (or built-in LED), (-) -> 220 ohm resistor -> GND

const int trigPin = 9;
const int echoPin = 10;
const int ledPin = 13;

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  // Send 10 microsecond ultrasonic pulse
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // Measure echo pulse duration and convert to cm
  long duration = pulseIn(echoPin, HIGH);
  float distance = duration * 0.034 / 2.0;

  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  // Blink LED if object is within 20 cm (or blink continuously at speed proportional to distance)
  if (distance > 0 && distance < 20) {
    digitalWrite(ledPin, HIGH);
    delay(200);
    digitalWrite(ledPin, LOW);
    delay(200);
  } else {
    digitalWrite(ledPin, LOW);
    delay(300);
  }
}
