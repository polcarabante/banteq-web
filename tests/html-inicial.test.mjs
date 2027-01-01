import assert from "node:assert/strict";
import { readFileSync, readdirSync } from "node:fs";
import test from "node:test";

// HTML inicial tal como sale del servidor, sin ejecutar JavaScript y CON la instantánea (#bq-pre) que
// ven los móviles y los buscadores. Si falla tras cambiar textos: npm run build y npm run prerender.
const raiz = new URL("../", import.meta.url);
const leer = (ruta) => readFileSync(new URL(`public/${ruta}${ruta ? "/" : ""}index.html`, raiz), "utf8");
const plano = (h) => h.replace(/<(script|style)\b[\s\S]*?<\/\1>/g, " ").replace(/<[^>]+>/g, " ").replace(/&nbsp;|\u00a0/g, " ").replace(/\s+/g, " ");
// No confundir la tarifa de €520 con el valor de €520,000 del gráfico de Atik.
const euros = (n) => `(?:${n} €|€${n}(?!,\\d{3}))(?!\\s*(?:/|al mes|per month|a month))`;
const FORMULA = {
  es: ["", "desarrollo-web", "mantenimiento-web", "aviso-legal"],
  ca: ["ca", "ca/desenvolupament-web", "ca/manteniment-web", "ca/avis-legal"],
  en: ["en", "en/web-development", "en/web-maintenance", "en/legal-notice"],
};
const instantanea = (h) => {
  const i = h.indexOf('id="bq-pre"');
  return i < 0 ? null : h.slice(i, h.indexOf('<div id="main"', i));
};

for (const [idioma, rutas] of Object.entries(FORMULA)) for (const ruta of rutas) {
  test(`HTML inicial ${idioma} /${ruta}: desarrollo 350 / 175 / 0 €`, () => {
    const h = leer(ruta);
    const partes = { página: plano(h.slice(h.indexOf("<body"))) };
    if (ruta) {
      const pre = instantanea(h);
      assert.ok(pre, "sin instantánea");
      partes.instantánea = plano(pre);
    }
    for (const [nombre, texto] of Object.entries(partes)) {
      for (const n of [350, 175, 0]) assert.match(texto, new RegExp(euros(n)), `${nombre}: falta ${n} €`);
      assert.doesNotMatch(texto, new RegExp(`${euros(620)}|${euros(520)}`), `${nombre}: total antiguo`);
      // Quedan 100 y 200 € legítimos: las cuotas de mantenimiento de los ejemplos, siempre «/mes».
      assert.doesNotMatch(texto, new RegExp(`${euros(200)}|${euros(100)}`), `${nombre}: precio antiguo del desarrollo`);
    }
    const ld = [...h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map((m) => m[1]).join(" ");
    assert.doesNotMatch(ld, new RegExp(["200", "100", "620", "520"].map(euros).join("|")), "JSON-LD con importes antiguos");
  });
}

test("La tabla del primer año es 770 / 595 / 420 €, también en la instantánea", () => {
  const h = leer("desarrollo-web");
  for (const [n, dev, total] of [[0, 350, 770], [1, 175, 595], [2, 0, 420]])
    assert.match(plano(instantanea(h)), new RegExp(`(?:^| )${n} ${dev} € ${total} €`), `${n} recomendaciones`);
});

test("Ninguna instantánea conserva los precios anteriores del desarrollo", () => {
  const dir = new URL("assets-banteq/prerender/", raiz);
  for (const f of readdirSync(dir)) {
    const texto = plano(JSON.stringify(JSON.parse(readFileSync(new URL(f, dir), "utf8"))).replace(/\\"/g, '"'));
    assert.doesNotMatch(texto, new RegExp(["200", "100", "620", "520"].map(euros).join("|")), f);
  }
});
