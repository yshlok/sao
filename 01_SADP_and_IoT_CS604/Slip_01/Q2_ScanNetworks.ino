// Slip 1 & 12 - Q.2: Sense available Wi-Fi networks using Arduino (ESP8266 / ESP32)
// Note: Select Board -> NodeMCU 1.0 (ESP-12E) or ESP32 Dev Module in Arduino IDE.
// If using ESP32, change #include <ESP8266WiFi.h> to #include <WiFi.h>

#include <ESP8266WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);   // Set Wi-Fi to Station mode
  WiFi.disconnect();     // Disconnect from any previous AP
  delay(100);
  Serial.println("Wi-Fi Network Scanner Ready!");
}

void loop() {
  Serial.println("\nScanning for available Wi-Fi networks...");
  int n = WiFi.scanNetworks();

  if (n == 0) {
    Serial.println("No networks found.");
  } else {
    Serial.print(n);
    Serial.println(" networks found:");
    for (int i = 0; i < n; i++) {
      Serial.print(i + 1);
      Serial.print(": ");
      Serial.print(WiFi.SSID(i));        // Network name
      Serial.print(" (Signal: ");
      Serial.print(WiFi.RSSI(i));        // Signal strength in dBm
      Serial.println(" dBm)");
      delay(10);
    }
  }
  delay(5000); // Scan again every 5 seconds
}
