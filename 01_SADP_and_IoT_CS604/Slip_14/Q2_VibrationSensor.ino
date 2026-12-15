// Slip 14 - Q.2: Detect vibration of an object using Arduino
const int vibrationPin = 2;
const int ledPin = 13;

void setup() {
  Serial.begin(9600);
  pinMode(vibrationPin, INPUT);
  pinMode(ledPin, OUTPUT);
  Serial.println("Vibration Sensor Ready...");
}

void loop() {
  int val = digitalRead(vibrationPin);
  if (val == HIGH) {
    Serial.println("Vibration Detected!");
    digitalWrite(ledPin, HIGH);
    delay(300);
  } else {
    Serial.println("No Vibration");
    digitalWrite(ledPin, LOW);
  }
  delay(200);
}
