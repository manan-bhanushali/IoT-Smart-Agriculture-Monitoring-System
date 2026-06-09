#include <DHT.h>
#include <HTTPClient.h>
#include <WiFi.h>


#define DHTPIN 4
#define DHTTYPE DHT22

#define SOIL_PIN 34
#define LDR_PIN 35
#define WATER_LEVEL_PIN 32
#define RELAY_PIN 26

DHT dht(DHTPIN, DHTTYPE);

// Thresholds
const int SOIL_THRESHOLD = 40;
const float TEMP_THRESHOLD = 35.0;
const int WATER_LEVEL_THRESHOLD = 20;

void setup() {
  Serial.begin(115200);

  dht.begin();

  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(RELAY_PIN, LOW);

  Serial.println("Smart Agriculture Monitoring System Started");
}

void loop() {

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  int soilRaw = analogRead(SOIL_PIN);
  int ldrRaw = analogRead(LDR_PIN);
  int waterRaw = analogRead(WATER_LEVEL_PIN);

  // Convert to percentage
  int soilMoisture = map(soilRaw, 4095, 0, 0, 100);
  int lightIntensity = map(ldrRaw, 0, 4095, 0, 100);
  int waterLevel = map(waterRaw, 0, 4095, 0, 100);

  Serial.println("================================");
  Serial.print("Temperature: ");
  Serial.print(temperature);
  Serial.println(" °C");

  Serial.print("Humidity: ");
  Serial.print(humidity);
  Serial.println(" %");

  Serial.print("Soil Moisture: ");
  Serial.print(soilMoisture);
  Serial.println(" %");

  Serial.print("Light Intensity: ");
  Serial.print(lightIntensity);
  Serial.println(" %");

  Serial.print("Water Level: ");
  Serial.print(waterLevel);
  Serial.println(" %");

  // Pump Logic
  if (soilMoisture < SOIL_THRESHOLD && waterLevel > WATER_LEVEL_THRESHOLD) {

    digitalWrite(RELAY_PIN, HIGH);

    Serial.println("ALERT: Dry Soil Detected");
    Serial.println("Pump Status: ON");

  } else {

    digitalWrite(RELAY_PIN, LOW);

    Serial.println("Pump Status: OFF");
  }

  // Temperature Alert
  if (temperature > TEMP_THRESHOLD) {
    Serial.println("ALERT: High Temperature!");
  }

  // Water Level Alert
  if (waterLevel < WATER_LEVEL_THRESHOLD) {
    Serial.println("ALERT: Low Water Level!");
  }

  delay(5000);
}