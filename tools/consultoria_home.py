"""Consultoría en la portada (2026-12-31): oferta de diagnóstico (#servicios), ejemplo ficticio del
restaurante y preguntas frecuentes propias. Una sola tabla (castellano, catalán, inglés): de aquí
salen el HTML de los tres bloques, sus traducciones y los datos estructurados.

El mismo HTML va en el módulo de la home (dangerouslySetInnerHTML) y en el HTML inicial; en /ca y
/en lo traduce banteq-i18n.js, texto a texto, así que cada nodo de texto es una entrada de TABLA.
"""
from html import escape

ID_OFERTA = "diagnostico-previo"

SERVICIO = "Consultoría de IA y automatización para empresas"
SERVICIO_DESC = "Primero revisamos cómo trabajáis, dónde están los datos y qué puede fallar. Después decidís qué automatizar."

OFERTA_TITULO = ("Diagnóstico antes de automatizar", "Diagnòstic abans d'automatitzar", "Assessment before automation")
REVISAMOS = ("Qué revisamos", "Què revisem", "What we review")
REVISAMOS_ITEMS = [
    (("Procesos:", "Processos:", "Processes:"),
     ("pasos, responsables, esperas y errores.", "passos, responsables, esperes i errors.", "steps, owners, waiting times and errors.")),
    (("Información:", "Informació:", "Information:"),
     ("dónde está, quién la usa y qué está duplicado.", "on és, qui la fa servir i què està duplicat.", "where it is, who uses it and what is duplicated.")),
    (("Vulnerabilidades:", "Vulnerabilitats:", "Vulnerabilities:"),
     ("accesos compartidos, copias de seguridad y tareas que dependen de una sola persona.",
      "accessos compartits, còpies de seguretat i tasques que depenen d'una sola persona.",
      "shared logins, backups and tasks that depend on a single person.")),
]
REVISAMOS_NOTA = ("No es una prueba de intrusión ni una auditoría de seguridad certificada.",
                  "No és una prova d'intrusió ni una auditoria de seguretat certificada.",
                  "It is not a penetration test or a certified security audit.")
RECIBES = ("Qué recibes", "Què reps", "What you receive")
RECIBES_ITEMS = [
    ("Procesos documentados.", "Processos documentats.", "Documented processes."),
    ("Mapa de información y riesgos.", "Mapa d'informació i riscos.", "A map of your information and risks."),
    ("Oportunidades ordenadas por impacto y esfuerzo.", "Oportunitats ordenades per impacte i esforç.", "Opportunities ranked by impact and effort."),
]
DESPUES = ("Qué pasa después", "Què passa després", "What happens next")
DESPUES_TEXTOS = [
    ("Puedes aplicarlo con tu equipo, con otro proveedor o con Banteq.", "Pots aplicar-lo amb el teu equip, amb un altre proveïdor o amb Banteq.",
     "You can put it into practice with your own team, with another provider or with Banteq."),
    ("La implementación es opcional y se presupuesta aparte.", "La implementació és opcional i es pressuposta a part.", "Implementation is optional and quoted separately."),
]
ISO = ("La documentación puede servirte para preparar ISO 9001. Banteq no certifica: la certificación la concede una entidad independiente.",
       "La documentació et pot servir per preparar la ISO 9001. Banteq no certifica: la certificació la concedeix una entitat independent.",
       "The documentation can help you prepare for ISO 9001. Banteq does not certify: certification is granted by an independent body.")
BOTON = ("Pedir diagnóstico", "Demanar diagnòstic", "Request an assessment")

