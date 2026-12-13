"""Caso interactivo de software interno para la portada."""
from html import escape

DEMO = "https://demo-banteq-inmobiliario.vercel.app/#demo"
TABLA = [
    ("software a medida", "programari a mida", "custom software"),
    ("Software a medida para organizar el trabajo de tu equipo", "Programari a mida per organitzar la feina del teu equip", "Custom software to organise your team’s work"),
    ("Desarrollamos herramientas internas para gestionar clientes, pedidos, inventario y tareas. Tu equipo puede ver qué falta por hacer, quién se encarga y qué ha cambiado sin tener que cruzar correos y hojas de cálculo.",
     "Desenvolupem eines internes per gestionar clients, comandes, inventari i tasques. El teu equip pot veure què falta per fer, qui se n’encarrega i què ha canviat sense haver de creuar correus i fulls de càlcul.",
     "We build internal tools to manage customers, orders, stock and tasks. Your team can see what needs doing, who is responsible and what has changed without piecing together emails and spreadsheets."),
    ("Una agencia guarda los requisitos de cada comprador y compara viviendas en un solo panel. Si un piso que descartó por precio entra en su presupuesto, el agente recibe un aviso y puede retomar la conversación con el cliente.",
     "Una agència desa els requisits de cada comprador i compara habitatges en un sol tauler. Si un pis que havia descartat pel preu entra dins del pressupost, l’agent rep un avís i pot reprendre la conversa amb el client.",
     "An agency saves each buyer’s requirements and compares homes in one dashboard. When a property becomes affordable, the agent receives an alert and can get back in touch with the buyer."),
    ("Abrir demo inmobiliaria", "Obrir la demo immobiliària", "Open property demo"),
    ("Ver cómo desarrollamos tu software", "Com desenvolupem el teu programari", "How we build your software"),
    ("Simulación con datos ficticios", "Simulació amb dades fictícies", "Simulation with sample data"),
    ("Ático en La Ribera", "Àtic a la Ribera", "Penthouse in La Ribera"),
    ("3 habitaciones · Ascensor", "3 habitacions · Ascensor", "3 bedrooms · Lift"),
    ("Presupuesto del comprador", "Pressupost del comprador", "Buyer’s budget"),
    ("Precio de la vivienda", "Preu de l’habitatge", "Property price"),
    ("Supera el presupuesto en 25.000 €", "Supera el pressupost en 25.000 €", "€25,000 over budget"),
    ("Nueva coincidencia · 2.000 € por debajo del límite", "Nova coincidència · 2.000 € per sota del límit", "New match · €2,000 under budget"),
    ("Simular bajada de 27.000 €", "Simular una baixada de 27.000 €", "Simulate a €27,000 price drop"),
    ("Restablecer precio", "Restablir el preu", "Reset price"),
]
def interior(lang=0):
    t = [escape(row[lang],quote=False) for row in TABLA]
    service = ['/software-a-medida','/ca/programari-a-mida','/en/custom-software'][lang]
    limit, high, low = ('500.000 €','525.000 €','498.000 €') if lang!=2 else ('€500,000','€525,000','€498,000')
    return f"""<div class="bqs-inner">
<div class="bqs-top"><div class="bqs-tag"><span>004</span>{t[0]}</div>
<h2 id="bqs-title">{t[1]}</h2><p>{t[2]}</p></div>
<div class="bqs-layout">
<div class="bqs-copy"><h3>Banteq Inmobiliaria</h3><p>{t[3]}</p>
<a class="bqs-primary" href="{DEMO}" target="_blank" rel="noopener noreferrer">{t[4]}<span aria-hidden="true">↗</span></a>
<a class="bqs-more" href="{service}">{t[5]}<span aria-hidden="true">→</span></a></div>
<div class="bqs-scene"><div class="bqs-demo">
<div class="bqs-cap">{t[6]}</div>
<div class="bqs-property"><svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M5 56h54M11 56V23h42v33M18 23V12h27v11M15 12h33M7 23h50M11 39h42M28 56V45h8v11M17 29h6v5h-6zM29 29h6v5h-6zM41 29h6v5h-6zM17 45h6v5h-6zM41 45h6v5h-6zM25 12v11m13-11v11"/></svg>
<div><strong>{t[7]}</strong><small>{t[8]}</small></div></div>
<input class="bqs-toggle" type="checkbox" id="bqs-price" aria-controls="bqs-result">
<div id="bqs-result" aria-live="polite">
<div class="bqs-row"><span>{t[9]}</span><b>{limit}</b></div>
<div class="bqs-row"><span>{t[10]}</span><b class="bqs-before">{high}</b><b class="bqs-after">{low}</b></div>
<div class="bqs-status"><span class="bqs-before">{t[11]}</span><span class="bqs-after">{t[12]}</span></div></div>
<label for="bqs-price"><span class="bqs-before">{t[13]}</span><span class="bqs-after">{t[14]}</span></label>
</div></div></div></div>""".replace("\n","")
