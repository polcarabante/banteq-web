"""Página «software para psicólogos» (Nara by Banteq) en los tres idiomas (2026-12-29).

Módulo autónomo, mismo formato de bloques que SERVICIOS; lo registran al final contenido.py,
contenido_ca.py y contenido_en.py. Solo describe funciones comprobadas en Nara
(https://nara.banteq.com/). Nara NO emite facturas ni escribe a los pacientes: se dice. Sin
precios, clientes, cifras ni afirmaciones de cumplimiento del RGPD hasta que Pol las confirme.
Los bloques "captura" (nombre, alt, pie) son pantallas de Nara con datos ficticios hechas con tools/capturas_nara.mjs.
"producto" añade el nodo SoftwareApplication al JSON-LD (build.py).
"""
APP = "https://nara.banteq.com/"

PSICOLOGOS_ES = {
    "slug": "software-para-psicologos",
    "id": "bqSvPsic1",
    "menu": "Software para psicólogos",
    "nombre": "Software para psicólogos",
    "audiencia": "Psicólogos y consultas de psicología",
    "producto": ["Agenda semanal", "Fichas de pacientes", "Notas clínicas privadas", "Portal del paciente",
                 "Cuestionario previo", "Cobros y bonos de sesiones"],
    "title": "Software para psicólogos: agenda, notas y bonos | Nara",
    "descripcion": (
        "Nara es un programa para psicólogos con agenda, fichas de pacientes, notas privadas, cobros y bonos "
        "de sesiones. Crea tu cuenta y pruébalo."
    ),
    "h1": "Software para psicólogos y consultas de psicología",
    "subtitulo": "La agenda, las notas y los cobros de tu consulta en un solo lugar. Y pacientes que no tienen que contar su historia desde cero.",
    "intro": [
        "Nara es un software de gestión para psicólogos desarrollado por Banteq. En un mismo programa llevas las citas, las fichas de pacientes, las notas de sesión, los cobros y los bonos. Tus pacientes tienen un portal propio para preparar su historia antes de la primera visita.",
        [("a", "Crea tu cuenta en Nara", APP), " y ábrelo en el navegador, sin instalar nada. Si antes quieres resolver alguna duda, ", ("a", "cuéntanos cómo trabajas", "#hablemos"), ". Las pantallas que verás aquí son de Nara, con datos ficticios."],
    ],
    "secciones": [
        ("Cambiar de psicólogo sin contarlo todo desde cero", [
            ("p", "Volver a explicar tu pasado a alguien que no conoces pesa, y a veces es lo que frena a una persona a la hora de pedir ayuda o de cambiar de psicólogo. Con Nara, la historia se escribe una vez y se queda con el paciente, aunque cambie de profesional."),
            ("captura", ("historia", "Pantalla «Mi historia» del portal del paciente en Nara", "El paciente ve que su historia se queda con él aunque cambie de psicólogo.")),
            ("p", "Si te elige a ti, crea un enlace con las respuestas que quiere enseñarte. Tú pides permiso con tu cuenta, el paciente ve quién eres y lo aprueba. Así puedes leer lo importante antes de la primera sesión, y la conversación empieza por lo que necesita ahora."),
            ("captura", ("elegir", "Pantalla de Nara para elegir qué respuestas se comparten con un enlace", "Marca lo que quiere enseñar. Lo que no marca sigue siendo privado.")),
        ]),
        ("Qué incluye el programa", [
            ("p", [("b", "Agenda para psicólogos. "), "La semana entera en el ordenador y un día cada vez en el móvil. Si dos citas se pisan, avisa y no guarda la segunda."]),
            ("captura", ("agenda", "Agenda semanal de Nara con las citas del día", "Cada cita muestra la hora y el nombre del paciente.")),
            ("p", [("b", "Fichas de pacientes. "), "Cada ficha reúne el resumen, las notas, las citas, los cobros y la historia que esa persona te ha enviado."]),
            ("captura", ("ficha", "Ficha de una paciente en Nara con sus apartados", "Notas, historia, citas y cobros, en las pestañas de la misma ficha.")),
            ("p", [("b", "Notas clínicas privadas. "), "Las escribes en la ficha y las vinculas a una cita. No aparecen en el portal del paciente."]),
            ("captura", ("notas", "Notas clínicas de una paciente en Nara", "Cada nota lleva su fecha y la cita a la que pertenece. Solo las ves tú.")),
            ("p", [("b", "Cuestionario previo. "), "Hay preguntas base y puedes añadir las tuyas. Cada paciente contesta a su ritmo y puede omitir las que quiera."]),
            ("captura", ("cuestionario", "Cuestionario previo de Nara con sus preguntas", "Las preguntas que el paciente encuentra al preparar su historia.")),
            ("p", [("b", "Cobros. "), "Registras cada pago con su vencimiento y ves qué está pagado, pendiente o vencido."]),
            ("captura", ("cobros", "Lista de cobros de Nara con un pago vencido", "Un pago vencido, con el botón para marcarlo como pagado.")),
            ("p", [("b", "Bonos de sesiones. "), "Ves cuántas sesiones quedan y cuándo caduca cada bono. Al cerrar la cita puedes descontar la sesión."]),
            ("captura", ("bonos", "Lista de bonos de sesiones en Nara", "A este bono le queda una sesión de cinco.")),
            ("p", [("b", "Avisos. "), "Te señala las citas sin cerrar, los cobros vencidos y los bonos a punto de acabarse."]),
            ("captura", ("avisos", "Avisos de Nara con los cobros que requieren atención", "Lo urgente aparece primero.")),
        ]),
        ("El paciente decide qué comparte", [
            ("p", "Contar una historia personal por primera vez cuesta. Con Nara, envías una invitación y la persona prepara su historia con calma, desde el móvil, antes de la sesión."),
            ("p", "Elige apartado por apartado lo que quiere que leas. Puede guardarse respuestas para sí y retirar el acceso más adelante. En su portal también consulta sus pagos y sus bonos."),
            ("captura", ("compartido", "Pantalla «Lo que he compartido» del portal del paciente", "El paciente ve quién puede leer su historia y puede retirar el acceso.")),
        ]),
        ("Un día de consulta con Nara", [
            ("p", "Es un ejemplo ilustrativo, con el tipo de tareas que ahora se reparten entre una agenda, un Excel y varias carpetas."),
            ("tabla", (
                ["Momento", "Con herramientas sueltas", "Con Nara"],
                [
                    ["Antes de la primera visita", "Un cuestionario en papel o por correo", "El paciente lo contesta en su portal y tú lo lees en su ficha"],
                    ["Al empezar el día", "Abrir el calendario y buscar cada carpeta", "Las citas de hoy y los avisos, en la misma pantalla"],
                    ["Después de la sesión", "Notas en un documento aparte", "La nota queda en la ficha, vinculada a la cita"],
                    ["Al cobrar", "Contar a mano las sesiones del bono", "Descuentas la sesión y ves las que quedan"],
                ],
            )),
        ]),
        ("Para quién encaja y para quién no", [
            ("ul", [
                [("b", "Encaja si "), "pasas consulta por tu cuenta y llevas la agenda, las notas y los cobros en sitios distintos."],
                [("b", "Encaja si "), "trabajas con bonos o haces sesiones individuales y de pareja, presenciales o en línea."],
                [("b", "Hoy no encaja si "), "buscas un programa que emita facturas o que envíe recordatorios automáticos a los pacientes. Nara no hace ninguna de las dos cosas."],
                [("b", "Si sois un centro "), "con varios profesionales o un proceso muy particular, puede compensar un ", ("a", "software a medida", "/software-a-medida"), "."],
            ]),
        ]),
        ("Cómo elegir un software de gestión para tu consulta", [
            ("p", "Los datos de salud tienen una protección especial en el RGPD. Antes de meter información real de un paciente en cualquier programa, también en el nuestro, pide respuestas por escrito a estas preguntas:"),
            ("ul", [
                "¿Dónde se guardan los datos y quién puede acceder a ellos?",
                "¿Firmáis un contrato de encargado del tratamiento?",
                "¿Puedo descargar toda mi información si dejo el programa?",
                "¿Qué ocurre con las fichas y las notas cuando me doy de baja?",
                "¿Cuánto cuesta al mes y qué queda fuera de ese precio?",
            ]),
            ("p", "En Nara puedes descargar tus pacientes, citas, notas, preguntas, bonos y cobros en un archivo desde los ajustes."),
        ]),
        ("Preguntas frecuentes", [
            ("faq", [
                ("¿Qué es un software para psicólogos?", "Es un programa pensado para gestionar una consulta de psicología: citas, fichas de pacientes, notas de sesión y cobros. Sustituye a la combinación de calendario, hojas de cálculo y documentos sueltos."),
                ("¿Puedo probar Nara antes de decidir?", "Sí. Creas tu cuenta y puedes hacer una prueba gratuita de 14 días. Para empezarla se pide una tarjeta, pero ese día no se cobra nada. Si cancelas antes de que termine, no pagas."),
                ("¿Mis pacientes pueden leer mis notas?", "No. Las notas clínicas no aparecen en el portal del paciente. Allí cada persona ve su propia historia, los permisos que ha dado, sus pagos y sus bonos."),
                ("¿Qué pasa con la historia del paciente si cambia de psicólogo?", "Se queda con él. Puede compartirla con el nuevo profesional mediante un enlace, elegir qué respuestas incluye y retirar el acceso al anterior. Las notas clínicas que escribió cada psicólogo no se comparten."),
                ("¿Nara hace facturas?", "No. Registra cobros, vencimientos y bonos, pero no emite facturas. Para eso sigues con tu programa de facturación o con tu gestoría."),
                ("¿Funciona en el móvil?", "Sí. Se usa desde el navegador, tanto en el ordenador como en el teléfono. En el móvil la agenda muestra un día cada vez."),
                ("¿Cómo empiezo a usarlo en mi consulta?", "Crea tu cuenta de profesional con tu nombre y tu correo. Antes de que puedas invitar a pacientes, comprobamos tu colegiación. Antes de guardar sus datos, aceptas el contrato de encargo de tratamiento. Si tienes dudas, escríbenos con el formulario de esta página."),
            ]),
        ]),
        ("¿Lo vemos con tu consulta?", [
            ("p", ["Estamos en Santa Perpètua de Mogoda (Barcelona) y atendemos en remoto a consultas de toda España. ", ("a", "Escríbenos", "#hablemos"), " o ", ("a", "entra en Nara", APP), "."]),
            ("p", ["También te puede interesar: ", ("a", "software a medida", "/software-a-medida"), ", ", ("a", "automatización de procesos", "/automatizacion-procesos"), " y ", ("a", "diseño web", "/desarrollo-web"), "."]),
        ]),
    ],
}

