"""Versión en catalán de las páginas de servicio (/ca/…).

Mismo contenido que contenido.SERVICIOS, traducido: sin datos nuevos, sin cifras ni testimonios que
no estén en castellano. Cada página lleva "es": la ruta de su par en castellano (hreflang y enlace
de idioma). Las páginas de proyecto, las legales y la home siguen solo en castellano: los enlaces
hacia ellas lo indican.

INTERFAZ_CA / INTERFAZ_CA_REGLAS: textos del menú, el pie, el formulario y la ventana de la Fórmula
Banteq, que en estas páginas traduce assets-banteq/web/banteq-ca.js sobre la página ya pintada (el
código de la web en castellano no cambia). tools/build.py comprueba que cada texto en castellano
sigue existiendo tal cual; si alguien lo cambia, el build avisa para actualizar la traducción.
"""
import contenido as C

ZONA_FRASE = ("Som a Santa Perpètua de Mogoda (Barcelona) i treballem amb empreses de Barcelona, el Vallès i, "
              "en remot, de la resta d'Espanya.")
_TANCAMENT = [ZONA_FRASE + " ", ("a", "Explica'ns el teu cas", "#hablemos"), " i et proposem un primer pas raonable."]

FORMULA_FRASE = f"Creem el teu web informatiu des de zero o redissenyem el que tens. El desenvolupament costa {C.FORMULA_DESARROLLO} €. Descomptem {C.FORMULA_POR_RECOMENDACION} € per cada client nou que contracti un servei per recomanació teva durant els primers 12 mesos: amb un costa {C.FORMULA_CON_UNA} € i amb dos et surt de franc. Quota mínima de manteniment de 35 €/mes amb 12 mesos de permanència. Preus sense IVA."
FORMULA_NOTA = "Des del tercer client que contracti un servei per recomanació teva, descomptem tres mesos de manteniment per cadascun, fins i tot després del primer any. Incloem un formulari de contacte. Les botigues, les reserves i les integracions es pressuposten a part."
FORMULA_HOME = (
    f"Desenvolupament del teu web informatiu: {C.FORMULA_DESARROLLO} € sense recomanacions, {C.FORMULA_CON_UNA} € amb una i 0 € amb dues.",
    "Compten els clients nous que contracten un servei per recomanació teva durant els teus primers 12 mesos. El manteniment es paga a part: quota mínima de 35 €/mes amb 12 mesos de permanència. Preus sense IVA.",
)

GARANTIA = {
    "ref": ("Les automatitzacions que implantem amb garantia tenen 60 dies per demostrar que t'estalvien temps. "
            "Si no ho fan, et retornem el cost d'implementació."),
    "alcance": ("Cobreix la implementació de les automatitzacions incloses en la garantia. No inclou manteniment, "
                "eines externes ni costos de tercers."),
    "enlace": ("Condicions de la garantia", "/aviso-legal#garantia"),
}

# Frase de cambio de idioma al final de cada página de servicio, con un enlace por idioma.
ALTERNA_CA = ("Aquesta pàgina també està disponible en ", {"es": "castellà", "en": "anglès"}, " i ", ".")

