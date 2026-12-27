# Web de Banteq

Web de Banteq construida sobre la plantilla de Framer exportada (`site-export-1790717808575.zip`),
conservando su estructura, animaciones, efectos de scroll, responsive y componentes. Referencia
visual de la plantilla original: https://breathtaking-step-882598.framer.app

Se publica en Vercel desde `main` como sitio estático (ver «Despliegue en Vercel»).

## Verla en local

Solo hace falta Node 18 o superior (no hay dependencias que instalar):

```bash
cd ~/Desktop/BANTEQ/banteq-web
npm run dev
```

Abre http://localhost:4400 y deja la terminal abierta mientras la revisas (Ctrl+C para pararla).
Si el puerto 4400 está ocupado por otro programa: `PORT=4401 npm run dev`.

El servidor local también responde a `/api/leads`: el formulario funciona de principio a fin,
pero en local no guarda ni envía nada (solo lo muestra en la terminal).

No abras `public/index.html` con doble clic: Framer carga módulos JavaScript que el navegador
bloquea desde `file://`, y la página se queda en blanco. Siempre a través del servidor.

## Cómo está montado

| Carpeta / archivo | Qué es |
|---|---|
| `plantilla-original/` | La exportación de Framer tal cual, sin tocar. Es la fuente. |
| `tools/contenido.py` | **Todos los textos de Banteq**: secciones, proyectos, FAQ, contacto, legales. |
| `tools/build.py` | Aplica Banteq sobre la plantilla y genera `public/`. |
| `tools/assets.py` | Genera logo, iconos, ilustraciones e imágenes de proyectos (`assets-banteq/generado/`). |
| `tools/framercms.py` | Lee y escribe el CMS binario de Framer (proyectos de Margon y RentUp). |
| `assets-banteq/web/` | CSS y JS propios de Banteq (colores, ocultar restos, envío del formulario). |
| `assets-banteq/capturas/` | Capturas reales de las webs de Margon y RentUp. |
| `public/` | La web final que se sirve. **Se regenera entera**: no editar a mano. |
| `api/leads.js` | Endpoint del formulario para el despliegue (Brevo). Variables en `.env.example`. |
| `tools/servidor-local.mjs` | Servidor para revisar la web en local (`npm run dev`). No se despliega. |
| `tools/whatsapp_clics.py` | Clics en los enlaces de WhatsApp por día y ruta, desde los registros de Vercel (ver «Clics en WhatsApp»). No se despliega. |
| `vercel.json`, `.vercelignore` | Despliegue en Vercel como sitio estático (ver abajo). |

Framer pinta la página con React a partir de sus módulos `.mjs`; el HTML exportado es solo la
primera pintura. Por eso cada texto se cambia en los dos sitios, y por eso los cambios se hacen
con el script y no a mano.

### Cambiar un texto

1. Edita `tools/contenido.py`.
2. Ejecuta `npm run build` (equivale a `python3 tools/build.py`).
3. Recarga el navegador (no hace falta reiniciar el servidor).

Si un texto original de la plantilla no aparece donde se espera, el build se detiene y dice cuál.
También se detiene si algún HTML queda mal anidado: una etiqueta mal cerrada saca contenido
fuera de la zona que controla React y aparece duplicado bajo el pie.

### Regenerar imágenes

`python3 tools/assets.py` (usa Chrome y `puppeteer-core` del proyecto de Margon) y después
`python3 tools/build.py`.

### Favicon e iconos

`python3 tools/assets.py iconos` (solo Pillow) y `python3 tools/build.py`. Es el logo del menú: el
símbolo de Banteq (la B blanca) sobre un disco negro `#0f0f0f`. No se rediseña: solo cambia cuánto
ocupa la B dentro del disco (56 % del alto, frente al 36 % del menú), porque un favicon se ve a
16–18 px y con la proporción del menú la B se quedaba en 6 px.

| Archivo (raíz del sitio) | Para qué |
| --- | --- |
| `favicon.ico` (16, 32 y 48) | Pestañas, marcadores y cualquier navegador o buscador que lo pida por su cuenta |
| `favicon-48x48.png` y `favicon-96x96.png` | Resultados de Google (solo acepta favicons cuadrados de un múltiplo de 48 px) |
| `favicon.png` (32) | Nombre que ya estaba publicado: se mantiene para páginas en caché |
| `apple-touch-icon.png` (180, opaco) | Favoritos y pantalla de inicio del iPhone (iOS redondea las esquinas). También como `apple-touch-icon-precomposed.png`, que iOS pide por su cuenta |
| `site.webmanifest` + `icon-192.png`, `icon-512.png`, `icon-maskable-512.png` | Acceso directo en Android (`display: browser`: abre la web en el navegador). El «maskable» deja la B dentro de la zona segura para cualquier forma de icono |

Hasta 96 px las medidas de la B se ajustan a píxeles enteros para que no salga borrosa. Las
etiquetas del `<head>` (todas las páginas) llevan `?v=<huella de los iconos>`: Safari guarda los
favicons en una caché propia por URL que no respeta las cabeceras HTTP, así que al cambiar un icono
cambia la URL y lo vuelve a pedir; mientras no cambie, la URL es siempre la misma. En un iPhone que
ya tenga la web en la pantalla de inicio hay que quitar el acceso directo y volver a añadirlo.

### Formulario de contacto: WhatsApp o correo

El cliente elige cómo prefiere que le contactemos (WhatsApp, por defecto, o correo electrónico) y
solo da ese dato: teléfono con prefijo (+34 por defecto) o email. El formulario sigue siendo el de
Framer; `assets-banteq/web/banteq.js` le añade el selector, el aviso y el campo de teléfono, y deja
como obligatorio solo el campo del método elegido. El aspecto está en `banteq.css`.

- Se envía a `/api/leads` con `contactPreference` («WhatsApp» o «Correo electrónico») y `phone` o
  `email`. Nunca se abre WhatsApp al enviar.
- `api/leads.js` valida el dato del método elegido, guarda el contacto en Brevo (los de WhatsApp,
  sin correo, con el teléfono como identificador) y avisa al equipo con el método elegido y, si es
  WhatsApp, un enlace para abrir el chat. El correo de confirmación al cliente solo sale si dio
  su email.
- En local (`npm run dev`) el envío solo se muestra en la terminal.
- Validación en el navegador (`validar` en `banteq.js`): nombre, empresa, mensaje y el dato del
  método (número de 9 cifras para +34; de 6 a 15 en total con otros prefijos; correo con dominio).
  El error sale debajo de cada campo y el estado del envío (enviando, recibido o error) debajo del
  botón. Un envío a la vez; la misma solicitud no se reenvía. Tras un error, el reintento lo manda
  el propio script (Framer se queda en su estado de error y ya no reenvía).
