"""Generate professional diagrams for the Lumair project report."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = "diagrams"
os.makedirs(OUT, exist_ok=True)

PRIMARY = "#1F3A68"
SEC = "#CCE1FF"
ACCENT = "#B23A48"
INK = "#2B2B2B"
LIGHT = "#F4F6FA"

plt.rcParams.update({
    "font.family": "Times New Roman",
    "font.size": 10,
})

# ---------------------------------------------------------------
# 1. SYSTEM ARCHITECTURE (4 layers)
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 7))
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")

def layer(y, h, label, color, items):
    ax.add_patch(FancyBboxPatch((0.3, y), 9.4, h,
                                boxstyle="round,pad=0.02,rounding_size=0.12",
                                facecolor=color, edgecolor=PRIMARY, lw=1.5))
    ax.text(0.5, y + h - 0.28, label, fontsize=11, fontweight="bold", color=PRIMARY)
    n = len(items)
    w = 9.0 / n
    for i, it in enumerate(items):
        ax.add_patch(FancyBboxPatch((0.55 + i * w, y + 0.15), w - 0.15, h - 0.55,
                                    boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor="white", edgecolor=PRIMARY, lw=1))
        ax.text(0.55 + i * w + (w - 0.15) / 2, y + 0.15 + (h - 0.55) / 2, it,
                ha="center", va="center", fontsize=9, color=INK, wrap=True)

layer(7.8, 1.5, "PRESENTATION LAYER",
      SEC, ["AQI Gauge", "Metric Cards", "Sparklines", "Global Compare", "Alerts"])
layer(5.7, 1.7, "PROCESSING LAYER (Next.js 14)",
      LIGHT, ["AQI Compute\n(EPA)", "Prediction\nEngine", "OpenWeather\nAPI", "IQAir API", "React Query"])
layer(3.6, 1.7, "COMMUNICATION LAYER",
      "#FFE4E1", ["Web Serial API", "Node.js Bridge\n(SerialPort / SSE)", "Capacitor\nUSB-OTG"])
layer(0.8, 2.4, "HARDWARE LAYER",
      SEC, ["Arduino UNO", "PMS5003", "MQ135", "DHT22", "BMP280", "LED Strip"])

# arrows
def down_arrow(x, y1, y2):
    ax.add_patch(FancyArrowPatch((x, y1), (x, y2), arrowstyle="->,head_width=5,head_length=6",
                                 color=PRIMARY, lw=1.5))
down_arrow(5, 7.8, 7.4)
down_arrow(5, 5.7, 5.3)
down_arrow(5, 3.6, 3.2)

ax.set_title("Fig. 4.1  LumaAir System Architecture", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/architecture.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 2. DATA FLOW DIAGRAM (Level 0 — Context)
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")

# External entities
ax.add_patch(patches.Rectangle((0.3, 2.5), 1.8, 1, facecolor="white", edgecolor=PRIMARY, lw=2))
ax.text(1.2, 3.0, "Sensor Rig", ha="center", va="center", fontsize=11, fontweight="bold")

ax.add_patch(patches.Rectangle((0.3, 0.5), 1.8, 1, facecolor="white", edgecolor=PRIMARY, lw=2))
ax.text(1.2, 1.0, "OpenWeather\n& IQAir APIs", ha="center", va="center", fontsize=10, fontweight="bold")

ax.add_patch(patches.Rectangle((7.9, 2.5), 1.8, 1, facecolor="white", edgecolor=PRIMARY, lw=2))
ax.text(8.8, 3.0, "User", ha="center", va="center", fontsize=11, fontweight="bold")

# Process (circle)
ax.add_patch(patches.Circle((5, 3), 1.2, facecolor=SEC, edgecolor=PRIMARY, lw=2))
ax.text(5, 3.1, "0", ha="center", va="center", fontsize=14, fontweight="bold")
ax.text(5, 2.7, "LumaAir\nSystem", ha="center", va="center", fontsize=10)

# flows
def flow(x1, y1, x2, y2, label, above=True):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="->,head_width=6,head_length=8",
                                 color=ACCENT, lw=1.5))
    xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
    ax.text(xm, ym + (0.22 if above else -0.28), label, ha="center", fontsize=9,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.9))

flow(2.1, 3.0, 3.85, 3.0, "JSON telemetry")
flow(2.1, 1.2, 3.95, 2.4, "AQI / weather", False)
flow(6.15, 3.2, 7.9, 3.2, "Dashboard view")
flow(7.9, 2.8, 6.15, 2.8, "User input", False)

ax.set_title("Fig. 4.2  Data Flow Diagram – Level 0 (Context)", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/dfd0.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 3. DFD LEVEL 1
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 11); ax.set_ylim(0, 7); ax.axis("off")

# entities
for (x, y, label) in [(0.2, 3, "Sensors"), (0.2, 5.5, "Weather APIs"), (9.5, 5, "User (Web)"), (9.5, 2, "User (Android)")]:
    ax.add_patch(patches.Rectangle((x, y - 0.4), 1.4, 0.8, facecolor="white", edgecolor=PRIMARY, lw=2))
    ax.text(x + 0.7, y, label, ha="center", va="center", fontsize=10, fontweight="bold")

# processes
procs = [(3, 5.5, "1.0\nRead\nSerial"),
         (3, 3, "2.0\nCompute\nAQI"),
         (6, 5.5, "3.0\nFetch\nContext"),
         (6, 3, "4.0\nGenerate\nTips"),
         (6, 1, "5.0\nRender\nDashboard")]
for (x, y, t) in procs:
    ax.add_patch(patches.Circle((x, y), 0.55, facecolor=SEC, edgecolor=PRIMARY, lw=2))
    ax.text(x, y, t, ha="center", va="center", fontsize=9)

# data stores
ax.add_patch(patches.Rectangle((4.5, 0.2), 2.5, 0.4, facecolor=LIGHT, edgecolor=PRIMARY, lw=1.5))
ax.text(5.75, 0.4, "D1  Rolling 120-sample history", ha="center", va="center", fontsize=9, fontweight="bold")

# arrows
def arrow(x1, y1, x2, y2, label="", offs=(0.1, 0.1)):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="->,head_width=5,head_length=7",
                                 color=ACCENT, lw=1.2))
    if label:
        ax.text((x1 + x2) / 2 + offs[0], (y1 + y2) / 2 + offs[1], label, fontsize=8,
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.9))

arrow(1.6, 3, 2.45, 3, "raw JSON")
arrow(1.6, 5.5, 2.45, 5.5, "readings")
arrow(3.55, 5.5, 5.45, 5.5, "AQI")
arrow(5.45, 5.1, 3.55, 3.35, "city data")
arrow(3.55, 3, 5.45, 3, "current AQI")
arrow(6.55, 3, 8.9, 4.7, "tips")
arrow(6, 2.45, 6, 1.55, "metrics")
arrow(6.55, 1, 8.9, 2, "android view")
arrow(6.55, 1, 8.9, 5, "web view")
arrow(3, 2.45, 5.5, 0.6, "store")

ax.set_title("Fig. 4.3  Data Flow Diagram – Level 1", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/dfd1.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 4. USE CASE DIAGRAM
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 6.5))
ax.set_xlim(0, 10); ax.set_ylim(0, 7.5); ax.axis("off")

# system boundary
ax.add_patch(patches.Rectangle((2.5, 0.5), 5, 6.5, facecolor="none", edgecolor=PRIMARY, lw=2))
ax.text(5, 7.15, "LumaAir System", ha="center", fontsize=11, fontweight="bold")

# actors
def actor(x, y, name):
    ax.add_patch(patches.Circle((x, y + 0.6), 0.22, facecolor="white", edgecolor=INK, lw=1.5))
    ax.plot([x, x], [y + 0.38, y - 0.2], color=INK, lw=1.5)
    ax.plot([x - 0.35, x + 0.35], [y + 0.1, y + 0.1], color=INK, lw=1.5)
    ax.plot([x, x - 0.3], [y - 0.2, y - 0.7], color=INK, lw=1.5)
    ax.plot([x, x + 0.3], [y - 0.2, y - 0.7], color=INK, lw=1.5)
    ax.text(x, y - 1.0, name, ha="center", fontsize=10, fontweight="bold")

actor(1, 5, "User")
actor(9, 5, "Admin")
actor(1, 1.5, "Sensor\nRig")

use_cases = [
    (5, 6.3, "Connect Hardware"),
    (5, 5.5, "View Live AQI"),
    (5, 4.7, "Compare Cities"),
    (5, 3.9, "Receive Health Tips"),
    (5, 3.1, "Get Emergency Alert"),
    (5, 2.3, "Calibrate Thresholds"),
    (5, 1.5, "Stream Telemetry"),
]
for (x, y, txt) in use_cases:
    ax.add_patch(patches.Ellipse((x, y), 2.5, 0.55, facecolor=SEC, edgecolor=PRIMARY, lw=1.3))
    ax.text(x, y, txt, ha="center", va="center", fontsize=9)
    # from user
    if txt not in ["Calibrate Thresholds", "Stream Telemetry"]:
        ax.plot([1.4, x - 1.25], [5, y], color=INK, lw=0.8)
ax.plot([8.6, 6.25], [5, 2.3], color=INK, lw=0.8)
ax.plot([1.4, 3.75], [1.5, 1.5], color=INK, lw=0.8)

ax.set_title("Fig. 4.4  Use Case Diagram", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/usecase.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 5. CLASS DIAGRAM
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 7))
ax.set_xlim(0, 11); ax.set_ylim(0, 8); ax.axis("off")

def cls(x, y, w, h, name, attrs, methods):
    ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="white", edgecolor=PRIMARY, lw=1.5))
    ax.add_patch(patches.Rectangle((x, y + h - 0.45), w, 0.45, facecolor=SEC, edgecolor=PRIMARY, lw=1.5))
    ax.text(x + w / 2, y + h - 0.22, name, ha="center", va="center", fontsize=10, fontweight="bold")
    # attrs
    y_top = y + h - 0.45
    for i, a in enumerate(attrs):
        ax.text(x + 0.1, y_top - 0.25 - i * 0.25, "- " + a, fontsize=8.5, va="center")
    # separator
    sep_y = y_top - 0.25 - len(attrs) * 0.25 - 0.05
    ax.plot([x, x + w], [sep_y, sep_y], color=PRIMARY, lw=0.8)
    for i, m in enumerate(methods):
        ax.text(x + 0.1, sep_y - 0.25 - i * 0.25, "+ " + m, fontsize=8.5, va="center")

cls(0.2, 4.8, 2.8, 2.8, "SensorReading",
    ["pm1 : int", "pm25 : int", "pm10 : int", "mq : int", "temp : float", "hum : float", "pres : float"],
    ["toAqi() : int", "isDangerous() : bool"])

cls(4, 4.8, 2.8, 2.8, "SerialService",
    ["port : SerialPort", "baud : int", "status : enum", "history : list"],
    ["connect()", "disconnect()", "readLoop()", "parseFrame()"])

cls(7.8, 4.8, 2.8, 2.8, "ApiClient",
    ["owKey : string", "iqKey : string"],
    ["fetchCityAqi(lat, lon)", "fetchNearest()", "normalizeToEpa()"])

cls(0.2, 1.5, 3.2, 2.8, "DashboardView",
    ["gauge : Gauge", "cards : MetricCard[]", "tips : HealthTip[]", "emergency : bool"],
    ["render()", "update(reading)", "toggleDemo()"])

cls(4.4, 1.5, 2.8, 2.8, "TipEngine",
    ["thresholds : Config"],
    ["generate(reading) : HealthTip[]", "classify(pm25) : category"])

cls(8, 1.5, 2.6, 2.8, "AlertManager",
    ["active : bool"],
    ["evaluate(reading)", "triggerLed()", "showOverlay()"])

# associations
def assoc(x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=INK, lw=0.9)

assoc(3, 6.2, 4, 6.2)  # reading -> serial
assoc(6.8, 6.2, 7.8, 6.2) # serial -> api
assoc(1.8, 4.8, 1.8, 4.3) # reading -> dashboard
assoc(5.4, 4.8, 5.8, 4.3) # serial -> tip
assoc(9.2, 4.8, 9.2, 4.3) # api -> alert

ax.set_title("Fig. 4.5  Class Diagram", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/class.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 6. SEQUENCE DIAGRAM
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 7))
ax.set_xlim(0, 11); ax.set_ylim(0, 8); ax.axis("off")

actors = ["User", "Dashboard", "SerialService", "Arduino", "ApiClient", "TipEngine"]
cols = [1, 2.8, 4.8, 6.8, 8.5, 10.3]

for i, a in enumerate(actors):
    ax.add_patch(patches.Rectangle((cols[i] - 0.55, 7.2), 1.1, 0.5, facecolor=SEC, edgecolor=PRIMARY, lw=1.3))
    ax.text(cols[i], 7.45, a, ha="center", va="center", fontsize=9, fontweight="bold")
    ax.plot([cols[i], cols[i]], [7.2, 0.5], color=INK, lw=0.6, linestyle="--")

def msg(c1, c2, y, label, dashed=False):
    ls = "--" if dashed else "-"
    ax.annotate("", xy=(cols[c2], y), xytext=(cols[c1], y),
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2, linestyle=ls))
    xm = (cols[c1] + cols[c2]) / 2
    ax.text(xm, y + 0.08, label, ha="center", fontsize=8)

msg(0, 1, 6.7, "click Connect")
msg(1, 2, 6.3, "connect()")
msg(2, 3, 5.9, "open serial port")
msg(3, 2, 5.5, "JSON frame (every 2s)", dashed=True)
msg(2, 1, 5.1, "reading event")
msg(1, 4, 4.7, "fetchCityAqi()")
msg(4, 1, 4.3, "AQI list", dashed=True)
msg(1, 5, 3.9, "generate(reading)")
msg(5, 1, 3.5, "HealthTip[]", dashed=True)
msg(1, 0, 3.1, "update UI", dashed=True)
msg(2, 3, 2.5, "(loop) readLoop()")
msg(3, 2, 2.1, "next JSON", dashed=True)

ax.set_title("Fig. 4.6  Sequence Diagram — Live Telemetry Flow", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/sequence.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 7. ACTIVITY / CONTROL FLOW
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 10))
ax.set_xlim(0, 6); ax.set_ylim(0, 12); ax.axis("off")

def node(y, label, shape="rect", color=SEC, h=0.7, w=3.6):
    cx = 3
    if shape == "oval":
        ax.add_patch(patches.Ellipse((cx, y), w, h, facecolor=color, edgecolor=PRIMARY, lw=1.5))
    elif shape == "diamond":
        ax.add_patch(patches.Polygon([(cx, y + h / 2 + 0.1), (cx + w / 2, y),
                                      (cx, y - h / 2 - 0.1), (cx - w / 2, y)],
                                     facecolor=color, edgecolor=PRIMARY, lw=1.5))
    else:
        ax.add_patch(FancyBboxPatch((cx - w / 2, y - h / 2), w, h,
                                    boxstyle="round,pad=0.02,rounding_size=0.1",
                                    facecolor=color, edgecolor=PRIMARY, lw=1.3))
    ax.text(cx, y, label, ha="center", va="center", fontsize=9)

def vedge(y1, y2):
    ax.annotate("", xy=(3, y2), xytext=(3, y1),
                arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))

node(11.3, "START", "oval", "#2EC4B6", h=0.6, w=2.2)
vedge(11.0, 10.5)
node(10.2, "Initialise sensors & MCU")
vedge(9.85, 9.5)
node(9.2, "Read sensor values (2 s cycle)")
vedge(8.85, 8.5)
node(8.2, "Emit JSON over Serial")
vedge(7.85, 7.5)
node(7.2, "Browser parses frame")
vedge(6.85, 6.5)
node(6.2, "PM2.5 ≥ 55 or MQ ≥ 400 ?", "diamond", "#FFE4E1", h=1.0, w=4.5)
vedge(5.7, 5.2)

# yes branch right
ax.annotate("", xy=(5.6, 6.2), xytext=(5.25, 6.2),
            arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))
ax.text(5.45, 6.35, "Yes", fontsize=9)
ax.add_patch(FancyBboxPatch((5.5 - 0.5, 6.2 - 0.35), 1.0, 0.7,
                            boxstyle="round,pad=0.02,rounding_size=0.1",
                            facecolor=ACCENT, edgecolor=PRIMARY, lw=1.3))
# no / continue
ax.text(3.2, 5.9, "No", fontsize=9)
node(5.0, "Compute AQI (EPA)")
vedge(4.65, 4.3)
node(4.0, "Fetch OpenWeather + IQAir")
vedge(3.65, 3.3)
node(3.0, "Generate health tips")
vedge(2.65, 2.3)
node(2.0, "Update UI (gauge, cards, charts)")
vedge(1.65, 1.3)
node(1.0, "END", "oval", "#2EC4B6", h=0.6, w=2.2)

ax.set_title("Fig. 4.7  Activity / Control Flow", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/activity.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 8. HARDWARE BLOCK DIAGRAM
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 11); ax.set_ylim(0, 7); ax.axis("off")

# UNO center
ax.add_patch(FancyBboxPatch((4, 2.5), 3, 2,
                            boxstyle="round,pad=0.03,rounding_size=0.15",
                            facecolor="#0A4A3A", edgecolor=PRIMARY, lw=2))
ax.text(5.5, 3.5, "ARDUINO\nUNO R3", ha="center", va="center",
        fontsize=13, fontweight="bold", color="white")

sensors = [
    (0.5, 5.5, "PMS5003", "D10 / D11 (SoftSerial)"),
    (0.5, 3.3, "MQ135", "A0"),
    (0.5, 1.1, "DHT22", "D2 (+ 4.7 kΩ)"),
    (8.3, 5.5, "BMP280", "A4 / A5 (I²C)"),
    (8.3, 3.3, "MOSFET + 220 Ω", "D13 gate"),
    (8.3, 1.1, "5 m Red LED Strip", "Drain"),
]
for (x, y, name, pin) in sensors:
    ax.add_patch(FancyBboxPatch((x, y), 2.2, 1.0,
                                boxstyle="round,pad=0.02,rounding_size=0.1",
                                facecolor=SEC, edgecolor=PRIMARY, lw=1.3))
    ax.text(x + 1.1, y + 0.65, name, ha="center", fontsize=10, fontweight="bold")
    ax.text(x + 1.1, y + 0.3, pin, ha="center", fontsize=8, style="italic")
    # arrow to UNO
    if x < 4:
        ax.annotate("", xy=(4, y + 0.5), xytext=(x + 2.2, y + 0.5),
                    arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2))
    else:
        ax.annotate("", xy=(7, y + 0.5), xytext=(x, y + 0.5),
                    arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2))

# PC
ax.add_patch(FancyBboxPatch((4.2, 0.2), 2.6, 1.0,
                            boxstyle="round,pad=0.02,rounding_size=0.1",
                            facecolor="#FFF8E1", edgecolor=PRIMARY, lw=1.5))
ax.text(5.5, 0.7, "PC / Android (USB-OTG)", ha="center", fontsize=10, fontweight="bold")
ax.annotate("", xy=(5.5, 1.2), xytext=(5.5, 2.4),
            arrowprops=dict(arrowstyle="<->", color=ACCENT, lw=1.5))
ax.text(5.7, 1.8, "USB / Serial", fontsize=9)

ax.set_title("Fig. 5.1  Hardware Block Diagram", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/hardware_block.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 9. CIRCUIT / PIN CONNECTIONS
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 7))
ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")

# UNO
ax.add_patch(FancyBboxPatch((4.5, 2.5), 3, 3,
                            boxstyle="round,pad=0.03,rounding_size=0.12",
                            facecolor="#0A4A3A", edgecolor=PRIMARY, lw=2))
ax.text(6, 5.25, "ARDUINO UNO R3", ha="center", color="white", fontweight="bold", fontsize=11)

# pin labels on UNO
pin_labels = [
    ("5V", 4.5, 5.0, "left"),
    ("GND", 4.5, 4.7, "left"),
    ("D2", 4.5, 4.2, "left"),
    ("D10", 4.5, 3.8, "left"),
    ("D11", 4.5, 3.5, "left"),
    ("A0", 4.5, 3.1, "left"),
    ("A4", 7.5, 3.1, "right"),
    ("A5", 7.5, 3.5, "right"),
    ("D13", 7.5, 3.8, "right"),
    ("GND", 7.5, 4.7, "right"),
]
for (lbl, x, y, side) in pin_labels:
    off = -0.15 if side == "left" else 0.15
    ha = "right" if side == "left" else "left"
    ax.text(x + off, y, lbl, ha=ha, va="center", fontsize=8, color="white", fontweight="bold",
            bbox=dict(facecolor=PRIMARY, edgecolor="white", boxstyle="round,pad=0.15"))

# sensors with wire colors
def sensor(x, y, name, pins):
    ax.add_patch(patches.Rectangle((x, y), 2, 1.5, facecolor=SEC, edgecolor=PRIMARY, lw=1.3))
    ax.text(x + 1, y + 1.2, name, ha="center", fontweight="bold", fontsize=9.5)
    for i, p in enumerate(pins):
        ax.text(x + 0.05, y + 0.85 - i * 0.22, "• " + p, fontsize=8)

sensor(0.2, 5.8, "DHT22", ["VCC → 5V", "DATA → D2", "GND → GND"])
sensor(0.2, 3.5, "PMS5003", ["VCC → 5V", "TX → D10", "RX → D11", "GND → GND"])
sensor(0.2, 0.8, "MQ135", ["VCC → 5V", "AO → A0", "GND → GND"])
sensor(9.8, 5.8, "BMP280", ["VCC → 3.3V/5V", "SDA → A4", "SCL → A5", "GND → GND"])
sensor(9.8, 3.5, "MOSFET", ["Gate ← 220 Ω ← D13", "Drain → LED(-)", "Source → GND"])
sensor(9.8, 0.8, "LED Strip + PSU", ["(+) → PSU(+)", "(-) → Drain", "PSU GND → UNO GND"])

# wire lines (coloured by type)
def wire(x1, y1, x2, y2, color):
    ax.plot([x1, x2], [y1, y2], color=color, lw=1.3)

# Just a few representative wires
wire(2.2, 6.3, 4.5, 5.0, "#D32F2F")  # DHT22 VCC
wire(2.2, 5.95, 4.5, 4.2, "#1976D2")  # DHT22 DATA
wire(2.2, 5.6, 4.5, 4.7, "#555555")  # DHT22 GND

wire(2.2, 4.9, 4.5, 3.8, "#1976D2")  # PMS TX
wire(2.2, 4.65, 4.5, 3.5, "#1976D2")  # PMS RX

wire(2.2, 1.8, 4.5, 3.1, "#1976D2")  # MQ AO

wire(9.8, 6.3, 7.5, 5.0, "#D32F2F")  # BMP VCC
wire(9.8, 6.0, 7.5, 3.1, "#F9A825")  # BMP SDA -> A4
wire(9.8, 5.8, 7.5, 3.5, "#F9A825")  # BMP SCL -> A5

wire(9.8, 4.7, 7.5, 3.8, "#2E7D32")  # MOSFET gate -> D13

# legend
ax.add_patch(patches.Rectangle((0.2, 7.5), 11.6, 0.35, facecolor="white", edgecolor="#aaa", lw=0.5))
legends = [("#D32F2F", "Power (5 V)"), ("#555555", "GND"), ("#1976D2", "Signal"),
           ("#F9A825", "I²C"), ("#2E7D32", "LED Ctrl")]
for i, (c, lbl) in enumerate(legends):
    x = 0.4 + i * 2.3
    ax.plot([x, x + 0.3], [7.68, 7.68], color=c, lw=2)
    ax.text(x + 0.4, 7.68, lbl, fontsize=9, va="center")

ax.set_title("Fig. 5.2  Circuit Connection Diagram", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/circuit.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

# ---------------------------------------------------------------
# 10. GANTT / COMPLETION CHART
# ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5))
ax.set_xlim(0, 12); ax.set_ylim(0, 9); ax.axis("off")

tasks = [
    ("Literature Survey",     0,   1.5, "#4C6FAE"),
    ("Requirement Analysis",  1.0, 2.0, "#4C6FAE"),
    ("Hardware Procurement",  2.0, 2.5, "#7AA95C"),
    ("Firmware Development",  3.0, 3.5, "#7AA95C"),
    ("Sensor Calibration",    5.0, 2.0, "#7AA95C"),
    ("Frontend Dev (Next.js)", 4.0, 4.0, "#B23A48"),
    ("API Integration",       7.0, 2.0, "#B23A48"),
    ("Capacitor Android",     8.5, 2.0, "#B23A48"),
    ("Testing & Calibration", 9.5, 1.5, "#CE8C2B"),
    ("Report & Presentation", 10.5, 1.5, "#CE8C2B"),
]
for i, (t, st, dur, col) in enumerate(tasks):
    y = 8 - i * 0.7
    ax.add_patch(patches.Rectangle((st, y - 0.3), dur, 0.55, facecolor=col, edgecolor=PRIMARY, lw=1))
    ax.text(-0.2, y, t, ha="right", va="center", fontsize=9)

# month labels
for m in range(13):
    ax.axvline(m, color="#ddd", lw=0.5)
months = ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr", "May"]
for i, mo in enumerate(months):
    ax.text(i + 0.5, 8.6, mo, ha="center", fontsize=9, fontweight="bold")

ax.set_title("Fig. 10.1  Overall Completion Chart (2025-26)", fontsize=12, pad=14, fontweight="bold")
plt.savefig(f"{OUT}/gantt.png", dpi=180, bbox_inches="tight", facecolor="white")
plt.close()

print("Generated:")
for f in sorted(os.listdir(OUT)):
    print(" ", f)
