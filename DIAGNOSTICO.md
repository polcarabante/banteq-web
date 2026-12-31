# Diagnósticos de Banteq

La ruta pública `/diagnostico` se genera exclusivamente desde `assets-banteq/diagnostico/acceso.html`. La función sirve la entrevista después de comprobar la sesión. No copies el HTML privado a public. Las preguntas compartidas están en `lib/core-preguntas.mjs`.

## Permisos y recepción

Conecta la integración de la web a la página privada [CORE 360](https://app.notion.com/p/447bb7ce19098186b974d1a02cbd0cf1). La autorización es una tarea marcada directamente en esa página, con un único correo, cuya última edición corresponde al propietario. Desmarcarla invalida aperturas y envíos posteriores. La sesión dura ocho horas. El código enviado con Brevo dura diez minutos y requiere el navegador de origen. Los borradores se conservan en el navegador hasta cerrar sesión y borrarlos. No usar equipos compartidos.

Cada envío crea un proyecto privado. Revisa y comparte únicamente su subpágina CORE 360 con las entrevistas y mapas Mermaid. Los pasos se extraen del editor de procesos o de líneas del tipo «Factura: recibir → comprobar → registrar». Revisa las excepciones y los mapas con la persona responsable. Las tablas de propuestas, riesgos y hoja de ruta quedan pendientes del análisis. La página de proyecto contiene contactos, honorarios y adjuntos privados.

`api/diagnosticos.js` valida el envío y utiliza `lib/notion-diagnostico.mjs` para adjuntar las respuestas originales y preparar otras tres páginas: procesos, oportunidades y propuesta comercial interna. Además genera en memoria dos PDF (procesos y oportunidades) con `lib/diagnostico-pdf.mjs` y los sube a la propiedad **Adjuntar archivo** del proyecto. No adjunta la propuesta comercial interna al PDF del cliente. El motor es determinista; no invoca un servicio de IA ni envía los borradores al cliente. Los hallazgos conservan la referencia al proceso y los datos desconocidos quedan pendientes de revisión.

## Configuración de servidor

Crear una integración interna de Notion con lectura, inserción y actualización, y acceso al panel CORE 360. Configurar como secreto de servidor `NOTION_DIAGNOSTIC_TOKEN` y configurar `BREVO_API_KEY` y `BREVO_SENDER_EMAIL` en Vercel, en los entornos de prueba y producción que corresponda. La conexión de Notion del chat no proporciona credenciales a las funciones desplegadas.

Esquema esperado: Nombre del proyecto (título), Estado con Sin empezar, Prioridad con Alta, Fecha de inicio, Fecha de finalización, Referencia diagnóstico (texto), Facturación declarada (texto), Honorarios propuestos (€) (número), Revisión diagnóstico con Pendiente y Adjuntar archivo (archivos). La fuente predeterminada es Diagnósticos CORE 360. Solo definir NOTION_CORE_DATA_SOURCE_ID para una fuente alternativa con el mismo esquema.

Sin credenciales, el endpoint devuelve 503. El servidor local usa el endpoint real del diagnóstico y no simula éxito. Para probar la conexión real en local, configurar las variables mediante un entorno seguro; no dejar claves en archivos versionados.

Los precios de `lib/diagnostico.mjs` son una propuesta inicial pendiente de aprobación, no un presupuesto aceptado. El plazo de contacto se guarda con 72 horas naturales desde la recepción inicial.

## Validación

Ejecutar `node --test tests/core.test.mjs tests/diagnostico.test.mjs`. Las pruebas usan un proveedor simulado y no envían datos al exterior.

Después de configurar credenciales, probar desde el navegador con una empresa ficticia: comprobar respuesta original, cuatro páginas y cuatro entrevistas, dos PDF en Adjuntar archivo, honorarios propuestos y vencimiento; repetir el envío sin editar y verificar la misma referencia. No confundir el éxito de las pruebas simuladas con una conexión de producción probada.

Antes de abrir a público: completar los datos pendientes de la política de privacidad, revisar la vista de escritorio y móvil y las páginas prerenderizadas, activar protección distribuida frente a spam y envíos concurrentes según el volumen previsto. La búsqueda de referencias de Notion reduce duplicados normales, pero no impone unicidad entre instancias simultáneas. No se han provisionado servicios adicionales.

Los PDF originales y su generador local no se han modificado. Esta integración conserva las páginas editables y adjunta los dos PDF de los borradores nuevos. Banteq debe revisarlos antes de entregar. El envío solo se confirma tras comprobar ambos PDF en la propiedad. Los reintentos conservan los adjuntos existentes y no vuelven a subir archivos del mismo nombre; si falla el segundo PDF, se reanuda desde él. Los borradores anteriores sin PDF se completan al reprocesar sus mismas respuestas con su referencia original.
