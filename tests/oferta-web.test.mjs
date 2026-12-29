import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import test from "node:test";

// Fórmula Banteq en la web generada (public/), en los tres idiomas. Las instantáneas de #bq-pre
// (HTML inicial de las subpáginas) no se miran: las regenera `npm run prerender` y hasta entonces
// conservan el texto anterior. En su lugar se lee el módulo que pinta cada página.
const raiz = new URL("../public/", import.meta.url);
const leer = (ruta) => readFileSync(new URL(ruta, raiz), "utf8");
const sitio = "framerusercontent.com/sites/70yiSpZyA9Z5dxDKIiuNjl/";
// Quita la instantánea: va desde <div id="bq-pre"> hasta el contenedor de React (#main).
const sinPre = (html) => {
  const i = html.indexOf('<div id="bq-pre">');
  if (i < 0) return html;
  const j = html.indexOf('<div id="main"', i);
  assert.ok(j > i, "no se encuentra #main detrás de #bq-pre");
  return html.slice(0, i) + html.slice(j);
};
const espacios = (t) => t.replace(/\u00a0|&nbsp;/g, " ");
const page = (ruta) => espacios(sinPre(leer(`${ruta}index.html`)));
const faq = (html) => [...html.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/gs)]
  .flatMap((m) => { const d = JSON.parse(m[1]); return d["@graph"] ?? [d]; })
  .filter((n) => n["@type"] === "FAQPage").flatMap((n) => n.mainEntity)
  .map((q) => [q.name, espacios(q.acceptedAnswer.text)]);

const home = page("");
const servicio = espacios(leer(`${sitio}bq-servicio-desarrollo-web.mjs`));
const IDIOMAS = [
  { web: "desarrollo-web", mant: "mantenimiento-web", coste: /Cuánto cuesta una web/, gratis: /primera web gratis/, e: (n) => `${n} €` },
  { web: "ca/desenvolupament-web", mant: "ca/manteniment-web", coste: /Quant costa un web/, gratis: /primer web de franc/, e: (n) => `${n} €` },
  { web: "en/web-development", mant: "en/web-maintenance", coste: /How much does a website cost/, gratis: /first website for free/, e: (n) => `€${n}` },
];

test("La home explica la Fórmula bajo «Desarrollo web», igual en el HTML y en el módulo", () => {
  const precios = "Desarrollo de tu web informativa: 350 € sin recomendaciones, 175 € con una y 0 € con dos.";
  const condiciones = "El mantenimiento se paga aparte: cuota mínima de 35 €/mes con 12 meses de permanencia. Precios sin IVA.";
  const bloque = home.slice(home.indexOf('class="bq-formula-resumen"')).slice(0, 900);
  const modulo = readdirSync(new URL(sitio, raiz)).filter((f) => f.endsWith(".mjs"))
    .map((f) => espacios(leer(sitio + f))).find((t) => t.includes("`bq-formula-resumen`"));
  assert.ok(modulo, "falta el bloque en el módulo de la home");
  for (const t of [bloque, modulo]) for (const s of [precios, condiciones]) assert.ok(t.includes(s), s);
  assert.match(bloque, /href="\/aviso-legal">Condiciones completas</);
  const ca = espacios(leer("banteq/i18n-ca.js")), en = espacios(leer("banteq/i18n-en.js"));
  assert.ok(ca.includes("350 € sense recomanacions, 175 € amb una i 0 € amb dues."));
  assert.ok(en.includes("€350 with no referrals, €175 with one and €0 with two."));
});

test("El visitante puede encargar su primera web o renovar la actual", () => {
  assert.match(servicio, /\/desarrollo-web\/cuestionario`,[^{}]*children:`Quiero mi primera web`/);
  assert.match(servicio, /#hablemos`,[^{}]*children:`Pedir presupuesto`/);
  assert.match(home, /id="hablemos"/);
  assert.match(page("banteq/brief/"), /El desarrollo cuesta 350 €\. Descontamos 175 €/);
});

test("La comparativa suma doce cuotas mínimas: 770, 595 y 420 €", () => {
  const celdas = [...servicio.matchAll(/children:`(\d+(?: €)?)`/g)].map((m) => m[1]).join("|");
  for (const [n, total] of [[0, 770], [1, 595], [2, 420]]) {
    const desarrollo = 350 - 175 * n;
    assert.equal(desarrollo + 12 * 35, total);
    assert.ok(celdas.includes(`${n}|${desarrollo} €|${total} €`), `fila de ${n} recomendaciones: ${celdas}`);
  }
  assert.match(servicio, /sin IVA, antes de otras bonificaciones/);
  const guia = page("guias/como-pedir-presupuesto-web-a-medida/");
  assert.match(guia, /350 €[^<]*175 €[^<]*0 €[^<]*770 €, 595 € o 420 €/);
});

