import {sesion,solicitar,verificar,normalizar} from '../lib/core-acceso.mjs';
import {formulario} from '../lib/core-form.mjs';
import { validateSubmission } from '../lib/diagnostico.mjs';
import { notionClient, coreSource, configReady, saveDiagnostic } from '../lib/notion-diagnostico.mjs';
let lastCheck=0;
async function disponible(){
  if(Date.now()-lastCheck<30000)return true;
  try{
    const db=await notionClient()('/data_sources/'+coreSource(process.env),undefined,'GET');
    if(db.in_trash||db.archived||!db.properties?.['Referencia diagnóstico']||!db.properties?.['Adjuntar archivo'])return false;
    lastCheck=Date.now();return true;
  }catch{return false;}
}
export const config={maxDuration:120};
const inFlight=new Map();const hits=new Map();
const reply=(res,status,data)=>{res.statusCode=status;res.setHeader('Content-Type','application/json; charset=utf-8');res.setHeader('Cache-Control','no-store');res.end(JSON.stringify(data));};
export default async function handler(req,res) {
  res.setHeader('Cache-Control','private, no-store');
  res.setHeader('X-Robots-Tag','noindex, nofollow');
  res.setHeader('X-Frame-Options','DENY');
  res.setHeader('Referrer-Policy','no-referrer');
  const ready=configReady(process.env)&&Boolean(process.env.BREVO_API_KEY&&process.env.BREVO_SENDER_EMAIL);
  if(req.method==='GET'){
    if(new URL(req.url||'/', 'https://banteq.com').searchParams.get('form')!=='1')return reply(res,200,{ready:ready&&await disponible()});
    try{
      const session=ready&&await sesion(req);
      if(!session){res.statusCode=303;res.setHeader('Location','/diagnostico');return res.end();}
      const html=formulario(session);
      res.setHeader('Content-Type','text/html; charset=utf-8');
      return res.end(html);
    }catch{return reply(res,503,{error:'No se pudo abrir la entrevista. Vuelve a /diagnostico.'});}
  }
  if(req.method!=='POST'){res.setHeader('Allow','GET, POST');return reply(res,405,{error:'Método no permitido.'});}
  const origin=req.headers.origin;
  const host=String(req.headers.host||'');
  let originHost;try{originHost=new URL(origin).host;}catch{}
  if(!originHost||originHost!==host) return reply(res,403,{error:'Envía el cuestionario desde esta web.'});
  if(req.body?.action==='salir'){
    res.setHeader('Set-Cookie','__Host-core360=; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=0');
    return reply(res,200,{ok:true});
  }
  const ip=String(req.headers['x-forwarded-for']||req.socket?.remoteAddress||'unknown').split(',')[0];
  const recent=(hits.get(ip)||[]).filter(t=>Date.now()-t<15*60000);
  if(recent.length>=6) return reply(res,429,{error:'Espera unos minutos antes de volver a intentarlo.'});
  recent.push(Date.now());hits.set(ip,recent);if(hits.size>5000)hits.clear();
  try {
    const raw=typeof req.body==='string'?req.body:Buffer.isBuffer(req.body)?req.body.toString('utf8'):JSON.stringify(req.body||{});
    if(Buffer.byteLength(raw)>350000) return reply(res,413,{error:'El cuestionario es demasiado grande. Reduce los comentarios o contacta con Banteq.'});
    const body=JSON.parse(raw);
    if(!ready)return reply(res,503,{error:'Acceso temporalmente no disponible. Contacta con Banteq.'});
    const email=normalizar(body.email);
    if(body.action==='solicitar'){
      if(!await disponible())return reply(res,503,{error:'La recepción de diagnósticos todavía no está disponible. Contacta con Banteq.'});
      await solicitar(email,res);
      return reply(res,200,{ok:true});
    }
    if(body.action==='verificar'){
      if(!await verificar(req,res,email,body.code))return reply(res,403,{error:'Código incorrecto, caducado o sin permiso.'});
      return reply(res,200,{ok:true});
    }

    const session=await sesion(req);
    if(!session||session.email!==normalizar(body.answers?.r?.contactEmail))return reply(res,403,{error:'Revisa el permiso y vuelve a entrar con tu correo autorizado en /diagnostico.'});
    const a=validateSubmission(body);

    const key=session.key+'-'+body.id;
    let work=inFlight.get(key);
    if(!work){work=saveDiagnostic(a,body);inFlight.set(key,work);work.finally(()=>inFlight.delete(key)).catch(()=>{});}
    const saved=await work;
    return reply(res,200,{ok:true,reference:saved.reference,deadline:saved.deadline});
  }catch(error){
    // No registrar respuestas, contactos, tokens ni errores completos del proveedor.
    console.error('Diagnostic submission failure',{status:error.status||500,serviceStatus:error.serviceStatus||null});
    return reply(res,error.status||502,{error:error.status?error.message:'No se ha podido confirmar el envío completo. Tus respuestas están guardadas; vuelve a intentarlo.'});
  }
}
