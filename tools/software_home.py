"""Software de la portada: primero Nara (software_nara.py) y después Atik (2026-12-17)."""
from html import escape

from software_nara import panel as panel_nara

DEMO = "https://demo-banteq-inmobiliario.vercel.app/#demo"
TABLA = [
    ("softwares y apps a medida", "programari i apps a mida", "custom software and apps"),  # 0 (rótulo pedido por Pol, 2026-12-29)
    ("Software que se adapta a tu empresa.", "Programari que s’adapta a la teva empresa.", "Software that adapts to your business."),
    ("Desarrollamos herramientas internas para gestionar clientes, pedidos, inventario y tareas. Tu equipo puede ver qué falta por hacer, quién se encarga y qué ha cambiado sin tener que cruzar correos y hojas de cálculo.",
     "Desenvolupem eines internes per gestionar clients, comandes, inventari i tasques. El teu equip pot veure què falta per fer, qui se n’encarrega i què ha canviat sense haver de creuar correus i fulls de càlcul.",
     "We build internal tools to manage customers, orders, stock and tasks. Your team can see what needs doing, who is responsible and what has changed without piecing together emails and spreadsheets."),
    ("Hablemos de tu proyecto", "Parlem del teu projecte", "Let’s talk about your project"),
    ("Centraliza tus operaciones", "Centralitza les teves operacions", "Centralise your operations"),
    ("Gestiona propiedades, clientes y procesos en un solo lugar.", "Gestiona immobles, clients i processos en un sol lloc.", "Manage properties, clients and processes in one place."),  # 5
    ("Automatiza tareas", "Automatitza tasques", "Automate tasks"),
    ("Reduce trabajo manual y gana tiempo en tu equipo.", "Redueix la feina manual i guanya temps per al teu equip.", "Cut manual work and give your team time back."),
    ("Toma mejores decisiones", "Pren millors decisions", "Make better decisions"),
    ("Analiza datos en tiempo real y detecta nuevas oportunidades.", "Analitza dades en temps real i detecta noves oportunitats.", "Analyse live data and spot new opportunities."),
    ("Ver demo de Atik", "Veure la demo d’Atik", "See the Atik demo"),  # 10
    ("Buscar propiedad, cliente o referencia…", "Cerca un immoble, client o referència…", "Search property, client or reference…"),
    ("Propiedades", "Immobles", "Properties"),
    ("Clientes", "Clients", "Clients"),
    ("Tareas", "Tasques", "Tasks"),
    ("Informes", "Informes", "Reports"),  # 15
    ("Configuración", "Configuració", "Settings"),
    ("Tipo", "Tipus", "Type"),
    ("Ubicación", "Ubicació", "Location"),
    ("Precio", "Preu", "Price"),
    ("Estado", "Estat", "Status"),  # 20
    ("Ático en La Ribera", "Àtic a la Ribera", "Penthouse in La Ribera"),
    ("3 habitaciones · Ascensor", "3 habitacions · Ascensor", "3 bedrooms · Lift"),
    ("Piso en El Centro", "Pis al Centre", "Flat in El Centro"),
    ("2 habitaciones · Reformado", "2 habitacions · Reformat", "2 bedrooms · Renovated"),
    ("Casa en Montjuïc", "Casa a Montjuïc", "House in Montjuïc"),  # 25
    ("4 habitaciones · Jardín", "4 habitacions · Jardí", "4 bedrooms · Garden"),
    ("Piso en Sant Andreu", "Pis a Sant Andreu", "Flat in Sant Andreu"),
    ("3 habitaciones · Terraza", "3 habitacions · Terrassa", "3 bedrooms · Terrace"),
    ("3 habitaciones · 120 m² · Ascensor", "3 habitacions · 120 m² · Ascensor", "3 bedrooms · 120 m² · Lift"),
    ("Evolución de precios", "Evolució de preus", "Price history"),  # 30
    ("Últimos 6 meses", "Últims 6 mesos", "Last 6 months"),
    ("Simulación con datos ficticios", "Simulació amb dades fictícies", "Simulation with sample data"),
    ("Presupuesto del comprador", "Pressupost del comprador", "Buyer’s budget"),
    ("Precio de la vivienda", "Preu de l’habitatge", "Property price"),
    ("Supera el presupuesto en 25.000 €", "Supera el pressupost en 25.000 €", "€25,000 over budget"),  # 35
    ("Nueva coincidencia · 2.000 € por debajo del límite", "Nova coincidència · 2.000 € per sota del límit", "New match · €2,000 under budget"),
    ("Simular bajada de 27.000 €", "Simular una baixada de 27.000 €", "Simulate a €27,000 price drop"),
    ("Restablecer precio", "Restablir el preu", "Reset price"),
    ("Ago", "Ago", "Aug"),
    ("Sep", "Set", "Sep"),
    ("Dic", "Des", "Dec"),
    ("Atik, software para inmobiliarias", "Atik, programari per a immobiliàries", "Atik, software for estate agents"),  # 42
    ("Ordena las viviendas según lo que busca cada comprador. Si una baja de precio y entra en su presupuesto, te avisa.",
     "Ordena els habitatges segons el que busca cada comprador. Si un baixa de preu i entra en el seu pressupost, t’avisa.",
     "It ranks homes by what each buyer is looking for. If one drops in price and comes within their budget, it lets you know."),
]

