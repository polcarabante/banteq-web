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
    h1: "Diseño web y automatización para empresas",
    sub: "Creamos páginas web a medida y automatizamos la atención por WhatsApp para que tus clientes puedan pedir presupuesto o reservar cita en cualquier momento.",
    cta: "Pedir presupuesto",
    title: "Diseño web en Barcelona y automatización con IA | Banteq",
    desc: "Diseño web a medida, chatbot de WhatsApp, reserva de citas y solicitudes de presupuesto automatizadas para empresas de Barcelona y toda España.",
  },
  ca: {
    ruta: "ca/index.html",
    h1: "Disseny web i automatització per a empreses",
    sub: "Creem pàgines web a mida i automatitzem l'atenció per WhatsApp perquè els teus clients puguin demanar pressupost o reservar cita en qualsevol moment.",
    cta: "Demanar pressupost",
    title: "Disseny web a Barcelona i automatització amb IA | Banteq",
    desc: "Disseny web a mida, xatbot de WhatsApp, reserva de cites i sol·licituds de pressupost automatitzades per a empreses de Barcelona i de tot Espanya.",
  },
  en: {
    ruta: "en/index.html",
    h1: "Web design and automation for businesses",
    sub: "We build custom websites and automate WhatsApp enquiries so your customers can request a quote or book an appointment at any time.",
    cta: "Request a quote",
    title: "Web design in Barcelona and AI automation | Banteq",
    desc: "Custom web design, WhatsApp chatbots, appointment booking and automated quote requests for businesses in Barcelona and across Spain.",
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
