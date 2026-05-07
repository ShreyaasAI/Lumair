// LumaAir hackathon presentation — "fresh air" natural theme.
const pptxgen = require("pptxgenjs");

const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pptx.title = "LumaAir - Air Quality Index Prediction";
pptx.author = "LumaAir Team";

// Palette — fresh air: sky teal + forest green + warm sand
const TEAL     = "028090";  // deep teal (primary)
const TEAL_LT  = "02C39A";  // mint / seafoam (accent)
const FOREST   = "2D6A4F";  // forest green
const SAND     = "F4E4C1";  // warm sand/cream (light bg)
const SKY      = "E8F6F3";  // very pale teal (slide bg tint)
const INK      = "1B1B1B";
const MUTED    = "555555";
const WHITE    = "FFFFFF";
const CORAL    = "E76F51";  // warm alert accent

// Master slide: thin top leaf-green strip, bottom teal strip
pptx.defineSlideMaster({
  title: "FRESH",
  background: { color: WHITE },
  objects: [
    { rect: { x: 0, y: 0, w: 13.333, h: 0.2, fill: { color: TEAL_LT } } },
    { rect: { x: 0, y: 7.3, w: 13.333, h: 0.2, fill: { color: TEAL } } },
    {
      text: {
        text: "LumaAir  |  BVCOE Kolhapur  |  2025-26",
        options: {
          x: 0.4, y: 7.3, w: 8, h: 0.2,
          fontSize: 9, color: WHITE, fontFace: "Calibri", bold: true,
        },
      },
    },
  ],
});

// --------- helpers ---------
function sectionTitle(slide, text) {
  slide.addText(text, {
    x: 0.5, y: 0.5, w: 12.3, h: 0.8,
    fontSize: 32, bold: true, color: TEAL, fontFace: "Georgia",
    align: "left", valign: "middle",
  });
  // subtle leaf-coloured underline
  slide.addShape(pptx.ShapeType.rect, {
    x: 0.5, y: 1.3, w: 2.5, h: 0.04, fill: { color: TEAL_LT }, line: { color: TEAL_LT },
  });
}

function bullet(slide, items, x, y, w, h, opts = {}) {
  slide.addText(
    items.map((t) => ({
      text: t,
      options: { bullet: { code: "25CF" }, color: opts.color || INK },
    })),
    {
      x, y, w, h,
      fontSize: opts.fontSize || 16,
      color: opts.color || INK,
      fontFace: "Calibri",
      paraSpaceAfter: 8,
      valign: "top",
    }
  );
}

// =====================================================================
// SLIDE 1 — Title
// =====================================================================
{
  const s = pptx.addSlide();
  s.background = { color: WHITE };

  // top / bottom coloured frames
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 0.35, fill: { color: TEAL }, line: { color: TEAL } });
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 7.15, w: 13.333, h: 0.35, fill: { color: TEAL_LT }, line: { color: TEAL_LT } });

  // Left decorative bar
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 0.15, h: 7.5, fill: { color: TEAL }, line: { color: TEAL } });

  s.addText("DEPARTMENT OF CSE (ARTIFICIAL INTELLIGENCE & MACHINE LEARNING)", {
    x: 0.6, y: 0.6, w: 12.3, h: 0.55,
    fontSize: 20, bold: true, color: TEAL, fontFace: "Georgia",
    align: "left",
  });

  s.addText("BHARATI VIDYAPEETH'S COLLEGE OF ENGINEERING, KOLHAPUR", {
    x: 0.6, y: 1.15, w: 12.3, h: 0.45,
    fontSize: 18, bold: true, color: FOREST, fontFace: "Calibri",
  });

  s.addText("YEAR: 2025-26", {
    x: 0.6, y: 1.6, w: 12.3, h: 0.35,
    fontSize: 15, bold: true, color: MUTED, fontFace: "Calibri",
  });

  // Project title
  s.addText("LumaAir : Air Quality Index Prediction using Weather and Traffic Data", {
    x: 0.8, y: 2.2, w: 12, h: 0.7,
    fontSize: 26, bold: true, color: TEAL, fontFace: "Georgia",
  });

  // Body block
  s.addText("For BTECH  Mega Project", {
    x: 0.8, y: 3.15, w: 12, h: 0.4,
    fontSize: 16, bold: true, color: INK, fontFace: "Calibri",
  });

  s.addText("Presented by", {
    x: 4.5, y: 3.6, w: 6, h: 0.4,
    fontSize: 17, bold: true, color: FOREST, fontFace: "Calibri",
    align: "left",
  });

  const names = [
    "1. Sakshi Chandrakant Gurav  (50)",
    "2. Shreyash Suresh More  (51)",
    "3. Shruti Vikram Kadam  (52)",
    "4. Sanika Santosh Jambhale  (53)",
    "5. Samrudhi Sardar Chopdar  (54)",
  ];
  s.addText(
    names.map((n) => ({ text: n, options: { bullet: false, color: INK } })),
    {
      x: 4.7, y: 4.05, w: 6.5, h: 1.8,
      fontSize: 15, bold: true, fontFace: "Calibri",
      paraSpaceAfter: 4,
    }
  );

  s.addText("Under the guidance of", {
    x: 4.5, y: 5.95, w: 6, h: 0.35,
    fontSize: 16, bold: true, color: INK, fontFace: "Calibri",
  });
  s.addText("Mrs. Kushal Kulkarni", {
    x: 4.5, y: 6.3, w: 6, h: 0.4,
    fontSize: 20, bold: true, color: TEAL, fontFace: "Georgia",
  });
}

