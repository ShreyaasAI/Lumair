import type { CityAqi } from "../types";
import { categorize } from "../aqi";

const BASE = "https://api.openweathermap.org";

// OpenWeather maps their own 1–5 scale. Rough mapping to US AQI midpoints.
const OW_TO_AQI: Record<number, number> = { 1: 25, 2: 75, 3: 125, 4: 175, 5: 275 };

export async function fetchOpenWeatherAqi(
  lat: number,
  lon: number,
  city: string,
  country: string
): Promise<CityAqi | null> {
  const key = process.env.NEXT_PUBLIC_OPENWEATHER_KEY;
  if (!key) return null;

  const [airRes, weatherRes] = await Promise.all([
    fetch(`${BASE}/data/2.5/air_pollution?lat=${lat}&lon=${lon}&appid=${key}`),
    fetch(`${BASE}/data/2.5/weather?lat=${lat}&lon=${lon}&units=metric&appid=${key}`),
  ]);

  if (!airRes.ok) return null;
  const air = await airRes.json();
  const weather = weatherRes.ok ? await weatherRes.json() : null;

  const owAqi = air?.list?.[0]?.main?.aqi ?? 1;
  const aqi = OW_TO_AQI[owAqi] ?? 50;

  return {
    city,
    country,
    aqi,
    category: categorize(aqi),
    temp: weather?.main?.temp,
    source: "openweather",
  };
}
