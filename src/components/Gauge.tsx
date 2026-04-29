"use client";

import { motion, useSpring, useTransform } from "framer-motion";
import { useEffect } from "react";
import { describe } from "@/lib/aqi";
import { clamp } from "@/lib/utils";

interface GaugeProps {
  aqi: number;
  size?: number;
  label?: string;
}

/**
 * Arc gauge with animated needle and pulsing glow.
 * Uses SVG for crisp scaling + Framer Motion springs for kinetic feel.
 */
export default function Gauge({ aqi, size = 340, label }: GaugeProps) {
  const info = describe(aqi);
  const clamped = clamp(aqi, 0, 400);
  const progress = clamped / 400;

  const spring = useSpring(0, { stiffness: 60, damping: 18 });
  useEffect(() => {
    spring.set(progress);
  }, [progress, spring]);

  const displayAqi = useTransform(spring, (v) => Math.round(v * 400).toString());
  const rotate = useTransform(spring, (v) => -110 + v * 220);

  const radius = size / 2 - 20;
  const cx = size / 2;
  const cy = size / 2;
  const arcLen = Math.PI * radius * (220 / 180);

  return (
    <div className="relative flex flex-col items-center" style={{ width: size }}>
      <div
        className="absolute inset-0 rounded-full blur-3xl opacity-40"
        style={{ background: `radial-gradient(circle, ${info.color}55, transparent 70%)` }}
      />
      <svg width={size} height={size * 0.78} viewBox={`0 0 ${size} ${size * 0.78}`} className="relative">
        <defs>
          <linearGradient id="arc-grad" x1="0" x2="1" y1="0" y2="0">
            <stop offset="0%" stopColor="#22D39A" />
            <stop offset="25%" stopColor="#F7C948" />
            <stop offset="50%" stopColor="#F97316" />
            <stop offset="75%" stopColor="#EF4444" />
            <stop offset="100%" stopColor="#8B5CF6" />
          </linearGradient>
          <filter id="soft-glow">
            <feGaussianBlur stdDeviation="4" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        {/* track */}
        <path
          d={describeArc(cx, cy, radius, -110, 110)}
          fill="none"
          stroke="rgba(255,255,255,0.06)"
          strokeWidth={18}
          strokeLinecap="round"
        />

        {/* progress arc */}
        <motion.path
          d={describeArc(cx, cy, radius, -110, 110)}
          fill="none"
          stroke="url(#arc-grad)"
          strokeWidth={18}
          strokeLinecap="round"
          strokeDasharray={arcLen}
          style={{
            strokeDashoffset: useTransform(spring, (v) => arcLen * (1 - v)),
            filter: "url(#soft-glow)",
          }}
        />

        {/* ticks */}
        {Array.from({ length: 21 }).map((_, i) => {
          const angle = -110 + (i * 220) / 20;
          const inner = polar(cx, cy, radius - 26, angle);
          const outer = polar(cx, cy, radius - 14, angle);
          return (
            <line
              key={i}
              x1={inner.x}
              y1={inner.y}
              x2={outer.x}
              y2={outer.y}
              stroke={i % 5 === 0 ? "rgba(255,255,255,0.4)" : "rgba(255,255,255,0.12)"}
              strokeWidth={i % 5 === 0 ? 2 : 1}
            />
          );
        })}

        {/* needle */}
        <motion.g style={{ rotate, transformOrigin: `${cx}px ${cy}px` }}>
          <line
            x1={cx}
            y1={cy}
            x2={cx}
            y2={cy - radius + 34}
            stroke={info.color}
            strokeWidth={3}
            strokeLinecap="round"
            filter="url(#soft-glow)"
          />
          <circle cx={cx} cy={cy} r={6} fill={info.color} />
        </motion.g>
      </svg>

      <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
        <span className="text-xs uppercase tracking-[0.3em] text-ink-muted">
          {label ?? "Local AQI"}
        </span>
        <motion.span
          className="text-6xl font-display font-semibold leading-none mt-1"
          style={{ color: info.color, textShadow: `0 0 24px ${info.color}66` }}
        >
          <motion.span>{displayAqi}</motion.span>
        </motion.span>
        <span className="mt-2 text-sm font-medium" style={{ color: info.color }}>
          {info.label}
        </span>
      </div>
    </div>
  );
}

function polar(cx: number, cy: number, r: number, angleDeg: number) {
  const a = ((angleDeg - 90) * Math.PI) / 180;
  return { x: cx + r * Math.cos(a), y: cy + r * Math.sin(a) };
}

function describeArc(cx: number, cy: number, r: number, startAngle: number, endAngle: number) {
  const start = polar(cx, cy, r, endAngle);
  const end = polar(cx, cy, r, startAngle);
  const largeArc = endAngle - startAngle <= 180 ? "0" : "1";
  return `M ${start.x} ${start.y} A ${r} ${r} 0 ${largeArc} 0 ${end.x} ${end.y}`;
}