// =====================================================================
// SLIDE 2 — Contents
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Contents");

  const col1 = [
    "Abstract",
    "Introduction",
    "Problem Statement",
    "Objectives",
    "Literature Survey",
    "Proposed System",
  ];
  const col2 = [
    "System Architecture",
    "Hardware & Software",
    "Methodology",
    "Features & Results",
    "Applications & Future Scope",
    "Conclusion & References",
  ];

  s.addText(
    col1.map((t, i) => ({
      text: `${i + 1}.  ${t}`,
      options: { color: INK, breakLine: true },
    })),
    { x: 1.2, y: 1.8, w: 5.5, h: 4.5, fontSize: 20, fontFace: "Calibri", paraSpaceAfter: 14 }
  );

  s.addText(
    col2.map((t, i) => ({
      text: `${i + 7}.  ${t}`,
      options: { color: INK, breakLine: true },
    })),
    { x: 7.2, y: 1.8, w: 5.5, h: 4.5, fontSize: 20, fontFace: "Calibri", paraSpaceAfter: 14 }
  );

  // Vertical divider
  s.addShape(pptx.ShapeType.line, {
    x: 6.85, y: 1.9, w: 0, h: 4.2, line: { color: TEAL_LT, width: 2 },
  });
}

// =====================================================================
// SLIDE 3 — Abstract
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Abstract");

  s.addText(
    "Air pollution has become a serious public-health threat across Indian cities. " +
    "Traditional AQI stations are sparse, expensive, and do not account for short-term " +
    "changes caused by local weather and traffic. LumaAir is a hybrid IoT system that " +
    "monitors the air in real time using an ESP32 DevKit v1 with PMS5003, MQ135, DHT22 " +
    "and BMP180 sensors, broadcasting telemetry wirelessly over WiFi WebSocket. A premium " +
    "web dashboard and an Android app present live readings, predictive health tips and " +
    "global comparisons, turning raw sensor values into clear, actionable advice.",
    {
      x: 0.8, y: 1.7, w: 11.7, h: 4.2,
      fontSize: 18, color: INK, fontFace: "Calibri",
      align: "justify", paraSpaceAfter: 10,
    }
  );

  // pullquote
  s.addShape(pptx.ShapeType.roundRect, {
    x: 0.8, y: 6.0, w: 11.7, h: 0.9, fill: { color: SKY }, line: { color: TEAL_LT, width: 1.5 }, rectRadius: 0.06,
  });
  s.addText("“The air around you, illuminated.”", {
    x: 0.8, y: 6.0, w: 11.7, h: 0.9,
    fontSize: 18, italic: true, color: TEAL, fontFace: "Georgia",
    align: "center", valign: "middle",
  });
}

// =====================================================================
// SLIDE 4 — Introduction
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Introduction");

  bullet(s, [
    "The Air Quality Index (AQI) measures how polluted the air is, on a 0–500 scale.",
    "WHO reports that over 7 million people die every year because of air pollution.",
    "AQI depends on pollutants like PM2.5, PM10, NO2, CO, ozone and VOCs.",
    "Weather (temperature, humidity, pressure, wind) and traffic density directly affect AQI.",
    "Public AQI stations are often far from where people actually live and work.",
    "An affordable WiFi-connected indoor monitor with prediction can genuinely help users plan their day.",
  ], 0.8, 1.7, 11.7, 4.5, { fontSize: 17 });

  // stat row
  s.addShape(pptx.ShapeType.roundRect, { x: 0.8, y: 6.2, w: 3.6, h: 0.7, fill: { color: SKY }, line: { color: TEAL_LT }, rectRadius: 0.06 });
  s.addShape(pptx.ShapeType.roundRect, { x: 4.9, y: 6.2, w: 3.6, h: 0.7, fill: { color: "FDEAE6" }, line: { color: CORAL }, rectRadius: 0.06 });
  s.addShape(pptx.ShapeType.roundRect, { x: 9.0, y: 6.2, w: 3.5, h: 0.7, fill: { color: SKY }, line: { color: TEAL_LT }, rectRadius: 0.06 });

  s.addText("PM2.5 danger: 55 µg/m³", { x: 0.8, y: 6.2, w: 3.6, h: 0.7, fontSize: 14, bold: true, color: TEAL, align: "center", valign: "middle", fontFace: "Calibri" });
  s.addText("7M+ deaths / year", { x: 4.9, y: 6.2, w: 3.6, h: 0.7, fontSize: 14, bold: true, color: CORAL, align: "center", valign: "middle", fontFace: "Calibri" });
  s.addText("EPA scale: 0 – 500", { x: 9.0, y: 6.2, w: 3.5, h: 0.7, fontSize: 14, bold: true, color: TEAL, align: "center", valign: "middle", fontFace: "Calibri" });
}

