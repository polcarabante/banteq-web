const endpoint='https://eu.api.ovh.com/1.0/order/cart';
let cart,expires=0;
async function cartId(){
  if(!cart||Date.now()>=expires){
    expires=Date.now()+15*60000;
    cart=fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ovhSubsidiary:'ES'}),signal:AbortSignal.timeout(5000)})
      .then(async r=>{if(!r.ok)throw Error('OVH cart '+r.status);const {cartId}=await r.json();if(!cartId)throw Error();return cartId;})
      .catch(err=>{console.warn('domain cart',err.message);cart=null;throw err;});
  }
  return cart;
}
export default async function handler(req,res){
  if(req.method!=='GET')return res.status(405).json({});
  const raw=String(req.query.name||'').trim().toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/\s+/g,'-');
  if(!/^[a-z0-9](?:[a-z0-9-]{0,60}[a-z0-9])?(?:\.[a-z]{2,16})?$/.test(raw))return res.status(400).json({});
  const [label,tld='com']=raw.split('.');
  const names=[...new Set([label+'.'+tld,label+'.es',label+'.com',label+'.net',label+'.cat',label+'web.'+tld])];
  try{
    const id=await cartId().catch(()=>null);
    const results=await Promise.all(names.map(async name=>{
      try{
        if(!id)throw Error();
        const r=await fetch(endpoint+'/'+id+'/domain?domain='+encodeURIComponent(name),{signal:AbortSignal.timeout(7500)});
        if(!r.ok)throw Error('OVH lookup '+r.status);
        const offers=await r.json();
        const available=offers.some(o=>o.action==='create'&&o.orderable===true);
        return {name,status:available?'available':offers.length?'unavailable':'unknown'};
      }catch(err){
        console.warn('domain lookup',err.message);
        try{
          const suffix=name.split('.').pop();
          const rdap={com:'https://rdap.verisign.com/com/v1/domain/',net:'https://rdap.verisign.com/net/v1/domain/',cat:'https://rdap.nic.cat/domain/'};
          const r=await fetch((rdap[suffix]||'https://rdap.org/domain/')+name,{headers:{Accept:'application/rdap+json'},signal:AbortSignal.timeout(5500)});
          const data=await r.json();
          if(r.ok&&data.objectClassName==='domain')return {name,status:'unavailable'};
          if(r.status===404&&data.errorCode===404)return {name,status:'unregistered'};
        }catch(err){console.warn('domain registry',err.message);}
        return {name,status:'unknown'};
      }
    }));
    if(results.every(o=>o.status==='unknown'))return res.status(503).json({});
    res.setHeader('Cache-Control','public, s-maxage=60');
    return res.status(200).json({results});
  }catch{return res.status(503).json({});}
}
