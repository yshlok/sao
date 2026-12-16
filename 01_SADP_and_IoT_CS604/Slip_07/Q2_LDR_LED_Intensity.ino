const int ldrPin = A0;
const int ledPin = 9;

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int ldrValue = analogRead(ldrPin);
  int ledBrightness = constrain(map(ldrValue, 0, 1023, 255, 0), 0, 255);
  analogWrite(ledPin, ledBrightness);

  Serial.print("LDR Value: ");
  Serial.print(ldrValue);
  Serial.print(" | LED Brightness: ");
  Serial.println(ledBrightness);

  delay(200);
}
