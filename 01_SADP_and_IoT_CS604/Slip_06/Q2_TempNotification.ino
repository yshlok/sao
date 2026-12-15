// Slip 6 & 17 - Q.2: Temperature Notification using Arduino (LM35 Sensor)
// Connections:
//   LM35 Pin 1 (VCC) -> 5V, Pin 2 (OUT) -> A0, Pin 3 (GND) -> GND
//   LED / Buzzer -> Pin 13 (alerts when temp exceeds threshold)

const int tempPin = A0;
const int alertPin = 13;
const float thresholdTemp = 30.0; // Alert above 30 C

void setup() {
  Serial.begin(9600);
  pinMode(alertPin, OUTPUT);
  Serial.println("Temperature Notification System Started...");
}

void loop() {
  int rawValue = analogRead(tempPin);
  float voltage = rawValue * (5.0 / 1024.0);
  float tempC = voltage * 100.0; // LM35 gives 10mV per degree Celsius

  Serial.print("Temperature: ");
  Serial.print(tempC);
  Serial.println(" C");

  if (tempC > thresholdTemp) {
    Serial.println("NOTIFICATION: High Temperature Alert!");
    digitalWrite(alertPin, HIGH);
  } else {
    digitalWrite(alertPin, LOW);
  }
  delay(1000);
}