// =====================================================================
// SLIDE 5 — Problem Statement
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Problem Statement");

  s.addText(
    "How can we build an affordable, real-time Air Quality Index monitoring and " +
    "prediction system that combines hardware sensor data with weather and traffic " +
    "information, and presents it to users wirelessly through an easy-to-use web and Android app?",
    {
      x: 0.8, y: 1.7, w: 11.7, h: 1.4,
      fontSize: 20, italic: true, color: INK, fontFace: "Calibri",
      align: "justify",
    }
  );

  // Pain points as 2x2 grid
  const pains = [
    ["Sparse data", "Government AQI stations are few and far apart — indoor AQI is rarely known."],
    ["Expensive devices", "Industrial-grade monitors cost ₹50,000+ and need trained setup."],
    ["No prediction", "Most apps show only current AQI, not what it will be in the next few hours."],
    ["Poor user advice", "Raw numbers don’t tell a normal user what action to take."],
  ];

  const gx = [0.8, 7.0];
  const gy = [3.5, 5.2];
  pains.forEach((p, i) => {
    const x = gx[i % 2], y = gy[Math.floor(i / 2)];
    s.addShape(pptx.ShapeType.roundRect, { x, y, w: 5.7, h: 1.6, fill: { color: SKY }, line: { color: TEAL_LT, width: 1 }, rectRadius: 0.06 });
    s.addText(p[0], { x: x + 0.2, y: y + 0.15, w: 5.4, h: 0.4, fontSize: 16, bold: true, color: CORAL, fontFace: "Calibri" });
    s.addText(p[1], { x: x + 0.2, y: y + 0.55, w: 5.4, h: 1.0, fontSize: 13, color: INK, fontFace: "Calibri" });
  });
}

// =====================================================================
// SLIDE 6 — Objectives
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Objectives");

  const items = [
    ["1", "Build a low-cost IoT node using ESP32 with PMS5003, MQ135, DHT22 and BMP180 sensors."],
    ["2", "Broadcast sensor data wirelessly over WiFi WebSocket for cable-free monitoring."],
    ["3", "Compute live AQI using US EPA breakpoint formulas and predict short-term AQI trends."],
    ["4", "Trigger a physical alert LED and an on-screen emergency overlay when pollution is unsafe."],
    ["5", "Present all this in a clean, animated web dashboard that also runs as an Android app."],
    ["6", "Suggest contextual, predictive health tips so users can plan their outdoor activities."],
  ];

  let y = 1.7;
  items.forEach(([n, txt]) => {
    s.addShape(pptx.ShapeType.ellipse, { x: 0.8, y, w: 0.6, h: 0.6, fill: { color: TEAL }, line: { color: TEAL } });
    s.addText(n, { x: 0.8, y, w: 0.6, h: 0.6, fontSize: 18, bold: true, color: WHITE, align: "center", valign: "middle", fontFace: "Calibri" });
    s.addText(txt, { x: 1.65, y: y + 0.05, w: 11.0, h: 0.55, fontSize: 16, color: INK, fontFace: "Calibri", valign: "middle" });
    y += 0.85;
  });
}

