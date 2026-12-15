// Slip 17 - Q.2: Temperature Notification using Arduino (LM35 Sensor)
const int tempPin = A0;
const int alertPin = 13;
const float thresholdTemp = 30.0;

void setup() {
  Serial.begin(9600);
  pinMode(alertPin, OUTPUT);
  Serial.println("Temperature Notification System Started...");
}

void loop() {
  int rawValue = analogRead(tempPin);
  float voltage = rawValue * (5.0 / 1024.0);
  float tempC = voltage * 100.0;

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