- `api/leads.js` repite la validación, acepta solo envíos desde banteq.com (y vistas previas y local),
  descarta en silencio el campo trampa y los envíos en menos de 2 s, y limita a 5 envíos por IP cada
  10 minutos. Guarda en Brevo NOMBRE, EMPRESA, MENSAJE, PREFERENCIA_CONTACTO, WHATSAPP/TELEFONO o el
  email, PAGINA, FECHA_ENVIO, FECHA_HORA y ESTADO, y avisa a `BREVO_ADMIN_EMAIL`. Si no puede guardar
  o avisar responde con error (con un `code`: `config`, `brevo_contact`, `brevo_email`…) y la web no
  da la solicitud por recibida. Los fallos quedan en los registros de la función en Vercel.
- Variables necesarias en Vercel (Production): `BREVO_API_KEY`, `BREVO_ADMIN_EMAIL`,
  `BREVO_SENDER_EMAIL` (remitente verificado en Brevo), `BREVO_SENDER_NAME` y `BREVO_CONTACT_LIST_ID`.
  Tras añadirlas o cambiarlas hay que volver a desplegar.
- No hay página de contacto (se quitó el 2026-11-01): «Hablemos», «Solicitar diagnóstico» y
  «Cuéntanos tu caso» bajan a este formulario en la misma página (ancla `#hablemos`, que pone
  `banteq.js` en el contenedor del formulario). `/contacto` redirige a `/#hablemos` (`vercel.json`;
  el servidor local lee las mismas redirecciones).

### Pie en el teléfono (home y subpáginas)

Es el mismo componente que el de la home. Por debajo de 810 px, `banteq.css` ajusta el logotipo
al ancho (medía 357 px fijos y se cortaba a 320 px) y deja que el copyright baje de línea, en todas
las páginas. Solo en las subpáginas (`data-bq-pagina="sub"` en `<html>`: lo pone `make_shells` y
`banteq.js` lo mantiene al navegar sin recargar) da además más área táctil a los enlaces.
La instantánea de carga (`npm run prerender`) guarda el pie ya aparecido (antes salía con el
formulario y los enlaces invisibles) y con el póster del vídeo de fondo.

### Demostraciones de «Automatización e inteligencia artificial» (home)

Las cinco tarjetas de la plantilla se sustituyen por seis demostraciones animadas (facturas,
asistente con documentación interna, CRM, informe semanal, tienda–ERP–logística y reservas con
WhatsApp). El contenido está en `tools/demos.py` (pasos con su duración, textos y etiquetas) y
`apply_demos_home` lo pone igual en el módulo de la home y en su HTML inicial. El movimiento lo
hace `banteq.js` («Demostraciones»): solo corre la demostración que se ve (fuera de pantalla, con la
pestaña oculta o en pausa no hay temporizadores), se puede pausar y repetir, va en bucle y, con
«reducir movimiento», enseña el resultado final sin animar. Las animaciones son de opacidad y
transformaciones (compositor). Los datos son de ejemplo y la sección lo dice al pie. La fila del
diagnóstico de debajo no cambia.

### Fórmula Banteq

Oferta (condiciones del 8 de noviembre de 2026): al contratar con Banteq el mantenimiento de su web,
la empresa recibe la remodelación gratuita de una **web informativa sencilla** (diseño adaptable,
contenido básico, formulario de contacto, estructura y navegación; lo demás se presupuesta aparte) y
una cuota con descuento: el menor de 25 % de su cuota actual, 50 €/mes o lo que pase de 35 €/mes.
La cuota con Banteq nunca baja de 35 €/mes. Importes sin IVA. Sin permanencia ni penalizaciones
definidas: no añadirlas.

- Cifras y textos: `contenido.py` (`FORMULA_DESCUENTO`, `FORMULA_AHORRO_MAX`, `FORMULA_CUOTA_MIN`,
  `FORMULA_FRASE`, `FORMULA_NOTA`, ejemplos comprobados en `FORMULA_EJEMPLOS`). `banteq.js` (`FX_*`)
  y `api/leads.js` (`FORMULA_*`) repiten las tres cifras; `build.py` falla si no coinciden.
- Condiciones completas: apartado «5. Condiciones de la Fórmula Banteq» del aviso legal
  (`contenido.CONDICIONES_FORMULA`, insertado por `apply_formula_terms` en `build.py`, con tabla de
  ejemplos `.bq-tabla`). La ventana y `/desarrollo-web` enlazan a `/aviso-legal`.

- Entrada: botón «Fórmula Banteq» bajo el título de la sección «Desarrollo web» de la home
  (`apply_formula_home` en `build.py`, en el módulo y en el HTML inicial) y bloque `("formula", …)`
  en `/desarrollo-web` (`contenido.SERVICIOS`). Los dos son enlaces a `#formula-banteq`; esa
  dirección también abre la ventana.
- La ventana (`<dialog>`) y su formulario los monta `banteq.js` («Fórmula Banteq»); estilos en
  `banteq.css`. Pide empresa, web actual, cuota mensual actual y WhatsApp o correo (mismo selector y prefijos
  que el formulario del pie). Con la cuota escrita (sin IVA) calcula la cuota orientativa con Banteq
  y el ahorro; si paga 35 € o menos, avisa de que no hay descuento.
- Se envía a `/api/leads` con `formType: "Fórmula Banteq"` y `monthlyFee`. El endpoint lo valida
  (empresa, importe > 0, contacto), lo guarda en la misma lista de Brevo que el contacto
  (`BREVO_CONTACT_LIST_ID`) con `TIPO_SOLICITUD` = «Fórmula Banteq», `WEB_ACTUAL` y `PAGO_MANTENIMIENTO` (número;
  los crea si no existen) y avisa a `BREVO_ADMIN_EMAIL` con el asunto «Fórmula Banteq: empresa ·
  importe €/mes», la cuota resultante y el plazo de 48 h. Si dio correo, recibe una confirmación. No usa variables nuevas.

### Botón «Quiero mejorar»: ventana con dos opciones

- El botón «Quiero mejorar» del hero abre una ventana (`banteq.js`, `montarMejorar`; estilos `.bq-qm-*` en `banteq.css`,
  sobre el armazón `.bq-fx-*` de la Fórmula). También se abre con la dirección `…#quiero-mejorar`.
  El enlace sigue apuntando a `/diagnostico` (sin JS, o con Cmd/Ctrl+clic). «Solicitar diagnóstico»
  y el botón de la tarjeta «Primero entendemos cómo trabajas» («Realizar diagnóstico avanzado»,
  `"Schedule a Session"` en contenido.py) van directo al cuestionario. En el móvil ese botón no cabe
  en una línea: no pasa del ancho de la tarjeta y el texto va en dos líneas (banteq.css).