// =====================================================================
// SLIDE 7 — Literature Survey
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Literature Survey");

  const rows = [
    [{ text: "Author / Year", options: { bold: true, color: WHITE, fill: { color: TEAL } } },
     { text: "Work", options: { bold: true, color: WHITE, fill: { color: TEAL } } },
     { text: "Limitation", options: { bold: true, color: WHITE, fill: { color: TEAL } } }],

    [{ text: "Kumar et al., 2021" }, { text: "Used Random Forest on CPCB AQI data" }, { text: "No live sensor input" }],
    [{ text: "Zhang et al., 2020" }, { text: "LSTM forecasting using weather features" }, { text: "Needs huge historical data" }],
    [{ text: "Sharma, 2022" }, { text: "IoT MQ-series sensor logging to ThingSpeak" }, { text: "No prediction, no UI" }],
    [{ text: "OpenAQ platform" }, { text: "Aggregates govt. station data globally" }, { text: "Sparse rural coverage" }],
    [{ text: "Bhatia, 2023" }, { text: "Traffic-aware AQI model in Delhi" }, { text: "Limited to one city" }],
  ];

  s.addTable(rows, {
    x: 0.8, y: 1.7, w: 11.7, colW: [2.5, 5.6, 3.6],
    rowH: 0.6,
    fontSize: 14, fontFace: "Calibri", color: INK,
    border: { type: "solid", pt: 1, color: TEAL_LT },
    valign: "middle",
  });

  s.addText("LumaAir closes the gap: real IoT sensors + weather + WiFi + prediction + a premium UI.",
    { x: 0.8, y: 6.3, w: 11.7, h: 0.6,
      fontSize: 15, italic: true, color: FOREST, fontFace: "Calibri", align: "center" });
}

// =====================================================================
// SLIDE 8 — Proposed System
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Proposed System");

  // Left: description
  s.addText(
    "LumaAir is a three-layer system:",
    { x: 0.8, y: 1.7, w: 6.0, h: 0.5, fontSize: 18, bold: true, color: FOREST, fontFace: "Georgia" }
  );

  bullet(s, [
    "Sensing layer — ESP32 with 4 sensors broadcasts JSON every 2 seconds over WiFi WebSocket.",
    "Processing layer — Web app connects wirelessly, computes AQI and combines it with OpenWeather + IQAir data.",
    "Presentation layer — Next.js dashboard (web + Android via Capacitor) shows gauge, charts, tips and alerts.",
  ], 0.8, 2.3, 6.0, 4.0, { fontSize: 15 });

  // Right: block diagram
  const bx = 7.4, by = 1.7;
  const drawBlock = (x, y, w, h, label, fill, border) => {
    s.addShape(pptx.ShapeType.roundRect, { x, y, w, h, fill: { color: fill }, line: { color: border, width: 1 }, rectRadius: 0.08 });
    s.addText(label, { x, y, w, h, fontSize: 12, bold: true, color: INK, fontFace: "Calibri", align: "center", valign: "middle" });
  };

  drawBlock(bx, by,         5.3, 0.7, "SENSORS  (PMS5003 · MQ135 · DHT22 · BMP180)", SKY, TEAL_LT);
  drawBlock(bx, by + 1.0,   5.3, 0.7, "ESP32 DevKit v1 — WiFi WebSocket (port 81)", SKY, TEAL_LT);
  drawBlock(bx, by + 2.0,   5.3, 0.7, "WiFi → ws://lumair.local:81 (mDNS)", "FDEAE6", CORAL);
  drawBlock(bx, by + 3.0,   5.3, 0.7, "Next.js App (AQI compute + ML)", SKY, TEAL_LT);
  drawBlock(bx, by + 4.0,   2.5, 0.7, "Web Browser", "FDEAE6", CORAL);
  drawBlock(bx + 2.8, by + 4.0, 2.5, 0.7, "Android (Capacitor)", "FDEAE6", CORAL);

  // arrows
  const arrow = (x1, y1, x2, y2) =>
    s.addShape(pptx.ShapeType.line, { x: x1, y: y1, w: x2 - x1, h: y2 - y1, line: { color: TEAL, width: 2, endArrowType: "triangle" } });
  arrow(bx + 2.65, by + 0.7, bx + 2.65, by + 1.0);
  arrow(bx + 2.65, by + 1.7, bx + 2.65, by + 2.0);
  arrow(bx + 2.65, by + 2.7, bx + 2.65, by + 3.0);
  arrow(bx + 2.65, by + 3.7, bx + 1.25, by + 4.0);
  arrow(bx + 2.65, by + 3.7, bx + 4.0,  by + 4.0);
}

