import {groups,steps,sections,features,styles,brandColors,isColor,fileTypes,materialType,maxFiles,maxFileBytes,sectionOrder} from './schema.mjs';
import {templatesFor} from './gallery.mjs';
import {animations,scenes} from './brief.mjs';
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
 return Object.entries(items).map(([name,hint])=>{
   let extra='';
   if(a[prefix+name]){
     if(name==='Agenda y reservas')extra+='<label class="choice inline-choice"><input type="checkbox" name="crearAgenda"'+checked(a.crearAgenda)+'> No tengo agenda y quiero que Banteq me cree una</label>';
     extra+=field([detail+name,hint,'area']);
     if(name==='Proyectos y galería'||name==='Sobre nosotros y equipo')extra+='<label class="field">Subir fotos desde el ordenador<input type="file" data-photo="'+esc(name)+'" multiple accept="image/jpeg,image/png,image/webp,image/gif,image/svg+xml"></label>';
   }
   return '<div><label class="choice inline-choice"><input type="checkbox" name="'+prefix+esc(name)+'"'+checked(a[prefix+name])+'> '+esc(name)+'</label>'+extra+'</div>';
 }).join('');
}
function orderEditor(){
 const items=sectionOrder(a);
 if(!items.length)return '';
 return '<h3>Orden de las secciones</h3><p>Arrastra las secciones para decidir el orden o usa las flechas. Solemos dedicar una página propia a las secciones más importantes, como Servicios o Proyectos.</p><ol class="order-list">'+items.map((n,i)=>'<li data-row="'+i+'"><span draggable="true" data-grip="'+i+'" title="Arrastrar sección">⠿ '+(i+1)+'. '+esc(n)+'</span><button type="button" data-move="-1" aria-label="Subir '+esc(n)+'" '+(i===0?'disabled':'')+'>↑</button><button type="button" data-move="1" aria-label="Bajar '+esc(n)+'" '+(i===items.length-1?'disabled':'')+'>↓</button><label><input type="checkbox" name="pagina:'+esc(n)+'"'+checked(a['pagina:'+n])+'> Página propia</label></li>').join('')+'</ol>';
}
function reorder(from,to){
 const items=sectionOrder(a);
 if(!Number.isInteger(from)||to<0||to>=items.length||from<0||from>=items.length||from===to)return;
 items.splice(to,0,items.splice(from,1)[0]);a.orden=items.join('|');save();render();
}
let dragging;
panel.addEventListener('dragstart',event=>{
 const grip=event.target.closest('[data-grip]');
 if(!grip)return;
 const row=grip.closest('[data-row]');
 const bounds=row.getBoundingClientRect();
 dragging=Number(row.dataset.row);
 event.dataTransfer.effectAllowed='move';
 event.dataTransfer.setData('text/plain',String(dragging));
 event.dataTransfer.setDragImage(row,event.clientX-bounds.left,event.clientY-bounds.top);
});
panel.addEventListener('dragover',e=>{if(dragging!==undefined&&e.target.closest('[data-row]'))e.preventDefault();});
panel.addEventListener('drop',e=>{const row=e.target.closest('[data-row]');if(row&&dragging!==undefined){e.preventDefault();reorder(dragging,Number(row.dataset.row));}dragging=undefined;});
panel.addEventListener('dragend',()=>{dragging=undefined;});
panel.addEventListener('click',e=>{const b=e.target.closest('[data-move]');if(b){const i=Number(b.closest('[data-row]').dataset.row);reorder(i,i+Number(b.dataset.move));}});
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
const materials=[];
function materialList(){
 return materials.map((item,i)=>'<li>'+esc(item.file.name)+(item.section?' · '+esc(item.section):'')+' <button type="button" data-remove-file="'+i+'" aria-label="Quitar '+esc(item.file.name)+'">Quitar</button></li>').join('');
}
function uploads(){
 return '<fieldset><legend>Materiales para tu web</legend><p>Opcional y recomendado. Si tienes logotipo, fotos, vídeos o textos, puedes subirlos desde tu ordenador, compartir enlaces o hacer ambas cosas.</p><label class="field">Adjuntar archivos<input id="materials" type="file" multiple accept="'+Object.keys(fileTypes).map(ext=>'.'+ext).join(',')+'"></label><small>Hasta '+maxFiles+' archivos de 3 MB cada uno. Para archivos mayores, puedes pegar un enlace.</small><ul id="material-list">'+materialList()+'</ul></fieldset>';
}
form.addEventListener('change',e=>{
 if(e.target.id!=='materials'&&!e.target.dataset.photo)return;
 const errors=[];
 for(const file of e.target.files){
   if(materials.some(m=>m.file.name===file.name&&m.file.size===file.size&&m.file.lastModified===file.lastModified))continue;
   if(!file.size||file.size>maxFileBytes||!materialType(file.name)||file.name.length>200||materials.length>=maxFiles){errors.push(file.name);continue;}
   materials.push({file,section:e.target.dataset.photo||''});
 }
 e.target.value='';
 $('#material-list').innerHTML=materialList();
 $('#status').textContent=errors.length?'Revisa el formato, tamaño o límite de archivos para añadir: '+errors.join(', '):'';
});
form.addEventListener('click',e=>{
 const button=e.target.closest('[data-remove-file]');if(!button)return;
 materials.splice(Number(button.dataset.removeFile),1);
 $('#material-list').innerHTML=materialList();
});
async function uploadMaterials(){
 const receipts=[];
 for(const [i,item] of materials.entries()){
   if(!item.receipt||item.receipt.exp<Date.now()+60000||item.email!==a.email){
     $('#status').textContent='Subiendo archivo '+(i+1)+' de '+materials.length+'…';
     const data=await new Promise((resolve,reject)=>{
       const reader=new FileReader();reader.onload=()=>resolve(reader.result.split(',')[1]);reader.onerror=reject;reader.readAsDataURL(item.file);
     });
     const r=await fetch('/api/cuestionario-web?material=1',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({answers:a,name:(item.section?item.section+' — ':'')+item.file.name,data})});
     if(!r.ok)throw new Error(String(r.status));
     item.receipt=(await r.json()).receipt;item.email=a.email;
   }
   receipts.push(item.receipt);
 }
 return receipts;
}
let lookupVersion=0;
async function findDomain(){
 const box=$('#domain-results'),input=form.elements.dominio;
 const name=input.value.trim();if(!name){input.focus();return;}
 const version=++lookupVersion;
 box.textContent='Consultando disponibilidad…';
 try{
   const res=await fetch('/api/disponibilidad-web?name='+encodeURIComponent(name));
   if(!res.ok)throw Error(String(res.status));
   const {results}=await res.json();
   if(version!==lookupVersion||!box.isConnected||input.value.trim()!==name)return;
   const first=results[0],available=results.filter(x=>['available','unregistered'].includes(x.status));
   const message={available:'Disponible para registrar',unavailable:'No disponible para registrar',unregistered:'Sin registro encontrado. Pendiente de confirmación al contratar.',unknown:'Disponibilidad sin confirmar'};
   box.innerHTML='<p>'+esc(first.name)+' · '+message[first.status]+'</p><a href="https://www.godaddy.com/es/dominios/buscar-nombre-de-dominio?domainToCheck='+encodeURIComponent(first.name)+'" target="_blank" rel="noopener noreferrer">Comprobar en GoDaddy</a>'+(available.length?'<p>Opciones para tu web:</p>'+available.map(x=>'<button type="button" data-domain="'+esc(x.name)+'">'+esc(x.name)+(x.status==='unregistered'?' · sin registro':' · disponible')+'</button>').join(' '):'<p>Prueba con otro nombre.</p>');
 }catch(err){if(version===lookupVersion&&box.isConnected)box.textContent=err.message==='400'?'Escribe un nombre o un dominio, por ejemplo miempresa.es.':'No hemos podido consultar la disponibilidad. Puedes guardar tu preferencia y volver a buscar.';}
}
panel.addEventListener('click',e=>{
 if(e.target.id==='find-domain')findDomain();
 const b=e.target.closest('[data-domain]');
 if(b){a.dominio=b.dataset.domain;form.elements.dominio.value=a.dominio;save();$('#domain-results').textContent='Dominio elegido: '+a.dominio;}
});
panel.addEventListener('keydown',e=>{if(e.target.name==='dominio'&&e.key==='Enter'){e.preventDefault();findDomain();}});
function navigate(target){
 if(busy||target===step)return;
 if(target<step){step=target;render(true);return;}
 while(step<target){
   if(!form.reportValidity())return;
   if(step===2&&!sectionOrder(a).length){$('#status').textContent='Selecciona al menos una sección.';return;}
   step++;render(true);
 }
}
$('#steps').addEventListener('click',e=>{const b=e.target.closest('[data-step]');if(b)navigate(Number(b.dataset.step));});
function render(focus=false){
 $('#steps').innerHTML=steps.map((s,i)=>'<button type="button" data-step="'+i+'" '+(i===step?'aria-current="step"':'')+'>'+(i+1)+'. '+s+'</button>').join('');
 let html='<h2 id="title" tabindex="-1">'+steps[step]+'</h2><p>Los campos con * son obligatorios.</p>';
 if(step===1)html+=design()+colorPalettes();
 if(step===2)html+='<h3>¿Qué secciones quieres incluir? *</h3><p>Selecciona al menos una. Si falta material, indica quién lo preparará.</p>'+detailList(sections,'sec:','detalle:')+orderEditor();
 if(step===3)html+='<h3>¿Qué tiene que poder hacer el visitante?</h3><p>Selecciona las funciones que necesites.</p>'+detailList(features,'fun:','flujo:');
 html+=groups[step].map(q=>(q[0]==='material'?uploads():'')+field(q)+(q[0]==='dominio'?'<button type="button" id="find-domain">Buscar disponibilidad</button><div id="domain-results" role="status"></div>':'')).join('');
 if(step===4&&materials.length)html+='<p>Archivos que se enviarán: '+materials.map(m=>esc(m.file.name)).join(', ')+'</p>';
 if(step===4)html+='<p><label><input required name="consent" type="checkbox"'+checked(a.consent)+'> He leído la <a href="/privacidad" target="_blank" rel="noopener">política de privacidad</a> y acepto que Banteq gestione mi solicitud. *</label></p>';
 panel.innerHTML=html;$('#prev').hidden=step===0;$('#next').textContent=step===4?'Enviar cuestionario':'Continuar';$('#status').textContent='';
 if(focus)$('#title').focus();
}
form.addEventListener('input',e=>{const el=e.target;if(!el.name)return;if(el.type==='color')showColor(el.closest('fieldset'),el.value.toUpperCase());a[el.name]=el.type==='checkbox'?el.checked:el.value;save();if(el.name==='dominio'){lookupVersion++;$('#domain-results').textContent='';}});
form.addEventListener('change',e=>{const n=e.target.name;if(n==='style'||n==='motion'||n?.startsWith('sec:')||n?.startsWith('fun:')){const value=e.target.value;
 if(n?.startsWith('sec:'))a.orden=sectionOrder(a).join('|');
 if(n==='style'&&a.template!=='delegar'&&!templatesFor(a.style).some(g=>g.id===a.template))delete a.template;
 if(n==='style'&&a.style!==styles[1]){delete a.motion;delete a.motionNotes;}
 save();render();Array.from(form.elements).find(x=>x.name===n&&x.value===value)?.focus();}});
