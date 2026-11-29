import {groups,steps,sections,features,styles,brandColors,isColor,sectionOrder} from './schema.mjs';
import {gallery} from './gallery.mjs';
export const scenes=[
  {name:'Un recorrido por dentro',example:'El tren de Margon',description:'El visitante entra en el vagón y descubre qué fabrica Margon en cada zona. Imagina ese recorrido por tu local, una vivienda o una máquina.',url:'https://margon-web.vercel.app/',video:'/banteq/margon-demo.mp4'},
  {name:'Una marca que responde al cursor',example:'La B de Banteq',description:'Mueve el puntero por la B de la portada. ¿Qué símbolo o forma de tu marca podría reaccionar al visitante?',url:'https://banteq.com/',video:'/banteq/hero-b.mp4'},
  {name:'Un objeto para explorar',example:'Las partículas de Vermora',description:'Arrastra la figura de la portada para girarla. Podrías enseñar un producto desde distintos ángulos.',template:'vermora'},
  {name:'Una galería en tres dimensiones',example:'El cubo de Studio Archive',description:'Mueve el cursor y observa cómo gira el cubo de imágenes. Cada cara podría presentar un proyecto o una colección.',template:'studio-archive'}
].map(scene=>{
  const ref=gallery.find(g=>g.id===scene.template);
  return ref?{...scene,url:ref.demo,image:ref.image}:scene;
});
export const animations=[...scenes.map(s=>s.name),'Tengo otra idea','Sin animación'];
export function describe(a){
 const lines=['INSTRUCCIONES PARA CLAUDE','Construye una web responsive a partir de este encargo. Usa la plantilla como referencia visual y adapta su composición a la marca. Implementa los recorridos y las integraciones acordadas. Verifica navegación, formularios, errores, teclado y móvil. Respeta la preferencia de movimiento reducido. No inventes testimonios, tarifas, datos legales ni credenciales. Identifica materiales, permisos y decisiones pendientes antes de publicar.','DATOS DEL CLIENTE'];
 groups.forEach((group,i)=>{
   lines.push('',steps[i].toUpperCase());
   for(const [key,label] of group) if(a[key])lines.push(label+'\n'+a[key]);
   if(i===1){
     const ref=gallery.find(x=>x.id===a.template);
     lines.push('Estilo: '+a.style,'Plantilla base: '+(ref?ref.name+' — '+ref.url:'A criterio de Banteq'));
     lines.push('Tipografía: conservar la de la plantilla elegida.');
     for(const [key,label] of Object.entries(brandColors))lines.push(label+': '+(isColor(a[key])?a[key].toUpperCase():'Usar el de la plantilla'));
     if(ref?.demo)lines.push('Demo de la plantilla: '+ref.demo);
     if(a.style===styles[1]){
       const scene=scenes.find(s=>s.name===a.motion);
       lines.push('Experiencia elegida: '+a.motion);
       if(scene)lines.push('Referencia de animación: '+scene.example+' — '+scene.url);
       if(a.motion!=='Sin animación'&&a.motionNotes)lines.push('Así quiere adaptarla el cliente: '+a.motionNotes);
     }
   }
   if(i===2)sectionOrder(a).forEach((name,index)=>lines.push((index+1)+'. '+name+' · '+(a['pagina:'+name]?'Página propia':'Sección en portada')+'\n'+(a['detalle:'+name]||'Pendiente de concretar')));
   if(i===3){
     for(const name of Object.keys(features))if(a['fun:'+name])lines.push(name+'\n'+(a['flujo:'+name]||'Pendiente de concretar'));
     if(a['fun:Agenda y reservas']&&a.crearAgenda)lines.push('Banteq debe crear el sistema de agenda y reservas.');
   }
 });
 return lines.join('\n\n');
}
