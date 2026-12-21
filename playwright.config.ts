/// <reference types="node" />
import { defineConfig } from "@playwright/test";

const PORT = process.env["PW_PORT"] ?? "4173";
const BASE_PATH = "/biostats-tutorial-builder/";

export default defineConfig({
  testDir: "tests/playwright",
  testIgnore: ["**/_temp*", "**/dist_*/**"],
  timeout: 30_000,
  fullyParallel: true,
  reporter: "list",
  use: {
    baseURL: `http://127.0.0.1:${PORT}${BASE_PATH}`,
    headless: true,
    launchOptions: process.env["PW_CHROMIUM_PATH"]
      ? { executablePath: process.env["PW_CHROMIUM_PATH"] }
      : {},
  },
  webServer: {
    command: `PW_PORT=${PORT} node tests/playwright/helper_server.mjs`,
    url: `http://127.0.0.1:${PORT}${BASE_PATH}`,
    reuseExistingServer: false,
    timeout: 30_000,
  },
});
