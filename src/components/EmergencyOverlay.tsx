"use client";

import { AnimatePresence, motion } from "framer-motion";
import { AlertOctagon } from "lucide-react";

interface EmergencyOverlayProps {
  active: boolean;
}

/**
 * Visible-only danger state. When PM2.5 or MQ135 crosses threshold,
 * a pulsing red vignette and banner appear. The hardware red LED is
 * driven in parallel by the Arduino firmware.
 */
export default function EmergencyOverlay({ active }: EmergencyOverlayProps) {
  return (
    <AnimatePresence>
      {active && (
        <>
          <motion.div
            key="vignette"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.6 }}
            className="fixed inset-0 z-30 pointer-events-none"
            style={{
              background:
                "radial-gradient(120% 120% at 50% 0%, transparent 40%, rgba(239,68,68,0.28) 100%)",
            }}
          >
            <motion.div
              className="absolute inset-0"
              animate={{ opacity: [0.4, 0.9, 0.4] }}
              transition={{ duration: 1.6, repeat: Infinity, ease: "easeInOut" }}
              style={{
                boxShadow: "inset 0 0 120px 10px rgba(239,68,68,0.45)",
              }}
            />
          </motion.div>

          <motion.div
            key="banner"
            initial={{ y: -60, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            exit={{ y: -60, opacity: 0 }}
            transition={{ duration: 0.4, ease: [0.22, 1, 0.36, 1] }}
            className="fixed top-4 left-1/2 -translate-x-1/2 z-40 flex items-center gap-3 px-5 py-3 rounded-2xl border border-aqi-severe/50 bg-aqi-severe/15 backdrop-blur-xl text-aqi-severe shadow-danger"
          >
            <motion.span
              animate={{ scale: [1, 1.15, 1] }}
              transition={{ duration: 1.2, repeat: Infinity }}
            >
              <AlertOctagon size={18} />
            </motion.span>
            <div className="text-sm font-medium tracking-wide">
              Air quality alert — threshold breached
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
