"use client";

import { useQueries } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { Globe2 } from "lucide-react";
import { FEATURED_CITIES } from "@/lib/cities";
import { fetchOpenWeatherAqi } from "@/lib/api/openweather";
import { describe } from "@/lib/aqi";
import { GlassCard } from "./GlassCard";

interface CityCompareGridProps {
  localAqi: number;
}

export default function CityCompareGrid({ localAqi }: CityCompareGridProps) {
  const queries = useQueries({
    queries: FEATURED_CITIES.map((c) => ({
      queryKey: ["ow-aqi", c.name],
      queryFn: () => fetchOpenWeatherAqi(c.lat, c.lon, c.name, c.country),
      staleTime: 10 * 60_000,
      retry: 1,
    })),
  });

  return (
    <GlassCard className="p-6 md:p-8">
      <div className="flex items-center gap-3 mb-6">
        <Globe2 size={18} className="text-accent" />
        <h3 className="font-display text-lg">Global comparison</h3>
        <span className="text-xs text-ink-muted ml-auto">Source: OpenWeather</span>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
        {FEATURED_CITIES.map((c, idx) => {
          const q = queries[idx];
          const data = q.data;
          const info = data ? describe(data.aqi) : null;
          const delta = data ? data.aqi - localAqi : 0;

          return (
            <motion.div
              key={c.name}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: idx * 0.05 }}
              className="relative rounded-2xl border border-white/[0.05] bg-white/[0.02] p-4 hover:border-white/[0.12] transition"
            >
              <div className="flex items-start justify-between">
                <div>
                  <div className="text-sm text-ink">{c.name}</div>
                  <div className="text-[11px] uppercase tracking-widest text-ink-dim">
                    {c.country}
                  </div>
                </div>
                {info && (
                  <span
                    className="text-xs px-2 py-0.5 rounded-full"
                    style={{ background: info.color + "22", color: info.color }}
                  >
                    {info.label}
                  </span>
                )}
              </div>

              <div className="mt-4 flex items-end justify-between">
                <div
                  className="font-display text-3xl font-semibold"
                  style={{ color: info?.color ?? "#8A97A3" }}
                >
                  {q.isLoading ? "…" : info?.value ?? "—"}
                </div>
                {data && (
                  <div className="text-[11px] text-ink-muted">
                    {delta > 0 ? "+" : ""}
                    {Math.round(delta)} vs you
                  </div>
                )}
              </div>
            </motion.div>
          );
        })}
      </div>
    </GlassCard>
  );
}
