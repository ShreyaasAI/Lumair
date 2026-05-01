#include <Adafruit_ESP8266.h>

#include <AVision_ESP8266.h>

#define BLYNK_TEMPLATE_ID "TMPL3UqDiGfT7"
#define BLYNK_TEMPLATE_NAME "Smart Green House"
#define BLYNK_AUTH_TOKEN "Blmz14Pf2PCa_pVZZpmLjGfkfY0udeop"

// #define BLYNK_PRINT Serial

#include <ESP8266WiFi.h>
#include <BlynkSimpleEsp8266.h>
#include <DHT.h>

// WiFi
char ssid[] = "OPPO56";
char pass[] = "12345678";

// DHT
#define DHTPIN D4
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

// Pins
#define PIR_PIN   D5
#define RAIN_PIN  D6
#define SOIL_PIN  D7
#define RELAY_PIN D0

BlynkTimer timer;

// Manual control from app
BLYNK_WRITE(V8)
{
  int state = param.asInt();
  digitalWrite(RELAY_PIN, state);
}

// Sensor + Logic
void sendData()
{
  // DHT
  float t = dht.readTemperature();
  float h = dht.readHumidity();

  if (!isnan(t) && !isnan(h))
  {
    Blynk.virtualWrite(V0, t);
    Blynk.virtualWrite(V1, h);
  }

  // Sensors
  int pir  = digitalRead(PIR_PIN);
  int rain = digitalRead(RAIN_PIN);
  int soil = digitalRead(SOIL_PIN);

  Blynk.virtualWrite(V2, pir);
  Blynk.virtualWrite(V3, rain);
  Blynk.virtualWrite(V4, soil);

  // 🔥 AUTO CONTROL LOGIC
  // Condition: Soil Dry AND No Rain
  if (soil == HIGH && rain == HIGH)
  {
    digitalWrite(RELAY_PIN, HIGH);  // Motor ON
    Blynk.virtualWrite(V5, 1);
  }
  else
  {
    digitalWrite(RELAY_PIN, LOW);   // Motor OFF
    Blynk.virtualWrite(V5, 0);
  }
}

// WiFi reconnect
void checkWiFi()
{
  if (WiFi.status() != WL_CONNECTED)
  {
    WiFi.begin(ssid, pass);
  }
}

// Blynk reconnect
void checkBlynk()
{
  if (!Blynk.connected())
  {
    Blynk.connect();
  }
}

void setup()
{
  Serial.begin(115200);

  dht.begin();

  pinMode(PIR_PIN, INPUT);
  pinMode(RAIN_PIN, INPUT);
  pinMode(SOIL_PIN, INPUT);
  pinMode(RELAY_PIN, OUTPUT);

  digitalWrite(RELAY_PIN, LOW);

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, pass);

  Blynk.config(BLYNK_AUTH_TOKEN);

  timer.setInterval(1000L, sendData);
  timer.setInterval(5000L, checkWiFi);
  timer.setInterval(7000L, checkBlynk);
}

void loop()
{
  if (WiFi.status() == WL_CONNECTED)
  {
    Blynk.run();
  }

  timer.run();
  yield();
}