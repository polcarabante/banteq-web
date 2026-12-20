import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

const page = (path) => readFileSync(new URL("../public/" + path + "index.html", import.meta.url), "utf8");
const home = page("");
const service = page("desarrollo-web/");

test("La oferta explica el precio y sus condiciones antes de la primera acción", () => {
  for (const html of [home, service]) {
    const body = html.slice(html.indexOf("<h1"));
    const hero = body.slice(0, body.indexOf("<a "));
    assert.match(hero, /GRATIS[\s\S]*0 € si dos [^<]+contratan/);
    assert.match(hero, /35 €\/mes \+ IVA durante al menos 12 meses/);
  }
  assert.match(home, /href="\/desarrollo-web">Desarrollo web gratis para tu negocio</);
  assert.match(service, /<title>Desarrollo web gratis para autónomos y pymes/);
});

test("El visitante puede encargar su primera web o renovar la actual", () => {
  assert.match(service, /href="\/desarrollo-web\/cuestionario">Quiero mi primera web</);
  assert.match(service, /href="\/#hablemos">Quiero renovar mi web</);
  assert.match(home, /id="hablemos"/);
  assert.match(page("banteq/brief/"), /<title>/);
});

test("La comparativa incluye el mínimo de doce cuotas en los tres supuestos", () => {
  for (const n of [0, 1, 2]) {
    const dev = 200 - 100 * n;
    assert.ok(service.includes(`<td>${n}</td><td>${dev} €</td><td>${dev + 12 * 35} €</td>`));
  }
  assert.match(service, /sin IVA, antes de otras bonificaciones/);
});
