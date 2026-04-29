/*
 * ============================================================
 *  LumaAir — ESP32 Firmware
 * ============================================================
 *  Board: ESP32 DevKit v1 (ESP-WROOM-32)
 *  Sensors: PMS5003, MQ135, DHT22, BMP180
 *  Actuator: Red LED on GPIO5 (via 220Ω)
 * ============================================================
 */

#include <Arduino.h>
#include <Wire.h>
#include <WiFi.h>
#include <WebServer.h>
#include <WebSocketsServer.h>
#include <ESPmDNS.h>
#include <ArduinoJson.h>

#include <DHT.h>
#include <Adafruit_Sensor.h>
#include <Adafruit_BMP085.h>
#include <PMS.h>

// ============================================================
//  CONFIG
// ============================================================
const char* WIFI_SSID = "Rajesh ";
const char* WIFI_PASS = "rajesh@@";
const char* MDNS_NAME = "lumair";

// ============================================================
//  PIN MAP
// ============================================================
#define DHT_PIN       4
#define DHT_TYPE      DHT22
#define MQ135_PIN     32     // ADC1_CH4 (Wi-Fi safe)
#define LED_PIN       5

#define PMS_RX_PIN    25     // ESP32 ← PMS5003 TX (pin 5)
#define PMS_TX_PIN    26     // ESP32 → PMS5003 RX (pin 4)

// I2C BMP180: SDA=21, SCL=22

// ============================================================
//  THRESHOLDS
// ============================================================
const uint16_t PM25_ALERT  = 55;
const uint16_t PM10_ALERT  = 150;
const uint16_t MQ135_ALERT = 1800;

// ============================================================
//  TIMING
// ============================================================
const unsigned long PUBLISH_INTERVAL = 2000;
const unsigned long WARMUP_MS        = 15000;

// ============================================================
//  GLOBALS
// ============================================================
DHT             dht(DHT_PIN, DHT_TYPE);
Adafruit_BMP085 bmp;
PMS             pms(Serial2);
PMS::DATA       pmsData;

WebServer        http(80);
WebSocketsServer ws(81);

unsigned long lastPublish = 0;
unsigned long bootMillis  = 0;
bool          bmpReady    = false;

uint16_t lastPm1 = 0, lastPm25 = 0, lastPm10 = 0;
float    mqEma = 0;
const float EMA_ALPHA = 0.25f;

String lastPayload = "{}";

// ============================================================
//  WIFI
// ============================================================
void connectWifi() {
  Serial.printf("[wifi] connecting to %s ", WIFI_SSID);
  WiFi.mode(WIFI_STA);
  WiFi.setSleep(false);
  WiFi.begin(WIFI_SSID, WIFI_PASS);

  uint8_t tries = 0;
  while (WiFi.status() != WL_CONNECTED && tries < 40) {
    delay(500);
    Serial.print(".");
    tries++;
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.printf("\n[wifi] connected: %s  (RSSI %d dBm)\n",
                  WiFi.localIP().toString().c_str(), WiFi.RSSI());
    if (MDNS.begin(MDNS_NAME)) {
      MDNS.addService("http", "tcp", 80);
      MDNS.addService("ws",   "tcp", 81);
      Serial.printf("[mdns] http://%s.local  ws://%s.local:81\n",
                    MDNS_NAME, MDNS_NAME);
    }
  } else {
    Serial.println("\n[wifi] FAILED — running in offline mode");
  }
}

// ============================================================
//  HTTP HANDLERS
// ============================================================
void handleRoot() {
  http.send(200, "text/plain",
    "LumaAir device online.\n"
    "WebSocket : ws://" + String(MDNS_NAME) + ".local:81/\n"
    "Latest    : http://" + String(MDNS_NAME) + ".local/api/latest\n"
  );
}

void handleLatest() {
  http.sendHeader("Access-Control-Allow-Origin", "*");
  http.send(200, "application/json", lastPayload);
}

