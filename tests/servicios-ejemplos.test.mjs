import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import { test } from "node:test";

// Enlaces de la portada y de las páginas de servicio a ejemplos concretos (chatbot, reservas y
// presupuestos), y FAQPage de /chatbot-whatsapp. Las páginas de servicio se comprueban en el módulo
// que las pinta: su HTML inicial depende de `npm run prerender`.
const raiz = new URL("../", import.meta.url);
const leer = ruta => readFileSync(new URL(`public/${ruta}`, raiz), "utf8");
const existe = ruta => leer(`${ruta.split("#")[0].slice(1)}/index.html`);
const CHAT = "/chatbot-whatsapp", PRESUPUESTOS = "/chatbot-whatsapp#presupuestos";
const RESERVAS = { es: "/automatizaciones/reservas", ca: "/ca/automatitzacions/reserves", en: "/en/automations/bookings" };

const linea = [...leer("index.html").matchAll(/<p class="bq-demos-servicios">(.*?)<\/p>/gs)][0][1];
const enlaces = [...linea.matchAll(/<a href="([^"]+)">([^<]+)<\/a>/g)].map(m => [m[1], m[2]]);

test("la portada enlaza ejemplos concretos encima de las demostraciones, sin gancho de precio", () => {
  assert.deepEqual(enlaces.map(e => e[0]), [CHAT, RESERVAS.es, PRESUPUESTOS, "/desarrollo-web"]);
  assert.doesNotMatch(linea, /gratis/i);
  for (const [destino] of enlaces) assert.ok(existe(destino));
  assert.match(existe(CHAT), /id="presupuestos"/);
});

for (const [idioma, web, aviso] of [["ca", "/ca/desenvolupament-web", "(en castellà)"], ["en", "/en/web-development", "(in Spanish)"]]) {
  test(`la portada /${idioma} traduce la línea y lleva cada enlace a su versión`, () => {
    const js = leer(`banteq/i18n-${idioma}.js`);
    const D = JSON.parse(js.match(/const D = (\{.*\});/)[1]);
    assert.ok(D.textos["Ejemplos concretos:"]);
    for (const [destino, texto] of enlaces) {
      assert.ok(D.textos[texto], texto);
      const soloCastellano = destino.startsWith(CHAT);
      assert.equal(D.textos[texto].endsWith(aviso), soloCastellano, texto);
      assert.equal(destino.split("#")[0] in D.enlaces, !soloCastellano, destino);
    }
    assert.equal(D.enlaces[RESERVAS.es], RESERVAS[idioma]);
    assert.equal(D.enlaces["/desarrollo-web"], web);
  });
}

const SERVICIOS = {
  es: ["automatizacion-procesos", "inteligencia-artificial", "automatizacion-n8n", "desarrollo-web"],
  ca: ["ca-automatitzacio-processos", "ca-intelligencia-artificial", "ca-automatitzacio-n8n", "ca-desenvolupament-web"],
  en: ["en-process-automation", "en-artificial-intelligence", "en-n8n-automation", "en-web-development"],
};
const sitios = new URL("public/framerusercontent.com/sites/", raiz);
const modulo = slug => {
  const sitio = readdirSync(sitios).find(s => readdirSync(new URL(`${s}/`, sitios)).includes(`bq-servicio-${slug}.mjs`));
  return readFileSync(new URL(`${sitio}/bq-servicio-${slug}.mjs`, sitios), "utf8");
};
for (const [idioma, slugs] of Object.entries(SERVICIOS)) {
  test(`las páginas de servicio (${idioma}) enlazan presupuestos y reservas en su idioma`, () => {
    assert.ok(existe(RESERVAS[idioma]));
    for (const slug of slugs) {
      const js = modulo(slug);
      for (const destino of [PRESUPUESTOS, RESERVAS[idioma]]) assert.ok(js.includes(`href:\`${destino}\``), `${slug}: ${destino}`);
    }
  });
}

test("la FAQPage del chatbot es exactamente lo que se lee en la página", () => {
  const html = leer("chatbot-whatsapp/index.html");
  const plano = x => x.replace(/<[^>]+>/g, "").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
  const visibles = [...html.matchAll(/<details[^>]*><summary>(.*?)<\/summary>(.*?)<\/details>/gs)].map(m => [plano(m[1]), plano(m[2])]);
  const faqs = [...html.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/gs)]
    .flatMap(m => JSON.parse(m[1])["@graph"]).filter(n => n["@type"] === "FAQPage");
  assert.equal(faqs.length, 1);
  assert.ok(visibles.length >= 3);
  assert.deepEqual(faqs[0].mainEntity.map(q => [q.name, q.acceptedAnswer.text]), visibles);
  assert.match(html, /<meta property="og:description" content="[^"]+"/);
  assert.match(html, /<nav>.*href="\/desarrollo-web">Diseño web a medida ↗</);
});
