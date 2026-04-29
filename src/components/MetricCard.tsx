"use client";

import { motion } from "framer-motion";
import { type LucideIcon } from "lucide-react";
import { GlassCard } from "./GlassCard";
import { cn } from "@/lib/utils";

interface MetricCardProps {
  icon: LucideIcon;
  label: string;
  value: string;
  unit?: string;
  accent?: string;
  sub?: string;
  delay?: number;
}

export default function MetricCard({
  icon: Icon,
  label,
  value,
  unit,
  accent = "#60A5FA",
  sub,
  delay = 0,
}: MetricCardProps) {
  return (
    <GlassCard
      transition={{ duration: 0.7, delay, ease: [0.22, 1, 0.36, 1] }}
      glow={accent + "33"}
      className="p-6"
    >
      <div className="flex items-start justify-between">
        <div>
          <div className="flex items-center gap-2 text-xs uppercase tracking-widest text-ink-muted">
            <Icon size={14} style={{ color: accent }} />
            <span>{label}</span>
          </div>
          <div className="mt-3 flex items-baseline gap-1.5 font-display">
            <motion.span
              key={value}
              initial={{ opacity: 0, y: 6 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.35 }}
              className="text-4xl font-semibold leading-none"
              style={{ color: accent }}
            >
              {value}
            </motion.span>
            {unit && <span className="text-sm text-ink-muted">{unit}</span>}
          </div>
          {sub && <div className="mt-2 text-xs text-ink-muted">{sub}</div>}
        </div>
        <div
          className={cn("h-10 w-10 rounded-xl flex items-center justify-center")}
          style={{ background: accent + "1a", border: `1px solid ${accent}33` }}
        >
          <Icon size={18} style={{ color: accent }} />
        </div>
      </div>
    </GlassCard>
  );
}
