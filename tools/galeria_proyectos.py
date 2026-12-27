"""Galería de proyectos de la portada: pila vertical de portadas reales en perspectiva.

Sustituye el carrusel de la plantilla en la sección «Proyectos». En reposo asoma la franja superior de
cada web; al señalar o enfocar una, se endereza y se ve entera, y las demás se apartan. Movimiento y
geometría en banteq.css (.bqp); estado (cuál está abierta) en banteq.js («Pila de proyectos»).

Los proyectos, su orden, su sector y sus enlaces salen de contenido.py (PROYECTOS y WEB_PROYECTO): al
añadir uno allí aparece aquí y el total se actualiza solo. Solo hay que indicar su portada en PORTADAS.
Las imágenes se generan con `python3 tools/galeria_proyectos.py` a partir de assets-banteq/capturas.
"""
from html import escape
from pathlib import Path

import contenido as C

ROOT = Path(__file__).resolve().parent.parent
PORTADAS = {"margon": "margon-home.png", "rentup-capital": "rentup-home.png"}  # 1440×900
ANCHOS = (480, 800, 1120, 1440)

# Ancho de la primera franja (la más lejana) y de la última (la más cercana) respecto a la captura abierta.
LEJOS, CERCA = 0.64, 0.94

FLECHA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
          'stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8.5 7H17v8.5"/></svg>')


def interior():
    e = lambda s: escape(s, quote=True)
    n = len(C.PROYECTOS)
    escalas = [round(LEJOS + (CERCA - LEJOS) * (i / (n - 1) if n > 1 else 1), 4) for i in range(n)]
    elementos = []
    for i, pr in enumerate(C.PROYECTOS):
        slug, sector = pr["slug"], pr.get("sector")
        base = f"/banteq/proyectos/{slug}"
        srcset = ", ".join(f"{base}-{w}.webp {w}w" for w in ANCHOS)
        destino = f"/proyectos/{slug}"
        web = C.WEB_PROYECTO.get(slug)
        visitar = f'<a href="{e(web[1])}" target="_blank" rel="noopener noreferrer"><span>{e(web[0])}</span>{FLECHA}</a>' if web else ""
        categoria = f'<p class="bqp-sector">{e(sector)}</p>' if sector else ""
        elementos.append(
            f'<li class="bqp-proyecto{" bqp-actual" if i == 0 else ""}" style="--i:{i};--s:{escalas[i]};--t:{round(sum(escalas[:i]), 4)}">'
            f'<a class="bqp-zona" href="{destino}" aria-label="{e(pr["titulo"])}"></a>'
            f'<div class="bqp-cara"><img src="{base}-800.webp" srcset="{srcset}" sizes="(max-width:809px) 88vw, 48vw" '
            f'width="1440" height="900" alt="Web de {e(pr["cliente"])}" loading="lazy" decoding="async" draggable="false"><span class="bqp-flecha">{FLECHA}</span></div>'
            f'<div class="bqp-ficha">{categoria}<h3>{e(pr["cliente"])}</h3>'
            f'<div class="bqp-enlaces"><a class="bqp-ver" href="{destino}"><span>Ver proyecto</span>{FLECHA}</a>{visitar}</div></div></li>')
    return (f'<div class="bqp" style="--n:{n};--suma:{round(sum(escalas), 4)}"><ul class="bqp-pila">{"".join(elementos)}</ul>'
            f'<p class="bqp-total"><span>Proyectos</span><b>{n}</b></p></div>')


def generar_imagenes():
    from PIL import Image

    destino = ROOT / "assets-banteq" / "web" / "proyectos"
    destino.mkdir(exist_ok=True)
    for slug, archivo in PORTADAS.items():
        im = Image.open(ROOT / "assets-banteq" / "capturas" / archivo).convert("RGB")
        assert im.size == (1440, 900), (archivo, im.size)
        for w in ANCHOS:
            im.resize((w, w * 10 // 16), Image.LANCZOS).save(destino / f"{slug}-{w}.webp", quality=82, method=6)


if __name__ == "__main__":
    generar_imagenes()