- Arriba, «Enviar mi idea»: texto libre, nombre, empresa y WhatsApp o correo. Va a `/api/leads` con
  `formType: "Idea de mejora"`: contacto en la lista de contacto de Brevo (`BREVO_CONTACT_LIST_ID`)
  con `TIPO_SOLICITUD` = «Idea de mejora», aviso a `BREVO_ADMIN_EMAIL` con el asunto «Idea de
  mejora (…)» y confirmación al cliente si eligió correo. La ventana solo da las gracias si el
  endpoint responde `ok`.
- Debajo, destacado, el diagnóstico avanzado: **servicio de pago** (no usar «gratis», «gratuito» ni
  «sin coste»); el botón lleva a `/diagnostico` sin cambiar el cuestionario, que envía aparte a
  `/api/diagnosticos`. No hay precio definido: el texto dice que los honorarios se explican al
  presentar el diagnóstico.

### Garantía de 60 días (automatizaciones)

- Textos en `contenido.py` (`GARANTIA_*`); condiciones completas en el apartado 6 del aviso legal
  (`CONDICIONES_GARANTIA`, ancla `/aviso-legal#garantia`). «Datos de contacto» pasa a ser el 7.
- Home: tarjeta bajo las demostraciones de «Automatización e IA» (`tools/demos.py`, `garantia_html`),
  con un fundido corto al entrar en pantalla (`banteq.js`, `montarGarantia`; nada con movimiento
  reducido). /automatizacion-procesos: bloque `("garantia", None)` (`build.py`, `garantia_ref_js`).
- Solo cubre el importe de implementación de las automatizaciones que el presupuesto marque como
  cubiertas: nunca desarrollo web, diagnósticos ni mantenimiento (no mostrarla en esas páginas).

### Identidad en buscadores (SEO)

Todo sale de `tools/contenido.py` (`META_TITLE`, `META_DESCRIPTION`, `SITIO`, `NOMBRE_SITIO`,
`LOCALIDAD`, `SERVICIOS`…) y lo aplica `tools/build.py`:

- **Canónica y `og:url` de cada página**, absolutas (`https://banteq.com/proyectos`…). La plantilla
  dejaba `/` en todas: para Google, todas eran copias de la home.
- **Open Graph y Twitter** con el título y la descripción de cada página y la imagen en URL
  absoluta; `og:site_name` y `og:locale`.
- **Datos estructurados** (JSON-LD, `structured_data()`): organización (nombre, logo, localidad y
  código postal, correo, zona de servicio `ZONAS_SERVICIO`, temas `TEMAS` y perfiles oficiales
  `PERFILES`; sin calle ni teléfono hasta tenerlos) y página (`WebPage`) en todas; sitio, catálogo
  de servicios y preguntas frecuentes en la home; servicio, preguntas y migas de pan en cada página
  de servicio; obra y migas en cada proyecto; lista en `/proyectos`. Solo lo que se lee en la
  propia página; sin valoraciones.
- **`robots.txt`** (todo permitido menos `/api/`, con el sitemap) y **`sitemap.xml`** con las
  páginas indexables y su `<lastmod>`. La fecha no es la del build: `page_dates()` guarda una
  huella del texto visible de cada página en `assets-banteq/seo/lastmod.json` y solo cambia la
  fecha cuando cambia ese texto (hay que subir ese archivo con cada cambio de contenido).
- Las páginas de proyecto se comparten en redes con su propia imagen (la tarjeta del proyecto); el
  resto (portadas, servicios, guías, demos, calculadora, cuestionario), con la **tarjeta de su
  idioma**, con tipo, medidas (1200×630) y `og:image:alt`, y `twitter:card` `summary_large_image`.
  Ver «Tarjetas para compartir en redes».
- El pie no lleva los iconos de redes de la plantilla (enlazaban a la portada de LinkedIn,
  Instagram, Facebook y X): `remove_social_links()`. Cuando haya perfiles reales, van en `PERFILES`.
- La página 404 lleva `noindex`.
- En el navegador, Framer ponía a cada página el título de la home y tenía como dominio el de la
  plantilla (`framer.app`): ahora usa el `<title>` de cada ruta y `SITIO`.
- **Textos alternativos** de las imágenes (`ALT` en `build.py`): descriptivos en las ilustraciones y
  capturas; vacíos en las decorativas.

### Tarjetas para compartir en redes

`python3 tools/tarjetas_sociales.py` (Chrome y `puppeteer-core`, como `assets.py`) genera
`assets-banteq/web/social/banteq-compartir-{es,ca,en}.jpg`: 1200×630, fondo oscuro con los
degradados iris, logo original de Banteq, titular («Digitalización de pymes», «Digitalització de
pimes», «Digitalisation for SMEs») y los tres servicios. Todo centrado y con márgenes amplios, para
que el recorte cuadrado central de WhatsApp o LinkedIn en el móvil conserve logo y titular. Los
textos y los `alt` están en `TEXTOS` de ese archivo; nada de cifras, promesas ni ayudas. Después,
`python3 tools/build.py`.

El build publica cada tarjeta dos veces en `public/banteq/social/`: con su nombre de siempre (para
enlaces antiguos) y como `banteq-compartir-<idioma>-<huella>.jpg`, con la huella del contenido. Las
páginas apuntan a la versionada: si cambia la imagen, cambia la URL y las redes la vuelven a pedir
(LinkedIn, WhatsApp o Facebook guardan la imagen por URL durante días). `apply_seo()` la pone en las
páginas del build y `tarjetas_sociales.aplicar_publicadas()`, al final, en las que se copian aparte;
el build falla si alguna página sigue con la imagen general (`og.png`, que sigue publicada y en los
datos estructurados) o con una tarjeta sin huella.

### Páginas de servicio

`/automatizacion-procesos`, `/inteligencia-artificial`, `/automatizacion-n8n`, `/desarrollo-web` y
`/mantenimiento-web` (contenido en `contenido.SERVICIOS`: título, subtítulo, secciones, listas,
preguntas frecuentes y enlaces). Cada página responde a una búsqueda distinta, para que no compitan
entre sí: qué procesos automatizar · cuándo aporta la IA · la herramienta (n8n, Make, API) · webs a
medida · mantenimiento y Fórmula Banteq. Cada una
es una copia del módulo de la página de texto de la plantilla (la del aviso legal) con otra columna
de contenido, registrada como una ruta más de Framer: misma cabecera, mismo pie con formulario,
mismas tipografías y puntos de corte. El menú enlaza a las marcadas como `"principal"` (dos o tres:
con tres, automatización, software a medida y diseño web, el menú gana una fila igual y el cuarto
hueco es Mantenimiento; en el menú, «Software» y «Mantenimiento» van con nombre corto para no partirse
en dos líneas) y el pie de todas las páginas, a todas (`apply_service_links`); cada
proyecto enlaza a sus servicios (`apply_project_seo`). `/inteligencia-artificial` se quitó el
2026-11-01 y vuelve el 2026-11-13 con contenido nuevo (auditoría SEO; pendiente de que Pol la
apruebe): ya no hay redirección en `vercel.json`. La página de mantenimiento no describe qué incluye
el mantenimiento porque no está definido: solo lo que fijan las condiciones de la Fórmula Banteq.

