"""Panel de «Nara by Banteq» (consultas de psicología) para la sección de software de la portada, 2026-12-28.

Va antes que el de Atik. Datos ficticios. El interruptor muestra lo que hace la aplicación: la
paciente decide qué apartados de su historia ve su psicóloga. El mensaje central (Pol, 2026-12-29): al
cambiar de psicólogo no hay que volver a contarlo todo; en la demo, el paciente comparte por enlace.
"""
from html import escape

DEMO = "https://nara-banteq.vercel.app/"
TABLA = [
    ("Nara, software para psicólogos", "Nara, programari per a psicòlegs", "Nara, software for psychologists"),  # 0
    ("La consulta, en orden", "La consulta, en ordre", "A practice in order"),
    ("Agenda, fichas de pacientes y notas privadas en un solo lugar.", "Agenda, fitxes de pacients i notes privades en un sol lloc.", "Diary, patient records and private notes in one place."),
    ("Dar el paso cuesta menos", "Fer el pas costa menys", "Taking the first step is easier"),
    ("Tu paciente llega con su historia ya escrita. Elige qué comparte y puede retirarlo cuando quiera.", "El teu pacient arriba amb la seva història ja escrita. Tria què comparteix i ho pot retirar quan vulgui.", "Your patient arrives with their history already written. They choose what to share and can withdraw it at any time."),
    ("Cobros y bonos al día", "Cobraments i abonaments al dia", "Payments and session packs up to date"),  # 5
    ("Sesiones que quedan, pagos pendientes y avisos antes de que venzan.", "Sessions que queden, pagaments pendents i avisos abans que vencin.", "Sessions left, outstanding payments and reminders before they fall due."),
    ("Ver demo de Nara", "Veure la demo de Nara", "See the Nara demo"),
    ("Hoy", "Avui", "Today"),
    ("Agenda", "Agenda", "Diary"),
    ("Pacientes", "Pacients", "Patients"),  # 10
    ("Ingresos", "Ingressos", "Income"),
    ("Preguntas", "Preguntes", "Questions"),
    ("Tu día", "El teu dia", "Your day"),
    ("Individual · 50 min", "Individual · 50 min", "Individual · 50 min"),
    ("Pareja · 75 min", "Parella · 75 min", "Couple · 75 min"),  # 15
    ("En línea · 50 min", "En línia · 50 min", "Online · 50 min"),
    ("Hugo y Vera", "Hugo i Vera", "Hugo and Vera"),
    ("Bono de 5 sesiones", "Abonament de 5 sessions", "Pack of 5 sessions"),
    ("Quedan 2 sesiones", "Queden 2 sessions", "2 sessions left"),
    ("Simulación con datos ficticios", "Simulació amb dades fictícies", "Simulation with sample data"),  # 20 (igual que en Atik)
    ("Lo que comparte Elena", "El que comparteix l’Elena", "What Elena shares"),
    ("Motivo de consulta", "Motiu de consulta", "Reason for the visit"),
    ("Sueño y descanso", "Son i descans", "Sleep and rest"),
    ("Compartido", "Compartit", "Shared"),
    ("Privado", "Privat", "Private"),  # 25
    ("Su psicóloga no ve este apartado", "La seva psicòloga no veu aquest apartat", "Her psychologist cannot see this section"),
    ("Me despierto varias noches a la semana.", "Em desperto diverses nits a la setmana.", "I wake up several nights a week."),
    ("Compartir también el sueño", "Compartir també el son", "Share sleep as well"),
    ("Retirar el acceso", "Retirar l’accés", "Withdraw access"),
    ("Qué incluye el software para psicólogos", "Què inclou el programari per a psicòlegs", "What the software for psychologists includes"),  # 30
    ("Cambiar de psicólogo ya no obliga a remover el pasado y contarlo todo otra vez desde cero.", "Canviar de psicòleg ja no obliga a remoure el passat i explicar-ho tot una altra vegada des de zero.", "Changing psychologist no longer means going back over the past and telling it all again from the beginning."),
    ("La escribió una vez. Ahora se la enseña a su nueva psicóloga.", "La va escriure una vegada. Ara l’ensenya a la seva nova psicòloga.", "She wrote it once. Now she is showing it to her new psychologist."),
]