test("Las preguntas frecuentes (JSON-LD) dan los tres precios y el mantenimiento en cada idioma", () => {
  for (const { web, mant, coste, gratis, e } of IDIOMAS) {
    for (const [ruta, pregunta] of [[web, coste], [mant, gratis]]) {
      const r = faq(page(`${ruta}/`)).find(([q]) => pregunta.test(q));
      assert.ok(r, `${ruta}: falta la pregunta ${pregunta}`);
      for (const s of [e(350), e(175), e(0), e(35)]) assert.ok(r[1].includes(s), `${ruta}: falta ${s}`);
      assert.match(r[1], /12/);
    }
  }
});

test("El aviso legal tiene los precios y la fecha nuevos en los tres idiomas", () => {
  const es = readdirSync(new URL(sitio, raiz)).filter((f) => f.endsWith(".mjs")).map((f) => espacios(leer(sitio + f)))
    .find((t) => t.includes("5. Condiciones de la Fórmula Banteq"));
  for (const [t, textos] of [
    [es, ["Última actualización: 29 de diciembre de 2026", "es de 350 € más IVA. Descontamos 175 €", "el desarrollo cuesta 350 € más IVA", "cuesta 175 € más IVA"]],
    [espacios(leer("banteq/i18n-ca.js")), ["Darrera actualització: 29 de desembre de 2026", "és de 350 € més IVA. Descomptem 175 €", "costa 175 € més IVA"]],
    [espacios(leer("banteq/i18n-en.js")), ["Last updated: 29 December 2026", "fee is €350 plus VAT. We deduct €175", "it costs €175 plus VAT"]],
  ]) for (const s of textos) assert.ok(t.includes(s), s);
});

test("No queda ningún importe antiguo del desarrollo", () => {
  // Las cuotas mensuales de ejemplo (100 €/mes, €200/month) son legítimas; también estos dos casos.
  const viejo = /(?<![\d.,])(?:200|100|620|520) €(?!\/m)|€(?:200|100|620|520)(?![\d,./])/g;
  const legitimos = /^(?:diagnostico\.html|automatizaciones\/seguimiento\/ahorro\/ahorro-calculo\.mjs)$/;
  const restos = [];
  for (const f of readdirSync(raiz, { recursive: true })) {
    if (!/\.(?:html|m?js|txt|xml|json|md)$/.test(f) || legitimos.test(f)) continue;
    const t = espacios(f.endsWith(".html") ? sinPre(leer(f)) : leer(f));
    for (const m of t.matchAll(viejo)) restos.push(`${f}: ${t.slice(Math.max(0, m.index - 60), m.index + 20)}`);
  }
  assert.deepEqual(restos, []);
});

test("Desarrollo web se presenta como servicio a medida y deja la oferta para después de los proyectos", () => {
  for (const [ruta, titulo, proyectos, oferta] of [
    ["desarrollo-web", "Desarrollo web a medida para empresas", "Proyectos reales", "Fórmula Banteq: cuánto cuesta"],
    ["ca/desenvolupament-web", "Desenvolupament web a mida per a empreses", "Projectes reals", "Fórmula Banteq: quant costa"],
    ["en/web-development", "Custom web development for businesses", "Real projects", "Banteq Formula: how much"],
  ]) {
    const h = espacios(leer(`${ruta}/index.html`)); // con la instantánea: es lo que se lee sin JavaScript
    const cabeza = h.slice(0, h.indexOf("</head>")).replace(/<(script|style)\b[\s\S]*?<\/\1>/g, "");
    assert.ok(cabeza.includes(`<title>${titulo} | Banteq</title>`), ruta);
    for (const m of ['property="og:title"', 'name="twitter:title"']) assert.ok(cabeza.includes(`<meta ${m} content="${titulo} | Banteq">`), `${ruta} ${m}`);
    const cuerpo = h.slice(h.indexOf('id="bq-pre"'));
    const h1 = cuerpo.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/)[1].replace(/<[^>]+>/g, "").trim();
    assert.equal(h1, titulo);
    const p = cuerpo.indexOf(proyectos), o = cuerpo.indexOf(oferta);
    assert.ok(p > 0 && o > p, `${ruta}: la oferta va después de los proyectos`);
    const antes = cuerpo.slice(cuerpo.indexOf("<h1"), o).replace(/<[^>]+>/g, " ");
    for (const t of [cabeza.replace(/<link[^>]*>/g, ""), antes]) assert.doesNotMatch(t, /gratis|gratu[iï]t|de franc|\bfree\b(?! slots)|€/i, ruta);
  }
});