Para añadir o cambiar una: editar `SERVICIOS`, `npm run build` y `npm run prerender`.

### Versión en catalán de las páginas de servicio (`/ca/…`)

Las cinco páginas de servicio tienen versión en catalán: `/ca/automatitzacio-processos`,
`/ca/intelligencia-artificial`, `/ca/automatitzacio-n8n`, `/ca/desenvolupament-web` y
`/ca/manteniment-web` (Search Console mostró búsquedas en catalán, 2026-11-14). La home, los
proyectos y las páginas legales siguen solo en castellano; los enlaces hacia ellas dicen «(en
castellà)».

- **Contenido:** `tools/contenido_ca.py` (`SERVICIOS_CA`), con la misma forma que
  `contenido.SERVICIOS` y `"es"`: la ruta de su par en castellano. Es una traducción: ningún dato
  nuevo. Si cambia una página en castellano, hay que cambiar también la catalana.
- **Rutas:** son rutas de Framer como las demás (`build_service_pages` recorre
  `todos_los_servicios()`); su módulo se llama `bq-servicio-ca-….mjs`.
- **Idioma:** `<html lang="ca">`, `og:locale` `ca_ES`, `inLanguage` en los datos estructurados y
  `hreflang` en las dos páginas de cada par (`es`, `ca` y `x-default` = castellano). Al final de
  cada página, una frase enlaza a la otra versión (enlace normal, con `hreflang`).
- **Menú, pie, formulario y ventana de la Fórmula:** los pintan los componentes de Framer y
  `banteq.js` en castellano. En las páginas en catalán los traduce `assets-banteq/web/banteq-ca.js`
  sobre la página ya pintada, con el diccionario `contenido_ca.INTERFAZ_CA` (texto exacto en
  castellano → catalán) y unas reglas para los textos con datos. Ese script **solo se carga en
  `/ca/…`**: la web en castellano no ejecuta nada nuevo. El build comprueba que cada texto del
  diccionario sigue existiendo tal cual; si alguien cambia un texto en castellano, falla y avisa.
  No están traducidos: los nombres de país del selector de prefijo, los correos de confirmación de
  Brevo ni el cuestionario `/diagnostico`.
- **Navegación:** desde una página en catalán, los enlaces internos cargan la página entera (no la
  navegación sin recarga de Framer), para que cada página llegue con su idioma. Los enlaces a
  servicios del menú y del pie apuntan a la versión en catalán.
- **Instantáneas:** `npm run prerender` captura también las `/ca/…` (ya traducidas); la firma
  incluye `contenido_ca.py`.

### SEO local

Banteq está en Santa Perpètua de Mogoda y trabaja con empresas de Barcelona, el Vallès y, en
remoto, del resto de España (desde el 2026-11-13). Se dice una vez por
página y con naturalidad (`ZONA_FRASE`): en el título de la home y de los servicios, en el cierre de
cada página de servicio, en una pregunta frecuente de la home, en el copyright del pie y en los
datos estructurados. Sin listas de municipios.

### HTML inicial de las páginas interiores (`npm run prerender`)

Framer pinta en el navegador todas las páginas menos la home: su HTML llegaba vacío (0 palabras) y
en un móvil no se veía nada hasta descargar y ejecutar el JavaScript. `tools/prerender.mjs` abre cada
página en Chrome a tamaño de teléfono y guarda su HTML y sus estilos en `assets-banteq/prerender/`;
el build los mete en cada página (`#bq-pre`, delante de `#main`):

- **Buscadores**: el contenido está en el HTML desde el primer byte.
- **Teléfono (< 800 px)**: se ve al instante. React pinta la página de verdad debajo, oculta, y
  cuando está lista se cambia una por otra en el mismo fotograma (son idénticas píxel a píxel). Las
  dos animaciones de entrada de esas páginas (título y subtítulo) no se repiten en ese caso.
- **Tableta y escritorio**: no se enseña (es la versión de teléfono); todo carga como siempre.

Hay que repetir `npm run prerender` cuando cambie el contenido de esas páginas; si no, el build
avisa («el HTML inicial… se capturó con otro contenido»).

Además, cada página precarga solo sus módulos (`page_preloads`: todas precargaban el de la home,
490 KB) y la fuente Geist se precarga en todas (sin eso llegaba tarde y movía los textos: era el
salto de diseño de la home en móvil, CLS 0,10 → 0).

Pendiente fuera del repositorio: `www.banteq.com` no está añadido al proyecto de Vercel (no carga
por HTTPS); hay que añadirlo como redirección a `banteq.com`.

## Despliegue en Vercel

La web es estática: Vercel sirve tal cual la carpeta `public/` (ya generada y versionada) y la única
función es `api/leads.js` (el formulario). No se ejecuta Python en Vercel; `tools/build.py` se usa
en local antes de hacer commit.

- `vercel.json` → `"framework": null` (sitio estático, preset «Other»), `outputDirectory: public` y
  un `buildCommand` que no hace nada. El `framework` del archivo manda sobre el preset guardado en el
  panel de Vercel.
- URLs sin extensión: no se usa `cleanUrls`, porque redirige **cualquier** dirección acabada en
  `.html` y Trustpilot necesita leer su archivo de verificación con 200 directo. `vercel.json` hace
  lo mismo a mano: redirige `…/index`, `…/index.html` y `….html` a la ruta limpia (salvo el archivo
  de Trustpilot) y reescribe `/diagnostico` → `/diagnostico.html`. Si se añade otra página suelta
  `x.html` (no `x/index.html`), hay que añadir su reescritura.
- Archivos de verificación en la raíz del dominio (Trustpilot:
  `/e35445b6-9b36-474d-a3dc-2cc36fe1c7b3.html`): van en `assets-banteq/raiz/` y el build los copia
  byte a byte al final (`copy_root_files`). Uno nuevo acabado en `.html` necesita también su
  excepción en la redirección de `….html` de `vercel.json`.
- `.vercelignore` → no sube la plantilla original, las herramientas ni las fuentes de los recursos.
- **No crear `server.js`/`server.mjs`/`server.ts` en la raíz ni en `src/`.** Vercel detecta esos
  nombres como el servidor de la web (preset «Node»), los convierte en una función y le envía todas
  las peticiones, incluidos `/` y `/favicon.ico`. Así se rompió el primer despliegue (500
  `INTERNAL_FUNCTION_INVOCATION_FAILED` en todas las rutas): el antiguo `server.mjs` del servidor
  local estaba en la raíz. Por eso ahora es `tools/servidor-local.mjs`.

