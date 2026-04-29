"use client";

import { useEffect, useState } from "react";
import type { SensorReading } from "@/lib/types";

/**
 * Soft-demo feed used when no hardware is connected.
 * Produces a gently oscillating PM2.5 / MQ135 signal so the UI
 * remains visually alive during development and static previews.
 */
export function useDemoFeed(enabled: boolean) {
  const [reading, setReading] = useState<SensorReading | null>(null);
  const [history, setHistory] = useState<SensorReading[]>([]);

  useEffect(() => {
    if (!enabled) return;
    let t = 0;
    const id = setInterval(() => {
      t += 1;
      const pm25 = 14 + 10 * Math.sin(t / 7) + Math.random() * 3;
      const mq = 280 + 40 * Math.cos(t / 11) + Math.random() * 10;
      const r: SensorReading = {
        pm1: Math.round(pm25 * 0.7),
        pm25: Math.round(pm25),
        pm10: Math.round(pm25 * 1.6),
        mq: Math.round(mq),
        temp: 22.5 + Math.sin(t / 21) * 1.2,
        hum: 48 + Math.cos(t / 19) * 4,
        pres: 1013.2 + Math.sin(t / 33) * 0.6,
        alert: false,
        warming: false,
        uptime: t * 2,
        _ts: Date.now(),
      };
      setReading(r);
      setHistory((prev) => {
        const next = [...prev, r];
        if (next.length > 120) next.shift();
        return next;
      });
    }, 2000);
    return () => clearInterval(id);
  }, [enabled]);

  return { reading, history };
}
