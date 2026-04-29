"use client";

import { motion } from "framer-motion";
import { ArrowDown, Radio } from "lucide-react";
import Gauge from "./Gauge";
import type { SensorReading } from "@/lib/types";
import { pm25ToAqi, describe } from "@/lib/aqi";

interface HeroProps {
  reading: SensorReading | null;
  isLive: boolean;
}

export default function Hero({ reading, isLive }: HeroProps) {
  const aqi = reading ? pm25ToAqi(reading.pm25) : 0;
  const info = describe(aqi);

  return (
    <section
      id="overview"
      className="relative min-h-[90vh] flex flex-col items-center justify-center px-6 pt-20 pb-12"
    >
      <BackgroundAurora color={info.color} />

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.9, ease: [0.22, 1, 0.36, 1] }}
        className="flex items-center gap-2 text-xs uppercase tracking-[0.4em] text-ink-muted"
      >
        <Radio size={12} className={isLive ? "text-aqi-good animate-pulse" : ""} />
        <span>{isLive ? "Live telemetry" : "Awaiting sensor"}</span>
      </motion.div>

      <motion.h1
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.9, delay: 0.1, ease: [0.22, 1, 0.36, 1] }}
        className="mt-4 font-display text-5xl md:text-7xl font-semibold tracking-tight text-center"
      >
        The air around you,{" "}
        <span
          className="bg-clip-text text-transparent"
          style={{
            backgroundImage: `linear-gradient(120deg, ${info.color}, #60A5FA)`,
          }}
        >
          illuminated
        </span>
        .
      </motion.h1>

      <motion.p
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.9, delay: 0.18 }}
        className="mt-4 max-w-xl text-center text-ink-muted"
      >
        LumaAir reads a custom PMS5003 · MQ135 · DHT22 · BMP180 rig over Wi-Fi and
        cross-references it against global air quality — in real time.
      </motion.p>

      <motion.div
        initial={{ opacity: 0, scale: 0.92 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 1, delay: 0.25, ease: [0.22, 1, 0.36, 1] }}
        className="mt-10"
      >
        <Gauge aqi={aqi} size={380} />
      </motion.div>

      <motion.p
        key={info.advice}
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.6, delay: 0.4 }}
        className="mt-8 max-w-md text-center text-sm text-ink-muted"
      >
        {info.advice}
      </motion.p>

      <motion.a
        href="#hardware"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.9 }}
        className="mt-12 inline-flex items-center gap-2 text-xs uppercase tracking-widest text-ink-muted hover:text-ink transition"
      >
        Scroll to dashboard
        <motion.span
          animate={{ y: [0, 4, 0] }}
          transition={{ duration: 1.6, repeat: Infinity }}
        >
          <ArrowDown size={14} />
        </motion.span>
      </motion.a>
    </section>
  );
}

function BackgroundAurora({ color }: { color: string }) {
  return (
    <div aria-hidden className="absolute inset-0 -z-10 overflow-hidden">
      <div
        className="absolute top-0 left-1/2 -translate-x-1/2 h-[600px] w-[900px] rounded-full blur-[120px] opacity-40"
        style={{ background: `radial-gradient(closest-side, ${color}55, transparent)` }}
      />
      <div
        className="absolute bottom-0 left-0 h-[300px] w-[400px] rounded-full blur-[100px] opacity-20"
        style={{ background: "radial-gradient(closest-side, #60A5FA55, transparent)" }}
      />
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,transparent_0%,#05070A_80%)]" />
    </div>
  );
}