Para comprobar lo que generará Vercel sin desplegar: `npx vercel build` (crea `.vercel/output`:
`static/` con la web y `functions/api/leads.func`; no debe aparecer ninguna otra función).

## Caché: direcciones con versión

Los módulos de Framer conservan su nombre entre publicaciones. Safari no vuelve a pedir los que la
página precarga aunque el servidor diga que hay que revalidarlos, así que quien ya había visitado la
web cargaba, tras publicar, el HTML, el CSS y los datos nuevos con el código antiguo: la tarjeta de
Margon se vio en producción con las métricas descolocadas, distinta de la versión aprobada en local
(en Chrome y en un navegador limpio se veía bien).

Por eso las páginas no piden los módulos en `…/sites/<id>/` sino en `…/sites/<id>-<huella>/`, donde
la huella sale del contenido de toda esa carpeta (módulos y datos del CMS): si cambia algo, cambia la
dirección de todo el conjunto y el navegador tiene que pedirlo. La carpeta en disco es la de
siempre; el sufijo lo resuelven la regla `rewrites` de `vercel.json` y `tools/servidor-local.mjs`.
`banteq.css` y los scripts propios llevan su huella como `?v=`. Lo hace `version_assets()` al final
de `tools/build.py`; no hay que tocar nada a mano.

Para comprobar una publicación como la vería alguien que ya había entrado, no basta con abrirla en
un navegador limpio: hay que cargar la versión anterior, publicar y volver a entrar en el mismo
navegador (mejor en Safari).

## B líquida del hero

El fondo del hero es una B de cristal líquido negro (referencia: `assets-banteq/referencias/hero-b-referencia.webp`).

- **Movimiento continuo**: vídeo generado con Higgsfield. GPT Image 2.5 quitó textos y botones de la
  referencia; MiniMax H3 animó la imagen limpia usándola como primer y último fotograma (bucle sin
  cortes). `tools/hero_b.py` hace el resto: deshace el degradado del hero para que el color final
  coincida con la referencia, reparte el movimiento de forma uniforme (el modelo frenaba al final),
  codifica escritorio (1920 × 1080, 0,9 MB) y móvil (720 × 1200 con la B entera, 0,5 MB), y crea
  pósteres y máscara.
- **Reacción al cursor**: `assets-banteq/web/banteq-liquid.js`. Un lienzo WebGL transparente, encima
  del vídeo, usa el propio vídeo como textura y pinta solo la zona deformada: alrededor del cursor
  (radio 50–85 px, el 4,5 % del ancho del hero; antes 100–170 px) el líquido se hunde y se aparta, y
  al irse vuelve con un pequeño rebote y ondas. Solo actúa sobre la B. El tamaño se cambia en
  `radius` (todo lo demás va en unidades de ese radio, así que la intensidad no cambia).
- **Sin «pared» en los bordes**: la máscara (`hero-b-mask.png`, `python3 tools/hero_b.py mascara`)
  sale de los 87 fotogramas del bucle y no solo del primero, porque el contorno de la B «respira»
  unos píxeles: R es la fracción de fotogramas en que cada píxel es B (borde suave donde se mueve),
  G la zona del cursor (cuándo reacciona y cuánto se hunde) y B una zona de dibujo más ancha, donde
  la refracción no se atenúa, para que el hoyuelo y las ondas crucen el contorno sin aplastarse. En
  el shader no hay cortes en seco: el hoyuelo, las ondas y la opacidad del lienzo llegan a cero de
  forma continua antes del límite del cálculo y del scissor.
- **Rendimiento**: en reposo no hay WebGL ni bucle de animación: se ve el `<video>` nativo
  (decodificado y compuesto por hardware). El lienzo solo dibuja mientras el cursor está cerca de la
  B y se oculta en cuanto el líquido se asienta. `pointermove` solo guarda coordenadas (sin medir el
  layout). Se pausa con la pestaña oculta o el hero fuera de pantalla. Si el equipo no llega a
  ~50 FPS baja la resolución interna (hasta el 60 %) y la recupera cuando va holgado; **nunca**
  desactiva la interacción por tiempos. Sin WebGL o en equipos muy modestos, solo vídeo. Con
  "reducir movimiento", la B queda quieta.

### Carga del hero en móvil y tableta (sin franja)

En móvil y tableta el vídeo de la B no llena el hero: Framer iguala el tono por encima y por debajo
con una capa, «Video Overlay». El HTML exportado es el de escritorio ya hidratado y no la traía (en
escritorio no existe), así que solo aparecía al arrancar React: durante 1–3 s se veía una franja más
oscura arriba y otra abajo. El diseño móvil no se ha tocado; solo cambia lo que se pinta antes de
hidratar:

- `tools/build.py` (`apply_hero_b`) devuelve esa capa al HTML inicial, tal como la pinta React.
  En escritorio no se muestra (`banteq.css`) y Framer la retira al hidratar.
- El contenedor del vídeo lleva el póster y, debajo, un degradado con los grises del fondo del
  vídeo: su hueco tiene el color definitivo aunque el póster aún no haya llegado.
- El póster se precarga al principio del `<head>`.

Medido en WebKit (motor de Safari) a 390 y 430 px, en frío, pestaña nueva y recarga: antes la
franja duraba desde el primer pintado hasta hidratar (~2 s en local); ahora el fondo del primer
fotograma ya es el definitivo.

Para regenerar el vídeo a partir de uno nuevo de Higgsfield:

```bash
python3 tools/hero_b.py video ruta/al/video.mp4
npm run build
```

## Rendimiento

Auditado con trazas de Chrome (GPU real) antes y después; los arreglos están en `tools/build.py`
(`apply_performance`, `convert_heavy_images`) y en `assets-banteq/web/`. No cambian nada visible.

