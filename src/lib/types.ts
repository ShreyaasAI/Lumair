export interface SensorReading {
  pm1: number;
  pm25: number;
  pm10: number;
  mq: number;
  temp: number;
  hum: number;
  pres: number;
  alert: boolean;
  warming: boolean;
  uptime: number;
  _ts?: number;
}

export type AqiCategory = "good" | "moderate" | "unhealthy" | "severe" | "hazard";

export interface AqiInfo {
  value: number;
  category: AqiCategory;
  label: string;
  color: string;
  advice: string;
}

export interface CityAqi {
  city: string;
  country: string;
  aqi: number;
  category: AqiCategory;
  temp?: number;
  source: "iqair" | "openweather";
}
