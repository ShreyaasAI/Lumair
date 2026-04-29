"use client";

import { useMemo, useState } from "react";
import { Activity, Droplets, Gauge as GaugeIcon, Thermometer, Waves, Wind } from "lucide-react";
import { useDevice } from "@/hooks/useDevice";
import { useDemoFeed } from "@/hooks/useDemoFeed";
import { pm25ToAqi, describe } from "@/lib/aqi";
import { generateTips } from "@/lib/tips";
import { isDangerous } from "@/lib/thresholds";
import { fmt } from "@/lib/utils";
import Hero from "@/components/Hero";
import StickyNav from "@/components/StickyNav";
import SectionHeading from "@/components/SectionHeading";
import MetricCard from "@/components/MetricCard";
import HardwareStatus from "@/components/HardwareStatus";
import CityCompareGrid from "@/components/CityCompareGrid";
import HealthTips from "@/components/HealthTips";
import EmergencyOverlay from "@/components/EmergencyOverlay";
import Sparkline from "@/components/Sparkline";
import { GlassCard } from "@/components/GlassCard";

export default function Page() {
  const device = useDevice();
  const [demoOn, setDemoOn] = useState(false);
  const demo = useDemoFeed(demoOn && device.status !== "connected");

  const reading =
    device.status === "connected" ? device.reading : demoOn ? demo.reading : device.reading;
  const history =
    device.status === "connected" ? device.history : demoOn ? demo.history : device.history;

  const aqi = reading ? pm25ToAqi(reading.pm25) : 0;
  const info = describe(aqi);
  const emergency =
    !!reading && (isDangerous(reading.pm25, reading.mq) || reading.alert);
  const tips = useMemo(() => generateTips(reading), [reading]);

  const pm25Series = history.map((h) => h.pm25);
  const mqSeries = history.map((h) => h.mq);
  const tempSeries = history.map((h) => h.temp);

  const isLive = device.status === "connected" || demoOn;

  return (
    <main className="relative">
      <StickyNav />
      <EmergencyOverlay active={emergency} />

      <Hero reading={reading} isLive={isLive} />

      {/* HARDWARE */}
      <section id="hardware" className="px-6 md:px-12 max-w-6xl mx-auto py-24">
        <SectionHeading
          eyebrow="Hardware"
          title="Your sensor rig, streaming live."
          sub="LumaAir's ESP32 node joins your Wi-Fi and pushes telemetry over WebSocket. Open the dashboard from any device on the same network — no cloud, no cables."
        />

        <HardwareStatus
          status={device.status}
          error={device.error}
          host={device.host}
          rssi={device.rssi}
          onConnect={device.connect}
          onDisconnect={device.disconnect}
          onHostChange={device.setHost}
          usingDemo={demoOn}
          onToggleDemo={() => setDemoOn((d) => !d)}
        />

        <div className="mt-6 grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
          <MetricCard
            icon={Wind}
            label="PM2.5"
            value={fmt(reading?.pm25, 0)}
            unit="µg/m³"
            accent={info.color}
            sub={reading ? `${reading.pm25 >= 55 ? "Unhealthy" : "Within range"}` : "—"}
            delay={0}
          />
          <MetricCard
            icon={Waves}
            label="PM10"
            value={fmt(reading?.pm10, 0)}
            unit="µg/m³"
            accent="#22D3EE"
            sub={reading ? `PM1: ${reading.pm1} µg/m³` : "—"}
            delay={0.05}
          />
          <MetricCard
            icon={Activity}
            label="MQ135 / VOC"
            value={fmt(reading?.mq, 0)}
            unit="raw"
            accent="#8B5CF6"
            sub={reading && reading.warming ? "Warming up…" : "Normalized"}
            delay={0.1}
          />
          <MetricCard
            icon={Thermometer}
            label="Temperature"
            value={fmt(reading?.temp, 1)}
            unit="°C"
            accent="#F7C948"
            delay={0.15}
          />
          <MetricCard
            icon={Droplets}
            label="Humidity"
            value={fmt(reading?.hum, 0)}
            unit="% RH"
            accent="#34D399"
            delay={0.2}
          />
          <MetricCard
            icon={GaugeIcon}
            label="Pressure"
            value={fmt(reading?.pres, 1)}
            unit="hPa"
            accent="#60A5FA"
            delay={0.25}
          />
        </div>
      </section>

      {/* TRENDS */}
      <section id="trends" className="px-6 md:px-12 max-w-6xl mx-auto py-24">
        <SectionHeading
          eyebrow="Trends"
          title="Last 4 minutes, at a glance."
          sub="Each point is a 2-second WebSocket frame from the ESP32. LumaAir keeps a rolling 120-sample window in memory so patterns surface immediately."
        />

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <GlassCard className="p-6">
            <div className="text-xs uppercase tracking-widest text-ink-muted">PM2.5 trend</div>
            <div className="mt-3 h-20">
              <Sparkline data={pm25Series} color={info.color} />
            </div>
            <div className="mt-2 text-xs text-ink-muted">µg/m³ rolling</div>
          </GlassCard>
          <GlassCard className="p-6">
            <div className="text-xs uppercase tracking-widest text-ink-muted">MQ135 trend</div>
            <div className="mt-3 h-20">
              <Sparkline data={mqSeries} color="#8B5CF6" />
            </div>
            <div className="mt-2 text-xs text-ink-muted">raw ADC rolling</div>
          </GlassCard>
          <GlassCard className="p-6">
            <div className="text-xs uppercase tracking-widest text-ink-muted">Temperature</div>
            <div className="mt-3 h-20">
              <Sparkline data={tempSeries} color="#F7C948" />
            </div>
            <div className="mt-2 text-xs text-ink-muted">°C rolling</div>
          </GlassCard>
        </div>
      </section>

      {/* GLOBAL */}
      <section id="global" className="px-6 md:px-12 max-w-6xl mx-auto py-24">
        <SectionHeading
          eyebrow="Context"
          title="How your air compares globally."
          sub="We pull real-time AQI for key cities from OpenWeather and normalize to the US EPA scale so you can benchmark your local rig."
        />
        <CityCompareGrid localAqi={aqi} />
      </section>

      {/* HEALTH */}
      <section id="health" className="px-6 md:px-12 max-w-6xl mx-auto py-24">
        <SectionHeading
          eyebrow="Health"
          title="Predictive guidance, not alarm fatigue."
          sub="Tips update with each sample, calibrated to WHO and EPA breakpoints. When PM2.5 or VOC crosses the danger line, Lumair turns the UI red and lights the hardware LED."
        />
        <HealthTips tips={tips} />
      </section>

      {/* FOOTER */}
      <footer className="px-6 md:px-12 max-w-6xl mx-auto pt-12 pb-20">
        <div className="divider-line mb-8" />
        <div className="flex flex-col md:flex-row gap-4 items-start md:items-center justify-between">
          <div>
            <div className="font-display text-lg">LumaAir</div>
            <div className="text-xs text-ink-muted mt-1">
              Built with Next.js 14 · ESP32 WebSocket · Framer Motion · Capacitor
            </div>
          </div>
          <div className="text-xs text-ink-muted">
            {reading?._ts
              ? `Last sample ${new Date(reading._ts).toLocaleTimeString()}`
              : "No samples yet"}
          </div>
        </div>
      </footer>
    </main>
  );
}
