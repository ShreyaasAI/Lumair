/** @type {import('next').NextConfig} */
const nextConfig = {
  output: process.env.CAPACITOR_BUILD === "true" ? "export" : undefined,
  images: {
    unoptimized: process.env.CAPACITOR_BUILD === "true",
    remotePatterns: [
      { protocol: "https", hostname: "openweathermap.org" },
      { protocol: "https", hostname: "api.airvisual.com" },
    ],
  },
  experimental: {
    optimizePackageImports: ["lucide-react", "framer-motion"],
  },
  env: {
    APP_NAME: "Lumair",
  },
};

export default nextConfig;
