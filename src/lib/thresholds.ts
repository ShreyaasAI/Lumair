export const THRESHOLDS = {
  pm25Alert: Number(process.env.NEXT_PUBLIC_PM25_ALERT ?? 55),
  pm10Alert: 150,
  mq135Alert: Number(process.env.NEXT_PUBLIC_MQ135_ALERT ?? 400),
  tempComfortHi: 28,
  tempComfortLo: 18,
  humComfortHi: 65,
  humComfortLo: 30,
} as const;

export function isDangerous(pm25: number, mq: number): boolean {
  return pm25 >= THRESHOLDS.pm25Alert || mq >= THRESHOLDS.mq135Alert;
}
