import {groups,steps,sections,features,styles,brandColors,isColor} from './schema.mjs';
import {templatesFor} from './gallery.mjs';
import {describe,animations,scenes} from './brief.mjs';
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
const swatches = [
 ['Negro','#171717'],['Blanco','#FFFFFF'],['Marfil','#F5EFDF'],['Gris','#64748B'],
 ['Azul marino','#162C51'],['Azul','#2563EB'],['Turquesa','#0D9488'],['Verde','#24734D'],
 ['Lila','#A78BFA'],['Violeta','#713BB8'],['Rosa','#DB5287'],['Rojo','#C63838'],
 ['Coral','#F47B68'],['Naranja','#F38A30'],['Dorado','#C79B40'],['Marrón','#795548']
];
function colorPalettes(){
 return '<h3>Colores de tu web</h3><p>Escoge una muestra o ajusta un color a medida. Usaremos la tipografía de la plantilla.</p><div class="brand-palettes">'+Object.entries(brandColors).map(([key,label])=>{
   const color=isColor(a[key])?a[key].toUpperCase():'';
   const options=swatches.map(([name,hex])=>'<button type="button" class="swatch" data-key="'+key+'" data-hex="'+hex+'" style="--swatch:'+hex+'" title="'+name+'" aria-label="'+label+' · '+name+'" aria-pressed="'+(color===hex)+'"></button>').join('');
   return '<fieldset class="palette"><legend>'+label+'</legend><div class="swatches">'+options+'</div><label class="custom-color">Personalizar <input type="color" name="'+key+'" value="'+(color||'#808080')+'"></label><output aria-live="polite">'+(color||'Color de la plantilla')+'</output><button type="button" class="reset-color" data-key="'+key+'" data-hex="">Usar color de la plantilla</button></fieldset>';
 }).join('')+'</div>';
}
function showColor(box,hex){
 box.querySelector('output').textContent=hex||'Color de la plantilla';
 box.querySelectorAll('.swatch').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.hex===hex)));
}
form.addEventListener('click',event=>{
 const button=event.target.closest('button[data-hex]');
 if(!button)return;
 const {key,hex}=button.dataset;
 if(hex)a[key]=hex;else delete a[key];
 button.closest('fieldset').querySelector('input[type=color]').value=hex||'#808080';
 showColor(button.closest('fieldset'),hex);
 save();
});
function choices(name,title,values){
 return '<fieldset><legend>'+title+' *</legend><div class="options">'+values.map(v=>'<label class="choice"><input required type="radio" name="'+name+'" value="'+esc(v)+'"'+checked(a[name]===v)+'> '+esc(v)+'</label>').join('')+'</div></fieldset>';
}
function detailList(items,prefix,detail){
 return Object.entries(items).map(([name,hint])=>'<div><label class="choice" style="display:inline-block;margin:.25rem 0"><input type="checkbox" name="'+prefix+esc(name)+'"'+checked(a[prefix+name])+'> '+esc(name)+'</label>'+(a[prefix+name]?field([detail+name,hint,'area']):'')+'</div>').join('');
}
function design(){
 const personality=choices('style','¿Qué personalidad quieres para la web?',styles);
 if(!a.style)return personality;
 const link=(url,label)=>'<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">'+esc(label)+'</a>';
 const cards=templatesFor(a.style).map(g=>'<article class="card"><img loading="lazy" src="'+esc(g.image)+'" alt="Vista previa de '+esc(g.name)+'"><label><input type="radio" name="template" required value="'+esc(g.id)+'"'+checked(a.template===g.id)+'> '+esc(g.name)+'</label><small>'+esc(g.description)+'</small>'+link(g.url,'Ver plantilla en '+(g.provider||'Lovable'))+(g.demo?link(g.demo,'Probar la demo'):'')+'</article>').join('');
 let motion='';
 if(a.style===styles[1]){
   const examples=scenes.map(s=>{
     const media=s.video?'<video controls playsinline muted preload="metadata" aria-label="'+esc(s.example)+'" src="'+s.video+'#t=0.1"></video>':'<img loading="lazy" alt="'+esc(s.example)+'" src="'+esc(s.image)+'">';
     return '<article class="card">'+media+'<label><input required type="radio" name="motion" value="'+esc(s.name)+'"'+checked(a.motion===s.name)+'> '+esc(s.name)+'</label><small>'+esc(s.description)+'</small>'+link(s.url,'Explorar · '+s.example)+'</article>';
   }).join('');
   motion='<fieldset><legend>¿Qué experiencia te gustaría crear? *</legend><p>Explora los ejemplos y elige la idea que mejor encaje con tu negocio.</p><div class="gallery">'+examples+'</div><div class="options scene-options">'+animations.slice(scenes.length).map(v=>'<label class="choice"><input required type="radio" name="motion" value="'+v+'"'+checked(a.motion===v)+'> '+v+'</label>').join('')+'</div></fieldset>';
   if(a.motion&&a.motion!=='Sin animación')motion+=field(['motionNotes','Cuéntanos tu escena. ¿Qué ve el visitante al empezar, qué puede hacer y qué descubre al final? Puedes pegar un enlace a otra animación.','area',true]);
 }
 const heading=a.style===styles[0]?'Plantillas sencillas y discretas':a.style===styles[1]?'Plantillas expresivas e interactivas':'Explora los dos estilos';
 return personality+'<h3>'+heading+' *</h3><p>Elige un diseño de partida. Puedes adaptar una plantilla de otro sector.</p><div class="gallery">'+cards+'</div><p><label class="choice"><input required type="radio" name="template" value="delegar"'+checked(a.template==='delegar')+'> Prefiero que Banteq elija la plantilla</label></p>'+motion;
}
function render(focus=false){
 $('#steps').innerHTML=steps.map((s,i)=>'<span '+(i===step?'aria-current="step"':'')+'>'+(i+1)+'. '+s+'</span>').join('');
 let html='<h2 id="title" tabindex="-1">'+steps[step]+'</h2><p>Los campos con * son obligatorios.</p>';
 if(step===1)html+=design()+colorPalettes();
 if(step===2)html+='<h3>¿Qué secciones quieres incluir? *</h3><p>Selecciona al menos una. Si falta material, indica quién lo preparará.</p>'+detailList(sections,'sec:','detalle:');
 if(step===3)html+='<h3>¿Qué tiene que poder hacer el visitante?</h3><p>Selecciona las funciones que necesites.</p>'+detailList(features,'fun:','flujo:');
 html+=groups[step].map(field).join('');
 if(step===4)html+='<p>Comparte enlaces de lectura. Guarda las contraseñas y claves de acceso para la puesta en marcha.</p><details><summary>Revisar mis respuestas</summary><pre class="summary"></pre></details><p><label><input required name="consent" type="checkbox"'+checked(a.consent)+'> He leído la <a href="/privacidad" target="_blank" rel="noopener">política de privacidad</a> y acepto que Banteq gestione mi solicitud. *</label></p>';
 panel.innerHTML=html;$('#prev').hidden=step===0;$('#next').textContent=step===4?'Enviar cuestionario':'Continuar';$('#status').textContent='';
 if(focus)$('#title').focus();
}
form.addEventListener('input',e=>{const el=e.target;if(!el.name)return;if(el.type==='color')showColor(el.closest('fieldset'),el.value.toUpperCase());a[el.name]=el.type==='checkbox'?el.checked:el.value;save();if($('.summary'))$('.summary').textContent=describe(a);});
form.addEventListener('change',e=>{const n=e.target.name;if(n==='style'||n==='motion'||n?.startsWith('sec:')||n?.startsWith('fun:')){const value=e.target.value;
 if(n==='style'&&a.template!=='delegar'&&!templatesFor(a.style).some(g=>g.id===a.template))delete a.template;
 if(n==='style'&&a.style!==styles[1]){delete a.motion;delete a.motionNotes;}
 save();render();Array.from(form.elements).find(x=>x.name===n&&x.value===value)?.focus();}});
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