I = {  # iconos de trazo, 24×24
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 12.5 9 5 9-5M3 16.5l9 5 9-5"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "chart": '<path d="M4 20v-5h3v5zM10.5 20v-9h3v9zM17 20V5h3v15z"/>',
    "home": '<path d="M3 11 12 4l9 7M6 9.5V20h12V9.5M10 20v-5h4v5"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.4 3-5.3 6-5.3s5.4 1.9 6 5.3M16 5.2a3 3 0 0 1 0 5.6M18 14.9c1.6.7 2.7 2.4 3 5.1"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.5M4 12h.5M4 18h.5"/>',
    "bars": '<path d="M5 20v-6M10 20V9M15 20v-8M20 20V5"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M5.5 18.5l1.7-1.7M16.8 7.2l1.7-1.7"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 20.5a2.2 2.2 0 0 0 4 0"/>',
    "user": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c.8-3.6 3.6-5.6 7-5.6s6.2 2 7 5.6"/>',
    "down": '<path d="m7 10 5 5 5-5"/>',
}
def ico(k, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'

EDIFICIO_ICONO = '<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M5 56h54M11 56V23h42v33M18 23V12h27v11M15 12h33M7 23h50M11 39h42M28 56V45h8v11M17 29h6v5h-6zM29 29h6v5h-6zM41 29h6v5h-6zM17 45h6v5h-6zM41 45h6v5h-6zM25 12v11m13-11v11"/></svg>'

# Ilustraciones (no son fotos): cielo, fachada y vegetación con colores distintos por vivienda.
def _miniatura(k, cielo, muro, luz):
    return (f'<svg class="bqs-thumb" viewBox="0 0 80 60" aria-hidden="true"><defs><linearGradient id="bqsC{k}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{cielo}"/><stop offset="1" stop-color="#f3e6d6"/></linearGradient></defs>'
            f'<rect width="80" height="60" fill="url(#bqsC{k})"/><rect y="48" width="80" height="12" fill="#86a37c"/>'
            f'<path d="M12 48V24h40v24z" fill="{muro}"/><path d="M8 24h48v-4H8z" fill="#3b3732"/>'
            f'<path d="M44 48V14h24v34z" fill="{muro}" opacity=".85"/><path d="M41 14h30v-3H41z" fill="#3b3732"/>'
            f'<rect x="16" y="29" width="14" height="10" fill="{luz}"/><rect x="34" y="31" width="7" height="17" fill="#5b4a3a"/>'
            f'<rect x="48" y="19" width="16" height="10" fill="#cfe3ee"/><rect x="48" y="33" width="16" height="10" fill="{luz}"/>'
            f'<circle cx="8" cy="44" r="6" fill="#4f7a4c"/><rect x="7" y="44" width="2" height="6" fill="#4a3a2a"/></svg>')

THUMBS = [("#8ec3e6", "#f4f1ec", "#f0b66f"), ("#b5d3ea", "#e8ddd0", "#f6d39a"),
          ("#9fcbe0", "#f1ece4", "#e9a861"), ("#c4dcec", "#d9cfc2", "#f0c47f")]

FOTO = ('<svg class="bqs-photo" viewBox="0 0 320 156" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>'
        '<linearGradient id="bqsSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9cfe9"/><stop offset="1" stop-color="#efe3d1"/></linearGradient>'
        '<linearGradient id="bqsGlass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d7e8f0"/><stop offset=".55" stop-color="#93aebb"/><stop offset="1" stop-color="#5f7783"/></linearGradient></defs>'
        '<rect width="320" height="156" fill="url(#bqsSky)"/>'
        '<path d="M150 98l14-8 10 5 16-12 14 9 18-7 20 10 22-6 22 9 34-4v22H150z" fill="#b9b2a6" opacity=".7"/>'
        '<path d="M0 30h130v100H0z" fill="#f2efe9"/><path d="M0 22h150v10H0z" fill="#e4e0d8"/>'
        '<path d="M8 40h112v78H8z" fill="url(#bqsGlass)"/><path d="M45 40v78M83 40v78" stroke="#2b2b2b" stroke-width="3"/>'
        '<path d="M0 118h320v38H0z" fill="#d8d1c5"/><path d="M0 118h320" stroke="#bfb7aa" stroke-width="2"/>'
        '<path d="M130 112h190" stroke="#eef3f5" stroke-width="3" opacity=".8"/><path d="M130 100h190v12H130z" fill="#dfeef3" opacity=".35"/>'
        '<path d="M150 128h96a8 8 0 0 1 8 8v8H142v-8a8 8 0 0 1 8-8z" fill="#f4efe6"/><path d="M146 120h104v12H146z" fill="#ebe4d8"/>'
        '<rect x="174" y="116" width="22" height="10" rx="4" fill="#d6cbb9"/><rect x="200" y="116" width="22" height="10" rx="4" fill="#d6cbb9"/>'
        '<path d="M262 140h30l-4 14h-22z" fill="#8c7f70"/><circle cx="277" cy="112" r="18" fill="#5d7f54"/><circle cx="268" cy="102" r="11" fill="#6f9364"/><circle cx="288" cy="104" r="10" fill="#4f7347"/>'
        '<path d="M277 128v14" stroke="#5a4634" stroke-width="3"/></svg>')

def _eur(v, lang):
    return f"€{v:,}" if lang == 2 else f"{v:,}".replace(",", ".") + " €"

def _grafica(lang):
    """Precio del ático en los últimos seis meses (datos ficticios); al simular la bajada, el último punto cae."""
    y = lambda v: 6 + (540 - v) / 60 * 88
    xs = [40 + i * 38 for i in range(6)]
    antes = [486, 490, 497, 505, 513, 525]
    despues = antes[:-1] + [498]
    def linea(vals, cls):
        pts = " ".join(f"{x},{y(v):.1f}" for x, v in zip(xs, vals))
        area = f"M{xs[0]},94 L" + " L".join(f"{x},{y(v):.1f}" for x, v in zip(xs, vals)) + f" L{xs[-1]},94Z"
        return (f'<g class="{cls}"><path d="{area}" fill="url(#bqsArea)"/><polyline points="{pts}" fill="none" stroke="#1d5b4e" stroke-width="1.8" stroke-linejoin="round"/>'
                f'<circle cx="{xs[-1]}" cy="{y(vals[-1]):.1f}" r="3.2" fill="#1d5b4e" stroke="#fff" stroke-width="1.5"/></g>')
    ejes = "".join(f'<text x="0" y="{y(v)+3:.1f}">{_eur(v * 1000, lang)}</text><path d="M34 {y(v):.1f}H232" stroke="#e7ecea"/>' for v in (540, 520, 500, 480))
    return ('<svg class="bqs-chart" viewBox="0 0 236 98" aria-hidden="true"><defs><linearGradient id="bqsArea" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#1d5b4e" stop-opacity=".16"/><stop offset="1" stop-color="#1d5b4e" stop-opacity="0"/></linearGradient></defs>'
            + ejes + linea(antes, "bqs-before") + linea(despues, "bqs-after") + '</svg>')

def interior(lang=0):
    t = [escape(row[lang], quote=False) for row in TABLA]
    ph = escape(TABLA[11][lang])  # el placeholder lo traduce banteq-i18n.js por atributo
    eur = lambda v: _eur(v, lang)
    features = "".join(f'<li>{ico(k)}<div><h4>{t[a]}</h4><p>{t[b]}</p></div></li>'
                       for k, a, b in (("layers", 4, 5), ("bolt", 6, 7), ("chart", 8, 9)))
    menu = "".join(('<li class="on">' if i == 0 else '<li>') + f'{ico(k)}<span>{t[n]}</span></li>'
                   for i, (k, n) in enumerate((("home", 12), ("users", 13), ("list", 14), ("bars", 15), ("gear", 16))))
    filtros = "".join(f'<span>{t[n]}{ico("down")}</span>' for n in (17, 18, 19, 20))
    filas = []
    for i, (nom, det, precio) in enumerate(((21, 22, 525000), (23, 24, 398000), (25, 26, 720000), (27, 28, 410000))):
        p = f'<b class="bqs-before">{eur(precio)}</b><b class="bqs-after">{eur(498000)}</b>' if i == 0 else f'<b>{eur(precio)}</b>'
        filas.append(f'<li>{_miniatura(i, *THUMBS[i])}<div><strong>{t[nom]}</strong><small>{t[det]}</small></div>{p}</li>')
    filas[0] = filas[0].replace("<li>", '<li class="on">', 1)
    meses = "".join(f"<span>{m}</span>" for m in ("Jul", t[39], t[40], "Oct", "Nov", t[41]))
    return f"""<div class="bqs-inner">
<div class="bqs-head">
<div class="bqs-head-l"><div class="bqs-tag"><span>004</span>{t[0]}</div><h2 id="bqs-title">{t[1]}</h2></div>
<div class="bqs-head-r"><p>{t[2]}</p><a class="bqs-primary" href="#hablemos">{t[3]}<span aria-hidden="true">↗</span></a></div>
</div>
{panel_nara(lang)}
<div class="bqs-panel">
<div class="bqs-side-l"><h3 class="bqs-name">{t[42]}</h3><p class="bqs-lead">{t[43]}</p><ul class="bqs-features">{features}</ul>
<a class="bqs-primary" href="{DEMO}" target="_blank" rel="noopener noreferrer">{t[10]}<span aria-hidden="true">↗</span></a></div>
<div class="bqs-app">
<input class="bqs-toggle" type="checkbox" id="bqs-price" aria-controls="bqs-result">
<div class="bqs-bar"><div class="bqs-logo">{ico("home")}<b>ATIK</b><small>by Banteq</small></div>
<div class="bqs-search" aria-hidden="true">{ico("search")}<span>{t[11]}</span></div>
<div class="bqs-icons" aria-hidden="true">{ico("bell")}<i>{ico("user")}</i></div></div>
<div class="bqs-body">
<ul class="bqs-nav" aria-hidden="true">{menu}</ul>
<div class="bqs-list"><h4>{t[12]}</h4><div class="bqs-filters" aria-hidden="true">{filtros}</div><ul>{"".join(filas)}</ul></div>
<div class="bqs-detail">{FOTO}<h4>{t[21]}</h4><small>{t[29]}</small>
<div class="bqs-chart-head"><b>{t[30]}</b><span>{t[31]}{ico("down")}</span></div>{_grafica(lang)}<div class="bqs-months" aria-hidden="true">{meses}</div></div>
<div class="bqs-demo">
<div class="bqs-cap">{t[32]}</div>
<div class="bqs-property"><span class="bqs-ico">{EDIFICIO_ICONO}</span><div><strong>{t[21]}</strong><small>{t[22]}</small></div></div>
<div id="bqs-result" aria-live="polite">
<div class="bqs-row"><span>{t[33]}</span><b>{eur(500000)}</b></div>
<div class="bqs-row"><span>{t[34]}</span><b class="bqs-before">{eur(525000)}</b><b class="bqs-after">{eur(498000)}</b></div>
<div class="bqs-status"><span class="bqs-before">{t[35]}</span><span class="bqs-after">{t[36]}</span></div></div>
<label for="bqs-price"><span class="bqs-before">{t[37]}</span><span class="bqs-after">{t[38]}</span></label>
</div></div></div></div></div>""".replace("\n", "")

# Framer comparte el HTML castellano entre idiomas. Incluimos también los importes de la demo.
TABLA.extend(tuple(_eur(miles * 1000, lang) for lang in range(3))
             for miles in (398, 410, 480, 498, 500, 520, 525, 540, 720))