SERVICIOS_CA = [
    {
        "slug": "ca/automatitzacio-processos",
        "es": "automatizacion-procesos",
        "id": "bqCaAuto1",
        "nombre": "Automatització de processos",
        "title": "Empresa per automatitzar processos a Barcelona | Banteq",
        "descripcion": "Som una empresa per automatitzar processos de pimes: comandes, cites, factures i correus, amb les eines que ja fas servir. Barcelona, el Vallès i en remot.",
        "h1": "Automatització de processos per a pimes",
        "subtitulo": "Connectem WhatsApp Business amb l’agenda i el CRM perquè cada cita quedi registrada.",
        "intro": [
            "Abans d’automatitzar, revisem amb el teu equip com arriba cada petició, qui l’atén i on s’encalla. Reps un diagnòstic de processos i vulnerabilitats i un altre d’oportunitats d’automatització. Tu decideixes si vols que les implementem.",
            "Quants missatges intercanvies per concretar una cita? A Banteq t’ajudem a automatitzar WhatsApp, registrar comandes i processar factures amb els programes que ja fas servir. Tu decideixes què es pot resoldre automàticament i quan hi intervé el teu equip.",
            "Cada cop que arriba una comanda per correu, algú n’ha de copiar les dades a l’Excel? Des de Santa Perpètua de Mogoda ajudem pimes de Barcelona i del Vallès, com les de Sabadell, Terrassa, Granollers o Mollet, a automatitzar feines com aquesta. L’equip continua revisant les dades que falten o que no quadren.",
            ["A ", ("a", "RentUp Capital", "/proyectos/rentup-capital"), " vam connectar els formularis del web amb la seva llista de contactes. Quan algú hi deixa les dades, rep una confirmació i l’equip rep un avís per fer-ne el seguiment."],
            [("a", "Vull saber si puc automatitzar una tasca", "#hablemos"), ". Explica’ns què fas a mà, amb quins programes treballes i quantes vegades al mes ho repeteixes. Si et cal una diagnosi avançada, t’explicarem què inclou i quant costa abans de contractar-la."],
        ],
        "secciones": [
            ("Xatbot per a WhatsApp Business amb reserva de cites", [
                ("p", "Imagina que un client escriu al teu taller des del web. «Puc portar el cotxe demà a la tarda per fer un canvi d’oli?» El xatbot consulta la durada del servei i la disponibilitat del taller. «Tinc hora a les 16 h o a les 18.30 h. Quina et va millor?»"),
                ("p", "Si tria les 16 h, el sistema torna a comprovar que l’hora estigui lliure, registra la cita i envia la confirmació. Si el client vol un recordatori, el rep abans de la visita. Si demana pressupost per a una avaria, el taller rep la conversa amb els missatges anteriors."),
                ("p", [("a", "Prova la demostració de reserves", "/ca/automatitzacions/reserves"), ": tries hora per a una videotrucada real amb nosaltres i reps la confirmació per correu. Per veure converses simulades de cites, taules i pressupostos, consulta els ", ("idioma", "exemples de xatbot de WhatsApp per a empreses", "/chatbot-whatsapp", "es"), " (en castellà)."]),
                ("p", [("a", "Explica’ns quina agenda fas servir", "#hablemos"), "."]),
            ]),
            ("Quins processos automatitzem", [
                ("ul", [
                    [("b", "Documents i factures. "), "Es reben, es classifiquen i es registren sense tornar-los a teclejar, amb una persona que valida el que ho necessita."],
                    [("b", "Correus i formularis. "), "Cada sol·licitud arriba a qui toca, queda registrada i rep resposta."],
                    [("b", "Vendes i CRM. "), "Contactes classificats, respostes personalitzades, seguiment automàtic i un CRM sempre al dia."],
                    [("b", "Informes i dades. "), "Informes automàtics, mètriques setmanals i alertes per decidir amb informació al dia."],
                    [("b", "Connexió entre eines. "), "Correu, Drive, Excel, CRM, ERP o WhatsApp connectats entre si, perquè la informació passi de l'una a l'altra sense copiar i enganxar."],
                ]),
            ]),
            ("Automatització de comandes per correu, web i WhatsApp", [
                ("p", "Automatitzar les comandes és fer que cadascuna entri sola a l’Excel, a l’ERP o al programa de gestió, arribi per on arribi, i que una persona només revisi les que tenen algun dubte."),
                ("ul", [
                    [("b", "Entrada. "), "La comanda arriba per correu, en un PDF, pel formulari del web o per WhatsApp."],
                    [("b", "Lectura i comprovació. "), "S’extreuen el client, les referències i les quantitats, i es comparen amb el teu catàleg i les fitxes de client."],
                    [("b", "Registre. "), "Si tot quadra, la comanda es crea al teu programa i el client en rep la confirmació."],
                    [("b", "Excepcions. "), "Si falta una dada, la referència no existeix o la comanda sembla repetida, passa al teu equip amb el missatge original al costat."],
                ]),
                ("p", ["Si el problema és que les comandes viuen en diversos Excel, potser et convé un ", ("a", "programari de gestió a mida", "/ca/programari-a-mida"), ". Per valorar el teu cas, ", ("a", "explica’ns com t’arriben les comandes", "#hablemos"), "."]),
            ]),
            ("Exemples d'automatitzacions", [
                ("p", "Així queda una tasca quan deixa de fer-se a mà. Són exemples habituals; a la teva empresa s'adapten als teus programes i a la teva manera de treballar."),
                ("ul", [
                    [("b", "Factures de proveïdors. "), "La factura arriba per correu, se'n llegeixen el proveïdor, la data i els imports, s'anota al teu full de càlcul o al teu programa de gestió i el PDF s'arxiva a la seva carpeta. Una persona revisa només les que no quadren."],
                    [("b", "Sol·licituds del web. "), "Cada formulari crea el contacte al teu CRM, envia una confirmació a qui escriu i avisa la persona de l'equip que ha de respondre."],
                    [("b", "Pressupostos i consultes. "), "Els correus entrants es classifiquen per tipus, es crea la fitxa amb les dades i es prepara un esborrany de resposta per revisar i enviar. Si la petició entra per WhatsApp, així seria ", ("idioma", "una sol·licitud de pressupost a un instal·lador", "/chatbot-whatsapp#presupuestos", "es"), " (conversa simulada, en castellà)."],
                    [("b", "Informe setmanal. "), "Les dades de vendes, comandes o incidències es recullen de cada eina i arriben resumides al correu cada dilluns."],
                    [("b", "Reserves i cites. "), "La cita queda al calendari, el client rep la confirmació i un recordatori, i els canvis s'actualitzen sols."],
                ]),
            ]),
            ("Abans i després d’automatitzar", [
                ("p", "Tres exemples il·lustratius de tasques habituals en una pime. No són clients concrets: a la teva empresa s’adapten als teus programes i a la teva manera de treballar."),
                ("ul", [
                    [("b", "Comandes per correu. "), "Abans: la comanda arriba per correu i algú la copia a mà a l’Excel o a l’ERP. Després: la comanda es registra i es confirma automàticament al client, i una persona revisa les que tenen dades que falten o no quadren."],
                    [("b", "Cites per telèfon o WhatsApp. "), "Abans: s’apunten en paper o en una llibreta. Després: el client reserva en línia, rep la confirmació i un recordatori, i la cita queda al calendari."],
                    [("b", "Factures de proveïdors. "), "Abans: els PDF arriben al correu i es teclegen un per un. Després: es llegeixen i es registren, el PDF s’arxiva a la seva carpeta i una persona revisa només les que no quadren."],
                ]),
                ("p", ["Així es veu una reserva: ", ("a", "demostració de reserves", "/ca/automatitzacions/reserves"), ". També pots veure com es veuen les ", ("a", "factures", "/ca/automatitzacions/factures"), " i el ", ("a", "CRM", "/ca/automatitzacions/crm"), " automatitzats. Són demostracions interactives."]),
            ]),
            ("Com pots calcular si et surt a compte automatitzar una tasca?", [
                ("p", "Tria una tasca d’una setmana habitual, com ara passar comandes del correu a l’Excel. Compta les comandes i mesura quants minuts hi dediques cada vegada. Quan provis el nou procés, compta també el temps de revisar les excepcions i corregir els errors."),
                ("p", "Exemple orientatiu: si tramites 100 comandes al mes i passes de 6 a 2 minuts per comanda, alliberes 6 hores i 40 minuts al mes. Si valores l’hora en 24 €, recuperes temps per valor de 160 € mensuals. Resta-hi les llicències i el manteniment i divideix la inversió inicial pel benefici mensual per saber en quants mesos l’amortitzaries. Si el benefici és zero o negatiu, aquest estalvi no permet recuperar la inversió."),
                ("p", ["Per valorar el teu cas, ", ("a", "explica’ns quina tasca repeteixes", "#hablemos"), ", amb quins programes la fas i quantes vegades al mes. El temps alliberat només és un estalvi de diners si redueix una despesa real."]),
                ("p", ["Si estàs comparant pressupostos de diversos proveïdors, la guia ", ("a", "com triar una empresa per automatitzar processos", "/guias/com-triar-empresa-automatitzacio-processos"), " proposa una prova amb tres comandes i quatre preguntes per comparar-los amb la mateixa tasca."]),
            ]),
            ("Quant costa automatitzar un procés en una pime?", [
                ("p", "El preu d’automatitzar un procés depèn de quants programes hi intervenen, de quantes vegades es repeteix la tasca, de les excepcions que cal resoldre i de quins passos ha de revisar una persona. Per això no hi ha una tarifa única: dues tasques que semblen iguals poden tenir un abast molt diferent. Al pressupost separem el que pagues una sola vegada, la implantació, del que es repeteix cada mes: les llicències i el manteniment."),
                ("p", "La taula compara tres tasques fictícies, sense imports, per mostrar què fa créixer l’abast en cada cas."),
                ("tabla", (
                    ["", "Formulari del web al CRM", "Factures de proveïdors", "Informe setmanal"],
                    [
                        ["Programes", "El formulari i el CRM", "El correu, el full de càlcul o el programa de gestió i la carpeta on s’arxiva el PDF", "Cada eina d’on surten les dades i el correu on arriba el resum"],
                        ["Volum", "Tantes execucions com sol·licituds", "Tantes execucions com factures", "Una execució per setmana"],
                        ["Excepcions", "Contactes duplicats i camps buits", "Imports que no quadren, proveïdors nous i factures escanejades", "Dades que falten o arriben tard en alguna eina"],
                        ["Revisió humana", "L’equip rep l’avís i respon la sol·licitud", "Una persona revisa les factures que no quadren", "Qui rep l’informe en valida les xifres abans de decidir"],
                        ["IA", "No cal: les dades arriben en camps fixos", "Sovint sí, per llegir factures que no arriben sempre igual", "No cal: les dades ja surten ordenades de cada eina"],
                        ["Manteniment", "Revisar el flux si canvia el formulari o el CRM", "Ajustar les regles quan entra un proveïdor amb un format nou", "Afegir o treure indicadors quan l’equip ho demana"],
                    ],
                )),
                ("p", "En tots tres casos, el pressupost té tres parts:"),
                ("ul", [
                    [("b", "Implantació. "), "Anàlisi del procés, disseny del flux, connexions amb els teus programes, proves amb dades d’exemple, posada en marxa, formació i documentació. Es paga una vegada."],
                    [("b", "Plataforma i llicències. "), "L’eina d’automatització, al núvol o en un servidor propi, i els consums d’altres serveis, com ara la IA, si escau. Es paga cada mes i pot créixer amb el volum."],
                    [("b", "Manteniment. "), "Qui supervisa els fluxos, qui atén les incidències i quins canvis o ampliacions es pressuposten a part."],
                ]),
                ("p", ["Si la tasca connecta diverses eines, a ", ("a", "automatització amb n8n", "/ca/automatitzacio-n8n"), " detallem què inclou cada partida i com es compten les execucions. Si cal llegir documents o classificar correus, com en l’exemple de les factures, hi afegim ", ("a", "intel·ligència artificial amb revisió humana", "/ca/intelligencia-artificial"), " i en preveiem el consum al pressupost."]),
                ("p", ["Per saber si et surt a compte, compara la implantació i les despeses mensuals amb el temps que recupera el teu equip, tal com explica l’apartat «Com pots calcular si et surt a compte automatitzar una tasca?». ", ("a", "Explica’ns la tasca, els programes i quantes vegades al mes es repeteix", "#hablemos"), " i et direm quins d’aquests factors pesen en el teu cas. Si cal una diagnosi avançada, t’explicarem què inclou i quant costa abans de contractar-la."]),
            ]),
            ("Comencem per un diagnòstic", [
                ("p", "Abans d'automatitzar res, analitzem com treballa la teva empresa i dibuixem un mapa dels seus processos, eines i connexions. Aquest mapa mostra on es perd temps i què convé automatitzar primer."),
                ("p", "Preparem dos diagnòstics separats: processos i oportunitats d'automatització. El primer organitza com treballeu i ajuda a preparar el camí cap a la ISO 9001. El segon identifica tasques que es podrien fer amb menys temps i errors. Us contactarem en menys de 72 hores naturals per comentar les conclusions, els honoraris i les condicions de lliurament. Enviar el qüestionari no suposa contractar ni pagar."),
                ("p", ["Després seguim un procés clar: disseny, desenvolupament, proves i formació del teu equip. Així és ", ("a", "com treballem", "/#como-trabajamos"), "."]),
            ]),
            ("Sobre les eines que ja fas servir", [
                ("p", ["No cal canviar de programes. Treballem amb Microsoft 365, Google Drive, WhatsApp, Notion, Airtable o Odoo, i les connectem amb n8n, Make o integracions a mida quan el procés ho requereix. Ho expliquem a ", ("a", "automatització amb n8n i integració d'eines", "/ca/automatitzacio-n8n"), "."]),
                ("p", ["Quan la tasca exigeix entendre un text, com ara llegir un document, classificar un correu o redactar una resposta, afegim ", ("a", "intel·ligència artificial", "/ca/intelligencia-artificial"), " al procés."]),
                ("p", ["Si les teves dades viuen en diversos Excel i connectar eines ja no n’hi ha prou, també fem ", ("a", "programari a mida d’ús intern", "/ca/programari-a-mida"), "."]),
            ]),
            ("Amb control i supervisió", [
                ("ul", [
                    "Revisió humana en els passos sensibles",
                    "Registre de cada acció",
                    "Integracions segures i protecció de dades",
                    "Proves amb dades reals o de prova abans de posar-ho en marxa",
                ]),
            ]),
            ("Garantia de 60 dies", [
                ("garantia", GARANTIA),
            ]),
            ("Preguntes freqüents", [
                ("faq", [
                    ("Quins processos es poden automatitzar?", "Els que es repeteixen i segueixen regles clares: registrar documents i factures, respondre i classificar correus, passar dades entre programes, fer seguiment de contactes o preparar informes. En el diagnòstic veiem quins compensen en el teu cas."),
                    ("S’integra amb les eines que ja fem servir?", "Sí. No cal canviar de programes: partim dels que ja fa servir la teva empresa (correu, fulls de càlcul, CRM, ERP, WhatsApp…) i els connectem entre si. Només proposem una eina nova quan resol alguna cosa que les actuals no poden."),
                    ("Què passa si una automatització s'equivoca?", "Les dissenyem amb validacions, registre d'accions i revisió humana en els passos sensibles, i les provem abans de posar-les en marxa. Les decisions importants continuen passant per una persona."),
                    ("Necessitem coneixements tècnics?", "No. Ens encarreguem de l'anàlisi, el desenvolupament, les integracions i les proves. Després formem el teu equip i deixem documentació perquè faci servir el sistema amb autonomia."),
                    ("Quant costa automatitzar un procés?", "Depèn de l’abast: dels programes que hi intervenen, del volum, de les excepcions i dels passos que ha de revisar una persona. Un cop entès el procés, et donem un pressupost per escrit. A l’apartat «Quant costa automatitzar un procés en una pime?» d’aquesta pàgina expliquem cada factor amb tres exemples i com separem la implantació de les llicències i el manteniment. En les automatitzacions incloses a la garantia, si en 60 dies no estalvies temps, et retornem el cost d’implementació segons les seves condicions."),
                    ("Què inclou una primera fase?", "Triem amb tu un procés concret i el portem de principi a fi: anàlisi, disseny del flux, connexió amb les teves eines, proves i formació del teu equip. El que queda dins i fora de l’abast es detalla per escrit abans de començar."),
                    ("Com es tracten les dades de la nostra empresa?", "Es tracten d’acord amb el RGPD i només per a l’abast acordat. Deixem revisió humana en els passos on importa, i qui hi té accés i a qui pertany cada element del projecte s’acorda per escrit a la proposta."),
                    ("Per què dos pressupostos per a la mateixa tasca poden ser tan diferents?", "Perquè sovint no tenen el mateix abast: l’un preveu els duplicats, les dades que falten i la revisió humana, i l’altre només el cas en què tot arriba bé. També pot variar qui paga les llicències i què cobreix el manteniment. Demana que cada proposta indiqui on comença i on acaba la feina i quines despeses es repeteixen cada mes."),
                    ("Demanar una valoració té cost?", "No. Enviar-nos la consulta o el qüestionari no suposa contractar ni pagar. Si el teu cas necessita una diagnosi avançada, que és de pagament, t’expliquem què inclou i quant costa abans que la contractis."),
                    ("Quant de temps s'estalvia?", "Depèn de quantes vegades es repeteix la tasca i de quant triga avui. En les automatitzacions amb garantia ho deixem per escrit abans de començar: quant de temps dedica el teu equip al procés i com es mesurarà després."),
                    ("Treballeu amb empreses de fora de Barcelona?", "Sí. L'anàlisi, el desenvolupament i la formació es poden fer en remot, així que treballem amb empreses d'arreu d'Espanya. Amb les de Barcelona i el Vallès (Sabadell, Terrassa, Granollers, Mollet o Santa Perpètua) també ens podem veure en persona."),
                ]),
            ]),
            ("Parlem dels teus processos?", [
                ("p", _TANCAMENT),
                ("p", ["També et pot interessar: ", ("a", "intel·ligència artificial per a empreses", "/ca/intelligencia-artificial"), ", ", ("a", "automatització amb n8n", "/ca/automatitzacio-n8n"), ", ", ("a", "programari a mida", "/ca/programari-a-mida"), " i ", ("a", "disseny web per a pimes", "/ca/desenvolupament-web"), "."]),
            ]),
        ],
    },
    {
        "slug": "ca/intelligencia-artificial",
        "es": "inteligencia-artificial",
        "id": "bqCaIntA1",
        "nombre": "Intel·ligència artificial per a empreses",
        "title": "IA per a empreses a Barcelona, amb revisió humana | Banteq",
        "descripcion": (
            "Assistents d'IA per a pimes de Barcelona i el Vallès: llegeixen documents, classifiquen correus i preparen "
            "esborranys. El teu equip revisa i decideix."
        ),
        "h1": "Intel·ligència artificial per a empreses",
        "subtitulo": "Assistents que atenen, classifiquen i redacten dins de les teves eines, amb el teu equip al comandament.",
        "intro": [
            "Abans de crear un assistent d’IA, comprovem amb el teu equip quina informació està al dia, qui la pot consultar i quan hi ha d’intervenir una persona. El diagnòstic pot indicar que primer cal ordenar els documents.",
            "A Banteq creem assistents d'intel·ligència artificial per a pimes de Barcelona i el Vallès: llegeixen documents, classifiquen correus i sol·licituds, "
            "responen les consultes habituals i preparen esborranys dins de les eines que ja fas servir. Sempre amb revisió humana: la IA proposa i el teu equip decideix.",
            "La intel·ligència artificial ja és útil en el dia a dia d'una pime: respon consultes, troba informació "
            "als teus documents, classifica el que entra i prepara esborranys. El difícil no és fer-la servir, sinó aplicar-la on de debò aporta.",
            "A Banteq la integrem en els teus processos i en les eines que ja utilitzes, i deixem clar què fa la IA i què continua decidint una persona.",
        ],
        "secciones": [
            ("Què pot fer la IA en una pime?", [
                ("ul", [
                    [("b", "Atenció al client. "), "Assistents que responen les consultes habituals i passen al teu equip les que necessiten una persona."],
                    [("b", "Consultes sobre la teva documentació interna. "), "El teu equip pregunta amb les seves paraules i l'assistent respon a partir dels documents de l'empresa."],
                    [("b", "Lectura de documents. "), "Factures, comandes o formularis dels quals s'extreuen les dades per registrar-les sense teclejar-les."],
                    [("b", "Classificació de sol·licituds. "), "Cada correu o formulari arriba etiquetat i a qui correspon."],
                    [("b", "Esborranys de resposta. "), "La IA prepara el text; una persona el revisa i l'envia."],
                ]),
                ("p", ["Un exemple il·lustratiu: un client escriu per WhatsApp «em va millor després de dinar». La IA interpreta el missatge, el sistema consulta les hores lliures de la tarda i l’assistent pregunta quina prefereix abans de confirmar. Pots veure converses simulades a la pàgina del ", ("idioma", "xatbot de WhatsApp per a empreses", "/chatbot-whatsapp", "es"), ", inclosa una ", ("idioma", "sol·licitud de pressupost", "/chatbot-whatsapp#presupuestos", "es"), " (en castellà)."]),
                ("p", ["Triar una hora lliure en un calendari no necessita IA: ho pots comprovar a la ", ("a", "demostració de reserves en línia", "/ca/automatitzacions/reserves"), "."]),
            ]),
            ("Quan té sentit fer servir IA i quan no?", [
                ("p", ["La IA aporta quan la tasca exigeix entendre llenguatge: llegir un text que no arriba sempre igual, decidir de què tracta un missatge o redactar una resposta. Si la tasca segueix regles fixes, com ara passar una dada d'un programa a un altre, sol ser suficient una automatització més senzilla, que és més barata i més previsible. La guia ", ("a", "vuit casos pràctics d'IA en pimes", "/guias/ia-en-pymes-casos-practicos"), " (en castellà) explica quines decisions convé deixar a l'equip."]),
                ("p", ["Per això no comencem per la tecnologia. Primer mirem el procés i després decidim si necessita IA, una ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), " sense IA o totes dues coses."]),
            ]),
            ("Qui decideix: la IA o el teu equip?", [
                ("p", "No deixem processos sensibles sense supervisió. Dissenyem cada solució amb revisió humana, registre d'accions i validacions: la IA prepara, classifica i executa tasques, i les decisions importants continuen passant per una persona."),
                ("p", ["Un exemple concret és el correu: a la guia sobre un ", ("a", "assistent d'IA per al correu amb revisió humana", "/guias/asistente-ia-correo-revision-humana"), " (en castellà) expliquem què prepara la IA i què revisa sempre una persona abans d'enviar."]),
            ]),
            ("Com es protegeixen les dades?", [
                ("ul", [
                    "Fem servir les dades que aportes només per a l'abast acordat",
                    "Les protegim amb mesures de seguretat adequades",
                    "No les fem servir per entrenar models d'IA públics sense el teu permís exprés",
                ]),
                ("p", ["Ho expliquem amb detall a la nostra ", ("a", "política de privacitat", "/privacidad"), "."]),
            ]),
            ("Amb quines eines es connecta?", [
                ("p", ["Treballem amb models d'OpenAI i els connectem amb el teu correu, els teus documents, el teu CRM o WhatsApp mitjançant ", ("a", "n8n, Make o integracions a mida", "/ca/automatitzacio-n8n"), ". Després formem el teu equip i deixem documentació perquè faci servir el sistema amb autonomia."]),
            ]),
            ("Preguntes freqüents", [
                ("faq", [
                    ("Quina diferència hi ha entre automatització i intel·ligència artificial?", "Una automatització segueix regles fixes: si passa això, fes allò. La intel·ligència artificial interpreta textos, documents o missatges que no segueixen un format. El més habitual és combinar-les: la IA entén el que entra i l'automatització fa la resta."),
                    ("La IA substitueix les persones de l'equip?", "No. S'ocupa de tasques repetitives, com ara classificar, buscar informació o redactar un primer esborrany, perquè el teu equip dediqui el temps al que requereix criteri. Les decisions importants continuen passant per una persona."),
                    ("Què passa amb les dades de la nostra empresa?", "Es fan servir només per a l'abast acordat, es protegeixen amb mesures de seguretat adequades i no s'utilitzen per entrenar models d'IA públics sense el teu permís exprés."),
                    ("Serveix per a un negoci petit?", "Sí, si hi ha una tasca concreta que es repeteix: respondre sempre les mateixes preguntes, llegir documents o classificar correus. L'important no és la mida de l'empresa, sinó triar bé el primer cas d'ús."),
                    ("Per on comencem?", "Per un diagnòstic de processos: analitzem com treballa la teva empresa i triem amb tu el primer cas d'ús, el que més temps estalvia amb menys risc."),
                ]),
            ]),
            ("Parlem del teu cas?", [
                ("p", _TANCAMENT),
                ("p", ["També et pot interessar: ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), ", ", ("a", "automatització amb n8n", "/ca/automatitzacio-n8n"), " i ", ("a", "programari a mida d’ús intern", "/ca/programari-a-mida"), "."]),
            ]),
        ],
    },
    {
        "slug": "ca/automatitzacio-n8n",
        "es": "automatizacion-n8n",
        "id": "bqCaN8nI1",
        "nombre": "Automatització amb n8n i integració d'eines",
        "title": "Consultor n8n a Barcelona: integracions a mida | Banteq",
        "descripcion": (
            "Implantem n8n a empreses de Barcelona i el Vallès: connectem correu, Excel, CRM, ERP i el teu web, "
            "al núvol o al teu servidor, amb avisos si falla."
        ),
        "h1": "Consultor n8n: automatització i integració d'eines",
        "subtitulo": "Els teus programes, connectats entre si: la informació passa de l'un a l'altre sense copiar i enganxar.",
        "intro": [
            "La consultoria amb n8n comença amb un diagnòstic. Si dos programes mostren imports diferents per a la mateixa comanda, acordem quin registre és correcte i qui resol les diferències abans de connectar els sistemes.",
            "La majoria de les empreses ja té bones eines. El problema és que no es parlen: la comanda és en un programa, el client en un altre i la factura en un tercer, i algú dedica part del dia a passar dades d'un lloc a un altre.",
            "A Banteq connectem aquestes eines amb n8n, amb Make o amb integracions a mida mitjançant les seves API, segons el que convingui a cada cas.",
        ],
        "secciones": [
            ("Consultoria n8n a Barcelona i a tot Espanya", [
                ("p", "Si busques un consultor d'n8n per a la teva empresa, ens encarreguem del projecte sencer: revisem el procés, dissenyem el flux, el connectem amb els teus programes, el provem amb dades d'exemple i formem qui l'ha de fer servir. Som a Santa Perpètua de Mogoda: amb empreses de Barcelona, Sabadell, Terrassa, Granollers o Mollet ens podem veure en persona, i amb la resta d'Espanya treballem en remot."),
                ("p", ["L'instal·lem al núvol d'n8n o en un servidor propi. Si les dades no han de sortir de la teva empresa, consulta ", ("a", "què cal revisar per fer servir n8n en un servidor propi amb el RGPD", "/guias/n8n-servidor-propio-rgpd"), " (en castellà). Si el flux emet factures, revisa també ", ("a", "què canvia Verifactu en les factures automàtiques", "/guias/verifactu-facturas-automaticas"), " (en castellà)."]),
                ("p", ["Si estàs comparant proveïdors, la guia ", ("a", "com triar una empresa per automatitzar processos", "/guias/com-triar-empresa-automatitzacio-processos"), " proposa una prova amb tres comandes per comparar-los amb la mateixa tasca."]),
                ("p", [("a", "Explica'ns quins programes vols connectar", "#hablemos"), " i quantes vegades al mes es repeteix la tasca."]),
            ]),
            ("Què és n8n i per a què el fem servir", [
                ("p", "n8n és una eina d'automatització que connecta aplicacions mitjançant fluxos: quan passa alguna cosa en un programa, s'executen una sèrie de passos en altres programes. Es pot fer servir al núvol d'n8n o instal·lar-se en un servidor propi, i permet afegir lògica a mida i intel·ligència artificial quan el flux ho necessita."),
                ("p", "El fem servir per als processos que creuen diverses eines: recollir una dada, transformar-la, comprovar-la i deixar-la on ha d'estar, amb avisos si alguna cosa falla."),
            ]),
            ("Quines eines connectem", [
                ("ul", [
                    [("b", "Correu i documents. "), "Microsoft 365 i Google Drive."],
                    [("b", "Dades i gestió. "), "Excel, Airtable, Notion i Odoo."],
                    [("b", "Clients. "), "El teu CRM, WhatsApp i els formularis del teu web."],
                    [("b", "Intel·ligència artificial. "), "Models d'OpenAI per llegir, classificar o redactar dins del flux."],
                    [("b", "Programes sense connector. "), "Si l'eina té API, la integrem a mida."],
                ]),
            ]),
            ("Exemples de fluxos", [
                ("ul", [
                    [("b", "D'Excel al CRM. "), "Cada fila nova crea o actualitza el contacte, sense duplicats."],
                    [("b", "Del correu a la carpeta. "), "Els adjunts d'un tipus de correu es desen amb el seu nom i al seu lloc, i s'anota qui els ha enviat."],
                    [("b", "Del formulari a l'equip. "), "La sol·licitud queda registrada, es confirma a qui escriu i s'avisa la persona responsable."],
                    [("b", "De la reserva al calendari. "), "Es comprova que l’hora continua lliure, s’anota la cita i surten la confirmació i el recordatori. Ho pots provar a la ", ("a", "demostració de reserves en línia", "/ca/automatitzacions/reserves"), "."],
                    [("b", "De WhatsApp al CRM. "), "La petició de pressupost s’afegeix a la fitxa del client, o en crea una de nova, i l’equip rep una tasca de seguiment. Mira’n ", ("idioma", "un exemple amb una conversa simulada", "/chatbot-whatsapp#presupuestos", "es"), " (en castellà)."],
                    [("b", "De diverses eines a un informe. "), "Les dades es reuneixen cada setmana i arriben resumides per correu."],
                ]),
                ("p", ["A ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), " expliquem quines tasques convé automatitzar primer i com ho decidim."]),
            ]),
            ("n8n, Make o Zapier: diferències i com triem", [
                ("p", "No hi ha una eina millor per a tot. Triem segons el volum d'operacions, com de sensibles són les dades, les eines que ja tens i qui mantindrà el flux després. Si ja treballes amb Make, amb Zapier o amb una altra plataforma, partim d'aquí."),
                ("tabla", (
                    ["", "n8n", "Make", "Zapier"],
                    [
                        ["Què es paga", "Cada execució del flux, tingui els passos que tingui", "Crèdits: la majoria de les accions en consumeix un", "Tasques: cada pas que es completa (els disparadors i els filtres no compten)"],
                        ["Servidor propi", "Sí: l'edició Community s'instal·la gratis al teu servidor", "No, només al seu núvol", "No, només al seu núvol"],
                        ["On queden les dades", "Al teu servidor o al núvol d'n8n", "Al seu núvol; es pot triar una zona de dades europea", "Al seu núvol"],
                        ["On encaixa millor", "Fluxos llargs o amb molt de volum, i dades que convé tenir a casa", "Escenaris visuals de complexitat mitjana sense servidor per mantenir", "Automatitzacions senzilles entre aplicacions molt conegudes"],
                    ],
                )),
                ("p", "Per això, en un flux de deu passos que s'executa mil vegades al mes, n8n compta mil execucions, mentre que a Make i a Zapier es compten les accions de cada pas. Quan cap de les tres encaixa, o el volum és molt alt, desenvolupem una integració a mida amb l'API de cada programa."),
                ("p", "Els preus i les condicions de cada eina canvien sovint: a cada proposta els revisem amb les seves tarifes del moment."),
            ]),
            ("Fluxos que es poden mantenir", [
                ("ul", [
                    "Registre de cada execució i avisos quan alguna cosa falla",
                    "Revisió humana en els passos sensibles",
                    "Proves amb dades reals o de prova abans de posar-ho en marxa",
                    "Documentació i formació perquè el teu equip entengui què fa cada flux",
                ]),
            ]),
            ("Preguntes freqüents", [
                ("faq", [
                    ("Necessito tenir n8n contractat?", "No. Si ja el fas servir, treballem sobre la teva instal·lació. Si no, et proposem l'opció que encaixa amb el teu cas: el núvol d'n8n, un servidor propi o una altra eina."),
                    ("n8n o Make?", "Depèn del procés. Valorem el volum, les dades que es manegen i qui ho mantindrà, i t'expliquem per què en recomanem l'un o l'altre."),
                    ("n8n és gratis?", "L'edició Community d'n8n es pot instal·lar gratis en un servidor propi per a ús intern de l'empresa: el que es paga és el servidor i el seu manteniment. El núvol d'n8n té plans de pagament segons el nombre d'execucions al mes."),
                    ("Podeu connectar un programa que no té integració?", "Si el programa ofereix una API, sí: desenvolupem la integració a mida. Si no en té, busquem una alternativa, com ara treballar amb les seves exportacions."),
                    ("Què passa si un flux falla?", "Cada flux registra el que fa i avisa quan alguna cosa no surt com cal, per corregir-ho com més aviat millor. Els passos sensibles porten revisió humana."),
                    ("Les dades surten de la nostra empresa?", "Només passen per les eines que acordem i es fan servir per a l'abast pactat. Quan convé, n8n es pot instal·lar en un servidor propi."),
                ]),
            ]),
            ("Parlem de les teves eines?", [
                ("p", _TANCAMENT),
                ("p", ["També et pot interessar: ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), ", ", ("a", "intel·ligència artificial per a empreses", "/ca/intelligencia-artificial"), " i ", ("a", "programari a mida d’ús intern", "/ca/programari-a-mida"), "."]),
            ]),
        ],
    },
    {
        "slug": "ca/desenvolupament-web",
        "es": "desarrollo-web",
        "id": "bqCaWebM1",
        "nombre": "Desenvolupament web a mida",
        "title": "Desenvolupament web a mida per a empreses | Banteq",
        "descripcion": "Dissenyem i desenvolupem webs a mida per a empreses de Barcelona, el Vallès i tot Espanya. Formularis, reserves i WhatsApp connectats. Demana pressupost.",
        "h1": "Desenvolupament web a mida per a empreses",
        "subtitulo": "Dissenyem i desenvolupem la teva pàgina web, o renovem la que tens, perquè els teus clients entenguin què fas i puguin demanar-te pressupost o cita. Treballem amb empreses de Barcelona, el Vallès i tot Espanya.",
        "intro": [
            "Explica’ns què ofereixes i què vols que faci qui entra al teu web. Si ja en tens un, envia’ns l’enllaç.",
            [("a", "Demanar pressupost", "#hablemos"), " · ", ("a", "Vull el meu primer web", "/desarrollo-web/cuestionario"), " (en castellà)"],
            ["Pots veure com vam resoldre dos encàrrecs diferents al ", ("a", "web industrial de Margon", "/proyectos/margon"), " i als ", ("a", "formularis de captació de RentUp Capital", "/proyectos/rentup-capital"), "."],
            ["Al ", ("a", "qüestionari de desenvolupament web", "/desarrollo-web/cuestionario"), " (en castellà), tria una referència visual, explica quins serveis ofereixes i què hi ha de poder fer el client, com ara demanar cita o sol·licitar un pressupost."],
        ],
        "secciones": [
            ("Quin tipus de webs fem", [
                ("ul", [
                    [("b", "Webs corporatius. "), "Moderns i cuidats fins a l'últim detall, pensats per explicar bé el que fas."],
                    [("b", "Redisseny de webs. "), "Nova imatge, millor estructura i una experiència pensada primer per al mòbil."],
                    [("b", "Experiències interactives. "), "Animacions, 3D i recorreguts que fan que un producte s'entengui d'un cop d'ull."],
                    [("b", "Webs en diversos idiomes. "), "Amb la terminologia correcta en cadascun."],
                    [("b", "Funcionalitats pròpies. "), "Newsletter, àrees específiques o el que el teu negoci necessiti."],
                ]),
            ]),
            ("Un web connectat, no un fullet", [
                ("ul", [
                    "Formularis que desen cada sol·licitud al teu CRM",
                    "Confirmació automàtica a qui escriu",
                    "Avís al teu equip al moment",
                    "Integració amb el teu correu i amb les teves automatitzacions",
                ]),
                ("p", ["És la mateixa feina que fem a ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), ", aplicada al teu web. Quan el formulari s’ha de connectar amb el CRM, el correu o el programa de gestió, ho fem amb ", ("a", "n8n o integracions a mida", "/ca/automatitzacio-n8n"), "."]),
                ("p", ["El teu web també pot obrir una conversa amb un ", ("idioma", "xatbot de WhatsApp", "/chatbot-whatsapp", "es"), " o recollir ", ("idioma", "sol·licituds de pressupost", "/chatbot-whatsapp#presupuestos", "es"), " amb les dades que necessites per valorar-les (exemples en castellà). I pot mostrar les teves hores lliures, com a la nostra ", ("a", "demostració de reserves en línia", "/ca/automatitzacions/reserves"), ". Aquestes integracions es pressuposten a part."]),
                ("p", ["Si les teves dades viuen en diversos Excel i necessites una cosa més que un web, fem ", ("a", "programari a mida d’ús intern", "/ca/programari-a-mida"), "."]),
            ]),
            ("Ràpid i ben construït", [
                ("p", "Disseny adaptat a mòbil, tauleta i escriptori, bon rendiment i una base tècnica preparada per créixer amb tu. Cuidem també l'estructura i el SEO de cada pàgina, perquè els teus clients et trobin."),
            ]),
            ("Abans i després de renovar un web", [
                ("p", "Dos exemples il·lustratius de situacions habituals. No són clients concrets: en el teu cas s’adapten al teu negoci."),
                ("ul", [
                    [("b", "Web antic. "), "Abans: un web que no es veu bé al mòbil i s’ha quedat enrere. Després: un web renovat, amb nova imatge, millor estructura i un disseny pensat primer per al mòbil."],
                    [("b", "Formulari de contacte. "), "Abans: el formulari envia un correu que ningú no mira i les consultes es perden. Després: el formulari registra cada sol·licitud, confirma a qui escriu i avisa l’equip al moment."],
                ]),
                ("p", ["Casos reals: a ", ("a", "RentUp Capital", "/ca/projectes/rentup-capital"), " els formularis registren cada contacte i avisen l’equip, i ", ("a", "Margon", "/ca/projectes/margon"), " és un web corporatiu en cinc idiomes."]),
            ]),
            ("Projectes reals", [
                ("p", [("b", "Margon. "), "Web corporatiu en cinc idiomes per a una empresa metal·lúrgica, amb una pàgina per sector, un recorregut interactiu per l'interior d'un tren i una secció de notícies amb newsletter. ", ("a", "Veure el projecte de Margon", "/proyectos/margon"), ]),
                ("p", [("b", "RentUp Capital. "), "Web d'onze pàgines per a una firma d'inversió immobiliària, amb formularis connectats que registren cada contacte i avisen l'equip. ", ("a", "Veure el projecte de RentUp Capital", "/proyectos/rentup-capital")]),
            ]),
            ("Fórmula Banteq: quant costa el desenvolupament del teu web", [
                ("p", FORMULA_FRASE),
                ("p", [FORMULA_NOTA + " ", ("a", "Condicions completes", "/aviso-legal"), "."]),
                ("p", ["Els exemples de quota i el que inclou són a ", ("a", "manteniment web per a empreses", "/ca/manteniment-web"), "."]),
                ("formula", "Descobreix com funciona"),
            ]),
            ("Preguntes freqüents", [
                ("faq", [
                    ("Quant triga Banteq a lliurar un web informatiu?", "Lliurem un web informatiu en menys d’una setmana des que acordem l’abast del projecte i rebem els materials. Si necessites una botiga en línia o integracions amb altres eines, concretem el termini a la proposta."),
                    ("Quant costa un web?", f"El desenvolupament d’un web informatiu costa {C.FORMULA_DESARROLLO} €. Si un negoci que ens recomanis contracta algun servei durant els teus primers 12 mesos, costa {C.FORMULA_CON_UNA} €, i si en contracten dos, 0 €. Imports sense IVA. Quota mínima de manteniment de 35 €/mes + IVA amb una permanència mínima de 12 mesos. Les botigues en línia, les reserves i les integracions es pressuposten a part."),
                    ("Què inclou una primera fase del projecte?", "Una primera fase habitual és un web informatiu amb disseny adaptat a mòbils, el contingut bàsic de l’empresa i un formulari de contacte. El que ho excedeixi es pressuposta a part i només es fa si ho acceptes."),
                    ("Feu webs per a negocis de Barcelona i Badalona?", "Sí. Som a Santa Perpètua de Mogoda i desenvolupem webs per a autònoms i pimes de Barcelona, Badalona i el Vallès. El projecte també es pot fer tot en remot, així que treballem amb negocis de tot Espanya."),
                    ("Treballeu amb plantilles?", "Pots triar una plantilla visual de Lovable com a punt de partida. N’adaptem el disseny, els continguts i les funcions al teu negoci."),
                    ("Podeu redissenyar el web que ja tenim?", "Sí. Renovem webs que s'han quedat enrere: nova imatge, millor estructura i una experiència pensada primer per al mòbil."),
                    ("El web es pot connectar amb les eines que ja fem servir?", "Sí. Els formularis poden desar cada sol·licitud al teu CRM, enviar la confirmació a qui escriu, avisar el teu equip al moment i connectar-se amb el teu correu, sense feina manual."),
                    ("Com es tracten les dades que arriben pels formularis?", "Es tracten d’acord amb el RGPD i només per a la finalitat acordada. Qui hi té accés i a qui pertany cada element del projecte s’acorda per escrit a la proposta."),
                    ("Feu webs en diversos idiomes?", "Sí. El web que hem desenvolupat per a Margon, per exemple, està disponible en cinc idiomes, amb la terminologia tècnica correcta en cadascun."),
                ]),
            ]),
            ("Parlem del teu web?", [
                ("p", _TANCAMENT),
                ("p", ["També et pot interessar: ", ("a", "manteniment web per a empreses", "/ca/manteniment-web"), " i ", ("a", "automatització de processos", "/ca/automatitzacio-processos"), "."]),
            ]),
        ],
    },
    {
        "slug": "ca/manteniment-web",
        "es": "mantenimiento-web",
        "id": "bqCaMant1",
        "nombre": "Manteniment web per a empreses",
        "title": "Manteniment web per a pimes · Mínim 35 €/mes + IVA | Banteq",
        "descripcion": "Manteniment web amb quota mínima de 35 €/mes + IVA i permanència de 12 mesos. Web o redisseny gratis si dos negocis recomanats contracten el primer any.",
        "h1": "Manteniment web per a pimes amb quota mínima de 35 €/mes + IVA",
        "subtitulo": "El desenvolupament del teu primer web informatiu o el redisseny et surt de franc si dos negocis que ens recomanis contracten durant els teus primers 12 mesos. El manteniment es paga a part, durant un mínim de 12 mesos.",
        "intro": [
            f"El desenvolupament d’un web informatiu costa {C.FORMULA_DESARROLLO} €. Si un negoci que ens recomanis contracta algun servei durant els teus primers 12 mesos, costa {C.FORMULA_CON_UNA} €, i si en contracten dos, 0 €. Imports sense IVA.",
            "Si véns d’un altre proveïdor, la quota es calcula a partir de la que pagues avui, amb un 25 % menys (fins a 50 €/mes de descompte) i un mínim de 35 €/mes + IVA. Les botigues en línia, les reserves, les integracions complexes i altres desenvolupaments avançats es pressuposten a part i només es fan si els acceptes.",
            "Moltes empreses paguen cada mes el manteniment d'un web que fa anys que no canvia. La quota continua; el web es queda enrere.",
        ],
        "secciones": [
            ("Com funciona la Fórmula Banteq", [
                ("p", "A partir del tercer client que contracti un servei per recomanació teva, et descomptem tres mesos de manteniment per cada client nou que ens portis, fins i tot després del primer any."),
                ("ul", [
                    "Si ja tens web i pagues manteniment, ens indiques quant; si no tens web, omples el qüestionari de desenvolupament web",
                    "Revisem el teu web actual, si en tens, i les seves necessitats tècniques",
                    "Reps una proposta amb la quota i, per escrit, el que inclou el web",
                    "Si l'acceptes, redissenyem o creem el web i passem a encarregar-nos del manteniment",
                ]),
                ("formula", "Calcular la meva quota"),
            ]),
            ("Quant pagaries", [
                ("p", "Si canvies de proveïdor, el descompte és el menor d'aquests tres imports: el 25 % de la teva quota actual, 50 € al mes o la diferència entre la teva quota i 35 €. La quota amb Banteq mai baixa de 35 € al mes. Alguns exemples, sense IVA:"),
                ("ul", [f"Si pagues {C._euros(a)} €/mes, passaries a pagar {C._euros(n)} €/mes: {C._euros(h)} € menys cada mes." for a, n, h in C.FORMULA_EJEMPLOS]),
            ]),
            ("Què inclou el web informatiu", [
                ("p", "Un web senzill, de caràcter informatiu, amb:"),
                ("ul", [
                    "Disseny modern, professional i adaptable a mòbils",
                    "Contingut bàsic de l'empresa, els seus serveis i dades de contacte",
                    "Un formulari de contacte funcional",
                    "Estructura i navegació bàsiques",
                ]),
                ("p", "Les botigues en línia, els sistemes de reserves, les integracions complexes, les animacions personalitzades i altres desenvolupaments avançats no formen part del web informatiu: es pressuposten a part i només es fan si els acceptes."),
            ]),
            ("Condicions clares", [
                ("ul", [
                    "Si canvies de proveïdor, la quota actual s’ha de poder acreditar amb una factura o un document equivalent",
                    "Per al teu primer web no cal factura ni proveïdor anterior",
                    "Quota mínima de manteniment de 35 €/mes + IVA amb una permanència mínima de 12 mesos",
                    "Abans de començar s'especifica per escrit què està inclòs i què tindria un cost addicional",
                    "No es fan càrrecs addicionals sense la teva autorització prèvia",
                ]),
                ("p", ["Les condicions completes són a l'", ("a", "avís legal", "/aviso-legal"), "."]),
            ]),
            ("Primer web o alguna cosa més?", [
                ("p", ["Per demanar el teu primer web, ", ("a", "omple el qüestionari de desenvolupament web", "/desarrollo-web/cuestionario"), " (en castellà). Si necessites més que un web informatiu (una botiga en línia, reserves o integracions amb les teves eines), t’ho pressupostem a part a ", ("a", "disseny web per a pimes", "/desarrollo-web"), ". Per veure com treballem, dos projectes reals de disseny web: ", ("a", "el web de Margon", "/proyectos/margon"), ", en cinc idiomes, i ", ("a", "el web de RentUp Capital", "/proyectos/rentup-capital"), ", amb formularis que registren cada contacte."]),
            ]),
            ("Preguntes freqüents", [
                ("faq", [
                    ("Quant pago al mes pel manteniment web?", "La quota mínima és de 35 €/mes + IVA. Si canvies de proveïdor, es calcula a partir del que pagues avui: un 25 % menys, amb un descompte màxim de 50 €/mes i una quota mínima de 35 €/mes; per exemple, de 100 €/mes passes a 75 €/mes, i de 300 €/mes a 250 €/mes. Si avui pagues 35 € o menys, o si és el teu primer web, no hi ha descompte. Els imports són sense IVA."),
                    ("Què inclou?", "El web informatiu, tant si és un redisseny com el teu primer web, és un web senzill i informatiu amb disseny modern adaptable a mòbils, el contingut bàsic de la teva empresa, els teus serveis i les dades de contacte, un formulari de contacte que funciona i una estructura i navegació bàsiques. El que inclou el manteniment es concreta per escrit a la proposta. Les botigues en línia, les reserves, les integracions complexes, les animacions personalitzades i els desenvolupaments avançats es pressuposten a part i només es fan si els acceptes."),
                    ("Ja tinc web: com funciona?", "Si pagues el manteniment a un altre proveïdor, ens dius quant i ho acredites amb una factura o un document equivalent. Revisem el teu web actual i t’enviem una proposta amb la quota i, per escrit, el que inclou el redisseny i el que costaria a part. Si l’acceptes, redissenyem el web i passem a encarregar-nos del manteniment; no fem cap càrrec sense la teva autorització."),
                    ("Puc aconseguir el primer web de franc?", f"Sí, si contracten dos negocis que ens recomanis. El desenvolupament d’un web informatiu costa {C.FORMULA_DESARROLLO} €. Si un negoci que ens recomanis contracta algun servei durant els teus primers 12 mesos, costa {C.FORMULA_CON_UNA} €, i si en contracten dos, 0 €. Imports sense IVA. No cal cap factura prèvia. El manteniment es paga a part, amb una quota mínima de 35 €/mes + IVA, amb una permanència mínima de 12 mesos."),
                    ("Necessito una factura del meu proveïdor actual?", "Només si canvies de proveïdor: la quota que pagues avui, que serveix per calcular el descompte, s’acredita amb una factura o un document equivalent. Per al teu primer web no cal factura ni proveïdor anterior."),
                ]),
            ]),
            ("Parlem del teu web?", [
                ("p", _TANCAMENT),
            ]),
        ],
    },
]

# Nombre de la portada en las migas de pan de los datos estructurados.
INICIO = "Inici"
AUDIENCIA = "Pimes i petits negocis"

# ---------------------------------------------------------------------------
# Interfaz (menú, pie, formulario de contacto y ventana de la Fórmula Banteq): texto exacto en
# castellano → catalán. Los que se escriben igual (Menú, WhatsApp, Empresa, Email…) no hacen falta.
# ---------------------------------------------------------------------------
INTERFAZ_CA = {
    # Cabecera, menú y pie
    "Hablemos": "Parlem",
    "Inicio": "Inici",
    "Proyectos": "Projectes",
    "Automatización": "Automatització",
    "Inteligencia artificial": "Intel·ligència artificial",
    "n8n e integraciones": "n8n i integracions",
    "Desarrollo web": "Desenvolupament web",
    "Mantenimiento web": "Manteniment web",
    "Aviso legal": "Avís legal",
    "Privacidad": "Privacitat",
    # Formulario de contacto del pie
    "Cuéntanos qué quieres mejorar.": "Explica'ns què vols millorar.",
    "Empezamos por ahí.": "Comencem per aquí.",
    "Revisaremos tu caso y te diremos qué tiene sentido automatizar, qué herramientas conectar o cómo mejorar tu web.":
        "Revisarem el teu cas i et direm què té sentit automatitzar, quines eines connectar o com millorar el teu web.",
    "Tu nombre*": "El teu nom*",
    "¿Qué te gustaría mejorar?*": "Què t'agradaria millorar?*",
    "¿Cómo prefieres que te contactemos?": "Com prefereixes que et contactem?",
    "Recomendado": "Recomanat",
    "Correo electrónico": "Correu electrònic",
    "Recomendamos WhatsApp para una comunicación más rápida y directa.": "Recomanem WhatsApp per a una comunicació més ràpida i directa.",
    "Prefijo del país": "Prefix del país",
    "Enviar solicitud": "Enviar sol·licitud",
    "¡Gracias! Te escribimos pronto": "Gràcies! T'escriurem aviat",
    "No se ha podido enviar": "No s'ha pogut enviar",
    # Avisos del formulario
    "Escribe tu nombre.": "Escriu el teu nom.",
    "Escribe el nombre de tu empresa.": "Escriu el nom de la teva empresa.",
    "Cuéntanos qué te gustaría mejorar.": "Explica'ns què t'agradaria millorar.",
    "Escribe tu número de WhatsApp.": "Escriu el teu número de WhatsApp.",
    "Revisa el número: en España son 9 cifras (por ejemplo, 612 345 678).": "Revisa el número: a Espanya són 9 xifres (per exemple, 612 345 678).",
    "Revisa el número de teléfono (sin el prefijo del país).": "Revisa el número de telèfon (sense el prefix del país).",
    "Introduce un número de teléfono válido.": "Introdueix un número de telèfon vàlid.",
    "Escribe tu correo electrónico.": "Escriu el teu correu electrònic.",
    "Revisa el correo: parece incompleto (por ejemplo, nombre@empresa.com).": "Revisa el correu: sembla incomplet (per exemple, nom@empresa.com).",
    "Revisa los campos marcados.": "Revisa els camps marcats.",
    "Revisa el campo marcado.": "Revisa el camp marcat.",
    "Enviando tu solicitud…": "Enviant la teva sol·licitud…",
    "No hemos podido confirmar el envío. Inténtalo de nuevo.": "No hem pogut confirmar l'enviament. Torna-ho a provar.",
    "Ya hemos recibido esta solicitud. Te escribiremos pronto.": "Ja hem rebut aquesta sol·licitud. T'escriurem aviat.",
    "No hemos podido enviar tu solicitud. Inténtalo de nuevo en unos minutos.": "No hem pogut enviar la teva sol·licitud. Torna-ho a provar d'aquí a uns minuts.",
    "No hemos podido enviar tu solicitud. Revisa tu conexión e inténtalo de nuevo.": "No hem pogut enviar la teva sol·licitud. Revisa la connexió i torna-ho a provar.",
    "Envío no confirmado": "Enviament no confirmat",
    # Ventana de la Fórmula Banteq
    "Tu web, nueva o renovada.": "El teu web, nou o renovat.",
    "Desarrollo gratis con dos clientes recomendados.": "Desenvolupament de franc amb dos clients recomanats.",
    "¿No tienes web? Pide tu primera web": "No tens web? Demana el teu primer web (en castellà)",
    "con dos clientes que contraten en 12 meses": "amb dos clients que contractin en 12 mesos",
    "hasta": "fins a",
    "de descuento al cambiar de proveedor": "de descompte en canviar de proveïdor",
    "de ahorro al mes": "d’estalvi al mes",
    "Ya tengo web. Comparar cuotas": "Ja tinc web. Compara quotes",
    "¿Ya tienes web?": "Ja tens web?",
    "Compara tu cuota actual. Para tu primera web no necesitas factura previa.": "Compara la teva quota actual. Per al teu primer web no et cal cap factura prèvia.",
    C.FORMULA_FRASE: FORMULA_FRASE,
    C.FORMULA_NOTA: FORMULA_NOTA,
    C.FORMULA_HOME[0]: FORMULA_HOME[0],
    C.FORMULA_HOME[1]: FORMULA_HOME[1],
    "Condiciones completas": "Condicions completes",
    "Tu web actual": "El teu web actual",
    "¿Cuánto pagas al mes por el mantenimiento de tu web? (sin IVA)": "Quant pagues al mes pel manteniment del teu web? (sense IVA)",
    "¿Por dónde te enviamos la propuesta?": "Per on t'enviem la proposta?",
    "Quiero mi propuesta": "Vull la meva proposta",
    "Usaremos estos datos solo para preparar y enviarte la propuesta.": "Farem servir aquestes dades només per preparar i enviar-te la proposta.",
    "Política de privacidad": "Política de privacitat",
    "Solicitud recibida": "Sol·licitud rebuda",
    "Cerrar": "Tancar",
    "Nombre de tu empresa": "Nom de la teva empresa",
    "tuempresa.com": "lamevaempresa.com",
    "Por ejemplo, 120": "Per exemple, 120",
    "Tu correo electrónico": "El teu correu electrònic",
    "Escribe la dirección de tu web actual.": "Escriu l'adreça del teu web actual.",
    "Revisa la dirección: por ejemplo, tuempresa.com.": "Revisa l'adreça: per exemple, lamevaempresa.com.",
    "Indica cuánto pagas al mes, aunque sea aproximado.": "Indica quant pagues al mes, encara que sigui aproximat.",
    "Escribe el importe en euros, por ejemplo 120.": "Escriu l'import en euros, per exemple 120.",
}

# Textos con datos dentro (teléfono, correo, importes): expresión regular → sustitución ($1, $2…).
REGLAS_CA = [
    (r"^Te escribiremos por WhatsApp al (.+)\.$", "T'escriurem per WhatsApp al $1."),
    (r"^Te responderemos a (.+) y te hemos enviado una confirmación\.$", "Et respondrem a $1 i t'hem enviat una confirmació."),
    (r"^Te responderemos a (.+)\.$", "Et respondrem a $1."),
    (r"^Con (.+) €/mes, tu cuota con Banteq sería de$", "Amb $1 €/mes, la teva quota amb Banteq seria de"),
    (r"^: (.+) € menos al mes\. Te la confirmamos al revisar tu mantenimiento actual\.$",
     ": $1 € menys al mes. Te la confirmem en revisar el teu manteniment actual."),
    (r"^La cuota mínima de mantenimiento con Banteq es de (.+) €/mes, así que con (.+) €/mes no habría descuento\.$",
     "La quota mínima de manteniment amb Banteq és de $1 €/mes, així que amb $2 €/mes no hi hauria descompte."),
    (r"^Te responderemos en menos de 48 h por WhatsApp al (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\. Te hemos enviado una confirmación a tu correo\.$",
     "Et respondrem en menys de 48 h per WhatsApp al $1 amb la proposta del teu web remodelat i l'oferta de manteniment. T'hem enviat una confirmació al teu correu."),
    (r"^Te responderemos en menos de 48 h por WhatsApp al (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\.$",
     "Et respondrem en menys de 48 h per WhatsApp al $1 amb la proposta del teu web remodelat i l'oferta de manteniment."),
    (r"^Te responderemos en menos de 48 h a (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\. Te hemos enviado una confirmación a tu correo\.$",
     "Et respondrem en menys de 48 h a $1 amb la proposta del teu web remodelat i l'oferta de manteniment. T'hem enviat una confirmació al teu correu."),
    (r"^Te responderemos en menos de 48 h a (.+) con la propuesta de tu web remodelada y la oferta de mantenimiento\.$",
     "Et respondrem en menys de 48 h a $1 amb la proposta del teu web remodelat i l'oferta de manteniment."),
]


# Tablas (castellano, catalán, inglés) de la home, los proyectos, las demostraciones y los avisos
# legales: tools/textos_*.py. Se funden con las de interfaz de arriba (si un texto está en las dos,
# la traducción tiene que ser la misma).
import textos_demos, textos_home, textos_legal, textos_proyectos, textos_meta  # noqa: E402

TABLAS = [textos_home.TABLA, textos_demos.TABLA, textos_proyectos.TABLA, textos_legal.TABLA, textos_meta.TABLA]


def fundir(base, columna):
    """Diccionario castellano → idioma: la base de interfaz más las tablas. Las entradas que se
    escriben igual en los dos idiomas no hacen falta (se omiten)."""
    out = dict(base)
    for tabla in TABLAS:
        for fila in tabla:
            es, nuevo = fila[0], fila[columna]
            assert out.get(es, nuevo) == nuevo, f"traducción distinta para {es[:60]!r}: {out[es]!r} / {nuevo!r}"
            out[es] = nuevo
    return {k: v for k, v in out.items() if " ".join(k.split()) != " ".join(v.split())}


TEXTOS_CA = fundir(INTERFAZ_CA, 1)

from servicio_software import SOFTWARE_CA  # noqa: E402
SERVICIOS_CA.insert(1, SOFTWARE_CA)
from servicio_psicologos import PSICOLOGOS_CA  # noqa: E402
SERVICIOS_CA.insert(2, PSICOLOGOS_CA)
