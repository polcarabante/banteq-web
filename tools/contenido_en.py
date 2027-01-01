"""Versión en inglés de la web (/en/…). Misma estructura que contenido_ca.py.

SERVICIOS_EN: las cinco páginas de servicio (contenido propio, con HTML inicial y datos
estructurados). TEXTOS_EN: castellano → inglés de todo lo demás (menú, pie, formularios, home,
proyectos, avisos legales, demostraciones…); lo traduce banteq-i18n.js (ver tools/idiomas.py).
Inglés británico, tono directo y sin promesas que la web en castellano no haga.
"""
import contenido as C
import contenido_ca as CA

ALTERNA_EN = ("This page is also available in ", {"es": "Spanish", "ca": "Catalan"}, " and ", ".")
INICIO = "Home"
AUDIENCIA = "SMEs and small businesses"

ZONA_FRASE = ("We are based in Santa Perpètua de Mogoda (Barcelona) and work with businesses in Barcelona, the Vallès and, "
              "remotely, the rest of Spain.")
_TANCAMENT = [ZONA_FRASE + " ", ("a", "Tell us about your case", "#hablemos"), " and we'll suggest a sensible first step."]

FORMULA_FRASE = f"We build your first informational website or redesign your current one. Development costs €{C.FORMULA_DESARROLLO}. We deduct €{C.FORMULA_POR_RECOMENDACION} for each new client you refer who buys a service within your first 12 months: it costs €{C.FORMULA_CON_UNA} with one and is free with two. Minimum maintenance fee of €35/month for a minimum of 12 months. Prices exclude VAT."
FORMULA_NOTA = "From your third successful referral onwards, you get three months off maintenance for each new paying client, even after the first year. A contact form is included. Online shops, bookings and integrations are quoted separately."
FORMULA_HOME = (
    f"Development of your informational website: €{C.FORMULA_DESARROLLO} with no referrals, €{C.FORMULA_CON_UNA} with one and €0 with two.",
    "A referral counts when a new client you recommend buys a service in your first 12 months. Maintenance is paid separately: minimum fee of €35/month for at least 12 months. Prices exclude VAT.",
)

GARANTIA = {
    "ref": ("Automations we implement with a guarantee have 60 days to prove they save you time. "
            "If they don't, we refund the implementation fee."),
    "alcance": ("It covers the implementation of the automations included in the guarantee. It does not include maintenance, "
                "external tools or third-party costs."),
    "enlace": ("Guarantee terms", "/aviso-legal#garantia"),
}

# ---------------------------------------------------------------------------
# Interfaz (menú, pie, formulario de contacto y ventana de la Fórmula Banteq): castellano → inglés.
# ---------------------------------------------------------------------------
INTERFAZ_EN = {
    "Hablemos": "Let's talk",
    "Inicio": "Home",
    "Proyectos": "Projects",
    "Automatización": "Automation",
    "Inteligencia artificial": "Artificial intelligence",
    "n8n e integraciones": "n8n and integrations",
    "Desarrollo web": "Web development",
    "Mantenimiento web": "Web maintenance",
    "Aviso legal": "Legal notice",
    "Privacidad": "Privacy",
    "Cuéntanos qué quieres mejorar.": "Tell us what you want to improve.",
    "Empezamos por ahí.": "We'll start there.",
    "Revisaremos tu caso y te diremos qué tiene sentido automatizar, qué herramientas conectar o cómo mejorar tu web.":
        "We'll review your case and tell you what makes sense to automate, which tools to connect or how to improve your website.",
    "Tu nombre*": "Your name*",
    "¿Qué te gustaría mejorar?*": "What would you like to improve?*",
    "¿Cómo prefieres que te contactemos?": "How would you prefer us to contact you?",
    "Recomendado": "Recommended",
    "Correo electrónico": "Email",
    "Recomendamos WhatsApp para una comunicación más rápida y directa.": "We recommend WhatsApp for faster, more direct communication.",
    "Prefijo del país": "Country code",
    "Enviar solicitud": "Send request",
    "¡Gracias! Te escribimos pronto": "Thank you! We'll write to you soon",
    "No se ha podido enviar": "It could not be sent",
    "Escribe tu nombre.": "Enter your name.",
    "Escribe el nombre de tu empresa.": "Enter your company name.",
    "Cuéntanos qué te gustaría mejorar.": "Tell us what you'd like to improve.",
    "Escribe tu número de WhatsApp.": "Enter your WhatsApp number.",
    "Revisa el número: en España son 9 cifras (por ejemplo, 612 345 678).": "Check the number: in Spain it has 9 digits (for example, 612 345 678).",
    "Revisa el número de teléfono (sin el prefijo del país).": "Check the phone number (without the country code).",
    "Introduce un número de teléfono válido.": "Enter a valid phone number.",
    "Escribe tu correo electrónico.": "Enter your email address.",
    "Revisa el correo: parece incompleto (por ejemplo, nombre@empresa.com).": "Check the email: it looks incomplete (for example, name@company.com).",
    "Revisa los campos marcados.": "Check the highlighted fields.",
    "Revisa el campo marcado.": "Check the highlighted field.",
    "Enviando tu solicitud…": "Sending your request…",
    "No hemos podido confirmar el envío. Inténtalo de nuevo.": "We couldn't confirm that it was sent. Please try again.",
    "Ya hemos recibido esta solicitud. Te escribiremos pronto.": "We've already received this request. We'll write to you soon.",
    "No hemos podido enviar tu solicitud. Inténtalo de nuevo en unos minutos.": "We couldn't send your request. Please try again in a few minutes.",
    "No hemos podido enviar tu solicitud. Revisa tu conexión e inténtalo de nuevo.": "We couldn't send your request. Check your connection and try again.",
    "Envío no confirmado": "Sending not confirmed",
    "Tu web, nueva o renovada.": "Your first website or a redesign.",
    "Desarrollo gratis con dos clientes recomendados.": "Free development with two paying referrals.",
    "¿No tienes web? Pide tu primera web": "Request your first website (form in Spanish)",
    "con dos clientes que contraten en 12 meses": "with two paying referrals in 12 months",
    "hasta": "up to",
    "de descuento al cambiar de proveedor": "off when switching providers",
    "de ahorro al mes": "saved per month",
    "Ya tengo web. Comparar cuotas": "I have a website. Compare fees",
    "¿Ya tienes web?": "Already have a website?",
    "Compara tu cuota actual. Para tu primera web no necesitas factura previa.": "Compare your current fee. You don’t need a previous invoice for your first website.",
    C.FORMULA_FRASE: FORMULA_FRASE,
    C.FORMULA_NOTA: FORMULA_NOTA,
    C.FORMULA_HOME[0]: FORMULA_HOME[0],
    C.FORMULA_HOME[1]: FORMULA_HOME[1],
    "Condiciones completas": "Full terms",
    "Tu web actual": "Your current website",
    "¿Cuánto pagas al mes por el mantenimiento de tu web? (sin IVA)": "How much do you pay per month to maintain your website? (excluding VAT)",
    "¿Por dónde te enviamos la propuesta?": "Where should we send the proposal?",
    "Quiero mi propuesta": "I want my proposal",
    "Usaremos estos datos solo para preparar y enviarte la propuesta.": "We'll use this data only to prepare and send you the proposal.",
    "Política de privacidad": "Privacy policy",
    "Solicitud recibida": "Request received",
    "Cerrar": "Close",
    "Nombre de tu empresa": "Your company name",
    "tuempresa.com": "yourcompany.com",
    "Por ejemplo, 120": "For example, 120",
    "Tu correo electrónico": "Your email address",
    "Escribe la dirección de tu web actual.": "Enter the address of your current website.",
    "Revisa la dirección: por ejemplo, tuempresa.com.": "Check the address: for example, yourcompany.com.",
    "Indica cuánto pagas al mes, aunque sea aproximado.": "Say how much you pay per month, even if approximate.",
    "Escribe el importe en euros, por ejemplo 120.": "Enter the amount in euros, for example 120.",
}

