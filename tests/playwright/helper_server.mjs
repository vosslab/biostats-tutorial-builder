// Serve the production `dist/` artifact at its GitHub Pages project prefix.
import { createReadStream, existsSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, resolve, sep } from "node:path";
import { REPO_ROOT } from "./repo_root.mjs";

const PORT = Number(process.env["PW_PORT"] ?? "4173");
const PREFIX = "/biostats-tutorial-builder/";
const DIST = resolve(REPO_ROOT, "dist");
const MIME_TYPES = new Map([
  [".css", "text/css; charset=utf-8"],
  [".html", "text/html; charset=utf-8"],
  [".js", "text/javascript; charset=utf-8"],
  [".json", "application/json; charset=utf-8"],
  [".svg", "image/svg+xml"],
  [".webp", "image/webp"],
  [".png", "image/png"],
  [".jpg", "image/jpeg"],
  [".jpeg", "image/jpeg"],
  [".xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"],
]);

createServer((request, response) => {
  const requestPath = new URL(request.url ?? "/", "http://localhost").pathname;
  if (!requestPath.startsWith(PREFIX)) {
    response.writeHead(404).end("Not found");
    return;
  }
  let relativePath;
  try {
    relativePath = decodeURIComponent(requestPath.slice(PREFIX.length));
  } catch {
    response.writeHead(400).end("Bad request");
    return;
  }
  const filePath = resolve(DIST, relativePath || "index.html");
  if (filePath !== DIST && !filePath.startsWith(`${DIST}${sep}`)) {
    response.writeHead(403).end("Forbidden");
    return;
  }
  const resolvedFile =
    existsSync(filePath) && statSync(filePath).isDirectory()
      ? resolve(filePath, "index.html")
      : filePath;
  if (!existsSync(resolvedFile) || !statSync(resolvedFile).isFile()) {
    response.writeHead(404).end("Not found");
    return;
  }
  response.writeHead(200, {
    "Content-Type": MIME_TYPES.get(extname(resolvedFile)) ?? "application/octet-stream",
  });
  createReadStream(resolvedFile).pipe(response);
}).listen(PORT, "127.0.0.1");
