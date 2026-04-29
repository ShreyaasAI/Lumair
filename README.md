# LumaAir

> **Premium Air Quality Index (AQI) monitor for browser and Android.**
> An ESP32 sensor node streams telemetry over Wi-Fi WebSocket; an animated
> Next.js dashboard renders live AQI and compares it against global cities in
> real time.

![Built with Next.js 14, Tailwind, Framer Motion, Capacitor](https://img.shields.io/badge/Next.js-14-black)
![ESP32](https://img.shields.io/badge/ESP32-WebSocket-orange)
![Capacitor](https://img.shields.io/badge/Capacitor-Android-green)

---

## Feature highlights

- **Live local AQI** computed from PM2.5 using US EPA breakpoints
- **Animated SVG gauge** with Framer Motion springs and glow filters
- **Scroll-driven reveal animations** across every section
- **Sticky sidebar navigation** with active-section tracking
- **Global comparison** via OpenWeather + IQAir (AirVisual)
- **Predictive health tips** calibrated to WHO/EPA thresholds
- **Emergency Red mode** — UI vignette + on-device LED co-fire
- **Wireless** — ESP32 hosts a WebSocket server on your LAN; any browser on the network connects directly
- **Android APK** via Capacitor (same WebSocket connection, no USB needed)

---

## 1 · Hardware

### Bill of materials

| Qty | Component                       | Notes                                     |
|-----|---------------------------------|-------------------------------------------|
| 1   | ESP32 DevKit v1 (ESP-WROOM-32) | 30-pin or 38-pin, USB-C / micro-USB       |
| 1   | PMS5003                         | Laser particulate sensor (PM1/2.5/10)     |
| 1   | MQ135                           | Air-quality / VOC sensor module           |
| 1   | DHT22 (AM2302)                  | Temperature + humidity (3-pin module)     |
| 1   | BMP180                          | Barometric pressure, I²C                  |
| 1   | Red LED + 220 Ω resistor        | Alert indicator                           |
| 2   | 10 kΩ resistors (optional)      | Voltage divider for MQ135 AO → ESP32 ADC  |
| 1   | 5 V / 2 A USB power supply      | Powers ESP32 + sensors                    |
| —   | Dupont / JST wires, breadboard  |                                           |

### Pin map (ESP32 → sensors)

| ESP32 Pin | Connects to              | Wire colour |
|-----------|--------------------------|-------------|
| `5V (Vin)`| PMS5003 VCC, MQ135 VCC, DHT22 + | Red |
| `3.3V`    | BMP180 VCC               | Red (thin)  |
| `GND`     | All sensor GNDs, LED −   | Black       |
| `GPIO4`   | DHT22 OUT                | Yellow      |
| `GPIO16` (RX2) | PMS5003 TX          | Cyan        |
| `GPIO17` (TX2) | PMS5003 RX          | Lime        |
| `GPIO21` (SDA) | BMP180 SDA          | Green       |
| `GPIO22` (SCL) | BMP180 SCL          | Orange      |
| `GPIO34`  | MQ135 AOUT (via divider) | Purple      |
| `GPIO5`   | LED + (via 220 Ω)        | Grey        |

> **MQ135 voltage divider:** the MQ135 module's analog output can swing up to
> 5 V. ESP32 GPIOs are **not** 5 V tolerant. Place two 10 kΩ resistors on the
> AO line — one between AO and GPIO34, one between GPIO34 and GND — to halve
> the signal to a safe 2.5 V max.

> **Why ESP32 instead of UNO?**
> *Hardware UART2* talks to the PMS5003 directly (no SoftwareSerial blocking).
> *Built-in Wi-Fi* removes the Node.js bridge entirely. *More memory* lets us
> run a JSON-serialised WebSocket server with mDNS discovery.

---

## 2 · Firmware setup

1. Install the **Arduino IDE** (2.x).
2. Add ESP32 board support:
   `File → Preferences → Additional Board Manager URLs` →
   `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
   Then `Tools → Board → Boards Manager → search "esp32"` → install.
3. Install these libraries via Library Manager:
   - **Adafruit Unified Sensor** (≥ 1.1.14)
   - **DHT sensor library** by Adafruit (≥ 1.4.6)
   - **Adafruit BMP085 Library** (≥ 1.2.4) — covers BMP180
   - **PMS Library** by Mariusz Kacki (≥ 1.1.0)
   - **WebSockets** by Markus Sattler (`arduinoWebSockets`)
   - **ArduinoJson** by Benoit Blanchon (≥ 7.0.0)
4. Open `arduino/lumair_firmware/lumair_firmware.ino`.
5. **Edit the top of the sketch** to set your Wi-Fi credentials:
   ```cpp
   const char* WIFI_SSID = "YourWiFiNetwork";
   const char* WIFI_PASS = "YourWiFiPassword";
   const char* MDNS_NAME = "lumair";   // → lumair.local
   ```
6. Select **Board: ESP32 Dev Module**, the right COM port, and **Upload**.
7. Open the Serial Monitor at **115200 baud**. You should see:
   ```
   [wifi] connected: 192.168.1.42  (RSSI -52 dBm)
   [mdns] http://lumair.local  ws://lumair.local:81
   [ready] streaming sensor data on :81
   {"pm1":5,"pm25":12,"pm10":18,"mq":286,"temp":22.5,"hum":48,"pres":1013.2,...}
   ```

Calibrate the MQ135: after 24 h of burn-in, record the stable ADC reading
and set `MQ135_ALERT` (raw 0–4095) in the `.ino` to ~30 % above that baseline.

---

## 3 · Web app setup (PC)

### Prerequisites

- **Node.js 20+**
- Any modern browser (Chrome, Edge, Firefox, Safari — WebSocket works everywhere)
- API keys (free tier):
  - OpenWeather — <https://openweathermap.org/api>
  - IQAir / AirVisual — <https://www.iqair.com/air-pollution-data-api>

### Install & run

```bash
npm install
cp .env.example .env.local
# edit .env.local with your API keys and (if needed) device host

npm run dev
# open http://localhost:3000
```

The dashboard auto-connects to `ws://lumair.local:81/` on load. If your
network blocks mDNS, set `NEXT_PUBLIC_DEVICE_HOST` to the raw IP printed
in the ESP32 serial monitor (e.g. `192.168.1.42`), or click **edit** next
to the device address on the Hardware card.

### Demo feed

No hardware yet? Click **Use demo feed** to drive the UI from a synthetic
oscillator — useful for design reviews and screenshots.

---

## 4 · Android app setup (Capacitor)

### Prerequisites

- **Android Studio** (Hedgehog or newer) + Android SDK 34
- **JDK 17**
- **Node.js 20+**

### Build the APK

```bash
npm install
cp .env.example .env.local   # fill in API keys

CAPACITOR_BUILD=true npm run build   # static export to /out
npx cap add android                   # first time only
npm run cap:sync                      # sync /out into /android
npm run cap:open                      # opens Android Studio
```

In Android Studio: **Build → Build Bundle(s) / APK(s) → Build APK(s)**.
The debug APK lands at `android/app/build/outputs/apk/debug/app-debug.apk`.

Or from the command line:

```bash
npm run android:build
```

### Network access on Android

Because the Android app talks to the ESP32 over WebSocket, **no USB-OTG
plugin is needed** — just make sure the phone is on the same Wi-Fi as the
ESP32. If mDNS doesn't resolve `lumair.local` on Android, edit the device
host on the Hardware card to the ESP32's IP address.

For HTTP cleartext on Android 9+, `android/app/src/main/res/xml/network_security_config.xml`
is preconfigured to allow LAN traffic.

---

## 5 · Project structure

```
lumair/
├── arduino/
│   └── lumair_firmware/
│       └── lumair_firmware.ino     ← ESP32 sketch (WiFi + WebSocket)
├── src/
│   ├── app/
│   │   ├── layout.tsx              ← Root layout, fonts, providers
│   │   ├── page.tsx                ← Dashboard
│   │   ├── providers.tsx           ← TanStack Query client
│   │   └── globals.css             ← Tailwind + theme
│   ├── components/
│   │   ├── Gauge.tsx               ← Animated SVG AQI gauge
│   │   ├── GlassCard.tsx
│   │   ├── Hero.tsx
│   │   ├── HardwareStatus.tsx      ← Connection controls (host editor)
│   │   ├── MetricCard.tsx
│   │   ├── Sparkline.tsx
│   │   ├── CityCompareGrid.tsx
│   │   ├── HealthTips.tsx
│   │   ├── EmergencyOverlay.tsx
│   │   ├── StickyNav.tsx
│   │   └── SectionHeading.tsx
│   ├── hooks/
│   │   ├── useDevice.ts            ← WebSocket client w/ auto-reconnect
│   │   └── useDemoFeed.ts          ← Synthetic feed for design mode
│   └── lib/
│       ├── aqi.ts                  ← EPA breakpoint math
│       ├── cities.ts
│       ├── thresholds.ts
│       ├── tips.ts
│       ├── types.ts
│       ├── utils.ts
│       └── api/
│           ├── openweather.ts
│           └── airvisual.ts
├── android/                        ← Capacitor (generated)
├── public/
│   ├── manifest.webmanifest
│   └── favicon.svg
├── breadboard_diagram.png          ← Visual wiring layout
├── docs/
│   └── circuit-diagram.svg         ← Schematic
├── capacitor.config.ts
├── next.config.mjs
├── tailwind.config.ts
├── tsconfig.json
└── package.json
```

---

## 6 · Threshold tuning

Edit either the `.ino` constants (source of truth for the LED) or the
`NEXT_PUBLIC_*_ALERT` env vars (UI alert copy). Defaults follow the WHO and
US EPA 24 h guidance:

| Signal | Alert if ≥ | Rationale                                |
|--------|------------|------------------------------------------|
| PM2.5  | 55 µg/m³   | US EPA "Unhealthy" breakpoint            |
| PM10   | 150 µg/m³  | US EPA "Unhealthy" breakpoint            |
| MQ135  | 1800 raw   | ESP32 12-bit ADC, calibrate per sensor   |

---

## 7 · Troubleshooting

| Symptom                                   | Likely cause / fix                                          |
|-------------------------------------------|-------------------------------------------------------------|
| Dashboard shows "Cannot reach device"     | mDNS blocked — set `NEXT_PUBLIC_DEVICE_HOST` to the raw IP  |
| ESP32 stuck on `[wifi] connecting...`     | Wrong SSID/password, or 5 GHz network (ESP32 is 2.4 GHz only) |
| `pres` is `-1`                            | BMP180 not detected — check SDA→GPIO21, SCL→GPIO22, 3.3 V power |
| `temp` is `-99`, `hum` is `-1`            | DHT22 cable too long / loose — re-seat the 3-pin connector  |
| `pm` values stay at 0                     | PMS5003 fan silent → check 5 V power. Fan running → swap RX/TX |
| MQ135 reads max (4095)                    | No voltage divider on AO — ESP32 ADC saturated by 5 V signal |
| `lumair.local` not found on Android       | Use the IP address instead — most Android versions skip mDNS |

---

## 8 · License

MIT. Attribution to the LumaAir project appreciated when adapting the gauge and
scroll treatments.
