"use client";

import { AnimatePresence, motion } from "framer-motion";
import { AlertTriangle, HeartPulse, Info, ShieldCheck } from "lucide-react";
import type { HealthTip } from "@/lib/tips";
import { GlassCard } from "./GlassCard";

const ICON = {
  info: Info,
  warn: AlertTriangle,
  danger: HeartPulse,
} as const;

const COLORS: Record<HealthTip["severity"], string> = {
  info: "#60A5FA",
  warn: "#F7C948",
  danger: "#EF4444",
};

interface HealthTipsProps {
  tips: HealthTip[];
}

export default function HealthTips({ tips }: HealthTipsProps) {
  return (
    <GlassCard className="p-6 md:p-8">
      <div className="flex items-center gap-3 mb-5">
        <ShieldCheck size={18} className="text-accent-mint" />
        <h3 className="font-display text-lg">Predictive health tips</h3>
      </div>

      <div className="space-y-3">
        <AnimatePresence initial={false}>
          {tips.map((t) => {
            const Icon = ICON[t.severity];
            const color = COLORS[t.severity];
            return (
              <motion.div
                key={t.id}
                layout
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -8 }}
                transition={{ duration: 0.45, ease: [0.22, 1, 0.36, 1] }}
                className="flex items-start gap-3 rounded-2xl border p-4"
                style={{ borderColor: color + "33", background: color + "0d" }}
              >
                <div
                  className="h-8 w-8 rounded-lg flex items-center justify-center shrink-0"
                  style={{ background: color + "1f" }}
                >
                  <Icon size={16} style={{ color }} />
                </div>
                <div>
                  <div className="text-sm font-medium" style={{ color }}>
                    {t.title}
                  </div>
                  <div className="mt-0.5 text-sm text-ink-muted">{t.body}</div>
                </div>
              </motion.div>
            );
          })}
        </AnimatePresence>
      </div>
    </GlassCard>
  );
}