$('#prev').onclick=()=>{if(!busy&&step>0){step--;render(true);}};
form.onsubmit=async e=>{
 e.preventDefault();if(busy)return;
 if(step===2&&!Object.keys(sections).some(k=>a['sec:'+k])){$('#status').textContent='Selecciona al menos una sección.';return;}
 if(step<4){navigate(step+1);return;}
 busy=true;$('#next').disabled=true;$('#prev').disabled=true;$('#status').textContent='Enviando tu cuestionario…';
 try{
 const attachments=await uploadMaterials();
 const res=await fetch('/api/cuestionario-web',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({...a,attachments})});if(!res.ok)throw Error(res.status);
 try{sessionStorage.removeItem(storage);}catch{}
 form.innerHTML='<h2 tabindex="-1">Hemos recibido tu cuestionario.</h2><p>Revisaremos tus respuestas y te contactaremos en <strong>'+esc(a.email)+'</strong> para confirmar el alcance y el plazo.</p><a href="/desarrollo-web">Volver a desarrollo web</a>';form.querySelector('h2').focus();
 }catch(err){$('#status').textContent=err.message==='429'?'Has enviado varias solicitudes. Espera unos minutos y vuelve a intentarlo.':'No hemos podido guardar tu solicitud. Tus respuestas siguen aquí. Vuelve a intentarlo.';$('#next').disabled=false;$('#prev').disabled=false;}finally{busy=false;}
};
render();
