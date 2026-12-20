"""Carrusel en abanico de «Desarrollo web» (portada): cada tarjeta enseña una función real.

Sustituye la cuadrícula de tarjetas de la plantilla. Movimiento en banteq.js («Carrusel en abanico»),
aspecto en banteq.css (.bqc) y capturas en assets-banteq/web/carrusel/ (hechas sobre las webs
publicadas, en vertical a 480×686). Añadir, quitar u ordenar ejemplos: solo la lista TARJETAS.
"""
from html import escape

MARGON = "https://margon-web.vercel.app/"
RENTUP = "https://www.rentupcapital.com/"
VUITANTAS = "https://demo-vuitantas.vercel.app/"  # desplegada desde BANTEQ/vuitantas-vercel

# (archivo, ¿vídeo?, proyecto, destino, {idioma: destino propio}, título, frase)
# Los destinos que empiezan por «/» son de banteq.com: banteq-i18n.js los lleva a su idioma.
TARJETAS = [
    ("animaciones", True, "Vuitantas", VUITANTAS + "#smash", {},
     ("Animaciones integradas en la web", "Animacions integrades al web", "Animations built into the website"),
     ("La hamburguesa se monta mientras bajas por la página.", "L’hamburguesa es munta mentre baixes per la pàgina.", "The burger builds itself as you scroll.")),
    ("formularios", False, "RentUp", RENTUP + "#contacto", {},
     ("Formularios de contacto", "Formularis de contacte", "Contact forms"),
     ("Cinco campos claros, cómodos también en el móvil.", "Cinc camps clars, còmodes també al mòbil.", "Five clear fields, easy to fill in on a phone.")),
    ("globo", True, "Margon", MARGON + "#obra", {"ca": MARGON + "ca#obra", "en": MARGON + "en#obra"},
     ("Mapas 3D interactivos", "Mapes 3D interactius", "Interactive 3D maps"),
     ("Un globo que giras con el dedo para ver los destinos.", "Un globus que gires amb el dit per veure les destinacions.", "A globe you spin with your finger to explore destinations.")),
    ("reservas", False, "Banteq", "/automatizaciones/reservas#t-paso1", {},
     ("Reservas online", "Reserves en línia", "Online bookings"),
     ("El cliente elige día y hora desde la web.", "El client tria dia i hora des del web.", "Customers pick a day and time on the website.")),
    ("carta", False, "Vuitantas", VUITANTAS + "#carta", {},
     ("Carta digital", "Carta digital", "Digital menu"),
     ("Platos, precios y alérgenos, ordenados por categorías.", "Plats, preus i al·lèrgens, ordenats per categories.", "Dishes, prices and allergens, sorted by category.")),
    ("crm", False, "Banteq", "/automatizaciones/crm#erp-panel", {},
     ("Contactos en tu CRM", "Contactes al teu CRM", "Enquiries in your CRM"),
     ("Cada solicitud queda registrada con su próxima acción.", "Cada sol·licitud queda registrada amb la pròxima acció.", "Every request is logged with its next step.")),
    ("idiomas", False, "Margon", MARGON, {"ca": MARGON + "ca", "en": MARGON + "en"},
     ("Webs en varios idiomas", "Webs en diversos idiomes", "Multilingual websites"),
     ("Cinco idiomas, con el selector siempre a mano.", "Cinc idiomes, amb el selector sempre a mà.", "Five languages, with the switcher always at hand.")),
    ("preguntas", False, "RentUp", RENTUP + "#faq", {},
     ("Dudas resueltas al momento", "Dubtes resolts al moment", "Questions answered on the spot"),
     ("Las respuestas se despliegan con un toque.", "Les respostes es despleguen amb un toc.", "Answers open with a single tap.")),
    ("pantallas", False, "RentUp", RENTUP, {},
     ("Adaptada a cada pantalla", "Adaptada a cada pantalla", "Adapted to every screen"),
     ("La misma web en ordenador, tableta y móvil.", "El mateix web a l’ordinador, la tauleta i el mòbil.", "The same website on desktop, tablet and phone.")),
]

