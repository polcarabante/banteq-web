import {createHash,createHmac} from 'node:crypto';
import {notionClient} from '../lib/notion-diagnostico.mjs';
import {groups,features,sections,styles,brandColors,isColor,materialType,maxFileBytes,maxFiles} from '../public/banteq/brief/schema.mjs';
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
function signature(a,r){
  return createHmac('sha256',process.env.NOTION_DIAGNOSTIC_TOKEN).update(JSON.stringify([a.ref,a.email,r.id,r.name,r.exp])).digest('hex');
}
export async function receiveMaterial(a,name,data,call){
  if(typeof name!=='string'||name.length>200||/[\x00-\x1f/\\]/.test(name)||!materialType(name)||typeof data!=='string'||data.length>4*Math.ceil(maxFileBytes/3))return null;
  const bytes=Buffer.from(data,'base64');
  if(!bytes.length||bytes.toString('base64')!==data)return null;
  const type=materialType(name);
  const u=await call('/file_uploads',{mode:'single_part',filename:name,content_type:type});
  const body=new FormData();
  body.append('file',new Blob([bytes],{type}),name);
  await call('/file_uploads/'+u.id+'/send',body,'POST',true);
  const receipt={id:u.id,name,exp:Date.now()+45*60000};
  return {...receipt,signature:signature(a,receipt)};
}
export async function persist(a,call,attachments=[]){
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
  for(const file of attachments)compact.push({object:'block',type:'file',file:{type:'file_upload',file_upload:{id:file.id},caption:rich(file.name)}});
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
  const uploading=req.query?.material==='1';
  let payload;try{const raw=typeof req.body==='string'?req.body:JSON.stringify(req.body);if(Buffer.byteLength(raw)>(uploading?4400000:160000))return reply(res,413,{ok:false});payload=JSON.parse(raw);}catch{return reply(res,400,{ok:false});}
  if(!payload||typeof payload!=='object')return reply(res,400,{ok:false});
  const {attachments=[],...answers}=payload;
  const a=uploading?payload.answers:answers;
  if(!valid(a))return reply(res,422,{ok:false});
  const ip=String(req.headers['x-forwarded-for']||req.socket?.remoteAddress||'').split(',')[0];
  const bucket=(uploading?'files:':'forms:')+ip;
  const recent=(attempts.get(bucket)||[]).filter(t=>t>Date.now()-900000);
  if(recent.length>=(uploading?40:8))return reply(res,429,{ok:false});
  if(attempts.size>5000)attempts.clear();
  attempts.set(bucket,[...recent,Date.now()]);
  const key=a.ref+'|'+a.email.toLowerCase();
  try{
    if(uploading){
      const receipt=await receiveMaterial(a,payload.name,payload.data,call);
      return receipt?reply(res,200,{receipt}):reply(res,422,{ok:false});
    }
    if(!Array.isArray(attachments)||attachments.length>maxFiles||attachments.some(r=>!r||typeof r.name!=='string'||!Number.isFinite(r.exp)||r.exp<=Date.now()||signature(a,r)!==r.signature))return reply(res,422,{ok:false});
    if(!pending.has(key))pending.set(key,persist(a,call,attachments).finally(()=>pending.delete(key)));
    await pending.get(key);
    return reply(res,200,{ok:true});
  }catch{return reply(res,503,{ok:false});}
}