CASO_TITULO = ("Automatizar un atasco solo lo acelera", "Automatitzar un embús només l'accelera", "Automating a bottleneck only speeds it up")
CASO_ROTULO = ("Ejemplo ilustrativo · restaurante ficticio", "Exemple il·lustratiu · restaurant fictici", "Illustrative example · fictional restaurant")
ANTES = ("Antes · Sin diagnóstico", "Abans · Sense diagnòstic", "Before · No assessment")
ENCONTRO = ("Qué encontró el diagnóstico", "Què va trobar el diagnòstic", "What the assessment found")
LUEGO = ("Después · Con diagnóstico", "Després · Amb diagnòstic", "After · With an assessment")
CLIENTE = ("Cliente:", "Client:", "Customer:")
ASISTENTE = ("Asistente:", "Assistent:", "Assistant:")
PIDE = ("Hola, ¿tenéis mesa para 4 este sábado a las 21:00?", "Hola, teniu taula per a 4 aquest dissabte a les 21:00?", "Hi, do you have a table for 4 this Saturday at 9 pm?")
CHAT_ANTES = [
    (CLIENTE, PIDE),
    (ASISTENTE, ("Este sábado está completo. La primera mesa libre es dentro de tres meses. ¿Te la reservo?",
                 "Aquest dissabte està complet. La primera taula lliure és d'aquí a tres mesos. Te la reservo?",
                 "This Saturday is fully booked. The first free table is in three months. Shall I book it for you?")),
    (CLIENTE, ("¿Tres meses? Déjalo, gracias.", "Tres mesos? Deixa-ho, gràcies.", "Three months? Never mind, thanks.")),
]
CHAT_DESPUES = [
    (CLIENTE, PIDE),
    (ASISTENTE, ("Sí, tengo una mesa para 4. ¿Te la confirmo?", "Sí, tinc una taula per a 4. Te la confirmo?", "Yes, I have a table for 4. Shall I confirm it?")),
    (CLIENTE, ("Sí, a nombre de Laura.", "Sí, a nom de Laura.", "Yes, under the name Laura.")),
    (ASISTENTE, ("Confirmada, Laura. Si no puedes venir, escribe ANULAR y liberamos la mesa.",
                 "Confirmada, Laura. Si no pots venir, escriu ANUL·LAR i alliberem la taula.",
                 "Confirmed, Laura. If you can't make it, reply CANCEL and we'll free up the table.")),
]
CAUSA = ("Causa", "Causa", "Cause")
CAUSA_TEXTO = ("Cada fecha consultada bloqueaba una mesa, aunque nadie confirmara. Al cambiar de día o anular, no se liberaba. El asistente respondía más rápido y llenaba antes la agenda de reservas fantasma.",
               "Cada data consultada bloquejava una taula, encara que ningú confirmés. En canviar de dia o anul·lar, no s'alliberava. L'assistent responia més ràpid i omplia abans l'agenda de reserves fantasma.",
               "Every date a customer asked about blocked a table, even if nobody confirmed. Changing the day or cancelling did not free it. The assistant replied faster, so it filled the diary with phantom bookings sooner.")
CAMBIO = ("Cambio", "Canvi", "Change")
CAMBIO_ITEMS = [
    ("Bloqueo temporal que caduca sin confirmación.", "Bloqueig temporal que caduca sense confirmació.", "A temporary hold that expires if it is not confirmed."),
    ("Liberación automática al cambiar o anular.", "Alliberament automàtic en canviar o anul·lar.", "Tables are freed automatically when a booking is changed or cancelled."),
    ("Revisión humana de los bloqueos antiguos.", "Revisió humana dels bloquejos antics.", "A person reviews the old holds."),
]

PREGUNTAS = [
    (("¿Qué incluye el diagnóstico?", "Què inclou el diagnòstic?", "What does the assessment include?"),
     ("La revisión de procesos, información y vulnerabilidades, y una lista de oportunidades priorizadas.",
      "La revisió de processos, informació i vulnerabilitats, i una llista d'oportunitats prioritzades.",
      "A review of processes, information and vulnerabilities, and a prioritised list of opportunities.")),
    (("¿Obliga a implementar?", "Obliga a implementar?", "Do we have to implement it?"),
     ("No. Tú decides si lo aplicas y con quién.", "No. Tu decideixes si l'apliques i amb qui.", "No. You decide whether to go ahead and with whom.")),
    (("¿Banteq certifica ISO 9001?", "Banteq certifica la ISO 9001?", "Does Banteq certify ISO 9001?"),
     ("No. La documentación puede ayudarte a prepararla; certifica una entidad independiente.",
      "No. La documentació et pot ajudar a preparar-la; certifica una entitat independent.",
      "No. The documentation can help you prepare for it; an independent body grants the certification.")),
    (("¿Es una auditoría de seguridad?", "És una auditoria de seguretat?", "Is it a security audit?"),
     ("No. Señala riesgos de organización y accesos; no es una prueba de intrusión.",
      "No. Assenyala riscos d'organització i accessos; no és una prova d'intrusió.",
      "No. It points out organisational and access risks; it is not a penetration test.")),
]

