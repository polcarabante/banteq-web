import {createHmac,randomBytes,timingSafeEqual} from 'node:crypto';
import {notionClient} from './notion-diagnostico.mjs';

const panel='447bb7ce-1909-8186-b974-d1a02cbd0cf1';
const owner='40bd872b-594c-8158-aef2-0002b17923c9';
export const normalizar=v=>typeof v==='string'?v.trim().toLowerCase():'';
export async function permiso(email,call=notionClient()){
  if(!/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email)||email.length>254)return null;
  let cursor='';
  do {
    const data=await call('/blocks/'+panel+'/children?page_size=100'+cursor,undefined,'GET');
    for(const b of data.results){
      if(b.type!=='to_do'||!b.to_do.checked||b.archived||b.in_trash||b.last_edited_by?.id!==owner)continue;
      if(normalizar(b.to_do.rich_text.map(t=>t.plain_text).join(''))===email)return b.id+':'+b.last_edited_time;
    }
    cursor=data.has_more?'&start_cursor='+encodeURIComponent(data.next_cursor):'';
  }while(cursor);
  return null;
}
function mac(label,data){
  return createHmac('sha256',process.env.NOTION_DIAGNOSTIC_TOKEN).update('banteq/core360/'+label+'/'+data).digest('base64url');
}
export function firma(email,grant,seconds=28800){
  const payload=Buffer.from(JSON.stringify([email,grant,Date.now()+seconds*1000])).toString('base64url');
  return payload+'.'+mac('sesion',payload);
}
function igual(a,b){
  const x=Buffer.from(a),y=Buffer.from(b);
  return x.length===y.length&&timingSafeEqual(x,y);
}
export async function sesion(req,call){
  const token=(req.headers.cookie||'').match(/(?:^|;\s*)__Host-core360=([\w.-]+)/)?.[1];
  if(!token)return null;
  const [payload,tag]=token.split('.');
  if(!tag||!igual(mac('sesion',payload),tag))return null;
  const [email,grant,expires]=JSON.parse(Buffer.from(payload,'base64url').toString());
  if(!grant||expires<=Date.now()||await permiso(email,call)!==grant)return null;
  return {email,key:mac('borrador',grant+email)};
}
const recently=new Map();
export async function solicitar(email,res,call,transport=fetch){
  if(recently.get(email)>Date.now()-60000)return;
  const nonce=randomBytes(24).toString('hex');
  res.setHeader('Set-Cookie','__Host-reto='+nonce+'; Max-Age=600; HttpOnly; Secure; SameSite=Strict; Path=/');
  const grant=await permiso(email,call);
  if(!grant)return;
  const expires=Date.now()+600000;
  const code=expires.toString(36)+'-'+mac('codigo',JSON.stringify([nonce,email,grant,expires])).slice(0,18);
  const sent=await transport('https://api.brevo.com/v3/smtp/email',{
    method:'POST',headers:{'api-key':process.env.BREVO_API_KEY,'Content-Type':'application/json'},
    body:JSON.stringify({sender:{name:'Banteq',email:process.env.BREVO_SENDER_EMAIL},to:[{email}],
      subject:'Acceso al diagnóstico CORE 360',textContent:'Tu código de acceso es\n\n'+code+'\n\nPégalo en el navegador desde el que lo has solicitado. Caduca en 10 minutos. Si no has solicitado este acceso, ignora el correo.'}),
    signal:AbortSignal.timeout(10000)
  });
  if(!sent.ok)throw Error('Brevo');
  recently.set(email,Date.now());
}
export async function verificar(req,res,email,code,call){
  const nonce=(req.headers.cookie||'').match(/(?:^|;\s*)__Host-reto=([a-f0-9]{48})/)?.[1];
  if(!nonce||typeof code!=='string')return false;
  const expires=parseInt(code.split('-')[0],36);
  if(!Number.isSafeInteger(expires)||expires<=Date.now()||expires>Date.now()+600000)return false;
  const grant=await permiso(email,call);
  if(!grant||!igual(code,expires.toString(36)+'-'+mac('codigo',JSON.stringify([nonce,email,grant,expires])).slice(0,18)))return false;
  res.setHeader('Set-Cookie',['__Host-reto=; Max-Age=0; Path=/; Secure; HttpOnly; SameSite=Strict',
    '__Host-core360='+firma(email,grant)+'; Max-Age=28800; HttpOnly; Secure; SameSite=Strict; Path=/']);
  return true;
}
