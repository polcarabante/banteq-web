// Capturas de la demo de Nara para /software-para-psicologos, con la zona que se explica resaltada.
//
// Entra con las cuentas de prueba de la demo (datos ficticios), va a cada pantalla, atenúa el resto y
// guarda dos versiones en assets-banteq/web/nara/: <nombre>.webp (ordenador, 1000×640) y
// <nombre>-m.webp (móvil, 390×520). Los textos están en tools/servicio_psicologos.py.
// Uso: node tools/capturas_nara.mjs   (después, npm run build)
import { createRequire } from "node:module";
import { mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";

const require = createRequire("/Users/polcarabante/margon-web/package.json");
const puppeteer = require("puppeteer-core");
const DEMO = "https://nara-banteq.vercel.app";
const OUT = fileURLToPath(new URL("../assets-banteq/web/nara/", import.meta.url));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
mkdirSync(OUT, { recursive: true });

// nombre, ruta, selectores que se resaltan juntos (el primer elemento visible de cada uno) y, si hace falta, pasos previos
const PSICOLOGA = [
  { nombre: "agenda", ruta: "agenda", marca: ["@cita"], ancho: 1180 },
  { nombre: "avisos", ruta: "avisos", marca: ["main h2", "main ul"] },
  { nombre: "bonos", ruta: "bonos", marca: ["li.bono:nth-of-type(2)"] },
  { nombre: "cobros", ruta: "ingresos", marca: ["li.pay.vencido"] },
  { nombre: "cuestionario", ruta: "preguntas", marca: [".nq-sec"] },
  { nombre: "ficha", ruta: "@ficha", marca: ["nav.tabs"] },
  { nombre: "notas", ruta: "@notas", marca: [".panel-notas .section-head > div", ".panel-notas .chron li"] },
];
const PACIENTE = [
  { nombre: "historia", ruta: "historia", marca: ["main .page-head .lead, main header p", "main header a.btn, main a.btn"] },
  { nombre: "compartido", ruta: "compartido", marca: ["@retirar"] },
  { nombre: "elegir", ruta: "enlaces/nuevo", marca: ["@respuesta1", "@respuesta2"], pasos: true },
];

async function sesion(inicio, cuenta, tomas, movil) {
  // Un navegador por sesión: las pestañas de fondo de un mismo Chrome no llegan a pintar la aplicación
  const browser = await puppeteer.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless: "new" });
  const page = await browser.newPage();
  const tamano = (ancho = 1000) => page.setViewport(movil
    ? { width: 390, height: 520, deviceScaleFactor: 2, isMobile: true, hasTouch: true }
    : { width: ancho, height: Math.round(ancho * 0.64), deviceScaleFactor: 1.8 });
  const clic = (texto) => page.evaluate((t) => {
    const e = [...document.querySelectorAll("button, a")].find((x) => x.innerText.trim().startsWith(t));
    if (!e) throw new Error(`no se encuentra «${t}»`);
    e.click();
  }, texto);
  await tamano();
  await page.goto(DEMO + inicio, { waitUntil: "networkidle2" });
  const guia = "dialog[open] [data-close]";
  for (let k = 0; k < 6 && !(await page.$(guia)); k++) { // el botón puede estar pintado antes de responder
    await clic(cuenta).catch(() => {});
    await page.waitForSelector(guia, { timeout: 3000 }).catch(() => {});
  }
  await page.evaluate(() => document.querySelector("dialog[open] [data-close]").click()); // guía de bienvenida
  await wait(700);
  await page.addStyleTag({ content: "*{animation:none!important;transition:none!important}.capt-fuera{display:none!important}" });
  for (const toma of tomas) {
    await tamano(toma.ancho);
    if (toma.ruta.startsWith("@")) {
      await page.evaluate(() => { location.hash = "#/pacientes"; });
      await page.waitForFunction(() => [...document.querySelectorAll("main a")].some((a) => a.innerText.includes("Lucía Campos")));
      await page.evaluate((r) => {
        const a = [...document.querySelectorAll("main a")].find((x) => x.innerText.includes("Lucía Campos"));
        location.hash = a.getAttribute("href").replace(/resumen$/, r === "@notas" ? "notas" : "resumen");
      }, toma.ruta);
    } else await page.evaluate((r) => { location.hash = `#/${r}`; }, toma.ruta);
    await wait(500);
    if (toma.pasos) { // crear un enlace: nombre y paso 2, «Qué compartes»
      await page.waitForSelector("main input");
      await page.type("main input", "Mi nueva psicóloga");
      await clic("Elegir respuestas");
      await page.waitForSelector("main input[type=checkbox]");
      await page.evaluate(() => document.querySelector("main input[type=checkbox]").click()); // comparte la primera y se guarda la segunda
      await wait(300);
    }
    const marcar = () => page.evaluate((marca) => {
      document.querySelectorAll(".capt-marca").forEach((e) => e.remove());
      // Fuera lo que tapa la pantalla: avisos emergentes, franja de demo y barra inferior del móvil
      for (const e of document.querySelectorAll("body *")) {
        const s = getComputedStyle(e), r = e.getBoundingClientRect();
        if (/^(Puedes volver a verla|Demo ·|Demostración con datos)/.test(e.innerText?.trim() ?? "") && e.innerText.length < 160) e.classList.add("capt-fuera");
        if (s.position === "fixed" && r.width > innerWidth * 0.9 && r.top > innerHeight / 2) e.classList.add("capt-fuera");
      }
      const visible = (e) => e && e.getBoundingClientRect().height > 4 && e.getBoundingClientRect().width > 4;
      const texto = (re, sel) => [...document.querySelectorAll(sel)].find((e) => re.test(e.innerText.trim()) && visible(e));
      const subir = (e, re) => { while (e && !re.test(e.innerText)) e = e.parentElement; return e; };
      const casilla = (n) => document.querySelectorAll("main input[type=checkbox]")[n]?.closest("li, label, .choice, div");
      const buscar = (m) => m === "@retirar" ? subir(texto(/^Retirar acceso/, "main button"), /Puede leerlo/)
        : m === "@respuesta1" ? casilla(0) : m === "@respuesta2" ? casilla(1)
        : m === "@cita" ? [...document.querySelectorAll(".day-col.is-today")].find(visible) ?? texto(/^Carmen Vidal/, "main strong, main a, main span, main button, main h3")?.closest("li, button, article")
        : [...document.querySelectorAll(m)].find(visible);
      const els = marca.map(buscar).filter(visible);
      if (els.length < marca.length) return null;
      const caja = () => els.map((e) => e.getBoundingClientRect()).reduce((a, r) => ({ l: Math.min(a.l, r.left), t: Math.min(a.t, r.top), r: Math.max(a.r, r.right), b: Math.max(a.b, r.bottom) }), { l: 1e9, t: 1e9, r: -1e9, b: -1e9 });
      let c = caja();
      const alto = c.b - c.t;
      window.scrollBy({ top: alto > innerHeight * 0.8 ? c.t - innerHeight * 0.25 : (c.t + c.b) / 2 - innerHeight * 0.52, behavior: "instant" });
      c = caja();
      const p = 8, d = document.createElement("div");
      const l = Math.max(5, c.l - p), t = Math.max(5, c.t - p), r = Math.min(innerWidth - 5, c.r + p), b = Math.min(innerHeight - 5, c.b + p);
      d.className = "capt-marca";
      d.style.cssText = `position:fixed;z-index:99999;left:${l}px;top:${t}px;width:${r - l}px;height:${b - t}px;box-sizing:border-box;border:3px solid #f0a92e;border-radius:12px;box-shadow:0 0 0 4000px rgba(15,32,23,.5);pointer-events:none`;
      document.body.append(d);
      return `${els.length} zona(s) ${Math.round(r - l)}×${Math.round(b - t)}`;
    }, toma.marca);
    // Se repite hasta que la pantalla está pintada, y una vez más por si algo se ha recolocado
    let ok = null;
    for (let k = 0; k < 25 && !ok; k++) if (!(ok = await marcar())) await wait(300);
    if (ok) { await wait(500); ok = await marcar(); }
    if (!ok) { console.log(`✗ ${toma.nombre}${movil ? "-m" : ""}: no se encuentra la zona`); process.exitCode = 1; continue; }
    await wait(150);
    await page.screenshot({ path: `${OUT}${toma.nombre}${movil ? "-m" : ""}.webp`, type: "webp", quality: 80 });
    console.log(`${toma.nombre}${movil ? "-m" : ""}: ${ok}`);
  }
  await browser.close();
}
const r = await Promise.allSettled([false, true].flatMap((movil) => [
  sesion("/", "Entrar como Ana", PSICOLOGA, movil), sesion("/portal", "Entrar como Luc", PACIENTE, movil)]));
r.forEach((x) => x.reason && (console.error(x.reason.message), process.exitCode = 1));
process.exit(process.exitCode ?? 0);
