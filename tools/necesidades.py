"""Selector de necesidades de la portada: «¿Qué quieres resolver primero?» (2026-12-05).

Va justo después del hero (antes de «Quiénes somos»). Tres tarjetas, una por línea de Banteq
Digital (automatización de procesos, software privado a medida de uso interno y diseño web), cada una
con la necesidad tal como la diría el cliente, la solución, una maqueta pequeña de antes/después
conectada a una tarea real, un ejemplo, el enlace a la página del servicio, una demostración o
proyecto que ya existe y un WhatsApp con el mensaje de esa necesidad (/whatsapp/… en vercel.json:
el número no va en el HTML). Debajo, ejemplos por sector que enlazan solo a páginas que existen.

build.py (apply_necesidades_home) pone el mismo HTML en el módulo de la home
(dangerouslySetInnerHTML: React no lo toca al hidratar) y en el HTML inicial. En /ca y /en,
banteq-i18n.js traduce cada texto (textos_home.py: cada nodo de texto tiene que estar allí tal cual)
y lleva cada enlace a su página en ese idioma. Las maquetas se animan solo mientras se ven
(banteq.js, montarNecesidades; aspecto en banteq.css, «Selector de necesidades»); sin JavaScript o
con «reducir movimiento» se ve el estado final, quieto.

Sin cifras de ahorro, sin promesas y sin clientes nuevos: los datos de las maquetas son de ejemplo.
"""
import html

esc = html.escape

TITULO = ("por dónde empezar", "¿Qué quieres resolver primero?",
          "Tres formas de digitalizar tu pyme. Elige la que más se parece a tu día a día.")
WHATSAPP = "Consultar por WhatsApp"

# Iconos de trazo (24 × 24), heredan el color del texto.
_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{}</svg>'
ICONOS = {
    "correo": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    "hoja": '<rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M4 9h16M4 15h16M10 3v18"/>',
    "campana": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "flecha": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chat": '<path d="M20 11.5a8 8 0 0 1-11.6 7.1L4 20l1.4-4.2A8 8 0 1 1 20 11.5z"/>',
}


def icono(nombre):
    return _SVG.format(ICONOS[nombre])


def _maqueta_automatizar():
    return (
        '<div class="bq-nc-lado bq-nc-antes"><span class="bq-nc-rot">Antes</span>'
        f'<div class="bq-nc-doc"><span class="bq-nc-ico">{icono("correo")}</span>'
        '<span class="bq-nc-txt"><b>Pedido 2481</b><small>12 cajas · por correo</small></span></div></div>'
        '<span class="bq-nc-flujo"><span class="bq-nc-punto"></span></span>'
        '<div class="bq-nc-lado bq-nc-despues"><span class="bq-nc-rot">Después</span>'
        '<div class="bq-nc-tabla bq-nc-a1"><span class="bq-nc-tabla-cab">ERP</span>'
        '<span class="bq-nc-fila"><span>2481 · 12 cajas</span>'
        f'<em class="bq-nc-ok bq-nc-a2">{icono("check")}Registrado</em></span></div>'
        f'<span class="bq-nc-aviso bq-nc-a3">{icono("check")}Confirmación enviada</span></div>'
    )


def _maqueta_software():
    hojas = "".join(f'<span class="bq-nc-hoja">{icono("hoja")}{esc(n)}</span>'
                    for n in ("clientes.xlsx", "stock.xlsx", "pedidos.xlsx"))
    roles = "".join(
        f'<span class="bq-nc-rol bq-nc-a{k + 1}"><b>{esc(rol)}</b><span>{esc(permiso)}</span></span>'
        for k, (rol, permiso) in enumerate((("Dirección", "ve todo"), ("Comercial", "edita clientes"), ("Almacén", "edita stock"))))
    return (
        f'<div class="bq-nc-lado bq-nc-antes"><span class="bq-nc-rot">Antes</span><div class="bq-nc-hojas">{hojas}</div></div>'
        '<span class="bq-nc-flujo"><span class="bq-nc-punto"></span></span>'
        '<div class="bq-nc-lado bq-nc-despues"><span class="bq-nc-rot">Después</span>'
        f'<div class="bq-nc-panel"><span class="bq-nc-tabla-cab">Panel interno</span>{roles}</div></div>'
    )


def _maqueta_web():
    return (
        '<div class="bq-nc-lado bq-nc-antes"><span class="bq-nc-rot">Antes</span>'
        '<div class="bq-nc-form"><b>Pide presupuesto</b><i></i><i></i>'
        '<span class="bq-nc-boton">Enviar</span></div></div>'
        '<span class="bq-nc-flujo"><span class="bq-nc-punto"></span></span>'
        '<div class="bq-nc-lado bq-nc-despues"><span class="bq-nc-rot">Después</span>'
        f'<div class="bq-nc-noti bq-nc-a1"><span class="bq-nc-ico">{icono("campana")}</span>'
        '<span class="bq-nc-txt"><b>Nueva solicitud</b><small>Aviso al equipo · ahora</small></span></div>'
        f'<span class="bq-nc-aviso bq-nc-a2">{icono("check")}Registrada</span></div>'
    )


