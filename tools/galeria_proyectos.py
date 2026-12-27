"""Galería de proyectos de la portada: pila vertical de portadas reales en perspectiva.

Sustituye el carrusel de la plantilla en la sección «Proyectos». En reposo asoma la franja superior de
cada captura; al señalar o enfocar una, se endereza y se ve entera, y las demás se apartan. Cada proyecto
aporta su portada y, como capas secundarias, otras páginas reales de la misma web: abren la misma ficha y
no cuentan como proyectos ni añaden enlaces. Movimiento y
geometría en banteq.css (.bqp); estado (cuál está abierta) en banteq.js («Pila de proyectos»).

Los proyectos, su orden, su sector y sus enlaces salen de contenido.py (PROYECTOS y WEB_PROYECTO): al
añadir uno allí aparece aquí y el total se actualiza solo. Solo hay que indicar sus capturas en CAPTURAS.
Las imágenes se generan con `python3 tools/galeria_proyectos.py` a partir de assets-banteq/capturas.
"""
from html import escape
from pathlib import Path

import contenido as C

ROOT = Path(__file__).resolve().parent.parent
# slug → [(nombre, captura de 1440×900, recorte o None)]. La primera es la portada; el orden es el de la pila,
# de la más lejana a la más cercana.
CAPTURAS = {
    "margon": [("portada", "margon-home.png", None), ("ferroviario", "margon-ferroviario.png", None),
               ("defensa", "margon-defensa.png", None)],
    # El recorte deja fuera el comienzo de la sección siguiente (blanca), que asomaba abajo.
    "rentup-capital": [("portada", "rentup-home.png", None), ("club", "rentup-club.png", (80, 0, 1360, 800))],
}
ANCHOS = (480, 800, 1200, 1440)

# Cada capa es un 6,5 % más ancha que la anterior; la más cercana mide lo mismo que una captura abierta.
PASO = 1.065

FLECHA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
          'stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8.5 7H17v8.5"/></svg>')


def interior():
    e = lambda s: escape(s, quote=True)
    total = sum(len(CAPTURAS[pr["slug"]]) for pr in C.PROYECTOS)
    escalas = [round(PASO ** (i - total + 1), 4) for i in range(total)]
    elementos, k = [], 0
    for i, pr in enumerate(C.PROYECTOS):
        slug, sector = pr["slug"], pr.get("sector")
        destino = f"/proyectos/{slug}"
        capas = []
        for j, (nombre, _, _) in enumerate(CAPTURAS[slug]):
            base = f"/banteq/proyectos/{slug}-{nombre}"
            srcset = ", ".join(f"{base}-{w}.webp {w}w" for w in ANCHOS)
            # Un solo enlace por proyecto: las capas secundarias lo usan (banteq.js).
            zona = f'<a class="bqp-zona" href="{destino}" aria-label="{e(pr["titulo"])}"></a>' if j == 0 else '<span class="bqp-zona"></span>'
            alt = f'Web de {e(pr["cliente"])}' if j == 0 else ""
            capas.append(
                f'<div class="bqp-capa" style="--s:{escalas[k]};--t:{round(sum(escalas[:k]), 4)}{";--sol:1" if k == total - 1 else ""}">{zona}'
                f'<div class="bqp-cara"><img src="{base}-800.webp" srcset="{srcset}" sizes="(max-width:809px) 88vw, 58vw" '
                f'width="1440" height="900" alt="{alt}" loading="lazy" decoding="async" draggable="false"><span class="bqp-flecha">{FLECHA}</span></div></div>')
            k += 1
        web = C.WEB_PROYECTO.get(slug)
        visitar = f'<a href="{e(web[1])}" target="_blank" rel="noopener noreferrer"><span>{e(web[0])}</span>{FLECHA}</a>' if web else ""
        categoria = f'<p class="bqp-sector">{e(sector)}</p>' if sector else ""
        elementos.append(
            f'<li class="bqp-proyecto{" bqp-actual" if i == 0 else ""}">{"".join(capas)}'
            f'<div class="bqp-ficha">{categoria}<h3>{e(pr["cliente"])}</h3>'
            f'<div class="bqp-enlaces"><a class="bqp-ver" href="{destino}"><span>Ver proyecto</span>{FLECHA}</a>{visitar}</div></div></li>')
    return (f'<div class="bqp" style="--suma:{round(sum(escalas), 4)}"><ul class="bqp-pila">{"".join(elementos)}</ul>'
            f'<p class="bqp-total"><span>Proyectos</span><b>{len(C.PROYECTOS)}</b></p></div>')


def generar_imagenes():
    from PIL import Image

    destino = ROOT / "assets-banteq" / "web" / "proyectos"
    destino.mkdir(exist_ok=True)
    for slug, capturas in CAPTURAS.items():
        for nombre, archivo, recorte in capturas:
            im = Image.open(ROOT / "assets-banteq" / "capturas" / archivo).convert("RGB")
            assert im.size == (1440, 900), (archivo, im.size)
            im = im.crop(recorte) if recorte else im
            for w in ANCHOS:
                im.resize((w, w * 10 // 16), Image.LANCZOS).save(destino / f"{slug}-{nombre}-{w}.webp", quality=82, method=6)


if __name__ == "__main__":
    generar_imagenes()
