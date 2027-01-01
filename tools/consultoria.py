"""Caso ilustrativo de portada. La misma tabla alimenta el HTML y los diccionarios."""
from html import escape

TEXTOS = {
    "titulo": ("¿Por qué hacer un diagnóstico antes de automatizar?", "Per què cal fer un diagnòstic abans d’automatitzar?", "Why review your processes before automating?"),
    "razon": ("Acelerar una tarea puede crear un cuello de botella en la siguiente. Antes de conectar herramientas, comprobamos qué información recibe cada persona y cuánto trabajo puede asumir.", "Accelerar una tasca pot crear un coll d’ampolla a la següent. Abans de connectar eines, comprovem quina informació rep cada persona i quanta feina pot assumir.", "Speeding up one task can create a bottleneck in the next. Before connecting tools, we check what information each person receives and how much work they can handle."),
    "caso": ("Ejemplo ficticio · Pedidos en una distribuidora", "Exemple fictici · Comandes en una distribuïdora", "Illustrative example · Orders at a distributor"),
    "pregunta": ("¿Podéis entregarnos 500 unidades este viernes?", "Ens podeu entregar 500 unitats aquest divendres?", "Can you deliver 500 units this Friday?"),
    "antes": ("Sin diagnóstico", "Sense diagnòstic", "Before the review"),
    "bot1": ("«Sí, el viernes recibiréis las 500 unidades.»", "«Sí, divendres rebreu les 500 unitats.»", "“Yes, you’ll receive all 500 units on Friday.”"),
    "fallo": ("El sistema confirma el pedido porque hay 600 unidades en el almacén. Cuando el equipo prepara el envío, descubre que Comercial ya había reservado 300 para otro cliente en una hoja de cálculo.", "El sistema confirma la comanda perquè hi ha 600 unitats al magatzem. Quan l’equip prepara l’enviament, descobreix que Comercial ja n’havia reservat 300 per a un altre client en un full de càlcul.", "The system confirms the order because there are 600 units in the warehouse. When the team prepares the shipment, they discover that Sales had already reserved 300 for another customer in a spreadsheet."),
    "despues": ("Tras el diagnóstico", "Després del diagnòstic", "After the review"),
    "bot2": ("«Podemos entregar 300 el viernes y 200 el martes. ¿Os encaja?»", "«En podem entregar 300 divendres i 200 dimarts. Us va bé?»", "“We can deliver 300 on Friday and 200 on Tuesday. Does that work for you?”"),
    "solucion": ("El diagnóstico revela que Comercial y Almacén usan registros distintos. El equipo unifica las reservas y n8n comprueba las unidades disponibles y la próxima reposición antes de confirmar la entrega.", "El diagnòstic revela que Comercial i Magatzem fan servir registres diferents. L’equip unifica les reserves i n8n comprova les unitats disponibles i la pròxima reposició abans de confirmar l’entrega.", "The review reveals that Sales and the warehouse use separate records. The team brings all reservations together, and n8n checks available units and the next restock before confirming delivery."),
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