| Qué cargaba la página | Arreglo |
|---|---|
| Botón de play oculto de «Quiénes somos»: su Magnetic Hover tenía un `requestAnimationFrame` perpetuo que leía `getComputedStyle` y reescribía una hoja de estilos en cada fotograma (60 recálculos de estilo/s en toda la web) y un `mousemove` que forzaba layout | Componente inerte (sigue oculto) |
| Vídeo del pie en 4K H.264 4:2:2 de 10 bits: sin decodificación por hardware en Mac/iPhone | 1080p 4:2:0 de 8 bits (`tools/videos.py`) |
| Framer guardaba la posición de scroll con `history.replaceState` en cada `scrollend` (con Lenis, cada fotograma) | Se guarda al terminar el scroll |
| Lenis observaba todo el DOM y ejecutaba `querySelector` sobre la página en cada nodo añadido | Solo observa lo necesario |
| Lenis (smooth scroll) movía la página desde JavaScript en cada fotograma: cualquier trabajo del hilo principal se notaba como tirón del scroll, sobre todo en Safari | Scroll nativo (lo hace el compositor del navegador, en otro hilo). Los enlaces a secciones siguen desplazándose con suavidad |
| Ticker de Framer (tiras de herramientas, carrusel de palabras, logos del hero): al entrar o salir de pantalla re-renderizaba React y ponía/quitaba `will-change` en cada copia de cada elemento (decenas de capas creadas de golpe: fotogramas de 40–75 ms en Safari al entrar) | Una capa estable por tira, animación de compositor, una sola copia extra (tiras un 33–50 % más estrechas); la pausa fuera de pantalla la hace `banteq.js` sin tocar React |
| Fichas de «Conectamos tus herramientas»: dos sombras interiores con desenfoque que Safari pinta en el hilo principal | Mismo aspecto con contorno y degradado sin desenfoque |
| El gestor de cursores de Framer leía en cada fotograma aunque la web no tiene cursores propios: con los tickers de «Conectamos tus herramientas» en pantalla, el hilo principal producía un fotograma por refresco | Solo mira al mover el puntero |
| Reveal Text importaba Urbanist de Google Fonts sin usarla | Eliminado (sin peticiones a terceros) |
| `filter: blur(0px)` residual en 23 elementos del hero tras su animación | `filter: none` al terminar |
| B líquida: shader a pantalla completa 30 veces/s en reposo | Vídeo nativo en reposo; shader solo en la zona deformada |
| Móvil: podía descargar también el vídeo de escritorio | Se elige el vídeo antes de que arranque Framer |
| PNG pesadas (capturas, tarjetas, retratos) | WebP (la imagen para redes sigue en PNG). Las PNG originales se siguen publicando: una página o caché anterior las pediría |

Medido en Chrome con GPU (Apple M3, 1440 × 900 a DPR 2) y en WebKit, el motor de Safari
(scripts en la carpeta temporal de la sesión; se pueden rehacer). Durante un scroll de toda la página
a 1500 px/s, hilo principal original → ahora: 270 → 190 ms/s (JavaScript 142 → 67, estilo 51 → 16);
en móvil con la CPU a ¼: 731 → 426 ms/s. En WebKit, el mismo scroll pasa de 22 FPS a 60 FPS, y el
tirón al entrar en «Conectamos tus herramientas» baja de 54–59 ms a 25 ms. En reposo, el hilo
principal está prácticamente libre (hero 190 → 4 ms/s). Imágenes de la home: 482 → 210 KB.

### Carga de la portada en móvil (LCP)

Medido con Lighthouse el 2026-11-13 (móvil simulado): el elemento más grande de la portada es el
póster de la B, y tardaba 4,9 s en pintarse.

- Las precargas de los pósters iban antes del `<meta viewport>`: en ese punto un teléfono aún se
  mide con 980 px, así que cumplía la condición de escritorio y descargaba también ese póster
  (70 KB). Ahora van justo detrás del `viewport` (`apply_hero_b`).
- Llevan `fetchpriority="high"`: sin esa marca el navegador las pedía con prioridad baja, detrás de
  los módulos de Framer.
- Fuera la hoja de la fuente Urbanist (bloqueaba el primer pintado y ningún texto la usa) y la
  preconexión a `fonts.gstatic.com` (las fuentes son propias): `remove_unused_requests()`.
- `vercel.json` → `headers`: caché de un año (`immutable`) solo para lo que cambia de dirección
  cuando cambia de contenido: los módulos (carpeta con versión), las fuentes y `banteq.css/.js`
  con `?v=`. Las imágenes y los vídeos no: se llaman igual aunque cambien.

### Rendimiento durante el hover

Segunda auditoría, centrada en mover el cursor (no en el scroll) por «¿Por qué Banteq?» (sección
retirada después; ver «Estructura de la home») y «Conectamos tus herramientas». Medido 25 s por caso con recorridos de ratón rápidos (barridos de
izquierda a derecha, círculos sobre cada tarjeta, entrar y salir de cada tarjeta y del botón
central) en WebKit (WebKitGTK 2.52, el motor de Safari, con el cursor real del sistema) y en Chrome
con trazas. Lo que se ha cambiado:

| Qué cargaba el hover | Arreglo |
|---|---|
| Botón central «B · Hablemos»: Framer Motion animaba por JavaScript el degradado y la sombra interior de 40 px (repintado del círculo en cada fotograma + re-render de React) | Hover en CSS: una capa con el aspecto final exacto del hover que aparece al pasar el cursor, sin repintar. Sin transición ni escala: en WebKit cualquier animación del hover triplicaba los fotogramas lentos |
| Tarjetas de «¿Por qué Banteq?»: 6 `backdrop-filter` (aro del icono y pestaña del número) que WebKit rehacía en cada fotograma | Sin desenfoque (detrás hay fondo oscuro liso: se ve igual). No tenían efecto de hover propio: no se ha añadido ninguno |
| Halo azul del botón central con `filter: blur(20px)` sobre las tiras en movimiento | El mismo halo ya desenfocado como degradado radial (diferencia máx. 3/255) |
| Desvanecido de los extremos de las tiras con `mask-image` | Degradado blanco por encima (el fondo es blanco liso: resultado idéntico) sin máscaras |
| Tiras: al entrar o salir el cursor se reasignaba `playbackRate` a la animación (sin efecto visible) | Eliminado |
| Gestor de cursores de Framer: en cada `pointermove` lanzaba una animación de 0,2 s aunque no hay cursores propios | Ignora el movimiento si no hay cursores registrados |

Las fichas de herramientas no tenían efecto de hover ni listeners propios, y no hay efecto magnético
activo (el Magnetic Hover ya quedó inerte en la auditoría anterior).

| Cursor en movimiento, 25 s | Antes | Ahora |
|---|---|---|
| WebKit · «Conectamos» | 43,6 FPS · 242 fotogramas > 33 ms · 57 > 50 ms · p95 50 ms | 59,3 FPS · 27 > 33 ms · 2 > 50 ms · p95 20 ms |
| WebKit · «¿Por qué Banteq?» | 33 fotogramas > 33 ms · p99 38 ms | 1 > 33 ms · p99 17 ms |
| WebKit · «¿Por qué Banteq?» con el cursor quieto | 26 fotogramas > 33 ms | 1 |
| Chrome · «Conectamos» | 1006 repintados · hilo principal 10,3 % (42 % con CPU ×4) | 0 repintados · 7,2 % (28 %) |

## Cuadrado central de «Quiénes somos»

