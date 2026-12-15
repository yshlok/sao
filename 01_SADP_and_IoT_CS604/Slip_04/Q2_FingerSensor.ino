// Slip 4 & 15 - Q.2: Sense a finger when it is placed on the Arduino/sensor
// Uses Capacitive Touch Sensor (TTP223) OR simple Touch/Wire pin on Pin 2
// Connections:
//   Touch Sensor VCC -> 5V, GND -> GND, SIG/OUT -> Digital Pin 2
//   LED -> Pin 13

const int touchPin = 2;
const int ledPin = 13;

void setup() {
  Serial.begin(9600);
  pinMode(touchPin, INPUT);
  pinMode(ledPin, OUTPUT);
  Serial.println("Finger / Touch Sensor Ready...");
}

void loop() {
  int touched = digitalRead(touchPin);

  if (touched == HIGH) {
    Serial.println("Finger Detected on Sensor!");
    digitalWrite(ledPin, HIGH);
  } else {
    Serial.println("No Finger Detected");
    digitalWrite(ledPin, LOW);
  }
  delay(300);
}
