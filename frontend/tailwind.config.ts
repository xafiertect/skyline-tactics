import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        hud: {
          canvas: "#0A0E17",
          panel: "#111827",
          border: "#1F2937",
          crimson: "#FF4655",
          cyan: "#00E5FF",
          emerald: "#10B981",
          amber: "#F59E0B",
        },
      },
    },
  },
  plugins: [],
} satisfies Config;
