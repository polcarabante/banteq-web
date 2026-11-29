import {groups,steps,sections,features,styles} from './schema.mjs';
import {gallery} from './gallery.mjs';
import {describe,animations} from './brief.mjs';
const $=s=>document.querySelector(s), panel=$('#panel'), form=$('#brief'), storage='banteq.web.brief.v1';
let a={},step=0,busy=false;
try{const draft=JSON.parse(sessionStorage.getItem(storage));if(draft&&typeof draft==='object')a=draft;}catch{}
a.ref ||=crypto.randomUUID();
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const checked=v=>v?' checked':'';
function save(){try{sessionStorage.setItem(storage,JSON.stringify(a));}catch{}}
function field([key,label,type,required]){
 const attrs=' name="'+esc(key)+'" '+(required?'required':'')+' maxlength="'+(type==='area'?1800:220)+'"';
 return '<label class="field">'+esc(label)+(required?' *':'')+(type==='area'?'<textarea'+attrs+'>'+esc(a[key])+'</textarea>':'<input type="'+type+'"'+attrs+' value="'+esc(a[key])+'">')+'</label>';
}
function choices(name,title,values){
 return '<fieldset><legend>'+title+' *</legend><div class="options">'+values.map(v=>'<label class="choice"><input required type="radio" name="'+name+'" value="'+esc(v)+'"'+checked(a[name]===v)+'> '+esc(v)+'</label>').join('')+'</div></fieldset>';
}
function detailList(items,prefix,detail){
 return Object.entries(items).map(([name,hint])=>'<div><label class="choice" style="display:inline-block;margin:.25rem 0"><input type="checkbox" name="'+prefix+esc(name)+'"'+checked(a[prefix+name])+'> '+esc(name)+'</label>'+(a[prefix+name]?field([detail+name,hint,'area']):'')+'</div>').join('');
}
function design(){
 const cards=gallery.map(g=>'<article class="card"><img loading="lazy" src="'+esc(g.image)+'" alt="Vista previa de '+esc(g.name)+'"><label><input type="radio" name="template" required value="'+esc(g.id)+'"'+checked(a.template===g.id)+'> '+esc(g.name)+'</label><small>'+esc(g.description)+'</small><a href="'+esc(g.url)+'" target="_blank" rel="noopener noreferrer">Ver plantilla en Lovable</a></article>').join('');
 let motion='';
 if(a.style===styles[1]){
   motion=choices('motion','¿Qué tipo de animación te gustaría?',animations);
   if(a.motion&&a.motion!=='Sin animación'){
     motion+=(animations.indexOf(a.motion)<3?'<div class="motion '+(['','zoom','slide'][animations.indexOf(a.motion)])+'"><b>Banteq.</b></div><button type="button" id="play">Ver ejemplo de movimiento</button>':'')+field(['motionNotes','¿Qué elemento se anima, en qué sección y cuándo? Por ejemplo, al entrar, al pulsar o al hacer scroll. Añade referencias.','area']);
   }
 }
 return choices('style','¿Qué personalidad quieres para la web?',styles)+motion+'<h3>Elige una plantilla de partida *</h3><p>El sector es orientativo. Fíjate en las imágenes, los colores y la forma de organizar el contenido.</p><div class="gallery">'+cards+'</div><p><label class="choice"><input required type="radio" name="template" value="delegar"'+checked(a.template==='delegar')+'> Prefiero que Banteq elija la plantilla</label></p>';
}
function render(focus=false){
 $('#steps').innerHTML=steps.map((s,i)=>'<span '+(i===step?'aria-current="step"':'')+'>'+(i+1)+'. '+s+'</span>').join('');
 let html='<h2 id="title" tabindex="-1">'+steps[step]+'</h2><p>Los campos con * son obligatorios.</p>';
 if(step===1)html+=design();
 if(step===2)html+='<h3>¿Qué secciones quieres incluir? *</h3><p>Selecciona al menos una. Si falta material, indica quién lo preparará.</p>'+detailList(sections,'sec:','detalle:');
 if(step===3)html+='<h3>¿Qué tiene que poder hacer el visitante?</h3><p>Selecciona las funciones que necesites.</p>'+detailList(features,'fun:','flujo:');
 html+=groups[step].map(field).join('');
 if(step===4)html+='<p>Comparte enlaces de lectura. Guarda las contraseñas y claves de acceso para la puesta en marcha.</p><details><summary>Revisar mis respuestas</summary><pre class="summary"></pre></details><p><label><input required name="consent" type="checkbox"'+checked(a.consent)+'> He leído la <a href="/privacidad" target="_blank" rel="noopener">política de privacidad</a> y acepto que Banteq gestione mi solicitud. *</label></p>';
 panel.innerHTML=html;$('#prev').hidden=step===0;$('#next').textContent=step===4?'Enviar cuestionario':'Continuar';$('#status').textContent='';
 if(focus)$('#title').focus();
}
form.addEventListener('input',e=>{const el=e.target;if(!el.name)return;a[el.name]=el.type==='checkbox'?el.checked:el.value;save();if($('.summary'))$('.summary').textContent=describe(a);});
form.addEventListener('change',e=>{const n=e.target.name;if(n==='style'||n==='motion'||n?.startsWith('sec:')||n?.startsWith('fun:')){const value=e.target.value;render();Array.from(form.elements).find(x=>x.name===n&&x.value===value)?.focus();}});
form.addEventListener('click',e=>{if(e.target.id==='play'){const el=$('.motion');el.classList.remove('play');void el.offsetWidth;el.classList.add('play');}});
panel.addEventListener('toggle',()=>{if($('.summary'))$('.summary').textContent=describe(a);},true);
$('#prev').onclick=()=>{if(!busy&&step>0){step--;render(true);}};
form.onsubmit=async e=>{
 e.preventDefault();if(busy)return;
 if(step===2&&!Object.keys(sections).some(k=>a['sec:'+k])){$('#status').textContent='Selecciona al menos una sección.';return;}
 if(step<4){step++;render(true);return;}
 busy=true;$('#next').disabled=true;$('#prev').disabled=true;$('#status').textContent='Enviando tu cuestionario…';
 try{
 const res=await fetch('/api/cuestionario-web',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(a)});if(!res.ok)throw Error(res.status);
 try{sessionStorage.removeItem(storage);}catch{}
 form.innerHTML='<h2 tabindex="-1">Hemos recibido tu cuestionario.</h2><p>Revisaremos tus respuestas y te contactaremos en <strong>'+esc(a.email)+'</strong> para confirmar el alcance y el plazo.</p><a href="/desarrollo-web">Volver a desarrollo web</a>';form.querySelector('h2').focus();
 }catch(err){$('#status').textContent=err.message==='429'?'Has enviado varias solicitudes. Espera unos minutos y vuelve a intentarlo.':'No hemos podido guardar tu solicitud. Tus respuestas siguen aquí. Vuelve a intentarlo.';$('#next').disabled=false;$('#prev').disabled=false;}finally{busy=false;}
};
render();