PSICOLOGOS_CA = {
    "slug": "ca/programari-per-a-psicolegs",
    "es": "software-para-psicologos",
    "id": "bqCaPsic1",
    "nombre": "Programari per a psicòlegs",
    "audiencia": "Psicòlegs i consultes de psicologia",
    "producto": ["Agenda setmanal", "Fitxes de pacients", "Notes clíniques privades", "Portal del pacient",
                 "Qüestionari previ", "Cobraments i abonaments de sessions"],
    "title": "Programari i software per a psicòlegs | Nara by Banteq",
    "descripcion": (
        "Nara és un programa per a psicòlegs amb agenda, fitxes de pacients, notes privades, cobraments i "
        "abonaments. Crea el teu compte i prova’l."
    ),
    "h1": "Programari per a psicòlegs i consultes de psicologia",
    "subtitulo": "L’agenda, les notes i els cobraments de la teva consulta en un sol lloc. I pacients que no han d’explicar la seva història des de zero.",
    "intro": [
        "Nara és un software de gestió per a psicòlegs desenvolupat per Banteq. En un mateix programa portes les cites, les fitxes de pacients, les notes de sessió, els cobraments i els abonaments. Els teus pacients tenen un portal propi per preparar la seva història abans de la primera visita.",
        [("a", "Crea el teu compte a Nara", APP), " i obre’l al navegador, sense instal·lar res. L’aplicació és en castellà. Si abans vols resoldre algun dubte, ", ("a", "explica’ns com treballes", "#hablemos"), ". Les pantalles que veuràs aquí són de Nara, amb dades fictícies."],
    ],
    "secciones": [
        ("Canviar de psicòleg sense explicar-ho tot des de zero", [
            ("p", "Tornar a explicar el teu passat a algú que no coneixes pesa, i de vegades és el que frena una persona a l’hora de demanar ajuda o de canviar de psicòleg. Amb Nara, la història s’escriu una vegada i es queda amb el pacient, encara que canviï de professional."),
            ("captura", ("historia", "Pantalla «Mi historia» del portal del pacient a Nara", "El pacient veu que la seva història es queda amb ell encara que canviï de psicòleg.")),
            ("p", "Si et tria a tu, crea un enllaç amb les respostes que et vol ensenyar. Tu demanes permís amb el teu compte, el pacient veu qui ets i ho aprova. Així pots llegir el més important abans de la primera sessió, i la conversa comença pel que necessita ara."),
            ("captura", ("elegir", "Pantalla de Nara per triar quines respostes es comparteixen amb un enllaç", "Marca el que vol ensenyar. El que no marca continua sent privat.")),
        ]),
        ("Què inclou el programa", [
            ("p", [("b", "Agenda per a psicòlegs. "), "La setmana sencera a l’ordinador i un dia cada vegada al mòbil. Si dues cites se solapen, avisa i no desa la segona."]),
            ("captura", ("agenda", "Agenda setmanal de Nara amb les cites del dia", "Cada cita mostra l’hora i el nom del pacient.")),
            ("p", [("b", "Fitxes de pacients. "), "Cada fitxa reuneix el resum, les notes, les cites, els cobraments i la història que aquella persona t’ha enviat."]),
            ("captura", ("ficha", "Fitxa d’una pacient a Nara amb els seus apartats", "Notes, història, cites i cobraments, a les pestanyes de la mateixa fitxa.")),
            ("p", [("b", "Notes clíniques privades. "), "Les escrius a la fitxa i les vincules a una cita. No apareixen al portal del pacient."]),
            ("captura", ("notas", "Notes clíniques d’una pacient a Nara", "Cada nota porta la data i la cita a la qual pertany. Només les veus tu.")),
            ("p", [("b", "Qüestionari previ. "), "Hi ha preguntes base i pots afegir-hi les teves. Cada pacient respon al seu ritme i pot ometre les que vulgui."]),
            ("captura", ("cuestionario", "Qüestionari previ de Nara amb les preguntes", "Les preguntes que el pacient troba en preparar la seva història.")),
            ("p", [("b", "Cobraments. "), "Registres cada pagament amb el seu venciment i veus què està pagat, pendent o vençut."]),
            ("captura", ("cobros", "Llista de cobraments de Nara amb un pagament vençut", "Un pagament vençut, amb el botó per marcar-lo com a pagat.")),
            ("p", [("b", "Abonaments de sessions. "), "Veus quantes sessions queden i quan caduca cada abonament. En tancar la cita pots descomptar la sessió."]),
            ("captura", ("bonos", "Llista d’abonaments de sessions a Nara", "A aquest abonament li queda una sessió de cinc.")),
            ("p", [("b", "Avisos. "), "T’assenyala les cites sense tancar, els cobraments vençuts i els abonaments a punt d’acabar-se."]),
            ("captura", ("avisos", "Avisos de Nara amb els cobraments que requereixen atenció", "El més urgent apareix primer.")),
        ]),
        ("El pacient decideix què comparteix", [
            ("p", "Explicar una història personal per primera vegada costa. Amb Nara, envies una invitació i la persona prepara la seva història amb calma, des del mòbil, abans de la sessió."),
            ("p", "Tria apartat per apartat el que vol que llegeixis. Es pot guardar respostes per a si mateixa i retirar l’accés més endavant. Al seu portal també consulta els pagaments i els abonaments."),
            ("captura", ("compartido", "Pantalla «Lo que he compartido» del portal del pacient", "El pacient veu qui pot llegir la seva història i pot retirar l’accés.")),
        ]),
        ("Un dia de consulta amb Nara", [
            ("p", "És un exemple il·lustratiu, amb el tipus de tasques que ara es reparteixen entre una agenda, un Excel i diverses carpetes."),
            ("tabla", (
                ["Moment", "Amb eines separades", "Amb Nara"],
                [
                    ["Abans de la primera visita", "Un qüestionari en paper o per correu", "El pacient el respon al seu portal i tu el llegeixes a la seva fitxa"],
                    ["En començar el dia", "Obrir el calendari i buscar cada carpeta", "Les cites d’avui i els avisos, a la mateixa pantalla"],
                    ["Després de la sessió", "Notes en un document a part", "La nota queda a la fitxa, vinculada a la cita"],
                    ["En cobrar", "Comptar a mà les sessions de l’abonament", "Descomptes la sessió i veus les que queden"],
                ],
            )),
        ]),
        ("Per a qui encaixa i per a qui no", [
            ("ul", [
                [("b", "Encaixa si "), "passes consulta pel teu compte i portes l’agenda, les notes i els cobraments en llocs diferents."],
                [("b", "Encaixa si "), "treballes amb abonaments o fas sessions individuals i de parella, presencials o en línia."],
                [("b", "Avui no encaixa si "), "busques un programa que emeti factures o que enviï recordatoris automàtics als pacients. Nara no fa cap de les dues coses."],
                [("b", "Si sou un centre "), "amb diversos professionals o un procés molt particular, pot compensar un ", ("a", "programari a mida", "/ca/programari-a-mida"), "."],
            ]),
        ]),
        ("Com triar un software de gestió per a la teva consulta", [
            ("p", "Les dades de salut tenen una protecció especial a l’RGPD. Abans de posar informació real d’un pacient en qualsevol programa, també en el nostre, demana respostes per escrit a aquestes preguntes:"),
            ("ul", [
                "On es desen les dades i qui hi pot accedir?",
                "Signeu un contracte d’encarregat del tractament?",
                "Puc descarregar tota la meva informació si deixo el programa?",
                "Què passa amb les fitxes i les notes quan em dono de baixa?",
                "Quant costa al mes i què queda fora d’aquest preu?",
            ]),
            ("p", "A Nara pots descarregar els teus pacients, cites, notes, preguntes, abonaments i cobraments en un fitxer des dels ajustos."),
        ]),
        ("Preguntes freqüents", [
            ("faq", [
                ("Què és un software per a psicòlegs?", "És un programa pensat per gestionar una consulta de psicologia: cites, fitxes de pacients, notes de sessió i cobraments. Substitueix la combinació de calendari, fulls de càlcul i documents separats."),
                ("Puc provar Nara abans de decidir?", "Sí. Crees el teu compte i pots fer una prova gratuïta de 14 dies. Per començar-la es demana una targeta, però aquell dia no es cobra res. Si cancel·les abans que s’acabi, no pagues."),
                ("Els meus pacients poden llegir les meves notes?", "No. Les notes clíniques no apareixen al portal del pacient. Allà cada persona veu la seva història, els permisos que ha donat, els seus pagaments i els seus abonaments."),
                ("Què passa amb la història del pacient si canvia de psicòleg?", "Es queda amb ell. La pot compartir amb el nou professional mitjançant un enllaç, triar quines respostes inclou i retirar l’accés a l’anterior. Les notes clíniques que va escriure cada psicòleg no es comparteixen."),
                ("Nara fa factures?", "No. Registra cobraments, venciments i abonaments, però no emet factures. Per a això continues amb el teu programa de facturació o amb la teva gestoria."),
                ("Funciona al mòbil?", "Sí. Es fa servir des del navegador, tant a l’ordinador com al telèfon. Al mòbil l’agenda mostra un dia cada vegada."),
                ("Com començo a fer-lo servir a la meva consulta?", "Crea el teu compte de professional amb el teu nom i el teu correu. Abans que puguis convidar pacients, comprovem la teva col·legiació. Abans de desar les seves dades, acceptes el contracte d’encàrrec de tractament. Si tens dubtes, escriu-nos amb el formulari d’aquesta pàgina."),
            ]),
        ]),
        ("Ho mirem amb la teva consulta?", [
            ("p", ["Som a Santa Perpètua de Mogoda (Barcelona) i atenem en remot consultes de tot Espanya. ", ("a", "Escriu-nos", "#hablemos"), " o ", ("a", "entra a Nara", APP), "."]),
            ("p", ["També et pot interessar: ", ("a", "programari a mida", "/ca/programari-a-mida"), ", ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), " i ", ("a", "disseny web", "/ca/desenvolupament-web"), "."]),
        ]),
    ],
}

PSICOLOGOS_EN = {
    "slug": "en/software-for-psychologists",
    "es": "software-para-psicologos",
    "id": "bqEnPsic1",
    "nombre": "Software for psychologists",
    "audiencia": "Psychologists and psychology practices",
    "producto": ["Weekly diary", "Patient records", "Private clinical notes", "Patient portal",
                 "Pre-visit questionnaire", "Payments and session packs"],
    "title": "Software for Psychologists in Spain | Nara by Banteq",
    "descripcion": (
        "Nara is practice software for psychologists: diary, patient records, private notes, payments and "
        "session packs. Create your account and try it."
    ),
    "h1": "Software for psychologists and psychology practices",
    "subtitulo": "Your practice’s diary, notes and payments in one place. And patients who do not have to tell their story from scratch.",
    "intro": [
        "Nara is practice management software for psychologists, developed by Banteq. One program holds your appointments, patient records, session notes, payments and session packs. Your patients get their own portal to prepare their history before the first visit.",
        [("a", "Create your Nara account", APP), " and open it in your browser, with nothing to install. The application is in Spanish. If you have any questions first, ", ("a", "tell us how you work", "#hablemos"), ". The screens on this page come from Nara, with fictional data."],
    ],
    "secciones": [
        ("Changing psychologist without starting from scratch", [
            ("p", "Explaining your past again to someone you do not know is hard, and sometimes it is what stops a person from asking for help or changing psychologist. With Nara, the history is written once and stays with the patient, even if they change professional."),
            ("captura", ("historia", "The “Mi historia” screen in Nara’s patient portal", "The patient sees that their history stays with them even if they change psychologist.")),
            ("p", "If they choose you, they create a link with the answers they want to show you. You ask for permission with your account, the patient sees who you are and approves it. You can read what matters before the first session, and the conversation starts with what they need now."),
            ("captura", ("elegir", "Nara screen for choosing which answers to share through a link", "They tick what they want to show. Anything left unticked stays private.")),
        ]),
        ("What the program includes", [
            ("p", [("b", "Diary for psychologists. "), "The whole week on a computer and one day at a time on a phone. If two appointments clash, it warns you and does not save the second."]),
            ("captura", ("agenda", "Nara’s weekly diary with the day’s appointments", "Each appointment shows the time and the patient’s name.")),
            ("p", [("b", "Patient records. "), "Each record holds the summary, notes, appointments, payments and the history that person has sent you."]),
            ("captura", ("ficha", "A patient record in Nara with its sections", "Notes, history, appointments and payments, in the tabs of the same record.")),
            ("p", [("b", "Private clinical notes. "), "You write them in the record and link them to an appointment. They do not appear in the patient portal."]),
            ("captura", ("notas", "A patient’s clinical notes in Nara", "Each note carries its date and the appointment it belongs to. Only you can see them.")),
            ("p", [("b", "Pre-visit questionnaire. "), "It comes with standard questions and you can add your own. Patients answer at their own pace and can skip any question."]),
            ("captura", ("cuestionario", "Nara’s pre-visit questionnaire", "The questions patients find when they prepare their history.")),
            ("p", [("b", "Payments. "), "Record each payment with its due date and see what is paid, pending or overdue."]),
            ("captura", ("cobros", "Nara’s payment list with an overdue payment", "An overdue payment, with the button to mark it as paid.")),
            ("p", [("b", "Session packs. "), "See how many sessions are left and when each pack expires. You can deduct the session when you close the appointment."]),
            ("captura", ("bonos", "List of session packs in Nara", "This pack has one session left out of five.")),
            ("p", [("b", "Alerts. "), "It flags appointments left open, overdue payments and packs that are about to run out."]),
            ("captura", ("avisos", "Nara’s alerts with the payments that need attention", "The most urgent things come first.")),
        ]),
        ("The patient decides what to share", [
            ("p", "Telling a personal story for the first time is hard. With Nara you send an invitation and the person prepares their history calmly, from their phone, before the session."),
            ("p", "They choose section by section what you can read. They can keep answers to themselves and withdraw access later. Their portal also shows their payments and session packs."),
            ("captura", ("compartido", "The “Lo que he compartido” screen in the patient portal", "The patient sees who can read their history and can withdraw access.")),
        ]),
        ("A day in practice with Nara", [
            ("p", "This is an illustrative example of the tasks that are often split between a diary, a spreadsheet and several folders."),
            ("tabla", (
                ["Moment", "With separate tools", "With Nara"],
                [
                    ["Before the first visit", "A questionnaire on paper or by email", "The patient answers it in their portal and you read it in their record"],
                    ["Starting the day", "Open the calendar and look for each folder", "Today’s appointments and alerts on the same screen"],
                    ["After the session", "Notes in a separate document", "The note stays in the record, linked to the appointment"],
                    ["Taking payment", "Count the sessions in the pack by hand", "Deduct the session and see how many are left"],
                ],
            )),
        ]),
        ("Who it suits, and who it does not", [
            ("ul", [
                [("b", "It suits you if "), "you run your own practice and keep the diary, notes and payments in different places."],
                [("b", "It suits you if "), "you sell session packs, or see individuals and couples, in person or online."],
                [("b", "It does not suit you today if "), "you need a program that issues invoices or sends patients automatic reminders. Nara does neither."],
                [("b", "If you are a centre "), "with several professionals or a very particular process, ", ("a", "custom software", "/en/custom-software"), " may be worth it."],
            ]),
        ]),
        ("How to choose software for your practice", [
            ("p", "Health data has special protection under the GDPR. Before entering a patient’s real information in any program, ours included, ask for written answers to these questions:"),
            ("ul", [
                "Where is the data stored and who can access it?",
                "Do you sign a data processing agreement?",
                "Can I download all my information if I leave?",
                "What happens to records and notes when I cancel?",
                "What does it cost each month and what is not included?",
            ]),
            ("p", "In Nara you can download your patients, appointments, notes, questions, session packs and payments as a file from the settings."),
        ]),
        ("Frequently asked questions", [
            ("faq", [
                ("What is software for psychologists?", "It is a program for running a psychology practice: appointments, patient records, session notes and payments. It replaces the mix of calendar, spreadsheets and separate documents."),
                ("Can I try Nara before deciding?", "Yes. You create your account and can take a 14-day free trial. A card is required to start it, but nothing is charged that day. If you cancel before it ends, you pay nothing."),
                ("Can my patients read my notes?", "No. Clinical notes do not appear in the patient portal. There, each person sees their own history, the permissions they have given, their payments and their session packs."),
                ("What happens to the patient’s history if they change psychologist?", "It stays with them. They can share it with the new professional through a link, choose which answers to include and withdraw the previous one’s access. The clinical notes each psychologist wrote are not shared."),
                ("Does Nara issue invoices?", "No. It records payments, due dates and session packs, but it does not issue invoices. You keep using your invoicing program or your accountant for that."),
                ("Does it work on a phone?", "Yes. You use it from the browser, on a computer or a phone. On a phone the diary shows one day at a time."),
                ("How do I start using it in my practice?", "Create your professional account with your name and email. Before you can invite patients, we check your professional registration. Before storing their data, you accept the data processing agreement. If you have questions, write to us using the form on this page."),
            ]),
        ]),
        ("Shall we look at your practice?", [
            ("p", ["We are based in Santa Perpètua de Mogoda (Barcelona) and work remotely with practices across Spain. ", ("a", "Write to us", "#hablemos"), " or ", ("a", "open Nara", APP), "."]),
            ("p", ["You may also be interested in: ", ("a", "custom software", "/en/custom-software"), ", ", ("a", "process automation", "/en/process-automation"), " and ", ("a", "web design", "/en/web-development"), "."]),
        ]),
    ],
}