// =====================================================================
// SLIDE 9 — System Architecture
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "System Architecture");

  const y0 = 1.7;

  // Layer 1 — HARDWARE
  s.addShape(pptx.ShapeType.roundRect, { x: 0.6, y: y0, w: 12.1, h: 1.1, fill: { color: SKY }, line: { color: TEAL_LT, width: 2 }, rectRadius: 0.1 });
  s.addText("HARDWARE  LAYER", { x: 0.8, y: y0 + 0.05, w: 3.0, h: 0.3, fontSize: 12, bold: true, color: TEAL, fontFace: "Calibri" });

  const sensors = ["PMS5003", "MQ135", "DHT22", "BMP180", "Alert LED"];
  sensors.forEach((n, i) => {
    const x = 0.9 + i * 2.35;
    s.addShape(pptx.ShapeType.roundRect, { x, y: y0 + 0.4, w: 2.1, h: 0.55, fill: { color: WHITE }, line: { color: TEAL_LT, width: 1 }, rectRadius: 0.05 });
    s.addText(n, { x, y: y0 + 0.4, w: 2.1, h: 0.55, fontSize: 12, bold: true, color: INK, align: "center", valign: "middle", fontFace: "Calibri" });
  });

  // arrow down
  s.addShape(pptx.ShapeType.line, { x: 6.65, y: y0 + 1.15, w: 0, h: 0.25, line: { color: TEAL, width: 2, endArrowType: "triangle" } });

  // Layer 2 — EDGE
  s.addShape(pptx.ShapeType.roundRect, { x: 0.6, y: y0 + 1.5, w: 12.1, h: 0.9, fill: { color: "FDEAE6" }, line: { color: CORAL, width: 2 }, rectRadius: 0.1 });
  s.addText("EDGE  /  COMMUNICATION", { x: 0.8, y: y0 + 1.55, w: 4.0, h: 0.3, fontSize: 12, bold: true, color: CORAL, fontFace: "Calibri" });
  ["ESP32 (WiFi WebSocket @ port 81)", "mDNS Discovery (lumair.local)", "Capacitor WiFi Bridge"].forEach((n, i) => {
    const x = 0.9 + i * 3.95;
    s.addShape(pptx.ShapeType.roundRect, { x, y: y0 + 1.85, w: 3.7, h: 0.45, fill: { color: WHITE }, line: { color: CORAL, width: 1 }, rectRadius: 0.05 });
    s.addText(n, { x, y: y0 + 1.85, w: 3.7, h: 0.45, fontSize: 11, bold: true, color: INK, align: "center", valign: "middle", fontFace: "Calibri" });
  });

  s.addShape(pptx.ShapeType.line, { x: 6.65, y: y0 + 2.45, w: 0, h: 0.25, line: { color: TEAL, width: 2, endArrowType: "triangle" } });

  // Layer 3 — PROCESSING
  s.addShape(pptx.ShapeType.roundRect, { x: 0.6, y: y0 + 2.8, w: 12.1, h: 1.3, fill: { color: SKY }, line: { color: TEAL_LT, width: 2 }, rectRadius: 0.1 });
  s.addText("PROCESSING  LAYER  (Next.js 14)", { x: 0.8, y: y0 + 2.85, w: 5.0, h: 0.3, fontSize: 12, bold: true, color: TEAL, fontFace: "Calibri" });

  const proc = [
    "AQI compute (EPA breakpoints)", "Predictive ML tips engine",
    "OpenWeather API fetch", "IQAir / AirVisual API fetch",
    "TanStack Query caching", "Threshold alert logic",
  ];
  proc.forEach((n, i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.9 + col * 4.0;
    const y = y0 + 3.2 + row * 0.45;
    s.addShape(pptx.ShapeType.roundRect, { x, y, w: 3.7, h: 0.4, fill: { color: WHITE }, line: { color: TEAL_LT, width: 1 }, rectRadius: 0.05 });
    s.addText(n, { x, y, w: 3.7, h: 0.4, fontSize: 11, color: INK, align: "center", valign: "middle", fontFace: "Calibri" });
  });

  s.addShape(pptx.ShapeType.line, { x: 6.65, y: y0 + 4.15, w: 0, h: 0.25, line: { color: TEAL, width: 2, endArrowType: "triangle" } });

  // Layer 4 — UI
  s.addShape(pptx.ShapeType.roundRect, { x: 0.6, y: y0 + 4.5, w: 12.1, h: 0.9, fill: { color: "FDEAE6" }, line: { color: CORAL, width: 2 }, rectRadius: 0.1 });
  s.addText("PRESENTATION  LAYER", { x: 0.8, y: y0 + 4.55, w: 4.0, h: 0.3, fontSize: 12, bold: true, color: CORAL, fontFace: "Calibri" });

  ["Animated Gauge", "Live Metric Cards", "Sparkline Trends", "Global Compare", "Health Tips", "Emergency Alert"].forEach((n, i) => {
    const x = 0.9 + i * 1.97;
    s.addShape(pptx.ShapeType.roundRect, { x, y: y0 + 4.85, w: 1.85, h: 0.45, fill: { color: WHITE }, line: { color: CORAL, width: 1 }, rectRadius: 0.05 });
    s.addText(n, { x, y: y0 + 4.85, w: 1.85, h: 0.45, fontSize: 10, bold: true, color: INK, align: "center", valign: "middle", fontFace: "Calibri" });
  });
}

