import type { Config } from "tailwindcss";
const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: { extend: {
    colors: {
      canvas: "#090D16", panel: "#111827", panel2: "#151E2E",
      line: "#263247", muted: "#8B98AD", accent: "#8B9AFF",
      mint: "#56D6B0", amber: "#F4BD62"
    },
    boxShadow: { glow: "0 0 40px rgba(139,154,255,.12)" }
  }},
  plugins: []
};
export default config;
