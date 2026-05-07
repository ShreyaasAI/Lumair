/*
 * LumaAir ESP32 — Real-time Air Quality Monitor
 * Broadcasts sensor JSON over WiFi WebSocket every 2 s.
 *
 *   Connect dashboard at:  ws://lumair.local:81
 *   Serial monitor:        115200 baud
 *
 * Hardware (ESP32 DevKit v1):
 *   DHT22   → GPIO4
 *   MQ135   → GPIO32   (analog, via 10k/10k voltage divider)
 *   LED     → GPIO5    (via 220 Ω → anode, cathode → GND)
 *   PMS5003 → TX→GPIO25 (ESP32 RX2),  RX→GPIO26 (ESP32 TX2)   [HW UART2]
 *   BMP180  → SDA→GPIO21, SCL→GPIO22   [I²C, 3.3 V only]
 *
 * ============================================================
 *  REQUIRED LIBRARIES (Arduino IDE → Library Manager)
 * ============================================================
 *   1. WiFi                  built-in (ESP32 board package)
 *   2. ESPmDNS               built-in (ESP32 board package)
 *   3. WebSockets            by Markus Sattler         (search "WebSockets")
 *   4. ArduinoJson           by Benoit Blanchon        (v7.x)
 *   5. DHT sensor library    by Adafruit
 *   6. Adafruit Unified Sensor by Adafruit             (dependency of DHT)
 *   7. Adafruit BMP085 Library by Adafruit             (also drives BMP180)
 *   8. PMS Library           by Mariusz Kacki          (search "PMS")
 *
 *   Board: "ESP32 Dev Module" — install via Boards Manager:
 *     File → Preferences → Additional Board URLs:
 *       https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
 * ============================================================
 */

#include <WiFi.h>
#include <ESPmDNS.h>
#include <WebSocketsServer.h>
#include <ArduinoJson.h>
#include <DHT.h>
#include <Wire.h>
#include <Adafruit_BMP085.h>
#include <PMS.h>

// ==================== WIFI ====================
const char* WIFI_SSID = "Airtel_atha_1337";
const char* WIFI_PASS = "Air@56653";
const char* MDNS_NAME = "lumair";   // → ws://lumair.local:81

// ==================== PINS ====================
#define DHT_PIN     4
#define DHT_TYPE    DHT22
#define MQ135_PIN   32        // ADC1_CH4
#define LED_PIN     5
#define PMS_RX      25        // ESP32 RX  ← PMS TX
#define PMS_TX      26        // ESP32 TX  → PMS RX
#define I2C_SDA     21
#define I2C_SCL     22

// ==================== THRESHOLDS ====================
#define PM25_ALERT      55.0f   // µg/m³
#define MQ135_ALERT     1800    // raw 12-bit ADC (0-4095)

// ==================== TIMING ====================
const unsigned long SAMPLE_INTERVAL = 2000;   // ms

// ==================== GLOBALS ====================
DHT dht(DHT_PIN, DHT_TYPE);
Adafruit_BMP085 bmp;
HardwareSerial pmsSerial(2);
PMS pms(pmsSerial);
PMS::DATA pmsData;

WebSocketsServer ws(81);

bool bmpOK = false;
unsigned long lastSample = 0;
uint32_t frameCount = 0;

float t   = NAN;
float h   = NAN;
float pres = 1012.3f;     // safe default, gets overwritten if bmp ok
int   pm1 = 0, pm25 = 0, pm10 = 0;
int   mq  = 0;
bool  alertActive = false;

// ==================== WS EVENTS ====================
void onWsEvent(uint8_t client, WStype_t type, uint8_t* payload, size_t len) {
  switch (type) {
    case WStype_CONNECTED: {
      IPAddress ip = ws.remoteIP(client);
      Serial.printf("[WS] client #%u connected from %s\n",
                    client, ip.toString().c_str());
      break;
    }
    case WStype_DISCONNECTED:
      Serial.printf("[WS] client #%u disconnected\n", client);
      break;
    default:
      break;
  }
}

