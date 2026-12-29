"""Página comercial «software a medida de uso interno» en los tres idiomas.

Módulo autónomo (no importa contenido*): lo registran al final contenido.py, contenido_ca.py y
contenido_en.py. Mismo formato de bloques que SERVICIOS. Sin cifras de ahorro, plazos, precios ni
clientes: lo concreto (alcance, plazos, datos, propiedad del código) se fija por escrito en la propuesta.
El ejemplo de la distribuidora es ilustrativo, no un cliente.
"""

# ---------------------------------------------------------------- castellano
_ZONA_ES = ("Estamos en Santa Perpètua de Mogoda (Barcelona) y trabajamos con empresas de Barcelona, "
            "el Vallès y, en remoto, del resto de España.")

SOFTWARE_ES = {
    "slug": "software-a-medida",
    "id": "bqSvSoft1",
    "menu": "Software a medida",
    "principal": True,
    "nombre": "Software a medida de uso interno",
    "title": "Software a medida para empresas en Barcelona | Banteq",
    "descripcion": (
        "Software de gestión a medida para pymes: cambia Excel dispersos por una herramienta privada con "
        "usuarios y permisos. Barcelona, el Vallès y toda España."
    ),
    "h1": "Software a medida de uso interno para pymes",
    "subtitulo": "Una herramienta privada, hecha para cómo trabaja tu equipo, que sustituye a los Excel dispersos y a los correos.",
    "intro": [
        "El software a medida de uso interno es una aplicación privada que se construye para los procesos de tu empresa: pedidos, clientes, partes de trabajo, inventario o aprobaciones. No es pública: solo entra tu equipo, con usuario y con permisos según su función. Es para pymes que hoy llevan ese trabajo en varios Excel, hojas compartidas y correos, y quieren una sola herramienta con los datos en un único sitio.",
        [("a", "Cuéntanos qué llevas hoy en Excel", "#hablemos"), " y vemos si compensa una primera versión pequeña. Puedes ver ejemplos de lo que se construye en las demostraciones de ", ("a", "informes automáticos", "/automatizaciones/informes"), " y de ", ("a", "CRM", "/automatizaciones/crm"), "."],
        ["¿Prefieres ordenar el trabajo repetitivo sin crear una aplicación nueva? Mira la ", ("a", "automatización de procesos", "/automatizacion-procesos"), "."],
    ],
    "secciones": [
        ("Para quién es y para quién no", [
            ("ul", [
                [("b", "Sí encaja si "), "la información está repartida en varios Excel que se envían por correo, hay versiones que no coinciden y alguien dedica horas a juntarlas."],
                [("b", "Sí encaja si "), "tu proceso es propio y ningún programa estándar lo cubre sin forzarlo."],
                [("b", "Quizá no hace falta si "), "un programa que ya existe hace lo que necesitas. En ese caso te lo decimos: es mejor no construir lo que ya está hecho."],
                [("b", "No es lo que buscas si "), "necesitas una web pública o una tienda. Para eso, mira el ", ("a", "desarrollo web a medida", "/desarrollo-web"), "."],
                [("b", "Si tienes una consulta de psicología, "), "mira primero Nara, nuestro ", ("a", "software para psicólogos", "/software-para-psicologos"), "."],
            ]),
        ]),
        ("Un ejemplo: de tres Excel a una sola herramienta", [
            ("p", "Es un ejemplo ilustrativo, no un cliente concreto: una distribuidora pequeña que controla los pedidos, el stock y las entregas."),
            ("tabla", (
                ["", "Antes", "Después"],
                [
                    ["Dónde están los datos", "Tres Excel (pedidos, stock y entregas) que se envían por correo y se copian a mano", "Una aplicación interna con una sola base de datos"],
                    ["Cómo se ve el día", "Hay que abrir los tres archivos y cruzarlos", "Un panel con los pedidos del día y su estado"],
                    ["Qué pasa si algo se retrasa", "Se detecta cuando el cliente llama", "La herramienta avisa al responsable de que una entrega va con retraso"],
                    ["Versiones", "Cada persona trabaja con su copia", "Todos ven y editan lo mismo, con registro de quién cambió qué"],
                ],
            )),
            ("p", "Cada empresa es distinta: este ejemplo solo muestra el tipo de cambio. El alcance real se define contigo antes de construir nada."),
        ]),
        ("Quién ve y edita qué", [
            ("p", "El acceso es con usuario y se controla por roles. Estos son roles de ejemplo; los definimos con tu equipo y se pueden ajustar."),
            ("tabla", (
                ["Rol", "Qué ve", "Qué puede editar"],
                [
                    ["Dirección", "Paneles e informes de toda la actividad", "Configuración, usuarios y permisos"],
                    ["Oficina / administración", "Pedidos, clientes, facturación y entregas", "Fichas de clientes, pedidos y estados"],
                    ["Comercial", "Sus clientes y sus pedidos", "Sus presupuestos y las notas de seguimiento"],
                    ["Almacén o técnico de campo", "Solo las tareas, entregas o partes que tiene asignados", "El estado de sus tareas y el parte de trabajo"],
                ],
            )),
        ]),
        ("Software de gestión a medida: CRM, pedidos y stock", [
            ("p", "Un software de gestión a medida reúne en una sola aplicación lo que hoy llevas en hojas sueltas: clientes, presupuestos, pedidos, stock y facturación. Tiene los campos y los pasos de tu empresa, sin módulos que no vas a usar."),
            ("p", ["Se puede empezar solo por una parte, como un CRM a medida para el equipo comercial, y añadir el resto cuando esa parte ya funcione. Si ya tienes un ERP que cumple, lo mantenemos y conectamos la herramienta con él. Mira cómo se ve en la ", ("a", "demostración de CRM", "/automatizaciones/crm"), "."]),
        ]),
        ("Qué se puede construir", [
            ("ul", [
                [("b", "Paneles. "), "Lo que importa hoy, en una pantalla y siempre al día."],
                [("b", "Fichas de clientes y pedidos. "), "Con su historial, documentos y estado."],
                [("b", "Partes de trabajo. "), "Que el equipo de campo rellena desde el móvil y llegan a la oficina sin pasar por el correo."],
                [("b", "Inventario. "), "Entradas, salidas y avisos cuando algo se acaba."],
                [("b", "Aprobaciones. "), "Solicitudes que pasan por quien debe validarlas, con registro."],
                [("b", "Informes. "), "Los datos de la herramienta, listos para revisar o descargar."],
            ]),
        ]),
        ("Conectado con lo que ya usas", [
            ("p", ["No empezamos de cero ni te obligamos a abandonar tus programas. La herramienta puede leer o importar tus hojas de Excel o Google Sheets, enviar y recibir correos, y conectarse por API con tu ERP o tu CRM cuando lo permiten. Para los avisos y las tareas entre programas usamos ", ("a", "n8n y otras integraciones", "/automatizacion-n8n"), " y, si lo que necesitas es quitar trabajo repetitivo sin una aplicación nueva, la ", ("a", "automatización de procesos", "/automatizacion-procesos"), " puede ser suficiente."]),
        ]),
        ("No es un SaaS público", [
            ("p", ["Es una herramienta de uso interno para tu empresa: no es un producto que vendamos a terceros ni una plataforma abierta. Se diseña para tus procesos y la usa tu equipo. Si lo que necesitas es una web pública para que te encuentren clientes, consulta el ", ("a", "desarrollo web a medida", "/desarrollo-web"), "."]),
        ]),
        ("Preguntas frecuentes", [
            ("faq", [
                ("¿Cuánto cuesta el software a medida?", "Depende del alcance: cuántos procesos cubre, cuántos usuarios y con qué programas se conecta. Lo presupuestamos después de entender tu proceso, y recomendamos empezar por una primera versión pequeña que se pueda probar. Si quieres ordenar las ideas antes, empezamos por un diagnóstico de tus procesos."),
                ("¿Qué alcance tiene una primera versión?", "Un proceso concreto y bien delimitado, por ejemplo los pedidos de un departamento, con sus usuarios, sus permisos y los datos que ya tienes. Tu equipo la usa, vemos qué falta y se amplía después con lo que haya demostrado ser útil."),
                ("¿Se integra con nuestro Excel, ERP o CRM?", "En general sí: se pueden importar hojas de Excel o Google Sheets y conectar con el ERP o el CRM por API, siempre que el programa ofrezca esa conexión. Lo revisamos al principio, antes de comprometer el alcance."),
                ("¿Quién puede ver los datos?", "Solo quien tenga usuario. El acceso se controla por roles y permisos, de modo que cada persona ve y edita lo que corresponde a su función. Dónde se alojan los datos, quién puede acceder a ellos y cómo se entrega el código se acuerdan por escrito en la propuesta."),
                ("¿En qué se diferencia de contratar un programa estándar?", "Un programa estándar se adapta a muchas empresas, y la tuya se adapta a él. Una herramienta a medida se construye a partir de tu proceso, con los campos, los pasos y los avisos que necesitas. La contrapartida es que requiere definirla bien y mantenerla; por eso, si un programa estándar ya cubre tu caso, no te propondremos construir otro."),
                ("¿Cuánto tarda?", "Depende del alcance. Una primera versión pequeña se planifica por fases, y el plazo se fija en la propuesta, una vez entendido el proceso. No damos plazos antes de conocerlo."),
            ]),
        ]),
        ("¿Ordenamos tus Excel?", [
            ("p", [_ZONA_ES + " ", ("a", "Cuéntanos tu caso", "#hablemos"), " y te proponemos un primer paso razonable."]),
            ("p", ["También te puede interesar: ", ("a", "automatización de procesos", "/automatizacion-procesos"), ", ", ("a", "automatización con n8n", "/automatizacion-n8n"), " y ", ("a", "desarrollo web a medida", "/desarrollo-web"), "."]),
        ]),
    ],
}

