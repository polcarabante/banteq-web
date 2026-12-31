"""Tarjetas para compartir en redes (Open Graph y X), una por idioma.

Generar (después, `python3 tools/build.py`):

    python3 tools/tarjetas_sociales.py

Maqueta cada tarjeta en HTML con el logo original de Banteq (`mark_svg()` y la palabra «banteq» en
Geist, de tools/assets.py), la renderiza con Chrome (tools/capture.mjs) a 1200×630 y la guarda en
JPG en assets-banteq/web/social/banteq-compartir-{es,ca,en}.jpg. Todo el texto va centrado y dentro
de una zona segura (márgenes amplios y titular en dos líneas), de modo que el recorte cuadrado
central que hacen WhatsApp o LinkedIn en el móvil conserva logo, titular y servicios enteros.

En el build (tools/build.py):
- `publicar()` copia cada tarjeta también como banteq-compartir-<idioma>-<huella>.jpg (huella del
  contenido): las páginas apuntan a esa dirección, así que al cambiar la imagen cambia la URL y las
  redes la vuelven a pedir. El nombre sin huella se sigue publicando, con el contenido actual, para
  que los enlaces antiguos no se rompan.
- `aplicar()` pone la tarjeta del idioma de la página en og:image y twitter:image de toda página que
  lleve la imagen general (la PNG de assets.py `og_image()`), con tipo, medidas y texto alternativo.
  Las páginas de proyecto llevan su propia tarjeta y no se tocan.
"""
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
FUENTE = ROOT / "assets-banteq" / "web" / "social"
ANCHO, ALTO = 1200, 630
CALIDAD = 90
MAX_BYTES = 150_000

# Imagen general que llevaban todas las páginas (sigue publicada y en los datos estructurados).
IMAGEN_GENERAL = "https://banteq.com/framerusercontent.com/images/mesMNsTTSgV6Xg1TUfNtMnEGZY.png"

TEXTOS = {
    "es": {
        "titular": ("Consultoría de IA", "y automatización"),
        "servicios": ("Procesos documentados", "Mapa de información y riesgos", "Oportunidades priorizadas"),
        "alt": "Banteq: consultoría de IA y automatización para empresas — procesos documentados, mapa de información y riesgos, oportunidades priorizadas",
    },
    "ca": {
        "titular": ("Consultoria d'IA", "i automatització"),
        "servicios": ("Processos documentats", "Mapa d'informació i riscos", "Oportunitats prioritzades"),
        "alt": "Banteq: consultoria d'IA i automatització per a empreses — processos documentats, mapa d'informació i riscos, oportunitats prioritzades",
    },
    "en": {
        "titular": ("AI and automation", "consulting"),
        "servicios": ("Documented processes", "Information and risk map", "Prioritised opportunities"),
        "alt": "Banteq: AI and automation consulting for businesses — documented processes, information and risk map, prioritised opportunities",
    },
}
IDIOMAS = tuple(TEXTOS)


# ---------------------------------------------------------------------------
# Generación (Chrome + Pillow)
# ---------------------------------------------------------------------------

def _html(idioma):
    sys.path.insert(0, str(TOOLS))
    from assets import IRIS, mark_svg, page

    t = TEXTOS[idioma]
    servicios = "".join(f"<li>{html.escape(s)}</li>" for s in t["servicios"])
    cuerpo = f"""<div class="c">
      <div class="lock">{mark_svg("#fff", "76px")}<span>banteq</span></div>
      <h1>{html.escape(t["titular"][0])}<br>{html.escape(t["titular"][1])}</h1>
      <ul>{servicios}</ul></div>"""
    css = f""".c{{width:{ANCHO}px;height:{ALTO}px;display:flex;flex-direction:column;align-items:center;
        justify-content:center;text-align:center;color:#fff;padding-bottom:6px;
        background:radial-gradient(70% 95% at 92% 0%,rgba(95,125,255,.40),transparent 62%),
        radial-gradient(60% 85% at 4% 100%,rgba(168,230,255,.20),transparent 62%),
        radial-gradient(38% 55% at 50% 52%,rgba(214,204,255,.07),transparent 70%),#0b0b0c}}
      .lock{{display:flex;align-items:center;gap:8px;margin-left:-10px}}
      .lock span{{font-family:Geist;font-weight:600;font-size:50px;letter-spacing:-.05em;line-height:1;margin-top:-4px}}
      h1{{font-family:Geist;font-weight:500;font-size:86px;line-height:.98;letter-spacing:-.045em;margin:30px 0 30px;
        padding-bottom:.06em;background:{IRIS};-webkit-background-clip:text;color:transparent}}
      ul{{list-style:none;margin:0;padding:0;font-size:25px;line-height:1.5;color:rgba(255,255,255,.74)}}
      ul:before{{content:"";display:block;width:56px;height:2px;margin:0 auto 22px;border-radius:2px;background:{IRIS};opacity:.9}}"""
    return page(cuerpo, ANCHO, ALTO, css, "#0b0b0c")


def _jpg(png, destino):
    from PIL import Image

    im = Image.open(png).convert("RGB")
    assert im.size == (ANCHO, ALTO), im.size
    for calidad in range(CALIDAD, 70, -2):
        im.save(destino, "JPEG", quality=calidad, subsampling=0, optimize=True, progressive=True)
        if destino.stat().st_size <= MAX_BYTES:
            return calidad
    raise SystemExit(f"{destino.name}: no baja de {MAX_BYTES} bytes")


