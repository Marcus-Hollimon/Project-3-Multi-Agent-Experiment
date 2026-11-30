import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// GitHub Pages serves the site under /<repo>/
export default defineConfig({
  base: "/Project-3-Multi-Agent-Experiment/",
  plugins: [react()],
});