Encima del carrusel de palabras (PROCESOS AUTOMATIZADOS · SOFTWARE A MEDIDA · WEBS A MEDIDA) hay un
cuadrado opaco con el logotipo de Banteq; el carrusel pasa por detrás. Su contenido se define en
`tools/contenido.py` → `CUADRO_CENTRAL`:

- **Logo** (ahora): `python3 tools/assets.py cuadro` genera `cuadro-logo.png`.
- **Vídeo** (más adelante): copia el `.mp4` (y un póster `.jpg` opcional) a `assets-banteq/web/`,
  escribe sus nombres en `"video"` y `"poster"` y ejecuta `npm run build`. El vídeo se coloca encima
  del logo, a pantalla del cuadrado, y solo se reproduce mientras se ve.

El aspecto (tamaño, esquinas, fondo, sombra) está en `assets-banteq/web/banteq.css`.

### Pila de proyectos (home)

La sección «Proyectos» de la portada muestra las portadas reales de los clientes en una pila vertical
en perspectiva; al señalar, enfocar o tocar una, se endereza y se ve entera. HTML en
`tools/galeria_proyectos.py`, geometría y movimiento en `banteq.css` (`.bqp`) y estado en `banteq.js`.
Los proyectos, enlaces y el total salen de `PROYECTOS` y `WEB_PROYECTO` (`tools/contenido.py`). Cada
proyecto aporta su portada y otras páginas reales de su web como capas secundarias, que abren la misma
ficha. Para añadir uno: sus capturas de 1440×900 en `assets-banteq/capturas/`, su línea en `CAPTURAS`,
`python3 tools/galeria_proyectos.py` (genera los WebP) y `npm run prerender`.

## Demo de la tarjeta de Margon

En `/proyectos`, la tarjeta de Margon enseña una grabación real de
su web encima de la imagen fija: el cursor va hasta «¿Qué hace Margon dentro de un tren?», hace
clic y corre la animación de la propia web hasta el interior del coche.

- Con ratón se reproduce mientras el cursor está sobre la tarjeta y al salir vuelve a la imagen
  fija; sin ratón (móvil, tableta), mientras la tarjeta se ve en pantalla. Con «reducir
  movimiento» o ahorro de datos se queda la imagen. El vídeo no se pide hasta que la tarjeta está
  cerca de la pantalla (`mountDemo` en `assets-banteq/web/banteq.js`).
- La imagen fija de la tarjeta es el primer fotograma del vídeo, con el mismo marco oscuro que las
  demás tarjetas: por eso no hay salto al empezar ni al terminar.
- Para rehacerla (por ejemplo, si cambia la portada de Margon), con su web sirviéndose en local
  (`npm run dev` en `~/margon-web`, puerto 4310):

      node tools/demo_margon.mjs      # graba la web: fotogramas + guion (cursor, cámara)
      python3 tools/demo_margon.py    # monta assets-banteq/generado/margon-demo.mp4 y cms-card-margon.jpg
      npm run build

- Qué proyecto lleva demo se decide en `tools/contenido.py` (`"demo"` en `PROYECTOS`).

Las métricas de cada tarjeta también están ahí (`"metricas"`: dos o tres; la casilla que falte no
se pinta, ni en la tarjeta ni en la ficha del proyecto). Si una es una cifra larga («+2.500 €/año»),
la tarjeta le da el ancho que queda en la fila y en móvil la baja a su propia línea; con cifras
cortas se queda como en la plantilla. `"destacado"` es la parte de la descripción que la tarjeta
pone en negrita («cinco idiomas» en Margon).

## Estructura de la home

