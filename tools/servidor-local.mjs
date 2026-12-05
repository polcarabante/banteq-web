// Servidor estático para revisar la web de Banteq en local (no se despliega).
// Uso: npm run dev (o node tools/servidor-local.mjs)  →  http://localhost:4400
//
// No puede llamarse server.* ni estar en la raíz o en src/: Vercel toma esos archivos como el
// servidor de la web (preset «Node») y le manda todas las peticiones (ver vercel.json y README).
import { existsSync } from "node:fs";
import { createServer } from "node:http";
import { readFile, stat } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = fileURLToPath(new URL("../public/", import.meta.url));
const PORT = Number(process.env.PORT) || 4400;

if (!existsSync(join(ROOT, "index.html"))) {
  console.error("No existe public/index.html. Genera la web con: npm run build");
  process.exit(1);
}

const TYPES = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".framercms": "application/octet-stream",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".avif": "image/avif",
  ".svg": "image/svg+xml",
  ".ico": "image/x-icon",
  ".woff2": "font/woff2",
  ".mp4": "video/mp4",
  ".webmanifest": "application/manifest+json",
  ".txt": "text/plain; charset=utf-8",
  ".pdf": "application/pdf",
  ".xml": "application/xml; charset=utf-8",
  ".wasm": "application/wasm",
  ".traineddata": "application/octet-stream",
};

// Las páginas piden los módulos de Framer en una carpeta con sufijo de versión
// (…/sites/<id>-<versión>/…, ver version_assets en tools/build.py): es la misma carpeta. En Vercel
// lo resuelve la regla «rewrites» de vercel.json.
const SIN_VERSION = /^(\/framerusercontent\.com\/sites\/70yiSpZyA9Z5dxDKIiuNjl)-[^/]+\//;

const resolveFile = async (urlPath) => {
  const clean = normalize(decodeURIComponent(urlPath).replace(SIN_VERSION, "$1/")).replace(/^(\.\.[/\\])+/, "");
  const candidates = [join(ROOT, clean), join(ROOT, clean, "index.html"), join(ROOT, `${clean}.html`)];
  for (const file of candidates) {
    if (!file.startsWith(ROOT)) continue;
    try {
      if ((await stat(file)).isFile()) return file;
    } catch {}
  }
  return null;
};

// Redirecciones de vercel.json (/contacto → /#hablemos…), para que en local se comporte igual.
// Mismo código que Vercel: statusCode si lo hay (las de WhatsApp, 302), si no 308 o 307 según «permanent».
const REDIRECTS = Object.fromEntries(
  (JSON.parse(await readFile(fileURLToPath(new URL("../vercel.json", import.meta.url)), "utf8")).redirects || []).map((r) => [
    r.source,
    [r.destination, r.statusCode || (r.permanent === false ? 307 : 308)],
  ]),
);

const handler = async (req, res) => {
  const url = new URL(req.url, "http://localhost");

  const redireccion = REDIRECTS[url.pathname.replace(/\/+$/, "")];
  if (redireccion) {
    res.writeHead(redireccion[1], { Location: redireccion[0] });
    res.end();
    return;
  }

  // En local no hay backend: los formularios responden OK para poder probar el flujo.
  if (url.pathname === "/api/leads" && req.method === "POST") {
    let body = "";
    for await (const chunk of req) body += chunk;
    console.log("[api/leads] (local, no se envía nada)", body);
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    res.end(JSON.stringify({ ok: true, local: true }));
    return;
  }

  // Calculadora de ahorro: el endpoint real. Sin BREVO_API_KEY en el entorno no llama a Brevo y
  // guarda los dos correos como HTML en AHORRO_SIMULAR_DIR (por defecto /tmp/banteq-ahorro).
  if (url.pathname === "/api/ahorro") {
    let raw = "";
    for await (const chunk of req) { raw += chunk; if (raw.length > 20000) { res.writeHead(413); res.end(); return; } }
    req.body = raw;
    if (!process.env.BREVO_API_KEY) process.env.AHORRO_SIMULAR = "1";
    const { default: ahorroHandler } = await import("../api/ahorro.js");
    return ahorroHandler(req, res);
  }

  // Reservas de videollamada: el endpoint real. Sin BREVO_API_KEY no llama a Brevo: guarda las
  // reservas en un JSON y los correos como HTML en RESERVAS_SIMULAR_DIR (por defecto /tmp/banteq-reservas).
  if (url.pathname === "/api/reservas") {
    let raw = "";
    for await (const chunk of req) { raw += chunk; if (raw.length > 20000) { res.writeHead(413); res.end(); return; } }
    req.body = raw;
    if (!process.env.BREVO_API_KEY) process.env.RESERVAS_SIMULAR = "1";
    const { default: reservasHandler } = await import("../api/reservas.js");
    return reservasHandler(req, res);
  }

  if (url.pathname === "/api/diagnosticos") {
    let raw = "";
    for await (const chunk of req) { raw += chunk; if (raw.length > 350000) { res.writeHead(413); res.end(); return; } }
    try { req.body = JSON.parse(raw || "{}"); } catch { res.writeHead(400); res.end(); return; }
    const { default: diagnosticHandler } = await import("../api/diagnosticos.js");
    return diagnosticHandler(req, res);
  }
  const file = await resolveFile(url.pathname);
  if (!file) {
    const notFound = await resolveFile("/404.html");
    res.writeHead(404, { "Content-Type": TYPES[".html"] });
    res.end(notFound ? await readFile(notFound) : "404");
    return;
  }

  const type = TYPES[extname(file).toLowerCase()] || "application/octet-stream";
  const data = await readFile(file);
  const range = req.headers.range;

  // Los vídeos necesitan peticiones por rango para que Safari los reproduzca.
  if (range && type === "video/mp4") {
    const [startRaw, endRaw] = range.replace(/bytes=/, "").split("-");
    const start = Number(startRaw);
    const end = endRaw ? Number(endRaw) : data.length - 1;
    res.writeHead(206, {
      "Content-Type": type,
      "Content-Range": `bytes ${start}-${end}/${data.length}`,
      "Accept-Ranges": "bytes",
      "Content-Length": end - start + 1,
    });
    res.end(data.subarray(start, end + 1));
    return;
  }

  res.writeHead(200, { "Content-Type": type, "Cache-Control": "no-cache" });
  res.end(data);
};

// En macOS "localhost" se resuelve primero a ::1 (IPv6), así que se escucha en las dos
// direcciones de loopback. Solo es accesible desde este ordenador.
const listen = (host) =>
  new Promise((resolve, reject) => {
    const server = createServer(handler);
    server.once("error", reject);
    server.listen(PORT, host, () => resolve(server));
  });

try {
  await listen("127.0.0.1");
} catch (error) {
  if (error.code === "EADDRINUSE") {
    console.error(
      `El puerto ${PORT} ya está en uso. Si ya tienes la web abierta, sigue en http://localhost:${PORT}.\n` +
        `Si es otro programa, arranca en otro puerto: PORT=4401 npm run dev`,
    );
    process.exit(1);
  }
  throw error;
}
await listen("::1").catch(() => {}); // Sin IPv6 basta con 127.0.0.1.
console.log(`Banteq en local → http://localhost:${PORT}`);
