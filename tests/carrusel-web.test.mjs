import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";

const raiz = new URL("../public/", import.meta.url);
const html = readFileSync(new URL("index.html", raiz), "utf8");
const bloque = html.slice(html.indexOf('id="ejemplos-web"'), html.indexOf('<section class="bqs"'));

test("El carrusel sustituye a la cuadrícula dentro de Desarrollo web", () => {
  assert.ok(html.indexOf('id="ejemplos-web"') > html.indexOf('data-framer-name="Testimonial Section"'));
  assert.ok(!html.includes('<div class="framer-g2q30q"'));
  assert.equal(html.split('id="ejemplos-web"').length, 2);
});

test("Cada tarjeta abre su destino en otra pestaña y tiene título, frase y captura", () => {
  const tarjetas = bloque.split("<li ").slice(1);
  assert.ok(tarjetas.length >= 5);
  for (const t of tarjetas) {
    assert.match(t, /<a href="(https?:\/\/|\/)[^"]+"[^>]* target="_blank"/);
    assert.match(t, /<strong>[^<]+<\/strong><span>[^<]+<\/span>/);
    for (const [, f] of t.matchAll(/(\/banteq\/carrusel\/[a-z-]+\.(?:webp|mp4))/g)) assert.ok(existsSync(new URL("." + f, raiz)), f);
  }
});

test("Debajo solo hay dos flechas", () => {
  assert.equal(bloque.split("<button").length, 3);
});

// Se escriben igual en catalán: no hace falta entrada en el diccionario.
const IGUALES = new Set(["Carta digital", "Adaptada a cada pantalla"]);

test("Títulos y frases están en catalán e inglés", () => {
  for (const l of ["ca", "en"]) {
    const capa = readFileSync(new URL(`banteq/i18n-${l}.js`, raiz), "utf8");
    for (const [, s, f] of bloque.matchAll(/<strong>([^<]+)<\/strong><span>([^<]+)</g)) for (const x of [s, f]) if (!(l === "ca" && IGUALES.has(x))) assert.ok(capa.includes(`"${x}":`), `${l}: ${x}`);
  }
});
