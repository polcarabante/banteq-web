import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

for (const [lang,service,price] of [["","software-a-medida","498.000 €"],["ca/","ca/programari-a-mida","498.000 €"],["en/","en/custom-software","€498,000"]]) {
  test("Software tras desarrollo web y antes de proyectos en /"+lang,()=>{
    const page=readFileSync(new URL("../public/"+lang+"index.html",import.meta.url),"utf8");
    const start=page.indexOf('<section class="bqs"');
    assert.ok(start>page.indexOf('data-framer-name="Testimonial Section"') && start<page.indexOf('data-framer-name="Case Studies Section"'));
    const block=page.slice(start,page.indexOf("</section>",start));
    assert.match(block,/Banteq Inmobiliaria/);
    assert.ok(block.includes('href="/'+service+'"'));
    assert.ok(block.includes('href="https://demo-banteq-inmobiliario.vercel.app/#demo"'));
    assert.ok(block.includes(price));
    assert.equal(page.split('id="bqs-price"').length,2);
    assert.ok(block.includes('for="bqs-price"'));
    assert.deepEqual([...page.matchAll(/>00([1-9])</g)].map(m=>Number(m[1])),[1,2,3,4,5,6,7,8]);
  });
}