// =====================================================================
// SLIDE 10 — Hardware Components
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Hardware Components");

  const rows = [
    [{ text: "Component",  options: { bold: true, color: WHITE, fill: { color: TEAL } } },
     { text: "Purpose",    options: { bold: true, color: WHITE, fill: { color: TEAL } } },
     { text: "ESP32 Pin",  options: { bold: true, color: WHITE, fill: { color: TEAL } } }],

    [{ text: "ESP32 DevKit v1" },   { text: "Central MCU (WiFi + WebSocket server)" },     { text: "—" }],
    [{ text: "PMS5003" },           { text: "Laser particulate sensor (PM1 / PM2.5 / PM10)" }, { text: "GPIO25 (RX), GPIO26 (TX)" }],
    [{ text: "MQ135" },             { text: "Gas / VOC / air-quality sensor" },              { text: "GPIO32 (ADC, via divider)" }],
    [{ text: "DHT22" },             { text: "Temperature + humidity" },                     { text: "GPIO4" }],
    [{ text: "BMP180" },            { text: "Barometric pressure (I²C)" },             { text: "GPIO21 (SDA), GPIO22 (SCL)" }],
    [{ text: "Alert LED + 220 Ω" }, { text: "Visual alarm for danger threshold" },     { text: "GPIO5" }],
    [{ text: "10kΩ × 2 Divider" }, { text: "Protects 3.3V ADC from 5V MQ135" }, { text: "GPIO32 midpoint" }],
    [{ text: "5V / 2A USB PSU" },   { text: "Powers ESP32 and sensors" },                  { text: "—" }],
  ];

  s.addTable(rows, {
    x: 0.8, y: 1.7, w: 11.7, colW: [3.0, 5.0, 3.7],
    rowH: 0.5,
    fontSize: 13, fontFace: "Calibri", color: INK,
    border: { type: "solid", pt: 1, color: TEAL_LT },
    valign: "middle",
  });
}

// =====================================================================
// SLIDE 11 — Software Stack
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Software Stack");

  const stacks = [
    { head: "Frontend",      items: ["Next.js 14 (App Router)", "TypeScript", "Tailwind CSS", "Framer Motion", "Lucide React icons"] },
    { head: "Communication", items: ["ESP32 WiFi WebSocket (port 81)", "mDNS Discovery (lumair.local)", "Auto-reconnect (3 s retry)", "Capacitor WiFi (Android)"] },
    { head: "Data & ML",     items: ["TanStack React Query", "OpenWeather API", "IQAir / AirVisual API", "EPA AQI breakpoint formula", "Threshold + rule-based tips"] },
    { head: "Embedded",      items: ["ESP32 C++ (Arduino framework)", "ArduinoJson", "Adafruit BMP085 (BMP180)", "DHT sensor library", "PMS library + HW UART2"] },
  ];

  stacks.forEach((col, i) => {
    const x = 0.8 + (i % 2) * 6.2;
    const y = 1.7 + Math.floor(i / 2) * 2.6;
    s.addShape(pptx.ShapeType.roundRect, { x, y, w: 5.8, h: 2.3, fill: { color: SKY }, line: { color: TEAL_LT, width: 1 }, rectRadius: 0.06 });
    s.addShape(pptx.ShapeType.rect, { x, y, w: 5.8, h: 0.55, fill: { color: TEAL }, line: { color: TEAL } });
    s.addText(col.head, { x: x + 0.2, y, w: 5.6, h: 0.55, fontSize: 17, bold: true, color: WHITE, fontFace: "Calibri", valign: "middle" });

    s.addText(
      col.items.map((t) => ({ text: t, options: { bullet: { code: "25CF" }, color: INK } })),
      { x: x + 0.3, y: y + 0.7, w: 5.4, h: 1.55, fontSize: 13, fontFace: "Calibri", paraSpaceAfter: 3 }
    );
  });
}

