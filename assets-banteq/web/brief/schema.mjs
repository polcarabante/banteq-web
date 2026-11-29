export const steps = ['Negocio', 'Diseño', 'Contenido', 'Funciones', 'Entrega'];
export const styles = ['Sencilla y discreta', 'Diferencial y expresiva', 'Quiero que Banteq me oriente'];
export const sections = {
  'Inicio':'¿Qué debe entender el visitante en cinco segundos? Indica el titular, la imagen de portada y el botón principal.',
  'Servicios':'Enumera tus servicios por orden de importancia. Para cada uno, indica a quién ayuda, qué incluye, precio si es público y cómo contratarlo.',
  'Sobre nosotros y equipo':'¿Cómo nació el negocio? Indica nombres, cargos, fotos y qué os distingue.',
  'Proyectos y galería':'Describe los trabajos que quieres mostrar. Añade enlaces a fotos, el reto, el resultado y si podemos identificar al cliente.',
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
  'Agenda y reservas':'¿Usas Calendly, Google Calendar u otra agenda? Indica enlace público, recordatorios y sincronización.',
  'Venta y pagos':'Indica pasarela, moneda, zonas y gastos de envío, impuestos, devoluciones y cómo recibes los pedidos.',
  'Newsletter':'¿Qué plataforma y lista utilizas? ¿Qué recibe el suscriptor al darse de alta?',
  'Área privada':'Indica tipos de usuario, permisos, contenidos privados y cómo se da acceso.',
  'CRM o automatizaciones':'¿Qué sistemas deben conectarse? Describe qué dato se envía, cuándo y a quién.',
  'Otra función':'Describe el recorrido del usuario desde que empieza hasta que termina.'
};
export const groups = [
  [['empresa','Nombre comercial','text',true],['contacto','Persona responsable','text',true],['email','Correo para hablar del proyecto','email',true],['actividad','¿Qué vendes y en qué zona trabajas?','area',true],['publico','¿Quién es tu cliente ideal y qué necesita resolver?','area',true],['objetivo','¿Qué acción principal quieres que haga el visitante?','text',true],['ventaja','¿Por qué te eligen a ti? ¿Qué prueba o ejemplo podemos mostrar?','area'],['idiomas','Idiomas de la web e idioma principal','text',true]],
  [['evitar','¿Hay algún elemento visual que quieras evitar?','area'],['referencias','¿Qué te gusta de la plantilla elegida? Puedes añadir otras webs y explicar qué tomarías de cada una.','area']],
  [['estructura','¿Qué orden prefieres? ¿Qué secciones tendrán página propia?','area'],['material','Enlaces a logotipo, fotos, vídeos, textos y carpeta de materiales con permiso de lectura','area'],['redaccion','¿Qué contenidos están aprobados y cuáles quieres que redactemos o fotografiemos?','area']],
  [['movil','¿Qué acción debe quedar más a mano en el móvil? ¿Algún requisito de accesibilidad?','area'],['seo','Localidades y búsquedas por las que quieres que te encuentren','area'],['metricas','¿Qué resultados quieres medir? Indica herramientas y eventos si los conoces.','area']],
  [['dominio','¿Tienes dominio, alojamiento y correo corporativo? Indica dirección y proveedores.','area'],['legal','Datos del titular y enlaces a textos de privacidad, cookies, venta o reservas que ya tengas','area'],['plazo','Fecha deseada y motivo, si tienes un lanzamiento previsto','text'],['presupuesto','Presupuesto orientativo','text'],['aprobacion','¿Quién aprobará la web y qué comprobará antes de publicarla?','area'],['pendientes','Material pendiente, dudas y decisiones que delegas en Banteq','area']]
];

export const brandColors = {principal:'Color principal',secundario:'Color secundario'};
export const isColor = value => typeof value==='string' && /^#[0-9a-f]{6}$/i.test(value);
