"use client";

import { motion, useScroll, useTransform } from "framer-motion";
import { Activity, Cpu, Globe2, HeartPulse, LayoutDashboard } from "lucide-react";
import { useEffect, useState } from "react";

interface NavItem {
  id: string;
  label: string;
  icon: React.ComponentType<{ size?: number; className?: string }>;
}

const ITEMS: NavItem[] = [
  { id: "overview",  label: "Overview",  icon: LayoutDashboard },
  { id: "hardware",  label: "Hardware",  icon: Cpu },
  { id: "trends",    label: "Trends",    icon: Activity },
  { id: "global",    label: "Global",    icon: Globe2 },
  { id: "health",    label: "Health",    icon: HeartPulse },
];

export default function StickyNav() {
  const { scrollYProgress } = useScroll();
  const opacity = useTransform(scrollYProgress, [0, 0.03, 1], [0, 1, 1]);
  const [active, setActive] = useState("overview");

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) setActive(e.target.id);
        });
      },
      { rootMargin: "-45% 0px -50% 0px", threshold: 0 }
    );
    ITEMS.forEach((i) => {
      const el = document.getElementById(i.id);
      if (el) observer.observe(el);
    });
    return () => observer.disconnect();
  }, []);

  return (
    <motion.aside
      style={{ opacity }}
      className="hidden lg:flex fixed left-8 top-1/2 -translate-y-1/2 z-40 flex-col gap-1 p-2 rounded-2xl border border-white/[0.06] bg-black/40 backdrop-blur-xl shadow-glass"
    >
      {ITEMS.map((item) => {
        const Icon = item.icon;
        const isActive = active === item.id;
        return (
          <a
            key={item.id}
            href={`#${item.id}`}
            className="group relative flex items-center gap-3 px-3 py-2 rounded-xl transition"
            style={{
              background: isActive ? "rgba(96,165,250,0.15)" : "transparent",
              color: isActive ? "#60A5FA" : "#8A97A3",
            }}
          >
            <Icon size={16} />
            <span className="text-xs tracking-wide">{item.label}</span>
            {isActive && (
              <motion.span
                layoutId="nav-dot"
                className="absolute -left-1 top-1/2 -translate-y-1/2 h-4 w-0.5 bg-accent rounded-full"
              />
            )}
          </a>
        );
      })}
    </motion.aside>
  );
}