REGLAS_EN = [
    (r"^Te escribiremos por WhatsApp al (.+)\.$", "We'll write to you on WhatsApp at $1."),
    (r"^Te responderemos a (.+) y te hemos enviado una confirmación\.$", "We'll reply to $1 and have sent you a confirmation."),
    (r"^Te responderemos a (.+)\.$", "We'll reply to $1."),
    (r"^Con (.+) €/mes, tu cuota con Banteq sería de$", "With €$1/month, your fee with Banteq would be"),
    (r"^: (.+) € menos al mes\. Te la confirmamos al revisar tu mantenimiento actual\.$",
     ": €$1 less per month. We'll confirm it once we review your current maintenance."),
    (r"^La cuota mínima de mantenimiento con Banteq es de (.+) €/mes, así que con (.+) €/mes no habría descuento\.$",
     "The minimum maintenance fee with Banteq is €$1/month, so at €$2/month there would be no discount."),
    (r"^Te responderemos en menos de 48 h por WhatsApp al (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\. Te hemos enviado una confirmación a tu correo\.$",
     "We'll reply within 48 hours on WhatsApp at $1 with the proposal for your remodelled website and the maintenance offer. We've sent a confirmation to your email."),
    (r"^Te responderemos en menos de 48 h por WhatsApp al (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\.$",
     "We'll reply within 48 hours on WhatsApp at $1 with the proposal for your remodelled website and the maintenance offer."),
    (r"^Te responderemos en menos de 48 h a (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\. Te hemos enviado una confirmación a tu correo\.$",
     "We'll reply within 48 hours to $1 with the proposal for your remodelled website and the maintenance offer. We've sent a confirmation to your email."),
    (r"^Te responderemos en menos de 48 h a (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\.$",
     "We'll reply within 48 hours to $1 with the proposal for your remodelled website and the maintenance offer."),
]


