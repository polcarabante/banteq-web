import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";

const raiz = new URL("../public/", import.meta.url);
const leer = (ruta) => readFileSync(new URL(ruta, raiz), "utf8");
const fuente = readFileSync(new URL("../tools/contenido.py", import.meta.url), "utf8");
const slugs = [...fuente.slice(fuente.indexOf("\nPROYECTOS = ["), fuente.indexOf("\nPAGINA_PROYECTO = [")).matchAll(/"slug": "([^"]+)"/g)].map((m) => m[1]);

for (const [pagina, base] of [["index.html", "/proyectos/"], ["ca/index.html", "/ca/projectes/"], ["en/index.html", "/en/projects/"]]) {
  test(`Pila de proyectos en ${pagina}: todos los proyectos, con sus enlaces y el total real`, () => {
    const html = leer(pagina);
    assert.equal(html.split('class="bqp-pila"').length, 2);
    const pila = html.slice(html.indexOf('class="bqp-pila"'), html.indexOf("</b></p>", html.indexOf('class="bqp-total"')));
    assert.deepEqual([...pila.matchAll(/class="bqp-zona" href="([^"]+)"/g)].map((m) => m[1]), slugs.map((s) => base + s));
    assert.ok(pila.endsWith(`<b>${slugs.length}`));
    // Las vistas interiores son capas de su proyecto: ni enlaces nuevos ni capturas repetidas.
    const capturas = [...pila.matchAll(/<img src="([^"]+)"/g)].map((m) => m[1]);
    assert.ok(capturas.length > slugs.length);
    assert.equal(new Set(capturas).size, capturas.length);
    assert.equal(pila.split('class="bqp-capa"').length - 1, capturas.length);
    for (const web of ["https://margon-web.vercel.app/", "https://rentupcapital.com"]) assert.ok(pila.includes(`href="${web}"`), web);
    for (const [f] of pila.matchAll(/\/banteq\/proyectos\/[a-z-]+-\d+\.webp/g)) assert.ok(existsSync(new URL("." + f, raiz)), f);
    for (const s of slugs) assert.ok(existsSync(new URL(`.${base}${s}/index.html`, raiz)), s);
  });
}
