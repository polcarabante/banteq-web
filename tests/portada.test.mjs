import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";

// Portada en los tres idiomas. El HTML inicial de /ca y /en sale de la instantánea de
// `npm run prerender`: tras cambiar textos hay que repetirla (y volver a construir) antes de probar.
const leer = (ruta) => readFileSync(new URL("../public/" + ruta, import.meta.url), "utf8");
const texto = (h) => h.replace(/<(script|style)\b[\s\S]*?<\/\1>/g, "").replace(/<[^>]*>/g, "")
  .replace(/&#x27;|&#39;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const meta = (h, attr) => {
  const v = [...h.matchAll(new RegExp(`<meta ${attr} content="([^"]*)"`, "g"))].map((m) => texto(m[1]));
  assert.equal(v.length, 1, attr);
  return v[0];
};
const GANCHO = /grat(is|uït|uit)|de franc|\bfree\b|\d\s*€|€\s*\d/i;

const PORTADAS = {
  es: {
    ruta: "index.html",
    h1: "Consultoría de IA y automatización para empresas",
    sub: "Primero revisamos cómo trabajáis, dónde están los datos y qué puede fallar. Después decidís qué automatizar.",
    cta: "Pedir diagnóstico",
    title: "Consultoría de IA y automatización en Barcelona | Banteq",
    desc: "Revisamos procesos, información y vulnerabilidades, y priorizamos dónde aplicar IA y automatización. También diseño web para empresas.",
  },
  ca: {
    ruta: "ca/index.html",
    h1: "Consultoria d'IA i automatització per a empreses",
    sub: "Primer revisem com treballeu, on són les dades i què pot fallar. Després decidiu què automatitzar.",
    cta: "Demanar diagnòstic",
    title: "Consultoria d'IA i automatització a Barcelona | Banteq",
    desc: "Revisem processos, informació i vulnerabilitats, i prioritzem on aplicar IA i automatització. També disseny web per a empreses.",
  },
  en: {
    ruta: "en/index.html",
    h1: "AI and automation consulting for businesses",
    sub: "First we review how you work, where your data lives and what can go wrong. Then you decide what to automate.",
    cta: "Request an assessment",
    title: "AI and automation consulting in Barcelona | Banteq",
    desc: "We review processes, information and vulnerabilities, and prioritise where to apply AI and automation. We also design business websites.",
  },
};

for (const [idioma, p] of Object.entries(PORTADAS)) {
  const html = leer(p.ruta);
  const head = html.slice(0, html.indexOf("</head>"));

  test(`Portada ${idioma}: título, descripción y redes coinciden y no hablan de precio`, () => {
    assert.equal(texto(head.match(/<title>([^<]*)<\/title>/)[1]), p.title);
    for (const a of ['property="og:title"', 'name="twitter:title"']) assert.equal(meta(head, a), p.title);
    for (const a of ['name="description"', 'property="og:description"', 'name="twitter:description"']) assert.equal(meta(head, a), p.desc);
    for (const m of head.matchAll(/<(?:title>|meta [^>]*content=")([^<"]*)/g)) assert.doesNotMatch(m[1], GANCHO);
    const imagen = meta(head, 'property="og:image"');
    assert.equal(meta(head, 'name="twitter:image"'), imagen);
    assert.match(imagen, new RegExp(`banteq-compartir-${idioma}-[0-9a-f]{8}\\.jpg$`));
    assert.ok(existsSync(new URL("../public" + new URL(imagen).pathname, import.meta.url)));
  });

  test(`Portada ${idioma}: titular, subtítulo y botón que baja al formulario`, () => {
    const i = html.indexOf('data-framer-name="Hero Section"');
    assert.ok(i > 0);
    const fin = html.indexOf("<section", i + 1); // la siguiente sección; la instantánea de /ca y /en no lleva ids
    assert.ok(fin > i, "fin de la cabecera");
    const hero = html.slice(html.lastIndexOf("<", i), fin);
    const h1 = [...html.matchAll(/<h1\b[^>]*>([\s\S]*?)<\/h1>/g)].map((m) => texto(m[1]));
    assert.deepEqual([...new Set(h1)], [p.h1]);
    assert.ok(texto(hero).includes(p.sub), "subtítulo");
    const cta = [...hero.matchAll(/<a\b[^>]*href="([^"]*)"[^>]*>([\s\S]*?)<\/a>/g)].filter((m) => texto(m[2]).includes(p.cta));
    assert.ok(cta.length >= 1, "botón principal");
    for (const m of cta) assert.match(m[1], /#hablemos$/);
    // En /ca y /en el ancla del formulario la pone banteq.js al cargar (el prerender quita los ids).
    if (idioma === "es") assert.match(html, /id="hablemos"/);
    else assert.match(leer("banteq/banteq.js"), /\.id = "hablemos"/);
    assert.doesNotMatch(texto(hero), GANCHO);
  });
}

test("Datos estructurados de las portadas y llms.txt usan la descripción nueva", () => {
  for (const p of Object.values(PORTADAS)) {
    const ld = [...leer(p.ruta).matchAll(/<script type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)].map((m) => m[1]).join("\n");
    assert.ok(ld.includes(p.desc), p.ruta);
  }
  assert.ok(leer("llms.txt").includes(`> ${PORTADAS.es.desc}\n`));
});
