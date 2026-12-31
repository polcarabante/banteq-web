import {readFileSync} from 'node:fs';
import {preguntas} from './core-preguntas.mjs';
export function formulario(session){
  const html=readFileSync(new URL('../assets-banteq/diagnostico/cuestionario-procesos.src.html',import.meta.url),'utf8');
  const font=readFileSync(new URL('../assets-banteq/diagnostico/geist.woff2',import.meta.url)).toString('base64');
  return html.replace('__GEIST__',font).replace('__CORE_DATA__',()=>JSON.stringify({preguntas,...session}).replaceAll('<','\\u003c'));
}
