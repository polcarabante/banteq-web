import {preguntas} from './core-preguntas.mjs';
import {block,rich,value} from './diagnostico.mjs';
const names={marketing:'Marketing',ventas:'Ventas',entrega:'Delivery · Prestación del servicio',administracion:'Administración y documentación'};
const p=t=>block('paragraph',t),h=t=>block('heading_2',t);
const clean=s=>value(s).replace(/[^\p{L}\p{N} .,¿?¡!():/áéíóú_-]/gu,' ').replace(/\s+/g,' ').slice(0,95)||'Por confirmar';
function mapa(proc){
  const pasos=proc.pasos.filter(s=>value(s.que));
  if(!pasos.length)return [p('Faltan los pasos del proceso.')];
  const lines=['flowchart TD','I(["'+clean(proc.inicio||'Inicio')+'"])'];
  let from='I';
  pasos.forEach((s,i)=>{
    const node='P'+i;
    lines.push(from+' --> '+node+'["'+clean([s.que,s.quienNombre].filter(Boolean).join(' · '))+'"]');
    from=node;
    if(s.decide){
      lines.push(node+' --> D'+i+'{"'+clean(s.decision)+'"}','D'+i+' -->|No| N'+i+'["'+clean(s.siNo)+'"]','D'+i+' -->|Sí| Y'+i+'((Sí))');
      from='Y'+i;
    }
  });
  lines.push(from+' --> F(["'+clean(value(proc.fin)||proc.pasaNombre||'Fin')+'"])');
  return [{object:'block',type:'code',code:{language:'mermaid',rich_text:rich(lines.join('\n'))}},
    ...pasos.map((s,i)=>p([String(i+1)+'. '+s.que,s.quienNombre,s.conNombre,s.tarda,s.decide?'Si no se cumple «'+(s.decision||'por confirmar')+'» → '+(s.siNo||'por confirmar'):null].filter(Boolean).join(' · ')))];
}
function tabla(cols){
  return {object:'block',type:'table',table:{table_width:cols.length,has_column_header:true,has_row_header:false,
    children:[cols,cols.map(()=> '…')].map(row=>({object:'block',type:'table_row',table_row:{cells:row.map(rich)}}))}};
}
export function informe(a){
  const areas=Object.entries(preguntas).map(([key,grupos])=>{
    const area=a.areas[key],datos={...area.core};
    if(key==='administracion')Object.assign(datos,{'0-0':a.r.E1,'0-1':'Administración','0-2':a.persona.puesto||datos['0-2']});
    const body=[p('Responsable del área · '+(area.responsableNombre||'Por confirmar'))];
    if(area.contestada===false)return {title:names[key],body:[p('Pendiente de entrevista con el área.')],total:0};
    grupos.forEach(([title,...qs],j)=>{
      body.push(h('0'+(j+1)+'　'+title));
      qs.forEach(([label,tipo],i)=>{
        if(key==='administracion'&&((tipo==='auto'&&datos['5-0']!=='Sí, tenemos algunas')||(tipo==='picos'&&datos['4-6']!=='Sí, hay picos')||(j===5&&i===2&&datos['5-0']!=='No, aún no')))return;
        const q=p(label);q.paragraph.rich_text[0].annotations={bold:true};
        body.push(q,p(value(datos[j+'-'+i])||'Pendiente de confirmar'));
      });
    });
    const flujos=area.procesos.filter(x=>x.pasos.some(s=>value(s.que)));
    body.push(h('Mapa de los flujos actuales'));
    if(!flujos.length)body.push(p('Pendiente de detallar los pasos.'));
    for(const proc of flujos){
      body.push(block('heading_3',proc.nombre),p('Entrada · '+(value(proc.necesita)||value(proc.inicio)||'Por confirmar')),...mapa(proc),
        p('Salida · '+(value(proc.fin)||'Por confirmar')+(proc.pasaNombre?' → '+proc.pasaNombre:'')));
      const m=proc.medicion||{};
      if(m.casosMes||m.minutosCaso)body.push(p('Casos al mes · '+(m.casosMes||'—')+'   |   Minutos por caso · '+(m.minutosCaso||'—')));
      if(value(proc.fallos))body.push(p('Dificultades declaradas · '+value(proc.fallos)));
    }
    body.push(p('Validación del mapa · Pendiente de revisión con el equipo.'));
    return {title:names[key],body,total:flujos.length};
  });
  const title='CORE 360 · '+a.r.E1;
  const intro=[p('Diagnóstico de procesos · Banteq'),p('Borrador para revisar juntos. Los recorridos reflejan lo declarado en el cuestionario.'),h('01　Auditorías por área'),
    ...areas.map(x=>p(x.title+' · '+(x.total?x.total+(x.total===1?' flujo documentado':' flujos documentados'):'Pendiente de completar el mapa')))];
  const end=[h('02　Oportunidades de IA y automatización'),p('A completar tras validar los procesos.'),tabla(['Solución','Área','Problema','Impacto','Dificultad','Urgencia','Descripción','Riesgo']),
    h('03　Revisión de ciberseguridad'),tabla(['Riesgo','Oportunidad','Descripción','Medida','Responsable','Revisión','Evidencia']),
    h('04　Hoja de ruta técnica'),tabla(['Acción','Estado','Orden','Oportunidad','Dependencias','Responsable','Fecha','Indicador']),
    h('Resumen para dirección'),p('Primera decisión, objetivo medible y fecha de revisión pendientes de acordar.')];
  return {title,areas,intro,end};
}
