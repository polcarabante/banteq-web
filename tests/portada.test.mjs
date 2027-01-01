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
    h1: "Consultoría de IA y n8n para empresas",
    sub: "Antes de automatizar, estudiamos cómo trabaja tu equipo, ordenamos la información y detectamos cuellos de botella. Tú decides qué mejoras implementar.",
    cta: "Pedir un diagnóstico",
    title: "Consultoría de IA y n8n en Barcelona para empresas | Banteq",
    desc: "Consultoría de IA y n8n para empresas de Barcelona y toda España. Diagnosticamos procesos y riesgos antes de automatizar WhatsApp, reservas y presupuestos.",
  },
  ca: {
    ruta: "ca/index.html",
    h1: "Consultoria d’IA i n8n per a empreses",
    sub: "Abans d’automatitzar, estudiem com treballa el teu equip, ordenem la informació i detectem colls d’ampolla. Tu decideixes quines millores vols aplicar.",
    cta: "Demanar un diagnòstic",
    title: "Consultoria d’IA i n8n a Barcelona per a empreses | Banteq",
    desc: "Consultoria d’IA i n8n per a empreses de Barcelona i tot Espanya. Analitzem processos i riscos abans d’automatitzar WhatsApp, reserves i pressupostos.",
  },
  en: {
    ruta: "en/index.html",
    h1: "AI and n8n consulting for businesses",
    sub: "Before automating, we review how your team works, organise your data and spot bottlenecks. You decide which improvements to put into practice.",
    cta: "Request a review",
    title: "AI consulting and n8n automation in Barcelona | Banteq",
    desc: "AI and n8n consulting for businesses in Barcelona and across Spain. We review processes and risks before automating WhatsApp, bookings and quotes.",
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

for (const [idioma, espera, opcion] of [
  ["es", "Podemos entregar 300 el viernes y 200 el martes", "Solo implementamos las mejoras que tú elijas"],
  ["ca", "En podem entregar 300 divendres i 200 dimarts", "Només implementem les millores que triïs"],
  ["en", "We can deliver 300 on Friday and 200 on Tuesday", "We only implement the changes you choose"],
]) {
  test(`Consultoría ${idioma}: caso y alcance visibles antes de las demos`, () => {
    const html = leer(PORTADAS[idioma].ruta);
    const caso = html.match(/<section class="bq-consulta">([\s\S]*?)<\/section>/);
    assert.ok(caso && caso.index < html.indexOf('<div class="bq-demos-rejilla">'));
    for (const frase of [espera, opcion, "ISO 9001", "500", "600", "n8n"]) {
      assert.ok(texto(caso[1]).includes(frase), frase);
    }
    assert.equal((caso[1].match(/<blockquote>/g) || []).length, 2);
  });
}

for (const idioma of ["es", "ca", "en"]) {
  test(`Consultoría ${idioma}: servicio en los datos estructurados y sin enlaces al cuestionario privado`, () => {
    const html = leer(PORTADAS[idioma].ruta);
    const grafo = [...html.matchAll(/<script type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)].flatMap((m) => JSON.parse(m[1])["@graph"] || []);
    const servicios = grafo.filter((n) => n["@type"] === "Service");
    assert.equal(servicios.length, 1);
    assert.equal(servicios[0].name, PORTADAS[idioma].h1);
    assert.equal(servicios[0].description, PORTADAS[idioma].sub);
    assert.equal(grafo.filter((n) => n["@type"] === "FAQPage").length, 1);
    assert.ok(!grafo.some((n) => n["@type"] === "Review"));
    assert.doesNotMatch(html, /href="[^"]*\/diagnostico"/);
  });
}
