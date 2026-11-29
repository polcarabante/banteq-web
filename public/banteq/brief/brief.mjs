import {groups,steps,sections,features,styles} from './schema.mjs';
import {gallery} from './gallery.mjs';
export const animations=['Aparición suave','Zoom de producto','Desplazamiento lateral','Otra idea','Sin animación'];
export function describe(a){
 const lines=['INSTRUCCIONES PARA CLAUDE','Construye una web responsive a partir de este encargo. Usa la plantilla como referencia visual y adapta su composición a la marca. Implementa los recorridos y las integraciones acordadas. Verifica navegación, formularios, errores, teclado y móvil. Respeta la preferencia de movimiento reducido. No inventes testimonios, tarifas, datos legales ni credenciales. Identifica materiales, permisos y decisiones pendientes antes de publicar.','DATOS DEL CLIENTE'];
 groups.forEach((group,i)=>{
   lines.push('',steps[i].toUpperCase());
   for(const [key,label] of group) if(a[key])lines.push(label+'\n'+a[key]);
   if(i===1){
     const ref=gallery.find(x=>x.id===a.template);
     lines.push('Estilo: '+a.style,'Plantilla base: '+(ref?ref.name+' — '+ref.url:'A criterio de Banteq'));
     if(a.style===styles[1])lines.push('Movimiento: '+a.motion,...(a.motionNotes&&a.motion!=='Sin animación'?[a.motionNotes]:[]));
   }
   if(i===2||i===3)for(const name of Object.keys(i===2?sections:features))if(a[(i===2?'sec:':'fun:')+name])lines.push(name+'\n'+(a[(i===2?'detalle:':'flujo:')+name]||'Pendiente de concretar'));
 });
 return lines.join('\n\n');
}