# ---------------------------------------------------------------- català
_ZONA_CA = ("Som a Santa Perpètua de Mogoda (Barcelona) i treballem amb empreses de Barcelona, el Vallès i, "
            "en remot, de la resta d'Espanya.")

SOFTWARE_CA = {
    "slug": "ca/programari-a-mida",
    "es": "software-a-medida",
    "id": "bqCaSoft1",
    "nombre": "Programari a mida d’ús intern",
    "title": "Programari i software a mida per a empreses | Banteq",
    "descripcion": (
        "Programari de gestió a mida per a pimes: canvia Excels dispersos per una eina privada amb usuaris "
        "i permisos. Barcelona, el Vallès i tot Espanya."
    ),
    "h1": "Programari a mida d’ús intern per a pimes",
    "subtitulo": "Una eina privada, feta per a com treballa el teu equip, que substitueix els Excel dispersos i els correus.",
    "intro": [
        "El programari a mida d’ús intern és una aplicació privada que es construeix per als processos de la teva empresa: comandes, clients, parts de treball, inventari o aprovacions. No és pública: hi entra només el teu equip, amb usuari i amb permisos segons la seva funció. És per a pimes que avui porten aquesta feina en diversos Excel, fulls compartits i correus, i volen una sola eina amb les dades en un únic lloc.",
        [("a", "Explica’ns què portes avui a l’Excel", "#hablemos"), " i mirem si compensa una primera versió petita. Pots veure exemples del que es construeix a les demostracions d’", ("a", "informes automàtics", "/ca/automatitzacions/informes"), " i de ", ("a", "CRM", "/ca/automatitzacions/crm"), "."],
        ["Prefereixes ordenar la feina repetitiva sense crear una aplicació nova? Mira l’", ("a", "automatització de processos", "/ca/automatitzacio-processos"), "."],
    ],
    "secciones": [
        ("Per a qui és i per a qui no", [
            ("ul", [
                [("b", "Hi encaixa si "), "la informació està repartida en diversos Excel que s’envien per correu, hi ha versions que no coincideixen i algú dedica hores a ajuntar-les."],
                [("b", "Hi encaixa si "), "el teu procés és propi i cap programa estàndard el cobreix sense forçar-lo."],
                [("b", "Potser no cal si "), "un programa que ja existeix fa el que necessites. En aquest cas t’ho diem: és millor no construir el que ja està fet."],
                [("b", "No és el que busques si "), "necessites un web públic o una botiga. Per a això, mira el ", ("a", "desenvolupament web a mida", "/ca/desenvolupament-web"), "."],
                [("b", "Si tens una consulta de psicologia, "), "mira primer Nara, el nostre ", ("a", "programari per a psicòlegs", "/ca/programari-per-a-psicolegs"), "."],
            ]),
        ]),
        ("Un exemple: de tres Excel a una sola eina", [
            ("p", "És un exemple il·lustratiu, no un client concret: una distribuïdora petita que controla les comandes, l’estoc i els lliuraments."),
            ("tabla", (
                ["", "Abans", "Després"],
                [
                    ["On són les dades", "Tres Excel (comandes, estoc i lliuraments) que s’envien per correu i es copien a mà", "Una aplicació interna amb una sola base de dades"],
                    ["Com es veu el dia", "Cal obrir els tres fitxers i creuar-los", "Un tauler amb les comandes del dia i el seu estat"],
                    ["Què passa si alguna cosa s’endarrereix", "Es detecta quan el client truca", "L’eina avisa el responsable que un lliurament va amb retard"],
                    ["Versions", "Cada persona treballa amb la seva còpia", "Tothom veu i edita el mateix, amb registre de qui ha canviat què"],
                ],
            )),
            ("p", "Cada empresa és diferent: aquest exemple només mostra el tipus de canvi. L’abast real es defineix amb tu abans de construir res."),
        ]),
        ("Qui veu i edita què", [
            ("p", "L’accés és amb usuari i es controla per rols. Aquests són rols d’exemple; els definim amb el teu equip i es poden ajustar."),
            ("tabla", (
                ["Rol", "Què veu", "Què pot editar"],
                [
                    ["Direcció", "Taulers i informes de tota l’activitat", "Configuració, usuaris i permisos"],
                    ["Oficina / administració", "Comandes, clients, facturació i lliuraments", "Fitxes de clients, comandes i estats"],
                    ["Comercial", "Els seus clients i les seves comandes", "Els seus pressupostos i les notes de seguiment"],
                    ["Magatzem o tècnic de camp", "Només les tasques, lliuraments o parts que té assignats", "L’estat de les seves tasques i el part de treball"],
                ],
            )),
        ]),
        ("Software de gestió a mida: CRM, comandes i estoc", [
            ("p", "Un programari o software de gestió a mida reuneix en una sola aplicació el que avui portes en fulls separats: clients, pressupostos, comandes, estoc i facturació. Té els camps i els passos de la teva empresa, sense mòduls que no faràs servir."),
            ("p", ["Es pot començar només per una part, com un CRM a mida per a l’equip comercial, i afegir-hi la resta quan aquella part ja funcioni. Si ja tens un ERP que compleix, el mantenim i hi connectem l’eina. Mira com es veu a la ", ("a", "demostració de CRM", "/ca/automatitzacions/crm"), "."]),
        ]),
        ("Què es pot construir", [
            ("ul", [
                [("b", "Taulers. "), "El que importa avui, en una pantalla i sempre al dia."],
                [("b", "Fitxes de clients i comandes. "), "Amb el seu historial, documents i estat."],
                [("b", "Parts de treball. "), "Que l’equip de camp omple des del mòbil i arriben a l’oficina sense passar pel correu."],
                [("b", "Inventari. "), "Entrades, sortides i avisos quan alguna cosa s’acaba."],
                [("b", "Aprovacions. "), "Sol·licituds que passen per qui les ha de validar, amb registre."],
                [("b", "Informes. "), "Les dades de l’eina, a punt per revisar o descarregar."],
            ]),
        ]),
        ("Connectat amb el que ja fas servir", [
            ("p", ["No comencem de zero ni t’obliguem a deixar els teus programes. L’eina pot llegir o importar els teus fulls d’Excel o Google Sheets, enviar i rebre correus, i connectar-se per API amb el teu ERP o el teu CRM quan ho permeten. Per als avisos i les tasques entre programes fem servir ", ("a", "n8n i altres integracions", "/ca/automatitzacio-n8n"), " i, si el que necessites és treure feina repetitiva sense una aplicació nova, l’", ("a", "automatització de processos", "/ca/automatitzacio-processos"), " pot ser suficient."]),
        ]),
        ("No és un SaaS públic", [
            ("p", ["És una eina d’ús intern per a la teva empresa: no és un producte que venguem a tercers ni una plataforma oberta. Es dissenya per als teus processos i la fa servir el teu equip. Si el que necessites és un web públic perquè et trobin clients, consulta el ", ("a", "desenvolupament web a mida", "/ca/desenvolupament-web"), "."]),
        ]),
        ("Preguntes freqüents", [
            ("faq", [
                ("Quant costa el programari a mida?", "Depèn de l’abast: quants processos cobreix, quants usuaris i amb quins programes es connecta. El pressupostem després d’entendre el teu procés, i recomanem començar per una primera versió petita que es pugui provar. Si vols ordenar les idees abans, comencem per una diagnosi dels teus processos."),
                ("Quin abast té una primera versió?", "Un procés concret i ben delimitat, per exemple les comandes d’un departament, amb els seus usuaris, els seus permisos i les dades que ja tens. El teu equip la fa servir, veiem què hi falta i després s’amplia amb el que hagi demostrat ser útil."),
                ("S’integra amb el nostre Excel, ERP o CRM?", "En general sí: es poden importar fulls d’Excel o Google Sheets i connectar amb l’ERP o el CRM per API, sempre que el programa ofereixi aquesta connexió. Ho revisem al principi, abans de comprometre l’abast."),
                ("Qui pot veure les dades?", "Només qui tingui usuari. L’accés es controla per rols i permisos, de manera que cada persona veu i edita el que correspon a la seva funció. On s’allotgen les dades, qui hi pot accedir i com es lliura el codi s’acorden per escrit a la proposta."),
                ("En què es diferencia de contractar un programa estàndard?", "Un programa estàndard s’adapta a moltes empreses, i la teva s’adapta a ell. Una eina a mida es construeix a partir del teu procés, amb els camps, els passos i els avisos que necessites. La contrapartida és que cal definir-la bé i mantenir-la; per això, si un programa estàndard ja cobreix el teu cas, no et proposarem construir-ne un altre."),
                ("Quant triga?", "Depèn de l’abast. Una primera versió petita es planifica per fases, i el termini es fixa a la proposta, un cop entès el procés. No donem terminis abans de conèixer-lo."),
            ]),
        ]),
        ("Ordenem els teus Excel?", [
            ("p", [_ZONA_CA + " ", ("a", "Explica’ns el teu cas", "#hablemos"), " i et proposem un primer pas raonable."]),
            ("p", ["També et pot interessar: ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), ", ", ("a", "automatització amb n8n", "/ca/automatitzacio-n8n"), " i ", ("a", "desenvolupament web a mida", "/ca/desenvolupament-web"), "."]),
        ]),
    ],
}

# ---------------------------------------------------------------- English
_ZONA_EN = ("We are based in Santa Perpètua de Mogoda (Barcelona) and work with businesses in Barcelona, the Vallès and, "
            "remotely, the rest of Spain.")

SOFTWARE_EN = {
    "slug": "en/custom-software",
    "es": "software-a-medida",
    "id": "bqEnSoft1",
    "nombre": "Custom internal software",
    "title": "Custom Internal Software for SMEs | Banteq",
    "descripcion": (
        "We replace scattered spreadsheets and emails with a private custom tool for your team only, "
        "with logins and permissions. For SMEs in Barcelona and across Spain."
    ),
    "h1": "Custom internal software for SMEs",
    "subtitulo": "A private tool built around how your team works, replacing scattered spreadsheets and email chains.",
    "intro": [
        "Custom internal software is a private application built around your company's own processes: orders, customers, job sheets, stock or approvals. It is not public: only your team can use it, with a login and permissions that match their role. It is for SMEs that currently run this work across several spreadsheets, shared files and emails, and want a single tool with all the data in one place.",
        [("a", "Tell us what you run in spreadsheets today", "#hablemos"), " and we will see whether a small first version is worthwhile. You can see examples of what gets built in the ", ("a", "automated reports", "/en/automations/reports"), " and ", ("a", "CRM", "/en/automations/crm"), " demos."],
        ["Would you rather sort out repetitive work without creating a new application? See ", ("a", "process automation", "/en/process-automation"), "."],
    ],
    "secciones": [
        ("Who it is for, and who it is not", [
            ("ul", [
                [("b", "It fits if "), "your information is spread across several spreadsheets sent by email, versions do not match and someone spends hours putting them together."],
                [("b", "It fits if "), "your process is your own and no standard package covers it without forcing it."],
                [("b", "You may not need it if "), "an existing product already does what you need. We will tell you so: it is better not to build what already exists."],
                [("b", "It is not what you are after if "), "you need a public website or an online shop. For that, see ", ("a", "custom web development", "/en/web-development"), "."],
                [("b", "If you run a psychology practice, "), "look at Nara first, our ", ("a", "software for psychologists", "/en/software-for-psychologists"), "."],
            ]),
        ]),
        ("An example: from three spreadsheets to one tool", [
            ("p", "This is an illustrative example, not a specific client: a small distributor that keeps track of orders, stock and deliveries."),
            ("tabla", (
                ["", "Before", "After"],
                [
                    ["Where the data lives", "Three spreadsheets (orders, stock and deliveries) emailed around and copied by hand", "An internal application with a single database"],
                    ["How the day looks", "You have to open all three files and cross-check them", "A dashboard with today's orders and their status"],
                    ["What happens when something is late", "It is noticed when the customer calls", "The tool alerts the person in charge that a delivery is running late"],
                    ["Versions", "Everyone works on their own copy", "Everyone sees and edits the same data, with a record of who changed what"],
                ],
            )),
            ("p", "Every company is different: this example only shows the kind of change involved. The real scope is agreed with you before anything is built."),
        ]),
        ("Who sees and edits what", [
            ("p", "Access is by login and controlled by role. These are example roles; we define them with your team and they can be adjusted."),
            ("tabla", (
                ["Role", "What they see", "What they can edit"],
                [
                    ["Management", "Dashboards and reports covering all activity", "Settings, users and permissions"],
                    ["Office / administration", "Orders, customers, invoicing and deliveries", "Customer records, orders and statuses"],
                    ["Sales", "Their own customers and orders", "Their own quotes and follow-up notes"],
                    ["Warehouse or field technician", "Only the tasks, deliveries or job sheets assigned to them", "The status of their tasks and the job sheet"],
                ],
            )),
        ]),
        ("What can be built", [
            ("ul", [
                [("b", "Dashboards. "), "What matters today, on one screen and always up to date."],
                [("b", "Customer and order records. "), "With their history, documents and status."],
                [("b", "Job sheets. "), "Filled in by the field team from a phone and sent to the office without going through email."],
                [("b", "Stock. "), "Goods in, goods out and alerts when something is running low."],
                [("b", "Approvals. "), "Requests routed to whoever has to approve them, with a record."],
                [("b", "Reports. "), "The tool's data, ready to review or download."],
            ]),
        ]),
        ("Connected to what you already use", [
            ("p", ["We do not start from scratch or make you give up your current programs. The tool can read or import your Excel or Google Sheets files, send and receive emails, and connect through an API to your ERP or CRM where they allow it. For alerts and tasks between programs we use ", ("a", "n8n and other integrations", "/en/n8n-automation"), ", and if what you need is to cut repetitive work without a new application, ", ("a", "process automation", "/en/process-automation"), " may be enough."]),
        ]),
        ("This is not a public SaaS", [
            ("p", ["It is an internal tool for your company: not a product we sell to third parties and not an open platform. It is designed around your processes and used by your team. If what you need is a public website so customers can find you, see ", ("a", "custom web development", "/en/web-development"), "."]),
        ]),
        ("Frequently asked questions", [
            ("faq", [
                ("How much does custom software cost?", "It depends on the scope: how many processes it covers, how many users and which programs it connects to. We quote once we understand your process, and we recommend starting with a small first version that can be tested. If you want to organise your ideas first, we start with a diagnosis of your processes."),
                ("What does a first version cover?", "One specific, well-defined process, for example a department's orders, with its users, its permissions and the data you already have. Your team uses it, we see what is missing and it is extended afterwards with whatever has proved useful."),
                ("Does it integrate with our Excel files, ERP or CRM?", "In general, yes: Excel or Google Sheets files can be imported and the ERP or CRM can be connected through an API, provided the program offers that connection. We check this at the start, before committing to a scope."),
                ("Who can see the data?", "Only people with a login. Access is controlled by roles and permissions, so each person sees and edits what belongs to their job. Where the data is hosted, who can access it and how the code is handed over are agreed in writing in the proposal."),
                ("How is it different from buying a standard program?", "A standard program is built for many companies, and yours adapts to it. A custom tool is built from your process, with the fields, steps and alerts you need. The trade-off is that it has to be defined well and maintained; so if a standard program already covers your case, we will not propose building another."),
                ("How long does it take?", "It depends on the scope. A small first version is planned in phases, and the timescale is set in the proposal once we understand the process. We do not give timescales before then."),
            ]),
        ]),
        ("Shall we sort out your spreadsheets?", [
            ("p", [_ZONA_EN + " ", ("a", "Tell us about your case", "#hablemos"), " and we'll suggest a sensible first step."]),
            ("p", ["You may also be interested in: ", ("a", "process automation", "/en/process-automation"), ", ", ("a", "n8n automation", "/en/n8n-automation"), " and ", ("a", "custom web development", "/en/web-development"), "."]),
        ]),
    ],
}
