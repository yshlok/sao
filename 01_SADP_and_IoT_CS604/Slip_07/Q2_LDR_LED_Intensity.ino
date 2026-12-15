// Slip 7 & 18 - Q.2: LDR to vary light intensity of LED using Arduino
// Connections:
//   LDR Voltage Divider -> Analog Pin A0 (one leg to 5V, other leg to A0 + 10k resistor to GND)
//   LED (+) -> PWM Pin 9 (~9) via 220 ohm resistor, (-) -> GND

const int ldrPin = A0;
const int ledPin = 9; // Must be a PWM (~) pin

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
}

void loop() {
  int ldrValue = analogRead(ldrPin); // 0 (dark) to 1023 (bright)
  // Brighter room -> dimmer LED; Darker room -> brighter LED
  int ledBrightness = map(ldrValue, 0, 1023, 255, 0);

  analogWrite(ledPin, ledBrightness);

  Serial.print("LDR Value: ");
  Serial.print(ldrValue);
  Serial.print(" | LED Brightness (PWM): ");
  Serial.println(ledBrightness);

  delay(200);
}