// ==================== WIFI ====================
void connectWiFi() {
  Serial.print("[WiFi] connecting");
  WiFi.mode(WIFI_STA);
  WiFi.setSleep(false);
  WiFi.begin(WIFI_SSID, WIFI_PASS);

  unsigned long t0 = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - t0 < 20000) {
    delay(400);
    Serial.print(".");
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.printf("\n[WiFi] connected  IP=%s  RSSI=%d dBm\n",
                  WiFi.localIP().toString().c_str(), WiFi.RSSI());
  } else {
    Serial.println("\n[WiFi] FAILED — will retry in loop()");
  }
}

void startMDNS() {
  if (MDNS.begin(MDNS_NAME)) {
    MDNS.addService("ws", "tcp", 81);
    Serial.printf("[mDNS] ws://%s.local:81\n", MDNS_NAME);
  } else {
    Serial.println("[mDNS] FAILED — fall back to raw IP");
  }
}

// ==================== SENSOR READ ====================
void readSensors() {
  // DHT22
  float nt = dht.readTemperature();
  float nh = dht.readHumidity();
  if (!isnan(nt)) t = nt;
  if (!isnan(nh)) h = nh;

  // BMP180 (Pa → hPa)
  if (bmpOK) {
    pres = bmp.readPressure() / 100.0f;
  }

  // PMS5003 (active mode → frame arrives ~1 Hz)
  if (pms.read(pmsData)) {
    pm1  = pmsData.PM_AE_UG_1_0;
    pm25 = pmsData.PM_AE_UG_2_5;
    pm10 = pmsData.PM_AE_UG_10_0;
  }

  // MQ135 — 12-bit ADC, 0..4095
  mq = analogRead(MQ135_PIN);
}

// ==================== ALERT LED ====================
void updateAlertLED() {
  alertActive = (pm25 >= PM25_ALERT) || (mq >= MQ135_ALERT);
  digitalWrite(LED_PIN, alertActive ? HIGH : LOW);
}

// ==================== BROADCAST JSON ====================
void broadcastFrame() {
  StaticJsonDocument<320> doc;
  doc["pm1"]    = pm1;
  doc["pm25"]   = pm25;
  doc["pm10"]   = pm10;
  doc["mq"]     = mq;
  doc["temp"]   = t;
  doc["hum"]    = h;
  doc["pres"]   = pres;
  doc["alert"]  = alertActive;
  doc["rssi"]   = WiFi.RSSI();
  doc["uptime"] = millis() / 1000;
  doc["frame"]  = ++frameCount;

  char buf[320];
  size_t n = serializeJson(doc, buf);
  ws.broadcastTXT(buf, n);

  Serial.println(buf);
}

// ==================== SETUP ====================
void setup() {
  Serial.begin(115200);
  delay(200);

  Serial.println("\n\n=================================");
  Serial.println(" LumaAir ESP32 — boot");
  Serial.println("=================================");

  // GPIO
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  pinMode(MQ135_PIN, INPUT);

  // I²C
  Wire.begin(I2C_SDA, I2C_SCL);

  // DHT22
  dht.begin();
  Serial.println("[DHT22] init");

  // BMP180 (Adafruit_BMP085 driver also handles BMP180)
  bmpOK = bmp.begin();
  Serial.printf("[BMP180] %s\n", bmpOK ? "OK" : "NOT FOUND — pressure disabled");

  // PMS5003 (HW UART2)
  pmsSerial.begin(9600, SERIAL_8N1, PMS_RX, PMS_TX);
  pms.passiveMode();   // we will request manually each cycle
  pms.activeMode();    // simpler: PMS pushes a frame ~1 Hz
  Serial.println("[PMS5003] active mode");

  // Network
  connectWiFi();
  startMDNS();

  // WebSocket
  ws.begin();
  ws.onEvent(onWsEvent);
  Serial.println("[WS] listening on :81");

  Serial.println("[LumaAir] ready\n");
}

// ==================== LOOP ====================
void loop() {
  ws.loop();

  // WiFi auto-reconnect
  static unsigned long lastWifiTry = 0;
  if (WiFi.status() != WL_CONNECTED && millis() - lastWifiTry > 5000) {
    lastWifiTry = millis();
    Serial.println("[WiFi] reconnect...");
    WiFi.reconnect();
  }

  // Sample + broadcast every 2 s
  if (millis() - lastSample >= SAMPLE_INTERVAL) {
    lastSample = millis();
    readSensors();
    updateAlertLED();
    broadcastFrame();
  }
}
