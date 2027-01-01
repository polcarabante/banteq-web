"""Caso ilustrativo de portada. La misma tabla alimenta el HTML y los diccionarios."""
from html import escape

TEXTOS = {
    "titulo": ("¿Por qué hacer un diagnóstico antes de automatizar?", "Per què cal fer un diagnòstic abans d’automatitzar?", "Why review your processes before automating?"),
    "razon": ("Acelerar una tarea puede crear un cuello de botella en la siguiente. Antes de conectar herramientas, comprobamos qué información recibe cada persona y cuánto trabajo puede asumir.", "Accelerar una tasca pot crear un coll d’ampolla a la següent. Abans de connectar eines, comprovem quina informació rep cada persona i quanta feina pot assumir.", "Speeding up one task can create a bottleneck in the next. Before connecting tools, we check what information each person receives and how much work they can handle."),
    "caso": ("Ejemplo ficticio · Reservas por WhatsApp", "Exemple fictici · Reserves per WhatsApp", "Illustrative example · WhatsApp bookings"),
    "pregunta": ("¿Tenéis mesa para dos este viernes?", "Teniu taula per a dues persones aquest divendres?", "Do you have a table for two this Friday?"),
    "antes": ("Sin diagnóstico", "Sense diagnòstic", "Before the review"),
    "bot1": ("La primera mesa libre es dentro de tres meses.", "La primera taula lliure és d’aquí a tres mesos.", "Our next table is available in three months."),
    "fallo": ("El chatbot apunta cada solicitud como reserva. Si alguien pregunta por tres horarios, bloquea tres mesas. Las cancelaciones por teléfono se quedan en la libreta del restaurante.", "El xatbot anota cada petició com a reserva. Si algú pregunta per tres horaris, bloqueja tres taules. Les cancel·lacions per telèfon es queden a la llibreta del restaurant.", "The chatbot books every enquiry. Asking about three times blocks three tables. Phone cancellations only reach the restaurant’s paper diary."),
    "despues": ("Tras el diagnóstico", "Després del diagnòstic", "After the review"),
    "bot2": ("Este viernes hay mesa a las 21:00. ¿Te la reservo?", "Aquest divendres hi ha taula a les 21 h. Te la reservo?", "We have a table this Friday at 9 pm. Shall I book it?"),
    "solucion": ("El equipo reúne las reservas en una sola agenda. Con n8n, el chatbot consulta los turnos y el aforo, reserva solo al recibir confirmación y libera la mesa si el cliente cancela.", "L’equip aplega les reserves en una sola agenda. Amb n8n, el xatbot consulta els torns i l’aforament, reserva només quan rep la confirmació i allibera la taula si el client cancel·la.", "The team uses a single booking calendar. With n8n, the chatbot checks seating times and capacity, books only after confirmation and releases cancelled tables."),
    "entrega": ("¿Qué recibe tu empresa?", "Què rep la teva empresa?", "What does your business receive?"),
    "procesos": ("Diagnóstico de procesos y vulnerabilidades", "Diagnòstic de processos i vulnerabilitats", "Process and risk assessment"),
    "mapa": ("Documentamos quién hace cada tarea, dónde guarda los datos y qué ocurre si falta información o falla una conexión. Este mapa de procesos puede ayudarte a preparar la certificación ISO 9001. Banteq no emite el certificado.", "Documentem qui fa cada tasca, on desa les dades i què passa si falta informació o falla una connexió. Aquest mapa de processos et pot ajudar a preparar la certificació ISO 9001. Banteq no emet el certificat.", "We document who handles each task, where data is stored and what happens if information is missing or a connection fails. This process map can help you prepare for ISO 9001 certification. Banteq does not issue certificates."),
    "oportunidades": ("Diagnóstico de oportunidades de automatización", "Diagnòstic d’oportunitats d’automatització", "Automation opportunities assessment"),
    "plan": ("Ordenamos las mejoras por impacto, esfuerzo y riesgo. Indicamos qué conviene corregir primero, dónde usar IA o n8n y qué debe revisar una persona. Solo implementamos las mejoras que tú elijas.", "Ordenem les millores per impacte, esforç i risc. Indiquem què convé corregir primer, on fer servir IA o n8n i què ha de revisar una persona. Només implementem les millores que triïs.", "We rank improvements by impact, effort and risk. We explain what to fix first, where AI or n8n can help and what needs human review. We only implement the changes you choose."),
}

def caso_html():
    t = {k: escape(v[0]) for k, v in TEXTOS.items()}
    return f"""<section class="bq-consulta">
    <h3>{t['titulo']}</h3><p>{t['razon']}</p>
    <figure><figcaption>{t['caso']}</figcaption><p>{t['pregunta']}</p>
    <div><div><h4>{t['antes']}</h4><blockquote>{t['bot1']}</blockquote><p>{t['fallo']}</p></div>
    <div><h4>{t['despues']}</h4><blockquote>{t['bot2']}</blockquote><p>{t['solucion']}</p></div></div></figure>
    <h3>{t['entrega']}</h3><div><div><h4>{t['procesos']}</h4><p>{t['mapa']}</p></div>
    <div><h4>{t['oportunidades']}</h4><p>{t['plan']}</p></div></div></section>"""