I = {  # iconos de trazo, 24×24
    "logo": '<path d="M12 20v-9M12 13.5C7.5 13.500 5.500 10 5.500 6c4 0 6.500 2.200 6.500 7.500ZM12 15.500c0-3.700 2.200-5.700 6.500-5.700 0 3.700-2.200 5.700-6.500 5.700Z"/>',
    "cal": '<path d="M4 6h16v14H4zM4 10h16M8 3.500V7M16 3.500V7"/>',
    "lock": '<path d="M6 11h12v9H6zM8.500 11V8a3.500 3.500 0 0 1 7 0v3"/>',
    "card": '<path d="M3.500 6h17v12h-17zM3.500 10h17M7 14.500h4"/>',
    "home": '<path d="M4 11l8-7 8 7M6 9.500V20h12V9.500"/>',
    "users": '<circle cx="9" cy="8" r="3.200"/><path d="M3 20c.6-3.400 3-5.300 6-5.300s5.400 1.900 6 5.300M16 5.200a3 3 0 0 1 0 5.600M18 14.900c1.600.7 2.700 2.400 3 5.100"/>',
    "ask": '<path d="M4 5h16v11h-8l-4 4v-4H4zM8 9h8M8 12h5"/>',
    "check": '<path d="m5 12.500 4.500 4.500L19 7.500"/>',
}
def ico(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'

def panel(lang=0):
    t = [escape(row[lang], quote=False) for row in TABLA]
    puntos = "".join(f'<li>{ico(k)}<div><h4>{t[a]}</h4><p>{t[b]}</p></div></li>'
                     for k, a, b in (("cal", 1, 2), ("lock", 3, 4), ("card", 5, 6)))
    menu = "".join(('<li class="on">' if i == 0 else '<li>') + f'{ico(k)}<span>{t[n]}</span></li>'
                   for i, (k, n) in enumerate((("home", 8), ("cal", 9), ("users", 10), ("card", 11), ("ask", 12))))
    dia = "".join(f'<li{c}><b>{h}</b><div><strong>{n}</strong><small>{d}</small></div>{x}</li>' for h, n, d, c, x in (
        ("09:30", "Elena R.", t[14], "", ico("check")), ("11:00", t[17], t[15], ' class="on"', ""), ("17:15", "Tomás L.", t[16], "", "")))
    return f"""<div class="bqs-panel bqn-panel">
<div class="bqs-app bqn-app">
<input class="bqs-toggle" type="checkbox" id="bqn-share" aria-controls="bqn-result">
<div class="bqn-body">
<div class="bqn-nav" aria-hidden="true"><div class="bqn-logo">{ico("logo")}<b>Nara</b><small>by Banteq</small></div><ul>{menu}</ul></div>
<div class="bqn-day"><h4>{t[13]}</h4><ul>{dia}</ul>
<div class="bqn-pack"><div><strong>{t[18]}</strong><small>Elena R.</small></div><span>{t[19]}</span></div></div>
<div class="bqn-share">
<div class="bqs-cap">{t[20]}</div><h4>{t[21]}</h4><p class="bqn-once">{t[32]}</p>
<div id="bqn-result" aria-live="polite">
<div class="bqn-part"><strong>{t[22]}</strong><span class="yes">{t[24]}</span></div>
<div class="bqn-part"><strong>{t[23]}</strong><span class="no bqs-before">{t[25]}</span><span class="yes bqs-after">{t[24]}</span></div>
<p><span class="bqs-before">{t[26]}</span><span class="bqs-after">{t[27]}</span></p></div>
<label for="bqn-share"><span class="bqs-before">{t[28]}</span><span class="bqs-after">{t[29]}</span></label>
</div></div></div>
<div class="bqs-side-l"><h3 class="bqn-title">{t[0]}</h3><p class="bqn-lead">{t[31]}</p><ul class="bqs-features">{puntos}</ul>
<a class="bqs-primary" href="{DEMO}" target="_blank" rel="noopener noreferrer">{t[7]}<span aria-hidden="true">↗</span></a>
<a class="bqn-more" href="/software-para-psicologos">{t[30]}</a></div>
</div>"""