// =====================================================================
// SLIDE 12 — Methodology
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Methodology / Workflow");

  const steps = [
    ["1", "Data acquisition", "Sensors capture PM2.5, PM10, gas, temperature, humidity, pressure every 2 seconds."],
    ["2", "WiFi broadcast", "ESP32 serialises readings to JSON and broadcasts via WebSocket on port 81."],
    ["3", "Browser connection", "Dashboard connects to ws://lumair.local:81 using mDNS discovery."],
    ["4", "AQI calculation", "EPA breakpoint formula converts PM2.5 to a 0–500 AQI value."],
    ["5", "Context fetch", "OpenWeather & IQAir APIs add weather + nearby station data."],
    ["6", "Prediction & tips", "Rule-based engine generates health advice; ML model forecasts next-hour AQI."],
    ["7", "UI update", "Dashboard re-renders the gauge, sparklines and alerts in real time."],
  ];

  let y = 1.7;
  steps.forEach(([n, head, desc]) => {
    s.addShape(pptx.ShapeType.ellipse, { x: 0.8, y, w: 0.55, h: 0.55, fill: { color: CORAL }, line: { color: CORAL } });
    s.addText(n, { x: 0.8, y, w: 0.55, h: 0.55, fontSize: 16, bold: true, color: WHITE, align: "center", valign: "middle", fontFace: "Calibri" });
    s.addText(head, { x: 1.55, y, w: 3.0, h: 0.35, fontSize: 15, bold: true, color: FOREST, fontFace: "Calibri", valign: "middle" });
    s.addText(desc, { x: 4.6, y, w: 8.0, h: 0.55, fontSize: 13, color: INK, fontFace: "Calibri", valign: "middle" });
    y += 0.72;
  });
}

// =====================================================================
// SLIDE 13 — Features & Results
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Features & Expected Results");

  const feats = [
    ["Animated AQI gauge", "SVG arc with spring animation, colour-coded by EPA category."],
    ["Live metric cards", "PM2.5, PM10, MQ135, temperature, humidity, pressure update every 2 s."],
    ["Rolling sparklines", "4-minute trend window for quick pattern recognition."],
    ["Global comparison", "Side-by-side AQI of 6 major cities via OpenWeather."],
    ["Predictive tips", "Context-aware health advice refreshed on every sample."],
    ["Emergency alert", "UI vignette + hardware LED when PM2.5 ≥ 55 or MQ135 ≥ 1800."],
  ];

  feats.forEach((f, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.8 + col * 6.2, y = 1.75 + row * 1.65;
    s.addShape(pptx.ShapeType.roundRect, { x, y, w: 5.8, h: 1.5, fill: { color: i % 2 === 0 ? SKY : "FDEAE6" }, line: { color: i % 2 === 0 ? TEAL_LT : CORAL }, rectRadius: 0.06 });
    s.addText(f[0], { x: x + 0.2, y: y + 0.15, w: 5.5, h: 0.4, fontSize: 16, bold: true, color: i % 2 === 0 ? TEAL : CORAL, fontFace: "Calibri" });
    s.addText(f[1], { x: x + 0.2, y: y + 0.55, w: 5.5, h: 0.9, fontSize: 13, color: INK, fontFace: "Calibri", valign: "top" });
  });
}

// =====================================================================
// SLIDE 14 — Applications & Future Scope
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Applications & Future Scope");

  // Two columns
  s.addShape(pptx.ShapeType.roundRect, { x: 0.8, y: 1.7, w: 5.8, h: 0.6, fill: { color: TEAL }, line: { color: TEAL }, rectRadius: 0.06 });
  s.addText("Applications", { x: 0.8, y: 1.7, w: 5.8, h: 0.6, fontSize: 18, bold: true, color: WHITE, fontFace: "Calibri", align: "center", valign: "middle" });

  bullet(s, [
    "Homes — bedrooms, kitchens, baby rooms",
    "Schools and college classrooms",
    "Hospitals and clinics for asthma patients",
    "Offices and co-working spaces",
    "Smart city dashboards and public displays",
    "Industry floors for occupational safety",
  ], 1.0, 2.5, 5.5, 3.8, { fontSize: 15 });

  s.addShape(pptx.ShapeType.roundRect, { x: 6.9, y: 1.7, w: 5.8, h: 0.6, fill: { color: CORAL }, line: { color: CORAL }, rectRadius: 0.06 });
  s.addText("Future Scope", { x: 6.9, y: 1.7, w: 5.8, h: 0.6, fontSize: 18, bold: true, color: WHITE, fontFace: "Calibri", align: "center", valign: "middle" });

  bullet(s, [
    "Add LSTM deep-learning model for 6-hour AQI forecast",
    "Integrate live traffic density via Google Maps API",
    "Push notifications on Android when threshold breached",
    "Cloud storage (Firebase) for long-term analytics",
    "Solar-powered outdoor node with LoRa mesh",
    "Voice assistant integration (Alexa / Google Home)",
  ], 7.1, 2.5, 5.5, 3.8, { fontSize: 15 });
}