SERVICIOS_EN = [
    {
        "slug": "en/process-automation",
        "es": "automatizacion-procesos",
        "id": "bqEnAuto1",
        "nombre": "Process automation",
        "title": "Process automation for SMEs with WhatsApp Business | Banteq",
        "descripcion": "Automate WhatsApp Business bookings, CRM follow-ups, orders and invoices. Try Banteq’s interactive demos for small businesses across Spain.",
        "h1": "Business process automation for SMEs",
        "subtitulo": "We connect WhatsApp Business to your calendar and CRM to keep track of every booking.",
        "intro": [
            "Before automating, we trace how requests arrive, who handles them and where work stalls. You receive a process and risk assessment and a separate review of automation opportunities. You decide whether to proceed with implementation.",
            "How many messages does it take to book an appointment? At Banteq we help small businesses across Spain automate WhatsApp conversations, log orders and process invoices using their existing software. You decide when your team steps in.",
            "Invoices entered by hand, emails that have to be forwarded, data copied from one spreadsheet to another, "
            "requests left unanswered. These are small tasks that add up to hours every week and end up causing mistakes.",
            "At Banteq we analyse how your business works, decide with you what is worth automating and build it on top of "
            "your own tools, with human review where it is needed.",
        ],
        "secciones": [
            ("A WhatsApp Business chatbot for appointments", [
                ("p", "Imagine a customer opens WhatsApp from your garage website and asks, “Can I bring my car in for an oil change tomorrow afternoon?” The chatbot checks how long the service takes and looks at your calendar. “I have 4 pm or 6:30 pm available. Which works best for you?”"),
                ("p", "If the customer picks 4 pm, the system checks the slot again, books it and sends a confirmation. Customers can opt in to a reminder before their visit. If they ask for a repair quote, the chatbot passes the conversation to your team with the previous messages."),
                ("p", [("a", "Try the booking demo", "/en/automations/bookings"), ": you pick a time for a real video call with us and get the confirmation by email. For simulated conversations about appointments, tables and quotes, see our ", ("idioma", "WhatsApp chatbot examples for businesses", "/chatbot-whatsapp", "es"), " (in Spanish)."]),
                ("p", [("a", "Tell us which calendar you use", "#hablemos"), "."]),
            ]),
            ("Which processes we automate", [
                ("ul", [
                    [("b", "Documents and invoices. "), "They arrive, are sorted and are recorded without being retyped, with a person validating whatever needs it."],
                    [("b", "Emails and forms. "), "Every request reaches the right person, is recorded and gets a reply."],
                    [("b", "Sales and CRM. "), "Contacts sorted, personalised replies, automatic follow-up and a CRM that is always up to date."],
                    [("b", "Reports and data. "), "Automatic reports, weekly metrics and alerts so you can decide with up-to-date information."],
                    [("b", "Tool integration. "), "Email, Drive, Excel, CRM, ERP or WhatsApp connected to each other, so information moves from one to the next without copying and pasting."],
                ]),
            ]),
            ("Examples of automations", [
                ("p", "This is what a task looks like once it stops being done by hand. These are typical examples; in your business they are adapted to your software and the way you work."),
                ("ul", [
                    [("b", "Supplier invoices. "), "The invoice arrives by email, the supplier, date and amounts are read, they are entered in your spreadsheet or management software and the PDF is filed in its folder. A person only reviews the ones that don't add up."],
                    [("b", "Website enquiries. "), "Each form creates the contact in your CRM, sends a confirmation to whoever wrote and alerts the team member who has to reply."],
                    [("b", "Quotes and enquiries. "), "Incoming emails are sorted by type, a record is created with the details and a draft reply is prepared for you to review and send. If the request comes in via WhatsApp, this is what ", ("idioma", "a quote request to an installer", "/chatbot-whatsapp#presupuestos", "es"), " could look like (simulated conversation, in Spanish)."],
                    [("b", "Weekly report. "), "Sales, order or incident data is collected from each tool and arrives summarised in your inbox every Monday."],
                    [("b", "Bookings and appointments. "), "The appointment goes into the calendar, the customer receives a confirmation and a reminder, and changes update themselves."],
                ]),
            ]),
            ("Before and after automating", [
                ("p", "Three illustrative examples of everyday tasks in an SME. They are not specific clients: in your business they are adapted to your software and the way you work."),
                ("ul", [
                    [("b", "Orders by email. "), "Before: the order arrives by email and someone copies it by hand into Excel or the ERP. After: the order is recorded and confirmed to the customer automatically, and a person reviews the ones with missing or inconsistent data."],
                    [("b", "Appointments by phone or WhatsApp. "), "Before: they are written down on paper or in a notebook. After: the customer books online, receives a confirmation and a reminder, and the appointment lands in the calendar."],
                    [("b", "Supplier invoices. "), "Before: PDFs arrive by email and are typed in one by one. After: they are read and recorded, the PDF is filed in its folder and a person only reviews the ones that don't add up."],
                ]),
                ("p", ["This is what a booking looks like: ", ("a", "bookings demo", "/en/automations/bookings"), ". You can also see the automated ", ("a", "invoices", "/en/automations/invoices"), " and ", ("a", "CRM", "/en/automations/crm"), ". They are interactive demos."]),
            ]),
            ("How to estimate whether a task is worth automating", [
                ("p", "Pick a task from a typical week, such as copying emailed orders into Excel. Count the orders and time how long each one takes. When you trial the new workflow, include the time someone still spends reviewing exceptions and correcting errors."),
                ("p", "For example, processing 100 orders a month in 2 minutes each instead of 6 frees up 6 hours and 40 minutes. At €24 an hour, that time is worth €160 a month. Subtract ongoing software and maintenance costs, then divide the setup cost by the monthly benefit to estimate the payback period. If the monthly benefit is zero or negative, these savings will not cover the investment."),
                ("p", ["To explore the numbers for your business, ", ("a", "tell us which task you repeat", "#hablemos"), ", which tools you use and how often you do it. Time saved translates into cash savings only if it reduces an actual expense."]),
            ]),
            ("We start with a diagnostic", [
                ("p", "Before automating anything, we analyse how your business works and draw a map of its processes, tools and connections. That map shows where time is lost and what is best to automate first."),
                ("p", "We prepare two separate diagnostics: processes and automation opportunities. The first organises how you work and helps prepare the way towards ISO 9001. The second identifies tasks that could be done with less time and fewer errors. We will contact you within 72 calendar hours to go over the conclusions, fees and delivery terms. Submitting the questionnaire does not mean hiring us or paying anything."),
                ("p", ["After that we follow a clear process: design, development, testing and training for your team. This is ", ("a", "how we work", "/#como-trabajamos"), "."]),
            ]),
            ("About the tools you already use", [
                ("p", ["There is no need to switch software. We work with Microsoft 365, Google Drive, WhatsApp, Notion, Airtable or Odoo, and connect them with n8n, Make or custom integrations when the process calls for it. We explain this in ", ("a", "n8n automation and tool integration", "/en/n8n-automation"), "."]),
                ("p", ["When the task requires understanding text, such as reading a document, sorting an email or drafting a reply, we add ", ("a", "artificial intelligence", "/en/artificial-intelligence"), " to the process."]),
                ("p", ["If your data lives in several Excel files and connecting tools is no longer enough, we also build ", ("a", "custom software for internal use", "/en/custom-software"), "."]),
            ]),
            ("With control and oversight", [
                ("ul", [
                    "Human review at sensitive steps",
                    "A record of every action",
                    "Secure integrations and data protection",
                    "Testing with real or test data before going live",
                ]),
            ]),
            ("60-day guarantee", [
                ("garantia", GARANTIA),
            ]),
            ("A real case: RentUp Capital", [
                ("p", "For RentUp Capital, a real estate investment firm, we automated everything that happens after someone submits a form on their website: each contact is saved to their list, the person receives an email confirmation and the team gets an alert with all the details."),
                ("p", [("a", "See the RentUp Capital project", "/proyectos/rentup-capital")]),
            ]),
            ("Frequently asked questions", [
                ("faq", [
                    ("Which processes can be automated?", "Those that repeat and follow clear rules: recording documents and invoices, replying to and sorting emails, moving data between programs, following up on contacts or preparing reports. In the diagnostic we see which ones are worth it in your case."),
                    ("Does it integrate with the tools we already use?", "Yes. There is no need to switch software: we start from the ones your business already uses (email, spreadsheets, CRM, ERP, WhatsApp…) and connect them to each other. We only propose a new tool when it solves something the current ones can't."),
                    ("What happens if an automation gets something wrong?", "We design them with validations, action logs and human review at sensitive steps, and we test them before they go live. Important decisions still go through a person."),
                    ("Do we need technical knowledge?", "No. We take care of the analysis, development, integrations and testing. Afterwards we train your team and leave documentation so they can use the system independently."),
                    ("How much does it cost to automate a process?", "It depends on the scope: the process and the tools that need to be connected. Once we have understood the process, we give you a written quote, and we separate the setup from the recurring licence and maintenance costs so you can compare them with the time your team gets back. For automations covered by the guarantee, if you don't save time within 60 days, we refund the implementation fee under its terms."),
                    ("What does a first phase include?", "We choose one specific process with you and take it from start to finish: analysis, workflow design, connection to your tools, testing and training for your team. What is in and out of scope is set out in writing before we start."),
                    ("How is our company's data handled?", "It is handled in line with the GDPR and only for the agreed scope. We keep human review at the steps where it matters, and who has access to what and who owns each part of the project is agreed in writing in the proposal."),
                    ("How much time will it save?", "It depends on how often the task is repeated and how long it takes today. For automations with a guarantee we put it in writing before starting: how much time your team spends on the process and how it will be measured afterwards."),
                    ("Do you work with companies outside Barcelona?", "Yes. Analysis, development and training can be done remotely, so we work with businesses across Spain. With companies in Barcelona and the Vallès we can also meet in person."),
                ]),
            ]),
            ("Shall we talk about your processes?", [
                ("p", _TANCAMENT),
                ("p", ["You may also be interested in: ", ("a", "artificial intelligence for businesses", "/en/artificial-intelligence"), ", ", ("a", "n8n automation", "/en/n8n-automation"), ", ", ("a", "custom software", "/en/custom-software"), " and ", ("a", "web design for SMEs", "/en/web-development"), "."]),
            ]),
        ],
    },
    {
        "slug": "en/artificial-intelligence",
        "es": "inteligencia-artificial",
        "id": "bqEnIntA1",
        "nombre": "Artificial intelligence for businesses",
        "title": "Artificial intelligence for businesses in Barcelona | Banteq",
        "descripcion": (
            "AI assistants for businesses in Barcelona and the Vallès: they read documents, sort emails and draft "
            "replies. Your team reviews and decides."
        ),
        "h1": "Artificial intelligence for businesses",
        "subtitulo": "Assistants that respond, sort and draft inside your tools, with your team in charge.",
        "intro": [
            "Before building an AI assistant, we check which information is current, who may access it and when a person should step in. The review may show that organising your documents comes first.",
            "At Banteq we build artificial intelligence assistants for SMEs in Barcelona and the Vallès area: they read documents, sort emails and requests, "
            "answer routine enquiries and prepare drafts inside the tools you already use. Always with human review: the AI proposes and your team decides.",
            "Artificial intelligence is already useful in the day-to-day of an SME: it answers enquiries, finds information "
            "in your documents, sorts what comes in and prepares drafts. The hard part is not using it, but applying it where it really adds value.",
            "At Banteq we build it into your processes and the tools you already use, and we make clear what the AI does and what a person still decides.",
        ],
        "secciones": [
            ("What can AI do in a small business?", [
                ("ul", [
                    [("b", "Customer service. "), "Assistants that answer the usual questions and pass to your team the ones that need a person."],
                    [("b", "Questions about your internal documentation. "), "Your team asks in their own words and the assistant replies from the company's documents."],
                    [("b", "Document reading. "), "Invoices, orders or forms from which data is extracted so it can be recorded without retyping."],
                    [("b", "Sorting requests. "), "Every email or form arrives labelled and with the right person."],
                    [("b", "Draft replies. "), "The AI prepares the text; a person reviews and sends it."],
                ]),
                ("p", ["An illustrative example: a customer writes on WhatsApp, “after lunch works better for me”. The AI interprets the message, the system checks the free afternoon slots and the assistant asks which one they prefer before confirming. You can see simulated conversations on our ", ("idioma", "WhatsApp chatbot for businesses", "/chatbot-whatsapp", "es"), " page, including a ", ("idioma", "quote request", "/chatbot-whatsapp#presupuestos", "es"), " (in Spanish)."]),
                ("p", ["Choosing a free slot in a calendar doesn't need AI: see for yourself in the ", ("a", "online booking demo", "/en/automations/bookings"), "."]),
            ]),
            ("When does it make sense to use AI, and when not?", [
                ("p", ["AI adds value when the task requires understanding language: reading text that doesn't always arrive in the same form, deciding what a message is about or drafting a reply. If the task follows fixed rules, such as moving a piece of data from one program to another, a simpler automation is usually enough, and it is cheaper and more predictable. Our guide to ", ("a", "eight practical AI use cases in SMEs", "/guias/ia-en-pymes-casos-practicos"), " (in Spanish) explains which decisions are best left to the team."]),
                ("p", ["That is why we don't start with the technology. We look at the process first and then decide whether it needs AI, a ", ("a", "process automation", "/en/process-automation"), " without AI, or both."]),
            ]),
            ("Who decides: the AI or your team?", [
                ("p", "We don't leave sensitive processes unsupervised. We design every solution with human review, action logs and validations: the AI prepares, classifies and carries out tasks, and important decisions still go through a person."),
                ("p", ["Email is a good example: in our guide to an ", ("a", "AI email assistant with human review", "/guias/asistente-ia-correo-revision-humana"), " (in Spanish) we explain what the AI prepares and what a person always checks before sending."]),
            ]),
            ("How is your data protected?", [
                ("ul", [
                    "We use the data you provide only for the agreed scope",
                    "We protect it with appropriate security measures",
                    "We do not use it to train public AI models without your express permission",
                ]),
                ("p", ["We explain this in detail in our ", ("a", "privacy policy", "/privacidad"), "."]),
            ]),
            ("Which tools does it connect to?", [
                ("p", ["We work with OpenAI models and connect them to your email, your documents, your CRM or WhatsApp using ", ("a", "n8n, Make or custom integrations", "/en/n8n-automation"), ". Afterwards we train your team and leave documentation so they can use the system independently."]),
            ]),
            ("Frequently asked questions", [
                ("faq", [
                    ("What is the difference between automation and artificial intelligence?", "An automation follows fixed rules: if this happens, do that. Artificial intelligence interprets texts, documents or messages that don't follow a set format. The most common approach is to combine them: the AI understands what comes in and the automation does the rest."),
                    ("Does AI replace people on the team?", "No. It takes care of repetitive tasks, such as sorting, searching for information or writing a first draft, so your team can spend its time on what needs judgement. Important decisions still go through a person."),
                    ("What happens to our company's data?", "It is used only for the agreed scope, protected with appropriate security measures and not used to train public AI models without your express permission."),
                    ("Is it suitable for a small business?", "Yes, if there is a specific task that repeats: always answering the same questions, reading documents or sorting emails. What matters is not the size of the company, but choosing the first use case well."),
                    ("Where do we start?", "With a process diagnostic: we analyse how your business works and choose the first use case with you, the one that saves the most time with the least risk."),
                ]),
            ]),
            ("Shall we talk about your case?", [
                ("p", _TANCAMENT),
                ("p", ["You may also be interested in: ", ("a", "process automation", "/en/process-automation"), ", ", ("a", "n8n automation", "/en/n8n-automation"), " and ", ("a", "custom software for internal use", "/en/custom-software"), "."]),
            ]),
        ],
    },
    {
        "slug": "en/n8n-automation",
        "es": "automatizacion-n8n",
        "id": "bqEnN8nI1",
        "nombre": "n8n automation and tool integration",
        "title": "n8n consultant in Barcelona: custom integrations | Banteq",
        "descripcion": (
            "We implement n8n for companies in Barcelona and across Spain: email, Excel, CRM, ERP and your website "
            "connected, in the cloud or on your own server."
        ),
        "h1": "n8n automation and tool integration",
        "subtitulo": "Your programs, connected to each other: information moves from one to the next without copying and pasting.",
        "intro": [
            "Our n8n consulting starts with a process review. If two systems show different amounts for the same order, we agree which record to trust and who resolves discrepancies before connecting them.",
            "Most businesses already have good tools. The problem is that they don't talk to each other: the order is in one program, the customer in another and the invoice in a third, and someone spends part of the day moving data from one place to another.",
            "At Banteq we connect those tools with n8n, with Make or with custom integrations through their APIs, depending on what suits each case.",
        ],
        "secciones": [
            ("What n8n is and what we use it for", [
                ("p", "n8n is an automation tool that connects applications through workflows: when something happens in one program, a series of steps runs in others. It can be used in n8n's cloud or installed on your own server, and it lets us add custom logic and artificial intelligence when the workflow needs it."),
                ("p", "We use it for processes that cross several tools: collecting a piece of data, transforming it, checking it and leaving it where it belongs, with alerts if something fails."),
            ]),
            ("Which tools we connect", [
                ("ul", [
                    [("b", "Email and documents. "), "Microsoft 365 and Google Drive."],
                    [("b", "Data and management. "), "Excel, Airtable, Notion and Odoo."],
                    [("b", "Customers. "), "Your CRM, WhatsApp and your website forms."],
                    [("b", "Artificial intelligence. "), "OpenAI models to read, sort or draft inside the workflow."],
                    [("b", "Programs without a connector. "), "If the tool has an API, we integrate it on a custom basis."],
                ]),
            ]),
            ("Examples of workflows", [
                ("ul", [
                    [("b", "From Excel to the CRM. "), "Every new row creates or updates the contact, with no duplicates."],
                    [("b", "From email to a folder. "), "Attachments from a type of email are saved with the right name and in the right place, and who sent them is noted."],
                    [("b", "From a form to the team. "), "The request is recorded, the sender gets a confirmation and the person responsible is alerted."],
                    [("b", "From a booking to the calendar. "), "The workflow checks that the slot is still free, records the appointment and sends the confirmation and the reminder. Try it in the ", ("a", "online booking demo", "/en/automations/bookings"), "."],
                    [("b", "From WhatsApp to the CRM. "), "The quote request is added to the customer's record, or a new record is created, and the team gets a follow-up task. See ", ("idioma", "an example with a simulated conversation", "/chatbot-whatsapp#presupuestos", "es"), " (in Spanish)."],
                    [("b", "From several tools to one report. "), "Data is gathered every week and arrives summarised by email."],
                ]),
                ("p", ["In ", ("a", "process automation", "/en/process-automation"), " we explain which tasks are best to automate first and how we decide."]),
            ]),
            ("n8n, Make or Zapier: differences and how we choose", [
                ("p", "There is no single best tool for everything. We choose based on the volume of operations, how sensitive the data is, the tools you already have and who will maintain the workflow afterwards. If you already work with Make, Zapier or another platform, we start from there."),
                ("tabla", (
                    ["", "n8n", "Make", "Zapier"],
                    [
                        ["What you pay for", "Each workflow execution, however many steps it has", "Credits: most actions use one", "Tasks: each step that completes (triggers and filters don't count)"],
                        ["Own server", "Yes: the Community edition installs on your server for free", "No, only in their cloud", "No, only in their cloud"],
                        ["Where the data stays", "On your server or in n8n's cloud", "In their cloud; a European data zone can be chosen", "In their cloud"],
                        ["Best fit", "Long or high-volume workflows, and data you'd rather keep in-house", "Visual scenarios of medium complexity with no server to maintain", "Simple automations between well-known apps"],
                    ],
                )),
                ("p", "So a ten-step workflow that runs a thousand times a month counts as a thousand executions in n8n, while Make and Zapier count the actions in each step. When none of the three fits, or the volume is very high, we build a custom integration with each program's API."),
                ("p", "Prices and terms for each tool change often: we check them against current rates in every proposal."),
            ]),
            ("Workflows you can maintain", [
                ("ul", [
                    "A record of every run and alerts when something fails",
                    "Human review at sensitive steps",
                    "Testing with real or test data before going live",
                    "Documentation and training so your team understands what each workflow does",
                ]),
            ]),
            ("Frequently asked questions", [
                ("faq", [
                    ("Do I need to have n8n already?", "No. If you already use it, we work on your installation. If not, we suggest the option that fits your case: n8n's cloud, your own server or another tool."),
                    ("n8n or Make?", "It depends on the process. We look at the volume, the data involved and who will maintain it, and we explain why we recommend one or the other."),
                    ("Is n8n free?", "n8n's Community edition can be installed for free on your own server for a company's internal use: what you pay for is the server and its maintenance. n8n's cloud has paid plans based on the number of executions per month."),
                    ("Can you connect a program that has no integration?", "If the program offers an API, yes: we build the integration to measure. If it doesn't, we look for an alternative, such as working with its exports."),
                    ("What happens if a workflow fails?", "Every workflow logs what it does and alerts you when something doesn't go as it should, so it can be fixed as soon as possible. Sensitive steps include human review."),
                    ("Does our data leave the company?", "It only passes through the tools we agree on and is used for the agreed scope. When it makes sense, n8n can be installed on your own server."),
                ]),
            ]),
            ("Shall we talk about your tools?", [
                ("p", _TANCAMENT),
                ("p", ["You may also be interested in: ", ("a", "process automation", "/en/process-automation"), ", ", ("a", "artificial intelligence for businesses", "/en/artificial-intelligence"), " and ", ("a", "custom software for internal use", "/en/custom-software"), "."]),
            ]),
        ],
    },
    {
        "slug": "en/web-development",
        "es": "desarrollo-web",
        "id": "bqEnWebM1",
        "nombre": "Custom web development",
        "title": "Custom web development for businesses | Banteq",
        "descripcion": "We design and build custom websites for businesses in Barcelona, the Vallès and across Spain. Forms, bookings and WhatsApp, connected. Request a quote.",
        "h1": "Custom web development for businesses",
        "subtitulo": "We design and build your website, or renew the one you have, so your customers understand what you do and can ask you for a quote or an appointment. We work with businesses in Barcelona, the Vallès and across Spain.",
        "intro": [
            "Tell us what you offer and what you want visitors to do. If you have a website, send us the link.",
            [("a", "Request a quote", "#hablemos"), " · ", ("a", "I want my first website", "/desarrollo-web/cuestionario"), " (in Spanish)"],
            ["In the questionnaire, choose a design reference, describe your services and tell us what visitors need to do, such as book an appointment or request a quote."],
        ],
        "secciones": [
            ("What kinds of websites we build", [
                ("ul", [
                    [("b", "Corporate websites. "), "Modern and carefully crafted, designed to explain clearly what you do."],
                    [("b", "Website redesign. "), "A new look, better structure and an experience designed mobile-first."],
                    [("b", "Interactive experiences. "), "Animations, 3D and journeys that make a product clear at a glance."],
                    [("b", "Multilingual websites. "), "With the right terminology in each language."],
                    [("b", "Custom features. "), "Newsletters, dedicated areas or whatever your business needs."],
                ]),
            ]),
            ("A connected website, not a brochure", [
                ("ul", [
                    "Forms that save each request in your CRM",
                    "Automatic confirmation to whoever writes",
                    "An instant alert to your team",
                    "Integration with your email and your automations",
                ]),
                ("p", ["It is the same work we do in ", ("a", "process automation", "/en/process-automation"), ", applied to your website."]),
                ("p", ["Your website can also open a conversation with a ", ("idioma", "WhatsApp chatbot", "/chatbot-whatsapp", "es"), " or collect ", ("idioma", "quote requests", "/chatbot-whatsapp#presupuestos", "es"), " with the details you need to price them (examples in Spanish). It can also show your free slots, as in our ", ("a", "online booking demo", "/en/automations/bookings"), ". These integrations are quoted separately."]),
                ("p", ["If your data lives in several Excel files and you need more than a website, we build ", ("a", "custom software for internal use", "/en/custom-software"), "."]),
            ]),
            ("Fast and well built", [
                ("p", "A design that adapts to mobile, tablet and desktop, good performance and a technical foundation ready to grow with you. We also take care of the structure and SEO of every page, so your customers can find you."),
            ]),
            ("Before and after renewing a website", [
                ("p", "Two illustrative examples of everyday situations. They are not specific clients: in your case they are adapted to your business."),
                ("ul", [
                    [("b", "An old website. "), "Before: a website that doesn't display well on mobile and has fallen behind. After: a renewed website, with a new look, better structure and a design made mobile-first."],
                    [("b", "The contact form. "), "Before: the form sends an email nobody checks and enquiries get lost. After: the form records every request, confirms to whoever wrote and alerts the team straight away."],
                ]),
                ("p", ["Real cases: at ", ("a", "RentUp Capital", "/en/projects/rentup-capital"), " the forms record each contact and alert the team, and ", ("a", "Margon", "/en/projects/margon"), " is a corporate website in five languages."]),
            ]),
            ("Real projects", [
                ("p", [("b", "Margon. "), "A corporate website in five languages for a metalworking company, with a page for each sector, an interactive walk through the inside of a train and a news section with a newsletter. ", ("a", "See the Margon project", "/proyectos/margon")]),
                ("p", [("b", "RentUp Capital. "), "An eleven-page website for a real estate investment firm, with connected forms that record each contact and alert the team. ", ("a", "See the RentUp Capital project", "/proyectos/rentup-capital")]),
            ]),
            ("Banteq Formula: how much your website development costs", [
                ("p", FORMULA_FRASE),
                ("p", [FORMULA_NOTA + " ", ("a", "Full terms", "/aviso-legal"), "."]),
                ("p", ["Fee examples and what is included are in ", ("a", "web maintenance for businesses", "/en/web-maintenance"), "."]),
                ("formula", "Find out how it works"),
            ]),
            ("Frequently asked questions", [
                ("faq", [
                    ("How long does Banteq take to deliver an informational website?", "We deliver an informational website in under a week once we agree on the scope and receive the materials. For an online store or a website with integrations, we confirm the delivery date in the proposal."),
                    ("How much does a website cost?", f"Developing an informational website costs €{C.FORMULA_DESARROLLO}. If one business you refer buys a service in your first 12 months, it costs €{C.FORMULA_CON_UNA}, and if two do, €0. Prices exclude VAT. Minimum maintenance fee of €35/month + VAT with a 12-month minimum commitment. We quote separately for shops, booking systems and integrations."),
                    ("What does a first phase of the project include?", "A typical first phase is an informational website with a mobile-friendly design, the company's basic content and a contact form. Anything beyond that is quoted separately and only done if you accept it."),
                    ("Do you work with templates?", "You can choose a Lovable template as a visual starting point. We adapt the design, content and features to your business."),
                    ("Can you redesign the website we already have?", "Yes. We renew websites that have fallen behind: a new look, better structure and an experience designed mobile-first."),
                    ("Can the website be connected to the tools we already use?", "Yes. Forms can save each request in your CRM, send a confirmation to whoever wrote, alert your team straight away and connect to your email, with no manual work."),
                    ("How is the data from the forms handled?", "It is handled in line with the GDPR and only for the agreed purpose. Who has access to what and who owns each part of the project is agreed in writing in the proposal."),
                    ("Do you build websites in several languages?", "Yes. The website we built for Margon, for example, is available in five languages, with the right technical terminology in each."),
                ]),
            ]),
            ("Shall we talk about your website?", [
                ("p", _TANCAMENT),
                ("p", ["You may also be interested in: ", ("a", "web maintenance for businesses", "/en/web-maintenance"), " and ", ("a", "process automation", "/en/process-automation"), "."]),
            ]),
        ],
    },
    {
        "slug": "en/web-maintenance",
        "es": "mantenimiento-web",
        "id": "bqEnMant1",
        "nombre": "Web maintenance for businesses",
        "title": "Website maintenance · Minimum €35/month + VAT | Banteq",
        "descripcion": "Minimum web maintenance fee of €35/month + VAT for at least 12 months. Free development or redesign if two businesses you refer hire us in year one.",
        "h1": "Website maintenance for small businesses · Minimum €35/month + VAT",
        "subtitulo": "Your first informational site or the redesign of your existing one is free if two businesses you refer buy a service in your first 12 months. Maintenance is paid separately, for a minimum of 12 months.",
        "intro": [
            f"Developing an informational website costs €{C.FORMULA_DESARROLLO}. If one business you refer buys a service in your first 12 months, it costs €{C.FORMULA_CON_UNA}, and if two do, €0. Prices exclude VAT.",
            "If you are switching from another provider, the fee is based on what you pay today, 25% less (a discount of up to €50/month), with a minimum of €35/month + VAT. Online shops, booking systems, complex integrations and other advanced developments are quoted separately and only carried out if you accept them.",
            "Many businesses pay every month for the maintenance of a website that hasn't changed in years. The fee carries on; the website falls behind.",
        ],
        "secciones": [
            ("How the Banteq Formula works", [
                ("p", "From your third successful referral onwards, you get three months of maintenance credited for each new customer you refer who buys a service, even after the first year."),
                ("ul", [
                    "If you already have a website and pay for maintenance, you tell us how much; if you don't have one, you fill in the website questionnaire",
                    "We review your current website, if you have one, and its technical needs",
                    "You receive a proposal with the fee and, in writing, what the website includes",
                    "If you accept, we redesign or build the website and take over its maintenance",
                ]),
                ("formula", "Calculate my fee"),
            ]),
            ("What you would pay", [
                ("p", "If you are switching provider, the discount is the lowest of these three amounts: 25% of your current fee, €50 per month, or the difference between your fee and €35. The fee with Banteq never falls below €35 per month. Some examples, excluding VAT:"),
                ("ul", [f"If you pay €{a:g}/month, you would pay €{n:g}/month: €{h:g} less every month." for a, n, h in C.FORMULA_EJEMPLOS]),
            ]),
            ("What your informational website includes", [
                ("p", "A simple informational website with:"),
                ("ul", [
                    "A modern, professional design that adapts to mobile devices",
                    "Basic content about the company, its services and contact details",
                    "A working contact form",
                    "Basic structure and navigation",
                ]),
                ("p", "Online shops, booking systems, complex integrations, custom animations and other advanced developments are not part of the informational website: they are quoted separately and only carried out if you accept them."),
            ]),
            ("Clear terms", [
                ("ul", [
                    "If you are switching provider, your current fee must be verifiable with an invoice or an equivalent document",
                    "For your first website, no invoice or previous provider is needed",
                    "Minimum maintenance fee of €35/month + VAT with a 12-month minimum commitment",
                    "Before starting, what is included and what would carry an extra cost is specified in writing",
                    "No additional charges are made without your prior authorisation",
                ]),
                ("p", ["The full terms are in the ", ("a", "legal notice", "/aviso-legal"), "."]),
            ]),
            ("First website, or something more?", [
                ("p", ["To request your first website, ", ("a", "fill in the website questionnaire", "/desarrollo-web/cuestionario"), " (in Spanish). If you need more than an informational website (an online shop, bookings or integrations with your tools), we quote it separately under ", ("a", "web design for SMEs", "/desarrollo-web"), ". To see how we work, here are two real web design projects: ", ("a", "the Margon website", "/proyectos/margon"), ", in five languages, and ", ("a", "the RentUp Capital website", "/proyectos/rentup-capital"), ", with forms that record every contact."]),
            ]),
            ("Frequently asked questions", [
                ("faq", [
                    ("How much do I pay per month for web maintenance?", "The minimum fee is €35/month + VAT. If you are switching provider, it is calculated from what you pay today: 25% less, with a maximum discount of €50/month and a minimum fee of €35/month; for example, €100/month becomes €75/month, and €300/month becomes €250/month. If you pay €35 or less today, or it is your first website, there is no discount. Amounts exclude VAT."),
                    ("What is included?", "The informational website, whether a redesign or your first site, is a simple informational website with a modern mobile-friendly design, basic content about your company, services and contact details, a working contact form, and basic structure and navigation. What maintenance includes is set out in writing in the proposal. Online shops, booking systems, complex integrations, custom animations and advanced developments are quoted separately and only carried out if you accept them."),
                    ("I already have a website: how does it work?", "If you pay another provider for maintenance, you tell us how much and show it with an invoice or an equivalent document. We review your current website and send you a proposal with the fee and, in writing, what the redesign includes and what would cost extra. If you accept, we redesign the website and take over its maintenance; we make no charges without your authorisation."),
                    ("Can I get my first website for free?", f"Yes, if two businesses you refer buy a service. Developing an informational website costs €{C.FORMULA_DESARROLLO}. If one business you refer buys a service in your first 12 months, it costs €{C.FORMULA_CON_UNA}, and if two do, €0. Prices exclude VAT. You do not need a previous invoice. Maintenance is charged separately at a minimum of €35/month + VAT with a 12-month minimum commitment."),
                    ("Do I need an invoice from my current provider?", "Only if you are switching provider: the fee you pay today, which is used to calculate the discount, is verified with an invoice or an equivalent document. For your first website, no invoice or previous provider is needed."),
                ]),
            ]),
            ("Shall we talk about your website?", [
                ("p", _TANCAMENT),
            ]),
        ],
    },
]

import textos_demos, textos_home, textos_legal, textos_proyectos, textos_meta  # noqa: E402

TABLAS = [textos_home.TABLA, textos_demos.TABLA, textos_proyectos.TABLA, textos_legal.TABLA, textos_meta.TABLA]
TEXTOS_EN = CA.fundir(INTERFAZ_EN, 2)

from servicio_software import SOFTWARE_EN  # noqa: E402
SERVICIOS_EN.insert(1, SOFTWARE_EN)
from servicio_psicologos import PSICOLOGOS_EN  # noqa: E402
SERVICIOS_EN.insert(2, PSICOLOGOS_EN)
