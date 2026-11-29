import {createHash} from 'node:crypto';
import {notionClient} from '../lib/notion-diagnostico.mjs';
import {groups,features,sections,styles,brandColors,isColor} from '../public/banteq/brief/schema.mjs';
import {templatesFor} from '../public/banteq/brief/gallery.mjs';
import {animations,describe} from '../public/banteq/brief/brief.mjs';

const source='427bb7ce-1909-81ab-89ae-000b0a393564';
const pending=new Map(), attempts=new Map();
const rich=content=>[{type:'text',text:{content}}];
const reply=(res,status,data)=>res.status(status).json(data);
export function valid(a){
  if(!a||Array.isArray(a)||typeof a!=='object'||!a.consent||a.consent!==true)return false;
  if(Object.values(a).some(v=>typeof v!=='boolean'&&(typeof v!=='string'||v.length>1800)))return false;
  if(!/^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(a.ref)||!/^\S+@[^\s@]+\.[^\s@]+$/.test(a.email)||String(a.email).length>220)return false;
  for(const [key,,type,required] of groups.flat()){
    if(required&&(typeof a[key]!=='string'||!a[key].trim()))return false;
    if(a[key]!==undefined&&(typeof a[key]!=='string'||a[key].length>(type==='area'?1800:220)))return false;
  }
  if(Object.keys(brandColors).some(key=>a[key]!==undefined&&!isColor(a[key])))return false;
  return styles.includes(a.style)&&(a.style!==styles[1]||(animations.includes(a.motion)&&(a.motion==='Sin animación'||(typeof a.motionNotes==='string'&&a.motionNotes.trim().length>0))))&&
    (a.template==='delegar'||templatesFor(a.style).some(g=>g.id===a.template))&&Object.keys(sections).some(k=>a['sec:'+k]===true)&&
    [...Object.keys(sections).map(k=>'sec:'+k),...Object.keys(features).map(k=>'fun:'+k)].every(k=>a[k]===undefined||typeof a[k]==='boolean');
}
export async function persist(a,call){
  const ref=createHash('sha256').update(a.ref+'|'+a.email.toLowerCase()).digest('hex');
  const found=await call('/data_sources/'+source+'/query',{filter:{property:'Referencia',rich_text:{equals:ref}},page_size:1});
  if(found.results.length)return;
  const chars=Array.from(describe(a)),compact=[];
  for(let start=0;start<chars.length;start+=9500){
    const runs=[];
    for(let i=start;i<Math.min(start+9500,chars.length);i+=950)
      runs.push(...rich(chars.slice(i,i+950).join('')));
    compact.push({object:'block',type:'paragraph',paragraph:{rich_text:runs}});
  }
  await call('/pages',{parent:{type:'data_source_id',data_source_id:source},properties:{Empresa:{title:rich(a.empresa.trim())},Contacto:{email:a.email.trim()},Referencia:{rich_text:rich(ref)},Estado:{select:{name:'Nueva'}}},children:compact});
}
export default async function handler(req,res){
  res.setHeader('Cache-Control','no-store');
  const call=notionClient();
  if(req.method==='GET'){
    try{await call('/data_sources/'+source,undefined,'GET');return reply(res,200,{ready:true});}catch{return reply(res,503,{ready:false});}
  }
  if(req.method!=='POST'){res.setHeader('Allow','GET, POST');return reply(res,405,{ok:false});}
  let host;try{host=new URL(req.headers.origin).host;}catch{}
  if(!host||host!==req.headers.host)return reply(res,403,{ok:false});
  let a;try{const raw=typeof req.body==='string'?req.body:JSON.stringify(req.body);if(Buffer.byteLength(raw)>160000)return reply(res,413,{ok:false});a=JSON.parse(raw);}catch{return reply(res,400,{ok:false});}
  if(!valid(a))return reply(res,422,{ok:false});
  const ip=String(req.headers['x-forwarded-for']||req.socket?.remoteAddress||'').split(',')[0];
  const recent=(attempts.get(ip)||[]).filter(t=>t>Date.now()-900000);
  if(recent.length>=8)return reply(res,429,{ok:false});
  if(attempts.size>5000)attempts.clear();
  attempts.set(ip,[...recent,Date.now()]);
  const key=a.ref+'|'+a.email.toLowerCase();
  try{
    if(!pending.has(key))pending.set(key,persist(a,call).finally(()=>pending.delete(key)));
    await pending.get(key);
    return reply(res,200,{ok:true});
  }catch{return reply(res,503,{ok:false});}
}
