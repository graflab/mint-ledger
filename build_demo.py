"""Build a standalone browser demo with no remote scripts or credentials."""
from pathlib import Path
import json
from pools import render,sample
base=render(sample(),'Illustration · synthetic data')
a=base.index("$('source').textContent")
b=base.index("let num=d.rows")
end=base.index('</script>')
src=base[:b].replace('const d=JSON.parse','const illustration=JSON.parse')
src=src.replace('<h1>', '''<section id="load"><label for="input">Open saved CoinGecko JSON</label><input type="file" accept=".json,application/json" id="input"><button id="reset">Restore example</button><p id="note" role="status">This example is invented. Open a Solana trending pools response to check your own sample. The file stays on your device.</p></section><h1>''').replace('</style>','''#load{padding:14px 0 0}#load label{font-weight:bold;display:inline-block;margin-right:12px}#load input{max-width:100%;margin:8px 5px 8px 0}#note{font-size:14px;color:#456358}#source{overflow-wrap:anywhere}#rows summary{overflow-wrap:anywhere}#rows .bar code{max-width:100%}</style>''')
body=base[b:end]
script=Path('read.js').read_text()
src+=script+'\nfunction draw(d){$("summary").replaceChildren();\n'+body+'\n}\n'+Path('controls.js').read_text()+base[end:]
Path('index.html').write_text(src)
