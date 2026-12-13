// Minimal offline DOM double for the generated page. No layout engine.
const fs=require('node:fs'),vm=require('node:vm'),ok=require('node:assert/strict');
class Tag {
 constructor(tag){this.tag=tag;this.style={};this.children=[]}
 appendChild(x){this.children.push(x)}
 append(x){this.children.push(x)}
 replaceChildren(){this.children=[]}
 setAttribute(k,v){this[k]=String(v)}
 get text(){return [this.textContent,...this.children.map(x=>x.text||x)].join(' ')}
}
const html=fs.readFileSync('example.html','utf8');
const nodes=Object.fromEntries(Array.from(html.matchAll(/ id="(\w+)"/g),x=>[x[1],new Tag(x[1])]));
const document={createElement:t=>new Tag(t),getElementById:id=>nodes[id]};
const script=html.split('<script>')[1].split('</script>')[0];
const run=s=>vm.runInNewContext(s,{document,atob,TextDecoder});
run(script);
const {rows,story,many,all}=nodes;
ok.equal(rows.children.length,5);ok.match(story.text,/1 of 6/);
many.onclick();ok.equal(rows.children.length,1);ok.equal(many['aria-pressed'],'true');
ok.match(rows.text,/PINE/);ok.match(rows.text,/IllustrationB/);ok.doesNotMatch(rows.text,/DUSK/);
all.onclick();ok.match(rows.text,/DUSK/);ok.equal(all['aria-pressed'],'true');
const data=JSON.parse(atob(script.split("atob('")[1].split("'")[0]));
data.rows=data.rows.filter(r=>r.symbol==='DUSK'); data.rows[0].parts[0].missing=1;
run(script.replace(/atob\('[^']+'\)/,"atob('"+btoa(JSON.stringify(data))+"')"));
ok.match(rows.text,/1 missing/);many.onclick();ok.match(rows.text,/No shared/);
console.log('11 interface checks passed on DOM double')
