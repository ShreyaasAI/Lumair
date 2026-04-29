import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{ts,tsx,js,jsx,mdx}"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        bg: {
          DEFAULT: "#05070A",
          soft: "#0B0F14",
          card: "rgba(255,255,255,0.03)",
        },
        ink: {
          DEFAULT: "#F2F5F7",
          muted: "#8A97A3",
          dim: "#4F5A66",
        },
        aqi: {
          good: "#22D39A",
          moderate: "#F7C948",
          unhealthy: "#F97316",
          severe: "#EF4444",
          hazard: "#8B5CF6",
        },
        accent: {
          DEFAULT: "#60A5FA",
          cyan: "#22D3EE",
          mint: "#34D399",
        },
      },
      fontFamily: {
        sans: ["'Inter'", "system-ui", "sans-serif"],
        display: ["'Space Grotesk'", "system-ui", "sans-serif"],
        mono: ["'JetBrains Mono'", "monospace"],
      },
      boxShadow: {
        glass: "0 8px 32px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.06)",
        glow: "0 0 40px rgba(96,165,250,0.25)",
        danger: "0 0 60px rgba(239,68,68,0.35)",
      },
      backdropBlur: {
        xs: "2px",
      },
      animation: {
        "pulse-slow": "pulse 3s cubic-bezier(0.4,0,0.6,1) infinite",
        "spin-slow": "spin 8s linear infinite",
        "float": "float 6s ease-in-out infinite",
        "shimmer": "shimmer 2.5s linear infinite",
      },
      keyframes: {
        float: {
          "0%,100%": { transform: "translateY(0)" },
          "50%": { transform: "translateY(-8px)" },
        },
        shimmer: {
          "0%": { backgroundPosition: "-200% 0" },
          "100%": { backgroundPosition: "200% 0" },
        },
      },
    },
  },
  plugins: [],
};

export default config;