1. Hero: "Digitalización de pymes hecha a tu medida" (desde el 2026-12-05; antes "Tecnología que mejora cómo
   trabaja tu empresa") + carrusel "Empresas que ya confían en Banteq" (Margon, RentUp Capital)
   - Selector de necesidades «¿Qué quieres resolver primero?», justo después del hero (ver abajo)
2. 001 Quiénes somos
3. 002 Automatización e IA (procesos, asistentes IA, ventas y CRM, informes, conexión entre herramientas, seguridad)
4. 003 Desarrollo web (diseño, rediseño, experiencias interactivas, formularios, integraciones, responsive, a medida)
5. 004 Proyectos: Margon y RentUp Capital, con página propia en `/proyectos/margon` y `/proyectos/rentup-capital`
6. 005 Cómo trabajamos
7. 006 Herramientas
8. 007 Preguntas frecuentes
9. Formulario de contacto (en todas las páginas)

### Selector de necesidades (tras el hero)

Tres tarjetas, una por línea de Banteq Digital: automatización de procesos, software privado a medida
de uso interno y diseño web. Cada una lleva la necesidad tal como la diría el cliente, la solución, una
maqueta pequeña de antes/después (HTML y CSS, sin imágenes), un ejemplo, el enlace a la página del
servicio, una demostración o los proyectos y un WhatsApp con el mensaje de esa necesidad. Debajo,
ejemplos por sector que solo enlazan a páginas que existen.

- Contenido: `tools/necesidades.py`. `apply_necesidades_home` (build.py) pone el mismo HTML en el
  módulo de la home (dangerouslySetInnerHTML) y en el HTML inicial: no cambia al hidratar.
- Traducciones: `tools/textos_home.py` (cada nodo de texto, tal cual). En /ca y /en los enlaces van
  a la página de ese idioma (banteq-i18n.js, igual que `SERVICIOS_HOME`).
- Aspecto: `banteq.css` («Selector de necesidades»). Las maquetas solo se animan mientras se ven
  (`montarNecesidades` en banteq.js); sin JavaScript o con «reducir movimiento», estado final quieto.
- WhatsApp: `/whatsapp`, `/whatsapp/automatizar`, `/whatsapp/software` y `/whatsapp/web` son
  redirecciones 302 de `vercel.json` a wa.me con el mensaje ya escrito (el número no va en el HTML).
  El servidor local las sirve igual. Cuántas veces se usan: «Clics en WhatsApp», justo debajo.

### Clics en WhatsApp (medición sin rastreo)

Los 12 enlaces de WhatsApp (`tools/whatsapp.py`: general, automatizar, software y web en es/ca/en)
se miden con lo que Vercel ya registra, sin tocar la web: siguen siendo redirecciones 302 de
`vercel.json` (mismo destino y mensaje, el teléfono solo allí) y no hay script, cookie, píxel ni
servicio nuevo. Cada clic es una petición a `/whatsapp/…` que queda en los registros de peticiones
del CDN de Vercel (`vercel logs requests`, Logs del panel). `tools/whatsapp_clics.py` (privada: tools/
no se publica) los lee y los reduce a **clics por día (hora de Madrid) y ruta**; la ruta ya dice la
necesidad y el idioma. Solo cuenta respuestas 302 a peticiones GET de producción; quita la consulta
(`?utm…`) de la ruta.

```bash
# Últimas 12 h, solo mirar (usa la CLI de Vercel con la sesión ya iniciada; no cambia nada en Vercel):
python3 tools/whatsapp_clics.py --vercel
# Ir sumando a un archivo privado, sin contar dos veces (cada vez lee desde donde lo dejó la anterior):
python3 tools/whatsapp_clics.py --vercel --acumulado ~/Documents/BANTEQ/whatsapp-clics.json
# Ver lo acumulado (o en CSV para una hoja de cálculo):
python3 tools/whatsapp_clics.py --acumulado ~/Documents/BANTEQ/whatsapp-clics.json [--csv]
# Desde un export guardado (JSON Lines de «vercel logs requests --json» o JSON):
vercel logs requests --scope <equipo> --project banteq-web --environment production \
  --since 12h --query 'requestPath:/whatsapp*' --limit 10000 --json > export.jsonl
python3 tools/whatsapp_clics.py export.jsonl
```

- **Retención real** (comprobada el 2026-12-06 con la CLI, plan Hobby del equipo del proyecto): los
  registros de peticiones del CDN se pueden consultar **12 horas** (más atrás Vercel pide
  Observability Plus, que es de pago y no existe en Hobby); los registros de ejecución de funciones,
  **1 hora**. Por eso no se mide con una función que escriba en los registros: duraría menos y
  añadiría un paso a la redirección. Para no perder días hay que ejecutar la orden con
  `--acumulado` **al menos cada 12 horas** (a mano o con una tarea programada del Mac). Si pasan más,
  el archivo apunta el tramo perdido en `huecos` y la herramienta avisa.
- **Sin datos personales**: los registros de Vercel traen país, user-agent, región e ids de petición;
  la herramienta los lee en memoria y los descarta, y nunca escribe los registros a disco. El
  user-agent solo se usa para separar robots conocidos (buscadores, vistas previas, `curl`…), que van
  en la columna `bots` y no suman como clics. No hay procedencia (el registro del CDN no la trae).
  Guarda el acumulado fuera de `public/` (mejor fuera del repositorio).
- **Por qué no pide consentimiento**: no se guarda ni se lee nada en el dispositivo (sin cookies ni
  almacenamiento local, así que no aplica el art. 22.2 LSSI) y el resultado son recuentos anónimos
  por día y ruta, que no son datos personales. Los registros de acceso los guarda Vercel igual que
  para cualquier otra página; la política de privacidad ya menciona «datos de uso» (IP, navegador,
  páginas visitadas) para mejorar la web.
- Limitaciones: es un recuento de clics en el enlace, no de conversaciones (no sabe si luego se
  envió el mensaje); las pruebas propias con navegador cuentan como clics; un robot que no se
  identifique cuenta como persona.
- Ejemplo ficticio para probarla: `tools/ejemplos/whatsapp-clics-ejemplo-{1,2,3}.jsonl` (el 2 se
  solapa con el 1 y el 3 deja un hueco).

### «¿Por qué Banteq?» (retirada)

La sección (título, subtítulo y las tres tarjetas: «Primero, el negocio», «De principio a fin»,
«Hecho a medida») no se publica: el build la quita del HTML y del módulo de la home a la vez, igual
que la de Copilot y FUNDAE, y tampoco publica su CSS (bloque `[Value Section]` de `banteq.css`), así
que no se piden sus iconos ni su fondo (4 peticiones menos) y la página es ~970 px más corta en
escritorio (~1.470 px en móvil). «Quiénes somos» enlaza directamente con «Automatización e IA», con
el mismo espacio que hay entre las demás secciones, y la numeración se recalcula sola. Ningún enlace
apuntaba a `#por-que-banteq`. Sus textos siguen en `tools/contenido.py`; para recuperarla:

```bash
# tools/contenido.py → MOSTRAR_POR_QUE_BANTEQ = True
npm run build
```

### Microsoft Copilot y formación FUNDAE (retirados temporalmente)

Mientras no se ofrezcan, no aparecen en ningún sitio de la web publicada: ni la sección «Microsoft
Copilot y formación FUNDAE» (con el enlace al simulador de crédito), ni la tarjeta de Copilot en
servicios (ese hueco lo ocupa «Conexión entre herramientas»), ni la pregunta sobre FUNDAE, ni «IA y
Copilot» en el carrusel, ni las menciones en contacto, aviso legal, metadatos e imagen para redes.
La numeración de secciones se recalcula sola y el build comprueba que no quede ninguna mención. Todo el contenido sigue en `tools/contenido.py`; para volver a mostrarlo:

```bash
# tools/contenido.py → MOSTRAR_COPILOT_FUNDAE = True
python3 tools/assets.py og   # imagen para redes con la línea de servicios completa
npm run build
```

El formulario (`api/leads.js`) mantiene la lista de Brevo de FUNDAE (`BREVO_FUNDAE_LIST_ID`); desde
la web ya no llega ninguna solicitud de ese tipo.

Páginas: `/proyectos`, `/aviso-legal`, `/privacidad` y 404 (la de contacto se quitó el 2026-11-01).

La sección de equipo de la plantilla se ha eliminado (no hay equipo documentado) y la de
testimonios se ha reconvertido en "Desarrollo web" (no hay testimonios reales).

## De dónde sale el contenido

- **Servicios, Copilot y FUNDAE (ahora ocultos), proceso, seguridad, FAQ**: web anterior de Kairvia (solo como fuente; la marca no aparece).
- **Margon**: repositorio `~/margon-web` (cinco idiomas, páginas por sector, recorrido interactivo, 3D, configurador, noticias y newsletter).
- **RentUp Capital**: repositorio `~/Desktop/PÁGINAS WEB/rentupv2` y la web en producción (11 páginas, 3 formularios con Brevo y Resend).
- No hay cifras de resultados, testimonios ni proyectos inventados.

## Pendiente de decidir o completar

- **Datos legales** del titular (razón social, NIF, domicilio, email): aviso legal y privacidad los marcan como pendientes.
- **Email / teléfono / WhatsApp** de contacto de Banteq (la web no muestra ninguno).
- **Zona**: aparece "Santa Perpètua de Mogoda, Barcelona" (de los emails de prospección). Confirmar.
- **Logo**: no había logo de Banteq en los archivos; el símbolo (dos bloques que forman una B) y el logotipo en minúsculas son una propuesta.
- **Colores**: base monocroma de la plantilla + iridiscencia fría (azul Banteq `#5f7dff`). Propuesta.
- **Margon**: la web nueva aún no está publicada (margon.es sigue siendo la anterior). Decidir si se muestra el caso antes del lanzamiento.
- **Redes sociales**: ocultas en el pie hasta tener perfiles.
- **Formulario en Vercel**: `api/leads.js` necesita las variables de Brevo (`.env.example`) en el proyecto de Vercel.
