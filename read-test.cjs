const analyze=require('./read.js'),assert=require('node:assert/strict'),sample=require('./example.json');
const r=analyze(sample);
assert.equal(r.pools,8);assert.equal(r.rows.length,5);assert.equal(r.rows[0].parts.length,2);assert.equal(r.rows[0].value,50400);
assert.equal(r.rows.find(x=>x.symbol==='DUSK').parts[0].pools,2);
sample.data.push(sample.data[0],null);sample.data[0].attributes.reserve_in_usd=null;
const m=analyze(sample);assert.equal(m.skipped,2);assert.equal(m.rows[0].parts[0].missing,1);
assert.throws(()=>analyze({}));assert.throws(()=>analyze({data:[],included:[]}));
sample.included.push({...sample.included[1],attributes:{symbol:'OTHER'}});assert.throws(()=>analyze(sample));
console.log('10 browser parser checks passed')