// =====================================================================
// SLIDE 15 — Conclusion
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "Conclusion");

  s.addText(
    "LumaAir successfully combines low-cost IoT hardware, open weather and traffic APIs, " +
    "and a modern web + Android interface to deliver accurate, real-time Air Quality Index " +
    "monitoring and prediction. The ESP32 broadcasts sensor data wirelessly, requiring no " +
    "cables between the sensor node and the user’s device. By turning raw sensor values " +
    "into clear, predictive advice, LumaAir makes air-quality awareness actionable for " +
    "schools, homes and smart cities.",
    {
      x: 0.8, y: 1.7, w: 11.7, h: 2.0,
      fontSize: 18, color: INK, fontFace: "Calibri", align: "justify", paraSpaceAfter: 6,
    }
  );

  // Three take-away boxes
  const takeaways = [
    ["Affordable", "Total hardware cost under ₹2,730 — much cheaper than industrial monitors."],
    ["Wireless", "WiFi WebSocket means zero cables — works from any room on the same network."],
    ["Accessible", "Single codebase runs on any browser and as a native Android app."],
  ];
  takeaways.forEach((t, i) => {
    const x = 0.8 + i * 4.05;
    const colors = [TEAL_LT, CORAL, TEAL_LT];
    const bgs = [SKY, "FDEAE6", SKY];
    const texts = [TEAL, CORAL, TEAL];
    s.addShape(pptx.ShapeType.roundRect, { x, y: 4.1, w: 3.8, h: 2.4, fill: { color: bgs[i] }, line: { color: colors[i], width: 2 }, rectRadius: 0.08 });
    s.addText(t[0], { x, y: 4.3, w: 3.8, h: 0.6, fontSize: 22, bold: true, color: texts[i], align: "center", fontFace: "Georgia" });
    s.addText(t[1], { x: x + 0.3, y: 5.0, w: 3.2, h: 1.4, fontSize: 13, color: INK, align: "center", fontFace: "Calibri" });
  });
}

// =====================================================================
// SLIDE 16 — References
// =====================================================================
{
  const s = pptx.addSlide({ masterName: "FRESH" });
  sectionTitle(s, "References");

  const refs = [
    "1. U.S. EPA, “Technical Assistance Document for the Reporting of Daily Air Quality – AQI,” 2018.",
    "2. World Health Organization, “Ambient (outdoor) air pollution” fact sheet, 2022.",
    "3. Plantower PMS5003 Laser Particulate Sensor — Datasheet, V2.3.",
    "4. Hanwei Electronics, MQ-135 Gas Sensor — Technical Data.",
    "5. Bosch Sensortec, BMP180 Digital Pressure Sensor — Datasheet Rev 2.5.",
    "6. Espressif Systems, ESP32 Technical Reference Manual, 2023.",
    "7. OpenWeatherMap Air Pollution API — openweathermap.org/api/air-pollution",
    "8. IQAir AirVisual API — iqair.com/air-pollution-data-api",
    "9. Next.js Documentation — nextjs.org/docs",
    "10. Kumar, Zhang, Sharma et al. — literature reviewed on AQI prediction (2020-23).",
  ];

  s.addText(
    refs.map((r) => ({ text: r, options: { color: INK, breakLine: true } })),
    { x: 0.8, y: 1.7, w: 11.7, h: 5.3,
      fontSize: 14, fontFace: "Calibri", paraSpaceAfter: 5 }
  );
}

// =====================================================================
// SLIDE 17 — Thank You
// =====================================================================
{
  const s = pptx.addSlide();
  s.background = { color: WHITE };

  // coloured frames
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 0.6, fill: { color: TEAL }, line: { color: TEAL } });
  s.addShape(pptx.ShapeType.rect, { x: 0, y: 6.9, w: 13.333, h: 0.6, fill: { color: TEAL_LT }, line: { color: TEAL_LT } });

  s.addText("Thank You", {
    x: 0.5, y: 2.3, w: 12.3, h: 1.8,
    fontSize: 96, bold: true, color: TEAL, fontFace: "Georgia",
    align: "center", valign: "middle",
  });

  s.addText("Questions & Feedback Welcome", {
    x: 0.5, y: 4.2, w: 12.3, h: 0.7,
    fontSize: 26, italic: true, color: CORAL, fontFace: "Georgia",
    align: "center",
  });

  s.addText("LumaAir Team  ·  Department of CSE (AI & ML)  ·  BVCOE Kolhapur  ·  2025-26", {
    x: 0.5, y: 5.3, w: 12.3, h: 0.5,
    fontSize: 14, color: MUTED, fontFace: "Calibri",
    align: "center",
  });
}

// ---------- save ----------
pptx
  .writeFile({ fileName: "LumaAir_Presentation.pptx" })
  .then((n) => console.log("WROTE:", n))
  .catch((e) => {
    console.error(e);
    process.exit(1);
  });
