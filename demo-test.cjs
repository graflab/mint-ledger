const fs=require('node:fs'),vm=require('node:vm'),ok=require('node:assert/strict');
class Tag{
 constructor(){this.style={};this.children=[]}
 appendChild(x){this.children.push(x)}
 append(x){this.children.push(x)}
 replaceChildren(){this.children=[]}
 setAttribute(k,v){this[k]=String(v)}
}
const html=fs.readFileSync('index.html','utf8');
const nodes=Object.fromEntries(Array.from(html.matchAll(/ id="(\w+)"/g),x=>[x[1],new Tag()]));
const document={createElement:()=>new Tag(),getElementById:id=>nodes[id]};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,atob,TextDecoder});
async function load(text){await nodes.input.onchange({target:{files:[{size:text.length,text:async()=>text}]}})}
(async()=>{
 ok.equal(nodes.rows.children.length,5);nodes.many.onclick();ok.equal(nodes.rows.children.length,1);
 const o=require('./example.json');o.data=o.data.slice(0,2);await load(JSON.stringify(o));
 ok.equal(nodes.rows.children.length,1);ok.match(nodes.source.textContent,/synthetic/);
 ok.equal(nodes.summary.children.length,4);await load('bad');ok.match(nodes.note.textContent,/retained/);
 nodes.reset.onclick();ok.equal(nodes.rows.children.length,5);
 console.log('7 standalone interface checks passed on DOM double');
})().catch(e=>{console.error(e);process.exitCode=1});
