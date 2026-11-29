export default async function handler(req,res){
  if(req.method!=='GET')return res.status(405).json({});
  const raw=String(req.query.name||'').trim().toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/\s+/g,'-');
  if(!/^[a-z0-9](?:[a-z0-9-]{0,60}[a-z0-9])?(?:\.[a-z]{2,16})?$/.test(raw))return res.status(400).json({});
  const [label,tld='com']=raw.split('.');
  const names=[...new Set([label+'.'+tld,label+'.es',label+'.com',label+'.net',label+'.cat',label+'web.'+tld])];
  try{
    const results=await Promise.all(names.map(async name=>{
      try{
        const response=await fetch('https://public-api.wordpress.com/rest/v1.3/domains/'+name+'/is-available',{signal:AbortSignal.timeout(4500)});
        if(!response.ok)throw Error();
        const info=await response.json();
        if(info.status==='available')return {name,status:'available'};
        if(['registered','not_available','taken'].includes(info.status))return {name,status:'unavailable'};
        throw Error();
      }catch{
        try{
          const suffix=name.split('.').pop();
          const rdap={com:'https://rdap.verisign.com/com/v1/domain/',net:'https://rdap.verisign.com/net/v1/domain/',cat:'https://rdap.nic.cat/domain/'};
          const r=await fetch((rdap[suffix]||'https://rdap.org/domain/')+name,{headers:{Accept:'application/rdap+json'},signal:AbortSignal.timeout(5500)});
          if(r.status===404&&rdap[suffix])return {name,status:'unregistered'};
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
