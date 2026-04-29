import type { SensorReading } from "./types";
import { THRESHOLDS } from "./thresholds";

export interface HealthTip {
  id: string;
  severity: "info" | "warn" | "danger";
  title: string;
  body: string;
}

export function generateTips(r: SensorReading | null): HealthTip[] {
  if (!r) return [];
  const tips: HealthTip[] = [];

  if (r.pm25 >= THRESHOLDS.pm25Alert) {
    tips.push({
      id: "pm25-high",
      severity: "danger",
      title: "PM2.5 elevated",
      body: "Close windows, run an air purifier on high, and wear an N95 if you must go outside.",
    });
  } else if (r.pm25 >= 12) {
    tips.push({
      id: "pm25-mod",
      severity: "warn",
      title: "Particulate matter moderate",
      body: "Sensitive individuals should reduce prolonged outdoor activity.",
    });
  }

  if (r.mq >= THRESHOLDS.mq135Alert) {
    tips.push({
      id: "mq-high",
      severity: "danger",
      title: "Gas / VOC spike",
      body: "Ventilate the space, check for smoke or solvent leaks, and step outside if symptoms occur.",
    });
  }

  if (r.hum > THRESHOLDS.humComfortHi) {
    tips.push({
      id: "hum-high",
      severity: "warn",
      title: "Humidity high",
      body: "Above 65% RH encourages mold and dust mites — run a dehumidifier.",
    });
  } else if (r.hum > 0 && r.hum < THRESHOLDS.humComfortLo) {
    tips.push({
      id: "hum-low",
      severity: "info",
      title: "Humidity low",
      body: "Below 30% RH can dry airways — a humidifier helps respiratory comfort.",
    });
  }

  if (r.temp > THRESHOLDS.tempComfortHi) {
    tips.push({
      id: "temp-high",
      severity: "info",
      title: "Warm indoor temperature",
      body: "Above 28 °C. Hydrate well and stage activity during cooler hours.",
    });
  } else if (r.temp > -50 && r.temp < THRESHOLDS.tempComfortLo) {
    tips.push({
      id: "temp-low",
      severity: "info",
      title: "Cool indoor temperature",
      body: "Below 18 °C. Layer up — cold air can stress the respiratory system.",
    });
  }

  if (tips.length === 0) {
    tips.push({
      id: "all-good",
      severity: "info",
      title: "Conditions nominal",
      body: "All sensors within healthy comfort ranges. Great time for a deep breath.",
    });
  }

  return tips;
}