# (clave, necesidad, solución, maqueta, ejemplo, (texto, destino) principal, (texto, destino) secundario, WhatsApp)
NECESIDADES = [
    ("automatizar", "Repito las mismas tareas cada día", "Automatizar pedidos y citas", _maqueta_automatizar,
     "un pedido que llega por correo se registra solo en el ERP y el cliente recibe la confirmación.",
     ("Ver automatización de procesos", "/automatizacion-procesos"),
     ("Probar la demo de facturas", "/automatizaciones/facturas"),
     "/whatsapp/automatizar"),
    ("software", "Tengo la información repartida en varios Excel", "Software privado de uso interno", _maqueta_software,
     "clientes, stock y pedidos en un solo panel; cada persona ve y edita solo lo que le permite su rol.",
     ("Ver software a medida", "/software-a-medida"),
     ("Probar la demo de informes", "/automatizaciones/informes"),
     "/whatsapp/software"),
    ("web", "Quiero captar más clientes", "Diseño y renovación web", _maqueta_web,
     "una web clara que explica lo que haces, y cada solicitud del formulario llega al momento a tu equipo.",
     ("Ver diseño web", "/desarrollo-web"),
     ("Ver proyectos reales", "/proyectos"),
     "/whatsapp/web"),
]

# Franja de la Fórmula Banteq bajo las tres tarjetas (2026-12-10, pedida por Pol): quien ya tiene web
# ve la oferta vigente y llega a /mantenimiento-web (banteq-i18n la lleva a /ca/manteniment-web y
# /en/web-maintenance). Condiciones en el aviso legal, apartado 5: no ampliarlas aquí.
# (sello, texto, texto del enlace, destino)
OFERTA = ("Fórmula Banteq", "Creamos o rediseñamos tu web informativa. Si en el primer año dos negocios que nos recomiendes contratan un servicio, el desarrollo es gratis. Con uno cuesta 100 € y sin ninguno, 200 €. Cuota mínima de mantenimiento de 35 €/mes con 12 meses de permanencia. Precios sin IVA.", "Ver condiciones de la oferta", "/mantenimiento-web")

# Ejemplos por sector: solo casos y páginas que ya existen (sin páginas nuevas ni clientes inventados).
SECTORES = ("Ejemplos por sector:", [
    ("industria: web en cinco idiomas (Margon)", "/proyectos/margon"),
    ("inversión inmobiliaria: web con formularios (RentUp Capital)", "/proyectos/rentup-capital"),
    ("distribución: facturas de proveedor al ERP", "/automatizaciones/facturas"),
    ("restaurantes y clínicas: reservas y citas", "#servicios"),
])


def tarjeta(clave, necesidad, solucion, maqueta, ejemplo, principal, secundario, whatsapp):
    return (
        f'<li class="bq-nc-tarjeta" data-linea="{clave}">'
        f'<p class="bq-nc-necesidad">{esc(necesidad)}</p>'
        f'<h3 class="bq-nc-solucion">{esc(solucion)}</h3>'
        f'<div class="bq-nc-prueba" aria-hidden="true">{maqueta()}</div>'
        f'<p class="bq-nc-ejemplo"><b>Ejemplo:</b> {esc(ejemplo)}</p>'
        '<div class="bq-nc-acciones">'
        f'<a class="bq-nc-principal" href="{principal[1]}">{esc(principal[0])}{icono("flecha")}</a>'
        f'<a class="bq-nc-secundario" href="{secundario[1]}">{esc(secundario[0])}</a>'
        f'<a class="bq-nc-wa" href="{whatsapp}" target="_blank" rel="noopener">{icono("chat")}{esc(WHATSAPP)}</a>'
        '</div></li>'
    )


def oferta_html():
    sello, texto, enlace, destino = OFERTA
    return (
        '<div class="bq-nc-oferta">'
        f'<span class="bq-nc-oferta-sello">{esc(sello)}</span>'
        f'<p class="bq-nc-oferta-texto">{esc(texto)}</p>'
        f'<a class="bq-nc-oferta-enlace" href="{destino}">{esc(enlace)}{icono("flecha")}</a>'
        '</div>'
    )


def seccion_html():
    """Contenido de la sección (va dentro de <section class="bq-nc">)."""
    rotulo, titulo, sub = TITULO
    tarjetas = "".join(tarjeta(*n) for n in NECESIDADES)
    texto, enlaces = SECTORES
    sectores = (chr(160) + "· ").join(f'<a href="{d}">{esc(t)}</a>' for t, d in enlaces)
    h = (
        '<div class="bq-nc-in">'
        f'<div class="bq-nc-cab"><p class="bq-nc-rotulo">{esc(rotulo)}</p>'
        f'<h2 id="bq-nc-titulo">{esc(titulo)}</h2><p class="bq-nc-sub">{esc(sub)}</p></div>'
        f'<ul class="bq-nc-rejilla">{tarjetas}</ul>'
        f'{oferta_html()}'
        f'<p class="bq-nc-sectores">{esc(texto)} {sectores}</p>'
        '</div>'
    )
    assert "`" not in h and "${" not in h and "\\" not in h, "el HTML del selector no puede ir en un template de JS"
    return h