INTERFAZ = [
    ("Ejemplos de funciones reales", "Exemples de funcions reals", "Examples of real features"),
    ("Ampliar", "Amplia", "Expand"),
    ("Ejemplo anterior", "Exemple anterior", "Previous example"),
    ("Ejemplo siguiente", "Exemple següent", "Next example"),
    ("Abrir esta página en una pestaña nueva", "Obre aquesta pàgina en una pestanya nova", "Open this page in a new tab"),
]
TABLA = INTERFAZ + [fila for t in TARJETAS for fila in (t[5], t[6])]

def _ico(d):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{d}</svg>')

ABRIR = _ico('<path d="M8 16 17 7M9.5 7H17v7.5"/>')
CANDADO = _ico('<rect x="5.5" y="10.5" width="13" height="9" rx="2.2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>')
GLOBO = _ico('<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c5 5.3 5 10.7 0 16M12 4c-5 5.3-5 10.7 0 16"/>')
AMPLIAR = _ico('<path d="M14 5h5v5M19 5l-6 6M10 19H5v-5M5 19l6-6"/>')
IZQ = _ico('<path d="m14.5 6-6 6 6 6"/>')
DER = _ico('<path d="m9.5 6 6 6-6 6"/>')

def visible(url):
    """Dirección tal y como se lee en la barra."""
    return ("banteq.com" + url) if url.startswith("/") else url.split("://", 1)[1].removeprefix("www.").rstrip("/")

def interior():
    e = lambda s: escape(s, quote=True)
    n = len(TARJETAS)
    tarjetas = []
    for i, (archivo, video, proyecto, url, otros, titulo, frase) in enumerate(TARJETAS):
        d = i if i <= n // 2 else i - n  # posición inicial respecto a la central
        propios = "".join(f' data-{k}="{e(v)}"' for k, v in otros.items())
        base = f"/banteq/carrusel/{archivo}"
        v = f'<video muted loop playsinline preload="none" data-src="{base}.mp4" aria-hidden="true" tabindex="-1"></video>' if video else ""
        oculta = "" if d == 0 else ' aria-hidden="true"'
        tab = "" if d == 0 else ' tabindex="-1"'
        tarjetas.append(
            f'<li class="bqc-tarjeta{" bqc-on" if d == 0 else ""}" data-d="{d}"{oculta}>'
            f'<a href="{e(url)}"{propios} data-proyecto="{e(proyecto)}" target="_blank" rel="noopener noreferrer" draggable="false"{tab}>'
            f'<img src="{base}-p.webp" srcset="{base}-p.webp 560w, {base}-g.webp {720 if video else 960}w" sizes="(max-width:809px) 72vw, 430px" '
            f'width="480" height="686" alt="" loading="lazy" decoding="async" draggable="false">{v}'
            f'<span class="bqc-ampliar"><span>{AMPLIAR}<span>{INTERFAZ[1][0]}</span></span></span>'
            f'<span class="bqc-pie"><strong>{e(titulo[0])}</strong><span>{e(frase[0])}</span></span>'
            f'<span class="bqc-lado" aria-hidden="true">{e(titulo[0])}</span></a></li>')
    _, _, proyecto, url, *_ = TARJETAS[0]
    return (
        f'<div class="bqc-nav{"" if url.startswith(("/", "https:")) else " bqc-sin-https"}"><a href="{e(url)}" target="_blank" rel="noopener noreferrer" title="{INTERFAZ[4][0]}">'
        f'<b>{e(proyecto)}</b><span class="bqc-url">{CANDADO}{GLOBO}<span>{e(visible(url))}</span></span><i>{ABRIR}</i></a></div>'
        f'<ul class="bqc-escena">{"".join(tarjetas)}</ul>'
        f'<div class="bqc-flechas"><button type="button" data-bqc-paso="-1" aria-label="{INTERFAZ[2][0]}">{IZQ}</button>'
        f'<button type="button" data-bqc-paso="1" aria-label="{INTERFAZ[3][0]}">{DER}</button></div>'
        '<p class="bqc-voz" aria-live="polite"></p>')

ATRIBUTOS = {"class": "bqc", "id": "ejemplos-web", "role": "region", "aria-roledescription": "carousel", "aria-label": INTERFAZ[0][0]}
