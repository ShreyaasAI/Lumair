import type { CityAqi } from "../types";
import { categorize } from "../aqi";

const BASE = "https://api.airvisual.com/v2";

export async function fetchIQAirCity(
  city: string,
  state: string,
  country: string
): Promise<CityAqi | null> {
  const key = process.env.NEXT_PUBLIC_AIRVISUAL_KEY;
  if (!key) return null;

  const url = `${BASE}/city?city=${encodeURIComponent(city)}&state=${encodeURIComponent(
    state
  )}&country=${encodeURIComponent(country)}&key=${key}`;

  const res = await fetch(url);
  if (!res.ok) return null;
  const data = await res.json();
  if (data?.status !== "success") return null;

  const aqi = data.data?.current?.pollution?.aqius ?? 0;
  const temp = data.data?.current?.weather?.tp;

  return {
    city: data.data?.city ?? city,
    country: data.data?.country ?? country,
    aqi,
    category: categorize(aqi),
    temp,
    source: "iqair",
  };
}

export async function fetchIQAirNearest(): Promise<CityAqi | null> {
  const key = process.env.NEXT_PUBLIC_AIRVISUAL_KEY;
  if (!key) return null;

  const res = await fetch(`${BASE}/nearest_city?key=${key}`);
  if (!res.ok) return null;
  const data = await res.json();
  if (data?.status !== "success") return null;

  const aqi = data.data?.current?.pollution?.aqius ?? 0;
  return {
    city: data.data?.city ?? "Nearest",
    country: data.data?.country ?? "",
    aqi,
    category: categorize(aqi),
    temp: data.data?.current?.weather?.tp,
    source: "iqair",
  };
}
