"""
LumaAir — clean ESP32 breadboard diagram.
Each component is a labelled block; wires are colour-coded straight lines.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(18, 11))
ax.set_xlim(0, 18)
ax.set_ylim(0, 11)
ax.set_aspect("equal")
ax.axis("off")
fig.patch.set_facecolor("#f5f5f0")
ax.set_facecolor("#f5f5f0")

# ── colors (light, paper-like) ───────────────────────────────────────────────
COLOR = {
    "5V":   "#d62828",   # red
    "3V3":  "#f77f00",   # orange (3.3 V)
    "GND":  "#1d3557",   # dark blue
    "DATA": "#fcbf49",   # yellow  (DHT22)
    "SDA":  "#06a77d",   # green   (I²C SDA)
    "SCL":  "#a86a3d",   # brown   (I²C SCL)
    "ADC":  "#7209b7",   # purple  (MQ135 analog)
    "RX":   "#0077b6",   # cyan    (PMS TX → ESP32 RX2)
    "TX":   "#588157",   # olive   (PMS RX ← ESP32 TX2)
    "LED":  "#6c757d",   # grey    (LED control)
}

def block(x, y, w, h, fill, label, sub="", border="#222", text="white"):
    rect = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.05,rounding_size=0.2",
        facecolor=fill, edgecolor=border, linewidth=1.5, zorder=3,
    )
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2 + (0.18 if sub else 0),
            label, ha="center", va="center",
            fontsize=11, fontweight="bold", color=text, zorder=4)
    if sub:
        ax.text(x + w/2, y + h/2 - 0.22, sub, ha="center", va="center",
                fontsize=7.5, color=text, zorder=4, alpha=0.85)

def pin(x, y, label, label_offset=(0, -0.28), size=8):
    ax.scatter([x], [y], s=55, color="#ffd166",
               edgecolor="#333", linewidth=0.8, zorder=5)
    ax.text(x + label_offset[0], y + label_offset[1], label,
            ha="center", va="center", fontsize=size,
            color="#222", zorder=5)

def wire(p1, p2, color, lw=2.4, label=None, label_pos=None):
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]],
            color=color, lw=lw, solid_capstyle="round", zorder=2)
    if label:
        x, y = label_pos or ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
        ax.text(x, y, label, fontsize=7, color=color,
                ha="center", va="center",
                bbox=dict(facecolor="#f5f5f0", edgecolor="none", pad=1),
                zorder=4, fontweight="bold")

# ── TITLE ────────────────────────────────────────────────────────────────────
ax.text(9, 10.5, "LumaAir — ESP32 Breadboard Wiring",
        ha="center", fontsize=18, fontweight="bold", color="#1d3557")
ax.text(9, 10.05, "ESP32 DevKit  ·  PMS5003  ·  MQ135  ·  DHT22  ·  BMP180  ·  LED",
        ha="center", fontsize=10, color="#555", style="italic")

# ── ESP32 (centre) ───────────────────────────────────────────────────────────
ESP_X, ESP_Y, ESP_W, ESP_H = 7.0, 3.5, 4.0, 5.5
block(ESP_X, ESP_Y, ESP_W, ESP_H, "#0d1b2a", "ESP32",
      "DevKit v1", border="#000")
ax.text(ESP_X + ESP_W/2, ESP_Y + ESP_H - 0.45,
        "USB ↧", ha="center", color="#aac", fontsize=8)

# ESP32 left-side pins
esp_left = {
    "5V":   (ESP_X, ESP_Y + 5.0),
    "GND":  (ESP_X, ESP_Y + 4.5),
    "3V3":  (ESP_X, ESP_Y + 4.0),
    "GPIO4":(ESP_X, ESP_Y + 3.4),
    "GPIO5":(ESP_X, ESP_Y + 2.8),
    "GPIO34":(ESP_X, ESP_Y + 2.2),
}
for name, (px, py) in esp_left.items():
    pin(px, py, name, label_offset=(-0.65, 0), size=7.5)

# ESP32 right-side pins
esp_right = {
    "GPIO16 (RX2)": (ESP_X + ESP_W, ESP_Y + 4.6),
    "GPIO17 (TX2)": (ESP_X + ESP_W, ESP_Y + 4.0),
    "GPIO21 (SDA)": (ESP_X + ESP_W, ESP_Y + 3.2),
    "GPIO22 (SCL)": (ESP_X + ESP_W, ESP_Y + 2.6),
}
for name, (px, py) in esp_right.items():
    pin(px, py, name, label_offset=(0.95, 0), size=7.5)

# ── DHT22 (top-left) ─────────────────────────────────────────────────────────
DHT_X, DHT_Y, DHT_W, DHT_H = 0.6, 7.5, 2.6, 1.5
block(DHT_X, DHT_Y, DHT_W, DHT_H, "#2a9d8f", "DHT22", "AM2302 module")
dht_pins = {
    "+":   (DHT_X + 0.5, DHT_Y),
    "OUT": (DHT_X + DHT_W/2, DHT_Y),
    "−":   (DHT_X + DHT_W - 0.5, DHT_Y),
}
for label, (px, py) in dht_pins.items():
    pin(px, py, label, size=8)

# DHT wires → ESP32
wire(dht_pins["+"],   esp_left["5V"],  COLOR["5V"],  label="5 V",  label_pos=(3.5, 8.0))
wire(dht_pins["−"],   esp_left["GND"], COLOR["GND"], label="GND",  label_pos=(4.8, 7.6))
wire(dht_pins["OUT"], esp_left["GPIO4"], COLOR["DATA"], label="GPIO4 (data)",
     label_pos=(4.0, 6.5))

# ── BMP180 (mid-left) ────────────────────────────────────────────────────────
BMP_X, BMP_Y, BMP_W, BMP_H = 0.6, 5.0, 2.6, 1.5
block(BMP_X, BMP_Y, BMP_W, BMP_H, "#9d4edd", "BMP180", "I²C  ·  addr 0x77")
bmp_pins = {
    "VCC": (BMP_X + 0.4, BMP_Y),
    "GND": (BMP_X + 1.0, BMP_Y),
    "SDA": (BMP_X + 1.6, BMP_Y),
    "SCL": (BMP_X + 2.2, BMP_Y),
}
for label, (px, py) in bmp_pins.items():
    pin(px, py, label, size=7)

wire(bmp_pins["VCC"], esp_left["3V3"], COLOR["3V3"], label="3.3 V",
     label_pos=(3.5, 5.2))
wire(bmp_pins["GND"], esp_left["GND"], COLOR["GND"])
wire(bmp_pins["SDA"], esp_right["GPIO21 (SDA)"], COLOR["SDA"], label="SDA",
     label_pos=(8.0, 4.5))
wire(bmp_pins["SCL"], esp_right["GPIO22 (SCL)"], COLOR["SCL"], label="SCL",
     label_pos=(8.0, 4.1))

# ── MQ135 (bottom-left) ──────────────────────────────────────────────────────
MQ_X, MQ_Y, MQ_W, MQ_H = 0.6, 1.8, 2.6, 1.5
block(MQ_X, MQ_Y, MQ_W, MQ_H, "#bc6c25", "MQ-135", "VOC sensor")
mq_pins = {
    "VCC":  (MQ_X + 0.4, MQ_Y),
    "GND":  (MQ_X + 1.3, MQ_Y),
    "AOUT": (MQ_X + 2.2, MQ_Y),
}
for label, (px, py) in mq_pins.items():
    pin(px, py, label, size=8)

# Voltage divider (two resistors)
DIV_X, DIV_Y = 4.0, 1.6
ax.add_patch(patches.Rectangle((DIV_X, DIV_Y + 0.6), 0.7, 0.25,
    facecolor="#e9c46a", edgecolor="#333", lw=1, zorder=3))
ax.text(DIV_X + 0.35, DIV_Y + 0.72, "10 kΩ", ha="center",
        fontsize=6.5, color="#222", zorder=4)
ax.add_patch(patches.Rectangle((DIV_X, DIV_Y), 0.7, 0.25,
    facecolor="#e9c46a", edgecolor="#333", lw=1, zorder=3))
ax.text(DIV_X + 0.35, DIV_Y + 0.12, "10 kΩ", ha="center",
        fontsize=6.5, color="#222", zorder=4)
ax.text(DIV_X + 0.35, DIV_Y + 1.05, "voltage\ndivider",
        ha="center", fontsize=6.5, color="#444",
        zorder=4, style="italic")

# wires through divider
wire(mq_pins["VCC"],  esp_left["5V"],  COLOR["5V"])
wire(mq_pins["GND"],  esp_left["GND"], COLOR["GND"])
wire(mq_pins["AOUT"], (DIV_X, DIV_Y + 0.72), COLOR["ADC"], lw=2)
wire((DIV_X + 0.7, DIV_Y + 0.72), (DIV_X + 0.7, DIV_Y + 0.12),
     COLOR["ADC"], lw=2)
wire((DIV_X + 0.7, DIV_Y + 0.12), esp_left["GND"],
     COLOR["GND"], lw=1.4)
wire((DIV_X + 0.7, DIV_Y + 0.42), esp_left["GPIO34"],
     COLOR["ADC"], label="GPIO34 (ADC)",
     label_pos=(5.8, 2.4))

# ── PMS5003 (top-right) ──────────────────────────────────────────────────────
PMS_X, PMS_Y, PMS_W, PMS_H = 12.5, 7.0, 4.5, 2.0
block(PMS_X, PMS_Y, PMS_W, PMS_H, "#264653", "PMS5003",
      "Particle sensor  ·  JST cable")
pms_pins = {
    "5 V": (PMS_X + 0.6, PMS_Y),
    "GND": (PMS_X + 1.5, PMS_Y),
    "TX":  (PMS_X + 2.7, PMS_Y),
    "RX":  (PMS_X + 3.9, PMS_Y),
}
for label, (px, py) in pms_pins.items():
    pin(px, py, label, size=8)

wire(pms_pins["5 V"], esp_left["5V"],  COLOR["5V"])
wire(pms_pins["GND"], esp_left["GND"], COLOR["GND"])
wire(pms_pins["TX"], esp_right["GPIO16 (RX2)"], COLOR["RX"],
     label="PMS TX → RX2", label_pos=(13.0, 5.6))
wire(pms_pins["RX"], esp_right["GPIO17 (TX2)"], COLOR["TX"],
     label="PMS RX ← TX2", label_pos=(13.6, 5.0))

# ── LED (bottom-right) ───────────────────────────────────────────────────────
LED_X, LED_Y, LED_W, LED_H = 12.5, 2.0, 1.6, 1.4
block(LED_X, LED_Y, LED_W, LED_H, "#9e2a2b", "LED", "Alert")
ax.scatter([LED_X + LED_W/2], [LED_Y + LED_H + 0.15],
           s=80, color="#ffd166", edgecolor="#333", lw=0.8, zorder=5)
ax.text(LED_X + LED_W/2 + 0.15, LED_Y + LED_H + 0.15,
        "+ (anode)", ha="left", va="center", fontsize=7, color="#444")
ax.scatter([LED_X + LED_W/2], [LED_Y - 0.15],
           s=80, color="#ffd166", edgecolor="#333", lw=0.8, zorder=5)
ax.text(LED_X + LED_W/2 + 0.15, LED_Y - 0.15,
        "− (cathode)", ha="left", va="center", fontsize=7, color="#444")

# 220 Ω resistor between GPIO5 and LED+
RES_X, RES_Y = 11.7, 2.6
ax.add_patch(patches.Rectangle((RES_X, RES_Y), 0.7, 0.25,
    facecolor="#e9c46a", edgecolor="#333", lw=1, zorder=3))
ax.text(RES_X + 0.35, RES_Y + 0.4, "220 Ω", ha="center",
        fontsize=7, color="#222")

wire(esp_left["GPIO5"], (RES_X, RES_Y + 0.12), COLOR["LED"])
wire((RES_X + 0.7, RES_Y + 0.12), (LED_X + LED_W/2, LED_Y + LED_H + 0.15),
     COLOR["LED"], label="GPIO5",
     label_pos=(12.8, 3.4))
wire((LED_X + LED_W/2, LED_Y - 0.15), esp_left["GND"], COLOR["GND"])

# ── LEGEND ───────────────────────────────────────────────────────────────────
LX, LY = 14.5, 0.3
legend = [
    ("5V",   COLOR["5V"]),
    ("3.3V", COLOR["3V3"]),
    ("GND",  COLOR["GND"]),
    ("DHT22 data",  COLOR["DATA"]),
    ("I²C SDA",     COLOR["SDA"]),
    ("I²C SCL",     COLOR["SCL"]),
    ("ADC (analog)",COLOR["ADC"]),
    ("UART RX",     COLOR["RX"]),
    ("UART TX",     COLOR["TX"]),
    ("LED control", COLOR["LED"]),
]
ax.text(LX - 0.3, LY + 1.45, "WIRE LEGEND", fontsize=8.5,
        color="#1d3557", fontweight="bold")
for i, (lab, col) in enumerate(legend):
    col_x = LX + (i % 2) * 1.7
    row_y = LY + 1.2 - (i // 2) * 0.22
    ax.plot([col_x, col_x + 0.4], [row_y, row_y], color=col, lw=3,
            solid_capstyle="round")
    ax.text(col_x + 0.5, row_y, lab, fontsize=7, color="#222", va="center")

# ── NOTE BAR ─────────────────────────────────────────────────────────────────
ax.add_patch(patches.FancyBboxPatch(
    (0.3, 0.05), 13.7, 0.55,
    boxstyle="round,pad=0.04", facecolor="#e0e0d8",
    edgecolor="#bbb", linewidth=1, zorder=1))
ax.text(0.5, 0.32,
        "① Wi-Fi: edit WIFI_SSID / WIFI_PASS in lumair_firmware.ino   "
        "② BMP180 must be on 3.3 V — never 5 V   "
        "③ MQ135 AO uses a 10 k/10 k divider so ESP32's 3.3 V ADC isn't damaged",
        fontsize=7.5, color="#222", va="center")

plt.tight_layout(pad=0.5)
out = "breadboard_diagram.png"
plt.savefig(out, dpi=170, bbox_inches="tight", facecolor="#f5f5f0")
print(f"Saved: {out}")
