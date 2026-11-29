export const steps = ['Negocio', 'Diseño', 'Contenido', 'Funciones', 'Entrega'];
export const styles = ['Sencilla y discreta', 'Diferencial y expresiva', 'Quiero que Banteq me oriente'];
export const sections = {
  'Inicio':'¿Qué debe entender el visitante en cinco segundos? Indica el titular, la imagen de portada y el botón principal.',
  'Servicios':'Enumera tus servicios por orden de importancia. Para cada uno, indica a quién ayuda, qué incluye, precio si es público y cómo contratarlo.',
  'Sobre nosotros y equipo':'¿Cómo nació el negocio? Indica nombres, cargos, fotos y qué os distingue.',
  'Proyectos y galería':'Describe los trabajos que quieres mostrar. Cuéntanos el reto, el resultado y si podemos identificar al cliente. Puedes adjuntar las fotos aquí.',
  'Tienda o catálogo':'Indica categorías, productos de ejemplo, variantes, precios, stock y si se compra en la web o se solicita presupuesto.',
  'Tarifas':'Detalla planes, importes, impuestos, periodicidad y qué incluye cada opción.',
  'Reservas':'¿Qué se reserva? Indica duración, personal, disponibilidad, antelación y condiciones de cancelación.',
  'Reseñas':'Comparte testimonios autorizados o el enlace a las reseñas e indica cómo quieres atribuirlas.',
  'Preguntas frecuentes':'Escribe las dudas que recibes antes de contratar y la respuesta que darías a cada una.',
  'Blog o recursos':'Indica temas, categorías, autores y los primeros contenidos disponibles.',
  'Contacto y ubicación':'Indica datos públicos, dirección, horario, mapa, redes y cómo prefieres que te contacten.',
  'Otra sección':'¿Cómo se llama esta sección y qué debe poder ver o hacer el visitante?'
};
export const features = {
  'Formulario de contacto':'¿Qué campos pedimos? ¿A qué correo o sistema llega y qué confirmación debe recibir el cliente?',
  'WhatsApp':'Indica el número con prefijo y el mensaje inicial.',
  'Agenda y reservas':'¿Qué se podrá reservar y en qué horarios? Si ya usas una agenda, puedes compartir su enlace.',
  'Venta y pagos':'Indica pasarela, moneda, zonas y gastos de envío, impuestos, devoluciones y cómo recibes los pedidos.',
  'Newsletter':'¿Qué te gustaría enviar a quienes se suscriban? Si ya usas una herramienta, puedes indicar cuál.',
  'CRM o automatizaciones':'¿Qué sistemas deben conectarse? Describe qué dato se envía, cuándo y a quién.',
  'Otra función':'Describe el recorrido del usuario desde que empieza hasta que termina.'
};
export const groups = [
  [['empresa','Nombre comercial','text',true],['contacto','Persona responsable','text',true],['email','Correo para hablar del proyecto','email',true],['actividad','¿Qué vendes y en qué zona trabajas?','area',true],['publico','¿Quién es tu cliente ideal y qué necesita resolver?','area',true],['objetivo','¿Qué acción principal quieres que haga el visitante?','text',true],['ventaja','¿Por qué te eligen a ti? ¿Qué prueba o ejemplo podemos mostrar?','area'],['idiomas','Idiomas de la web e idioma principal','text',true]],
  [['evitar','¿Hay algún elemento visual que quieras evitar?','area'],['referencias','¿Qué te gusta de la plantilla elegida? Puedes añadir otras webs y explicar qué tomarías de cada una.','area']],
  [['material','Enlaces a tus materiales (opcional)','area']],
  [['movil','¿Qué acción debe quedar más a mano en el móvil? ¿Algún requisito de accesibilidad?','area'],['seo','Localidades y búsquedas por las que quieres que te encuentren','area'],['metricas','¿Qué resultados quieres medir? Indica herramientas y eventos si los conoces.','area']],
  [['dominio','¿Qué dominio te gustaría para tu web?','text'],['correoEmpresa','¿Tienes correo corporativo? Si quieres usarlo en la web, escríbelo aquí.','text'],['legal','¿Hay algo que quieras añadir a la política de privacidad o de cookies?','area']]
];

export const brandColors = {principal:'Color principal',secundario:'Color secundario'};
export const isColor = value => typeof value==='string' && /^#[0-9a-f]{6}$/i.test(value);

export const maxFileBytes=3*1024*1024;
export const maxFiles=10;
export const fileTypes={png:'image/png',jpg:'image/jpeg',jpeg:'image/jpeg',webp:'image/webp',gif:'image/gif',svg:'image/svg+xml',pdf:'application/pdf',txt:'text/plain',docx:'application/vnd.openxmlformats-officedocument.wordprocessingml.document',mp4:'video/mp4',mov:'video/quicktime'};
export function materialType(name){return Object.hasOwn(fileTypes,name.split('.').pop().toLowerCase())?fileTypes[name.split('.').pop().toLowerCase()]:null;}

export function sectionOrder(a){
 const selected=Object.keys(sections).filter(k=>a['sec:'+k]);
 const existing=String(a.orden||'').split('|').filter(k=>selected.includes(k));
 return [...new Set([...existing,...selected])];
}
