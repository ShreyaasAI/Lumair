# LumaAir ESP32 Firmware

Flash `lumair_firmware/lumair_firmware.ino` to an **ESP32 DevKit (ESP-WROOM-32)**.

## Required Libraries (Arduino Library Manager)

| Library | Source |
|---|---|
| Adafruit Unified Sensor | Adafruit |
| DHT sensor library | Adafruit |
| Adafruit BMP085 Library | Adafruit (works for BMP180) |
| PMS Library | Mariusz Kacki (fu-hsi) |
| WebSockets | Markus Sattler (arduinoWebSockets) |
| ArduinoJson | Benoit Blanchon |

## ESP32 Board Support

`File → Preferences → Additional Board Manager URLs`:
```
https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
```
Then install `esp32` from Boards Manager. Select board: **ESP32 Dev Module**.

## Pin Map

| Sensor | ESP32 |
|---|---|
| DHT22 DATA | GPIO 4 (with 10kΩ pull-up to 3.3V) |
| BMP180 SDA | GPIO 21 |
| BMP180 SCL | GPIO 22 |
| MQ135 AOUT | GPIO 34 (via 10k+20k voltage divider) |
| PMS5003 TX | GPIO 25 (ESP32 RX) |
| PMS5003 RX | GPIO 26 (ESP32 TX) |
| Alert LED | GPIO 5 (via 220Ω) |

PMS5003 SET (pin 3) and RESET (pin 6) → 3.3V.

## Configuration

Edit lines 45–46 of `lumair_firmware.ino` with your Wi-Fi:

```cpp
const char* WIFI_SSID = "YourWiFiNetwork";
const char* WIFI_PASS = "YourWiFiPassword";
```

## Output

- WebSocket: `ws://lumair.local:81/` — JSON frame every 2 s
- HTTP latest: `http://lumair.local/api/latest`
- HTTP health: `http://lumair.local/api/health`
- Serial debug: 115200 baud
