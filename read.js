function analyze(saved){
  if(!Array.isArray(saved?.data)||!Array.isArray(saved?.included))throw Error('Include pool data and base_token metadata.');
  const meta=new Map(), seen=new Set(), group=new Map();
  for(const t of saved.included){
    const symbol=t?.attributes?.symbol;
    if(t?.type!=='token'||typeof symbol!=='string'||!symbol.trim())continue;
    const s=symbol.trim().toUpperCase();
    if(meta.has(t.id)&&meta.get(t.id)!==s)throw Error('Conflicting symbols for one mint. Check the input.');
    meta.set(t.id,s);
  }
  let skipped=0;
  for(const p of saved.data){
    const id=p?.id, base=p?.relationships?.base_token?.data?.id,s=meta.get(base);
    if(typeof id!=='string'||typeof base!=='string'||!/^solana_.+/.test(id)||!/^solana_.+/.test(base)||!s||seen.has(id)){skipped++;continue}
    seen.add(id);
    if(!group.has(s))group.set(s,new Map());
    const m=group.get(s),mint=base.slice(7);
    if(!m.has(mint))m.set(mint,{mint,pools:0,usd:0,missing:0});
    const row=m.get(mint),v=p.attributes?.reserve_in_usd;
    row.pools++;
    if((typeof v==='number'||(typeof v==='string'&&/^\d+(\.\d+)?([eE][+-]?\d+)?$/.test(v.trim())))&&Number.isFinite(Number(v))&&Number(v)>=0)row.usd+=Number(v);
    else row.missing++;
  }
  if(!seen.size)throw Error('No usable Solana pools. Include base_token metadata.');
  const rows=Array.from(group,([symbol,m])=>{
    const parts=Array.from(m.values()).sort((a,b)=>b.usd-a.usd);
    const value=parts.reduce((n,p)=>n+p.usd,0);
    if(!Number.isFinite(value))throw Error('Reserve total is too large.');
    return {symbol,parts,value};
  }).sort((a,b)=>b.parts.length-a.parts.length||b.value-a.value||a.symbol.localeCompare(b.symbol));
  return {rows,pools:seen.size,skipped};
}
if(typeof module!=='undefined')module.exports=analyze;
