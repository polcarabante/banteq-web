import test from 'node:test';
import assert from 'node:assert/strict';
import {permiso,solicitar,verificar,sesion,firma} from '../lib/core-acceso.mjs';
import {informe} from '../lib/core-informe.mjs';
import {formulario} from '../lib/core-form.mjs';
import {fixture} from './fixture.mjs';
import handler from '../api/diagnosticos.js';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const owner='40bd872b-594c-8158-aef2-0002b17923c9';
const email='cliente@example.invalid';
process.env.NOTION_DIAGNOSTIC_TOKEN='mock';
process.env.NOTION_PROJECTS_DATA_SOURCE_ID='mock';
process.env.BREVO_API_KEY='mock';
process.env.BREVO_SENDER_EMAIL='banteq@example.invalid';
function response(){return {headers:{},setHeader(k,v){this.headers[k]=v},end(v){this.body=v}}}
test('correo, aprobación personal, navegador, vencimiento y revocación',async()=>{
 const b={id:'123',last_edited_by:{id:owner},last_edited_time:'now',type:'to_do',to_do:{checked:true,rich_text:[{plain_text:email}]}};
 const call=async()=>({results:[b]});
 assert.equal(await permiso('otro@example.invalid',call),null);
 b.last_edited_by.id='otra';assert.equal(await permiso(email,call),null);b.last_edited_by.id=owner;
 const res=response();let code;
 await solicitar(email,res,call,async (url,opts)=>{code=JSON.parse(opts.body).textContent.split('\n')[2];return {ok:true}});
 const req={headers:{cookie:res.headers['Set-Cookie'].split(';')[0]}};
 assert.equal(await verificar({headers:{}},res,email,code,call),false);
 assert.equal(await verificar(req,res,email,code+'x',call),false);
 assert.equal(await verificar(req,res,email,code,call),true);
 req.headers.cookie=res.headers['Set-Cookie'][1].split(';')[0];
 assert.equal((await sesion(req,call)).email,email);
 b.to_do.checked=false;assert.equal(await sesion(req,call),null);
 b.to_do.checked=true;b.last_edited_time='later';assert.equal(await sesion(req,call),null);
 req.headers.cookie='__Host-core360='+firma(email,'123:later',-10);
 assert.equal(await sesion(req,call),null);
});
test('la página pública y los accesos directos sin sesión no exponen el cuestionario',async()=>{
 assert.doesNotMatch(readFileSync('public/diagnostico.html','utf8'),/S\.areas|Organigrama|nuevoProceso/);
 const get=response();await handler({method:'GET',url:'/api/diagnosticos?form=1',headers:{}},get);assert.equal(get.statusCode,303);
 const post=response();await handler({method:'POST',headers:{host:'banteq.com',origin:'https://banteq.com'},body:fixture()},post);assert.equal(post.statusCode,403);
 const html=formulario({email,key:'test'});assert.match(html,/Organigrama/);
 new vm.Script(html.split('<script>')[1].split('</script>')[0]);
});
test('el borrador recoge las respuestas y rutas sin arrastrar información interna',()=>{
 const a=fixture().answers;a.areas.administracion.core={'4-1':'72','5-0':'No, aún no','5-2':['Falta de tiempo']};
 a.areas.ventas.procesos[0].pasos[0].decide=true;
 const doc=informe(a),data=JSON.stringify(doc);
 assert.equal(doc.areas.length,4);assert.match(data,/Falta de tiempo/);assert.match(data,/flowchart TD/);assert.match(data,/-->.No/);assert.doesNotMatch(data,/example.invalid|Honorarios propuestos|100.000 a 500.000/);
});