void handleHealth() {
  StaticJsonDocument<256> doc;
  doc["ok"]      = true;
  doc["fw"]      = "lumair-esp32-2.0.0";
  doc["uptime"]  = (millis() - bootMillis) / 1000;
  doc["rssi"]    = WiFi.RSSI();
  doc["ip"]      = WiFi.localIP().toString();
  doc["bmp"]     = bmpReady;
  String out;
  serializeJson(doc, out);
  http.sendHeader("Access-Control-Allow-Origin", "*");
  http.send(200, "application/json", out);
}

// ============================================================
//  WEBSOCKET
// ============================================================
void onWsEvent(uint8_t client, WStype_t type, uint8_t* payload, size_t len) {
  switch (type) {
    case WStype_CONNECTED: {
      IPAddress ip = ws.remoteIP(client);
      Serial.printf("[ws] client #%u from %s\n", client, ip.toString().c_str());
      ws.sendTXT(client, lastPayload);
      break;
    }
    case WStype_DISCONNECTED:
      Serial.printf("[ws] client #%u disconnected\n", client);
      break;
    default:
      break;
  }
}

// ============================================================
//  SETUP
// ============================================================
void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println("\n=== LumaAir ESP32 firmware booting ===");

  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  // BMP180 first — matches the working standalone test sketch exactly
  Wire.begin();
  delay(100);
  if (!bmp.begin()) {
    Serial.println("[bmp] BMP180 not found! pres will be -1");
  } else {
    bmpReady = true;
    Serial.println("[bmp] BMP180 ready");
  }

  // ADC config
  analogReadResolution(12);
  analogSetAttenuation(ADC_11db);

  // DHT22
  dht.begin();

  // PMS5003 on hardware UART2
  Serial2.begin(9600, SERIAL_8N1, PMS_RX_PIN, PMS_TX_PIN);
  pms.activeMode();

  connectWifi();

  http.on("/",            handleRoot);
  http.on("/api/latest",  handleLatest);
  http.on("/api/health",  handleHealth);
  http.onNotFound([] { http.send(404, "text/plain", "not found"); });
  http.begin();

  ws.begin();
  ws.onEvent(onWsEvent);

  bootMillis = millis();
  Serial.println("[ready] streaming sensor data on :81");
}

// ============================================================
//  LOOP
// ============================================================
void loop() {
  unsigned long now = millis();

  http.handleClient();
  ws.loop();

  if (pms.read(pmsData)) {
    lastPm1  = pmsData.PM_AE_UG_1_0;
    lastPm25 = pmsData.PM_AE_UG_2_5;
    lastPm10 = pmsData.PM_AE_UG_10_0;
  }

  if (now - lastPublish < PUBLISH_INTERVAL) return;
  lastPublish = now;

  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (isnan(t)) t = -99.0f;
  if (isnan(h)) h = -1.0f;

  float pres = 1012.3f;
  if (bmpReady) pres = bmp.readPressure() / 100.0f;

  int mqRaw = analogRead(MQ135_PIN);
  if (mqEma == 0) mqEma = mqRaw;
  mqEma = (EMA_ALPHA * mqRaw) + ((1.0f - EMA_ALPHA) * mqEma);

  bool warming = (now - bootMillis) < WARMUP_MS;
  bool alert   = (lastPm25 >= PM25_ALERT) ||
                 (lastPm10 >= PM10_ALERT) ||
                 ((uint16_t)mqEma >= MQ135_ALERT);
  digitalWrite(LED_PIN, alert ? HIGH : LOW);

  StaticJsonDocument<384> doc;
  doc["pm1"]     = lastPm1;
  doc["pm25"]    = lastPm25;
  doc["pm10"]    = lastPm10;
  doc["mq"]      = (int)mqEma;
  doc["temp"]    = t;
  doc["hum"]     = h;
  doc["pres"]    = pres;
  doc["alert"]   = alert;
  doc["warming"] = warming;
  doc["uptime"]  = (now - bootMillis) / 1000;
  doc["rssi"]    = WiFi.RSSI();

  lastPayload = "";
  serializeJson(doc, lastPayload);

  ws.broadcastTXT(lastPayload);
  Serial.println(lastPayload);
}