TABLA = [
    (SERVICIO, "Consultoria d'IA i automatització per a empreses", "AI and automation consulting for businesses"),
    OFERTA_TITULO, REVISAMOS, *(x for par in REVISAMOS_ITEMS for x in par), REVISAMOS_NOTA, RECIBES, *RECIBES_ITEMS,
    DESPUES, *DESPUES_TEXTOS, ISO,
    CASO_TITULO, CASO_ROTULO, ANTES, ENCONTRO, LUEGO, CLIENTE, ASISTENTE, PIDE,
    *(m for _, m in CHAT_ANTES[1:] + CHAT_DESPUES[1:]), CAUSA, CAUSA_TEXTO, CAMBIO, *CAMBIO_ITEMS,
    *(x for par in PREGUNTAS for x in par),
]


def _t(fila):
    return escape(fila[0], quote=False)


def _ul(items, clase="bq-of-lista"):
    return f'<ul class="{clase}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def oferta():
    revisa = _ul(f"<b>{_t(a)}</b> <span>{_t(b)}</span>" for a, b in REVISAMOS_ITEMS)
    despues = "".join(f"<p>{_t(x)}</p>" for x in DESPUES_TEXTOS)
    return (f'<h2>{_t(OFERTA_TITULO)}</h2><div class="bq-of-rejilla">'
            f'<div class="bq-of-caja"><h3>{_t(REVISAMOS)}</h3>{revisa}<p class="bq-of-nota">{_t(REVISAMOS_NOTA)}</p></div>'
            f'<div class="bq-of-caja"><h3>{_t(RECIBES)}</h3>{_ul(map(_t, RECIBES_ITEMS))}</div>'
            f'<div class="bq-of-caja"><h3>{_t(DESPUES)}</h3>{despues}</div></div>'
            f'<div class="bq-of-pie"><p><b>ISO 9001</b> <span>{_t(ISO)}</span></p>'
            f'<a class="bq-of-boton" href="#hablemos">{_t(BOTON)}</a></div>')


def _chat(mensajes):
    return '<ol class="bq-at-chat">' + "".join(
        f'<li class="{"bq-at-cliente" if quien is CLIENTE else "bq-at-asistente"}"><b>{_t(quien)}</b> <span>{_t(texto)}</span></li>'
        for quien, texto in mensajes) + "</ol>"


def caso():
    return ('<div class="bq-demos bq-at">'
            f'<div class="bq-at-cab"><p class="bq-at-rotulo">{_t(CASO_ROTULO)}</p><h2 id="bq-at-titulo">{_t(CASO_TITULO)}</h2></div>'
            '<div class="bq-at-rejilla">'
            f'<div class="bq-dm bq-at-paso"><h3>{_t(ANTES)}</h3>{_chat(CHAT_ANTES)}</div>'
            f'<div class="bq-dm bq-at-paso bq-at-causa"><h3>{_t(ENCONTRO)}</h3><h4>{_t(CAUSA)}</h4><p>{_t(CAUSA_TEXTO)}</p>'
            f'<h4>{_t(CAMBIO)}</h4>{_ul(map(_t, CAMBIO_ITEMS))}</div>'
            f'<div class="bq-dm bq-at-paso"><h3>{_t(LUEGO)}</h3>{_chat(CHAT_DESPUES)}</div></div></div>')


def preguntas_html(desde):
    """Continúa la numeración del acordeón de la plantilla con <details> nativos."""
    return "".join(f'<details><summary><i aria-hidden="true">{n}</i><span>{_t(q)}</span></summary><p>{_t(r)}</p></details>'
                   for n, (q, r) in enumerate(PREGUNTAS, desde))


def faq():
    return [(q[0], r[0]) for q, r in PREGUNTAS]
