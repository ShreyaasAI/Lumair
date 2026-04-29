import type { AqiCategory, AqiInfo } from "./types";

/**
 * US EPA PM2.5 breakpoints (24-hour; we use instantaneous as a proxy).
 * Source: https://www.airnow.gov/aqi/aqi-basics/
 */
const PM25_BREAKPOINTS: Array<{ cLo: number; cHi: number; iLo: number; iHi: number }> = [
  { cLo: 0.0,   cHi: 12.0,  iLo: 0,   iHi: 50  },
  { cLo: 12.1,  cHi: 35.4,  iLo: 51,  iHi: 100 },
  { cLo: 35.5,  cHi: 55.4,  iLo: 101, iHi: 150 },
  { cLo: 55.5,  cHi: 150.4, iLo: 151, iHi: 200 },
  { cLo: 150.5, cHi: 250.4, iLo: 201, iHi: 300 },
  { cLo: 250.5, cHi: 500.4, iLo: 301, iHi: 500 },
];

export function pm25ToAqi(pm25: number): number {
  const c = Math.max(0, pm25);
  for (const bp of PM25_BREAKPOINTS) {
    if (c >= bp.cLo && c <= bp.cHi) {
      return Math.round(((bp.iHi - bp.iLo) / (bp.cHi - bp.cLo)) * (c - bp.cLo) + bp.iLo);
    }
  }
  return 500;
}

export function categorize(aqi: number): AqiCategory {
  if (aqi <= 50) return "good";
  if (aqi <= 100) return "moderate";
  if (aqi <= 150) return "unhealthy";
  if (aqi <= 300) return "severe";
  return "hazard";
}

const LABELS: Record<AqiCategory, string> = {
  good: "Good",
  moderate: "Moderate",
  unhealthy: "Unhealthy",
  severe: "Very Unhealthy",
  hazard: "Hazardous",
};

const COLORS: Record<AqiCategory, string> = {
  good: "#22D39A",
  moderate: "#F7C948",
  unhealthy: "#F97316",
  severe: "#EF4444",
  hazard: "#8B5CF6",
};

const ADVICE: Record<AqiCategory, string> = {
  good: "Air is clean. Open the windows and enjoy the outdoors.",
  moderate: "Acceptable, but unusually sensitive people should cut back on extended outdoor effort.",
  unhealthy: "Sensitive groups should limit prolonged exertion outdoors.",
  severe: "Everyone may feel health effects — limit outdoor activity and consider an N95.",
  hazard: "Health warning: emergency conditions. Stay indoors and run an air purifier.",
};

export function describe(aqi: number): AqiInfo {
  const category = categorize(aqi);
  return {
    value: Math.round(aqi),
    category,
    label: LABELS[category],
    color: COLORS[category],
    advice: ADVICE[category],
  };
}
