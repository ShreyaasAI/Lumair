export interface CityFixture {
  name: string;
  country: string;
  lat: number;
  lon: number;
  state?: string;
}

export const FEATURED_CITIES: CityFixture[] = [
  { name: "Delhi",     country: "India",          lat: 28.6139, lon: 77.2090, state: "Delhi" },
  { name: "Beijing",   country: "China",          lat: 39.9042, lon: 116.4074, state: "Beijing" },
  { name: "London",    country: "United Kingdom", lat: 51.5074, lon: -0.1278, state: "England" },
  { name: "New York",  country: "USA",            lat: 40.7128, lon: -74.0060, state: "New York" },
  { name: "Tokyo",     country: "Japan",          lat: 35.6762, lon: 139.6503, state: "Tokyo" },
  { name: "Zurich",    country: "Switzerland",    lat: 47.3769, lon: 8.5417,  state: "Zurich" },
];
