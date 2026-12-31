import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

// Consultoría en la portada (tools/consultoria_home.py): oferta, ejemplo ficticio y preguntas.
const leer = (r) => readFileSync(new URL("../public/" + r, import.meta.url), "utf8");
const texto = (h) => h.replace(/<[^>]*>/g, " ").replace(/&#x27;|&#39;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();

for (const [lang, ruta, iso, rotulo, espera] of [
  ["es", "index.html", "Banteq no certifica", "restaurante ficticio", "dentro de tres meses"],
  ["ca", "ca/index.html", "Banteq no certifica", "restaurant fictici", "d'aquí a tres mesos"],
  ["en", "en/index.html", "Banteq does not certify", "fictional restaurant", "in three months"],
]) {
  test(`Portada ${lang}: oferta en servicios, ejemplo antes de desarrollo web y preguntas visibles`, () => {
    const h = leer(ruta);
    const [servicios, oferta, caso, web, preguntas] = ['data-framer-name="Service Section"', 'class="bq-oferta"', 'class="bq-atasco"', 'data-framer-name="Testimonial Section"', 'class="bq-faq"'].map((m) => h.indexOf(m));
    assert.ok(servicios > 0 && servicios < oferta && oferta < caso && caso < web && web < preguntas);
    const bloque = texto(h.slice(caso, web));
    assert.ok(texto(h.slice(oferta, caso)).includes(iso));
    assert.ok(bloque.includes(rotulo) && bloque.includes(espera));
    assert.equal((h.slice(caso, web).match(/<ol class="bq-at-chat">/g) || []).length, 2);
    assert.equal((h.slice(preguntas).match(/<details>/g) || []).length, 4);
    const grafo = [...h.matchAll(/<script type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)].flatMap((m) => JSON.parse(m[1])["@graph"] || []);
    const faq = grafo.filter((n) => n["@type"] === "FAQPage");
    assert.equal(faq.length, 1);
    assert.equal(faq[0].mainEntity.length, 9);
    const visible = texto(h.slice(h.indexOf("</head>")));
    for (const q of faq[0].mainEntity.slice(5)) assert.ok(visible.includes(q.name) && visible.includes(q.acceptedAnswer.text), q.name);
    const servicio = grafo.filter((n) => n["@type"] === "Service");
    assert.equal(servicio.length, 1);
    assert.ok(visible.includes(servicio[0].name) && visible.includes(servicio[0].description));
    assert.ok(!grafo.some((n) => n["@type"] === "Review"));
  });

  test(`Portada ${lang}: no enlaza al cuestionario privado`, () => {
    assert.doesNotMatch(leer(ruta), /href="[^"]*\/diagnostico"/);
  });
}
