"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import { CircleDashed, Cpu, Plug, Wifi, WifiOff } from "lucide-react";
import type { DeviceStatus } from "@/hooks/useDevice";
import { GlassCard } from "./GlassCard";

interface HardwareStatusProps {
  status: DeviceStatus;
  error: string | null;
  host: string;
  rssi: number | null;
  onConnect: () => void;
  onDisconnect: () => void;
  onHostChange: (h: string) => void;
  usingDemo: boolean;
  onToggleDemo: () => void;
}

const LABEL: Record<DeviceStatus, string> = {
  idle: "Ready",
  connecting: "Connecting…",
  connected: "Live",
  disconnected: "Disconnected",
  error: "Cannot reach device",
};

export default function HardwareStatus({
  status,
  error,
  host,
  rssi,
  onConnect,
  onDisconnect,
  onHostChange,
  usingDemo,
  onToggleDemo,
}: HardwareStatusProps) {
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState(host);
  const live = status === "connected";

  return (
    <GlassCard className="p-6">
      <div className="flex items-start gap-4">
        <div
          className="h-11 w-11 rounded-xl flex items-center justify-center shrink-0"
          style={{
            background: live ? "rgba(34,211,154,0.14)" : "rgba(96,165,250,0.12)",
            border: `1px solid ${live ? "#22D39A55" : "#60A5FA33"}`,
          }}
        >
          <Cpu size={20} className={live ? "text-aqi-good" : "text-accent"} />
        </div>

        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 text-xs uppercase tracking-widest text-ink-muted">
            <span>ESP32 · LumaAir</span>
            <span className="text-ink-dim">/</span>
            <span>PMS5003 · MQ135 · DHT22 · BMP180</span>
          </div>

          <div className="mt-2 flex items-center gap-2">
            <StatusDot status={status} />
            <span
              className="font-display text-lg"
              style={{ color: live ? "#22D39A" : "#F2F5F7" }}
            >
              {LABEL[status]}
            </span>
            {live && rssi !== null && (
              <span className="ml-2 inline-flex items-center gap-1 text-[10px] text-ink-muted">
                <Wifi size={11} /> {rssi} dBm
              </span>
            )}
            {usingDemo && (
              <span className="ml-2 text-[10px] uppercase tracking-widest text-ink-muted border border-white/10 px-2 py-0.5 rounded-full">
                demo feed
              </span>
            )}
          </div>

          {/* Device host editor */}
          <div className="mt-3 flex items-center gap-2 text-xs">
            <span className="text-ink-muted">Device:</span>
            {editing ? (
              <>
                <input
                  className="bg-white/5 border border-white/10 rounded-md px-2 py-1 text-ink outline-none focus:border-accent/60 w-44"
                  value={draft}
                  onChange={(e) => setDraft(e.target.value)}
                  placeholder="lumair.local"
                />
                <button
                  className="text-accent hover:underline"
                  onClick={() => {
                    onHostChange(draft.trim() || "lumair.local");
                    setEditing(false);
                  }}
                >
                  save
                </button>
                <button
                  className="text-ink-muted hover:text-ink"
                  onClick={() => {
                    setDraft(host);
                    setEditing(false);
                  }}
                >
                  cancel
                </button>
              </>
            ) : (
              <>
                <code className="bg-white/5 border border-white/10 rounded-md px-2 py-1 text-ink">
                  ws://{host}:81
                </code>
                <button
                  className="text-ink-muted hover:text-ink"
                  onClick={() => {
                    setDraft(host);
                    setEditing(true);
                  }}
                >
                  edit
                </button>
              </>
            )}
          </div>

          {error && <div className="mt-2 text-xs text-aqi-severe">{error}</div>}

          <div className="mt-4 flex flex-wrap gap-2">
            {live ? (
              <Btn onClick={onDisconnect} icon={<WifiOff size={14} />}>
                Disconnect
              </Btn>
            ) : (
              <>
                <Btn onClick={onConnect} primary icon={<Plug size={14} />}>
                  Connect
                </Btn>
                <Btn onClick={onToggleDemo} icon={<CircleDashed size={14} />}>
                  {usingDemo ? "Stop demo" : "Use demo feed"}
                </Btn>
              </>
            )}
          </div>
        </div>
      </div>
    </GlassCard>
  );
}

function Btn({
  children,
  onClick,
  primary,
  icon,
  disabled,
}: {
  children: React.ReactNode;
  onClick: () => void;
  primary?: boolean;
  icon?: React.ReactNode;
  disabled?: boolean;
}) {
  return (
    <motion.button
      whileHover={{ y: -1 }}
      whileTap={{ scale: 0.97 }}
      onClick={onClick}
      disabled={disabled}
      className={
        "inline-flex items-center gap-2 text-xs font-medium px-3.5 py-2 rounded-xl border transition " +
        (primary
          ? "border-accent/40 bg-accent/15 text-accent hover:bg-accent/25"
          : "border-white/10 bg-white/[0.02] text-ink-muted hover:text-ink hover:bg-white/[0.06]") +
        (disabled ? " opacity-40 cursor-not-allowed" : "")
      }
    >
      {icon}
      {children}
    </motion.button>
  );
}

function StatusDot({ status }: { status: DeviceStatus }) {
  const c =
    status === "connected"
      ? "#22D39A"
      : status === "connecting"
      ? "#F7C948"
      : status === "error"
      ? "#EF4444"
      : "#8A97A3";
  return (
    <span className="relative inline-flex h-2.5 w-2.5">
      <span
        className={
          "absolute inline-flex h-full w-full rounded-full opacity-60 " +
          (status === "connected" ? "animate-ping" : "")
        }
        style={{ background: c }}
      />
      <span className="relative inline-flex h-2.5 w-2.5 rounded-full" style={{ background: c }} />
    </span>
  );
}