def generar():
    FUENTE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        jobs = []
        for idioma in IDIOMAS:
            f = tmp / f"{idioma}.html"
            f.write_text(_html(idioma), encoding="utf-8")
            jobs.append({"url": f"file://{f}", "width": ANCHO, "height": ALTO, "scale": 1,
                         "out": str(tmp / f"{idioma}.png"), "wait": 800, "transparent": False})
        (tmp / "jobs.json").write_text(json.dumps(jobs), encoding="utf-8")
        subprocess.run(["node", str(TOOLS / "capture.mjs"), str(tmp / "jobs.json")], check=True)
        for idioma in IDIOMAS:
            destino = FUENTE / f"banteq-compartir-{idioma}.jpg"
            calidad = _jpg(tmp / f"{idioma}.png", destino)
            print(f"OK → {destino.relative_to(ROOT)} ({destino.stat().st_size // 1024} KB, calidad {calidad}) "
                  f"→ {nombre(idioma)}")


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def nombre(idioma):
    """banteq-compartir-<idioma>-<huella>.jpg: la huella cambia con el contenido de la imagen."""
    huella = hashlib.sha256((FUENTE / f"banteq-compartir-{idioma}.jpg").read_bytes()).hexdigest()[:8]
    return f"banteq-compartir-{idioma}-{huella}.jpg"


def url(idioma, sitio="https://banteq.com"):
    return f"{sitio}/banteq/social/{nombre(idioma)}"


def publicar(destino):
    """Copia cada tarjeta con su nombre versionado a destino (public/banteq/social)."""
    for idioma in IDIOMAS:
        shutil.copyfile(FUENTE / f"banteq-compartir-{idioma}.jpg", destino / nombre(idioma))


def metas(idioma):
    """Etiquetas que acompañan a og:image cuando es la tarjeta del idioma."""
    return ('\n    <meta property="og:image:type" content="image/jpeg">'
            f'\n    <meta property="og:image:width" content="{ANCHO}">'
            f'\n    <meta property="og:image:height" content="{ALTO}">'
            f'\n    <meta property="og:image:alt" content="{html.escape(TEXTOS[idioma]["alt"])}">')


def idioma_html(h):
    m = re.search(r'<html\b[^>]*\blang="([a-zA-Z]{2})', h)
    idioma = m.group(1).lower() if m else "es"
    return idioma if idioma in TEXTOS else "es"


# Imágenes que se sustituyen por la tarjeta del idioma: la general y las tarjetas sin huella (que
# siguen publicadas para enlaces antiguos, pero una página no debe pedirlas: la caché de las redes
# no se enteraría de los cambios).
SUSTITUIBLES = (re.escape(IMAGEN_GENERAL)
                + r"|https://banteq\.com/banteq/social/banteq-compartir-(?:es|ca|en)\.jpg")


def aplicar(h, idioma=None):
    """Cambia la imagen general por la tarjeta del idioma en og:image, og:image:secure_url y
    twitter:image, con tipo, medidas y alt, y twitter:card summary_large_image. Las páginas con
    imagen propia (proyectos) no se tocan."""
    og = re.search(rf'<meta property="og:image" content="(?:{SUSTITUIBLES})">', h)
    if not og:
        return h
    assert len(re.findall(r'<meta property="og:image" ', h)) == 1, "og:image repetida"
    idioma = idioma or idioma_html(h)
    tarjeta = url(idioma)
    h = re.sub(r'\s*<meta property="og:image:(?:type|width|height|alt)" content="[^"]*">', "", h)
    h, n = re.subn(r'<meta name="twitter:card" content="[^"]*">',
                   '<meta name="twitter:card" content="summary_large_image">', h)
    bloque = f'<meta property="og:image" content="{tarjeta}">' + metas(idioma)
    if not n:
        bloque += '\n    <meta name="twitter:card" content="summary_large_image">'
    if 'name="twitter:image"' not in h:  # guías, demos, calculadora: X/Slack/Discord la leen igual
        bloque += f'\n    <meta name="twitter:image" content="{tarjeta}">'
    h = re.sub(rf'<meta property="og:image" content="(?:{SUSTITUIBLES})">', lambda _: bloque, h)
    return re.sub(rf'<meta (property="og:image:secure_url"|name="twitter:image") content="(?:{SUSTITUIBLES})">',
                  lambda m: f'<meta {m.group(1)} content="{tarjeta}">', h)


def aplicar_publicadas(out):
    """Pasada final sobre public/: páginas que no pasan por apply_seo (guías, calculadora, demos,
    cuestionario de la web)."""
    for f in sorted(out.rglob("*.html")):
        rel = f.relative_to(out).as_posix()
        if rel.startswith(("third-party-assets/", "framerusercontent.com/")):
            continue
        h = f.read_text(encoding="utf-8")
        nuevo = aplicar(h)
        if nuevo != h:
            f.write_text(nuevo, encoding="utf-8")
    quedan = [f.relative_to(out).as_posix() for f in out.rglob("*.html")
              if re.search(rf'<meta (?:property="og:image(?::secure_url)?"|name="twitter:image") content="(?:{SUSTITUIBLES})"',
                           f.read_text(encoding="utf-8", errors="ignore"))]
    assert not quedan, f"aún con la imagen general en og/twitter: {quedan}"


if __name__ == "__main__":
    generar()
