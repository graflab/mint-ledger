"""Aggregate a single CoinGecko Solana response locally. Python 3.10+."""
import json, os, sys, base64, pathlib, datetime, urllib.request
from collections import defaultdict
from decimal import Decimal,InvalidOperation
here=pathlib.Path(__file__).resolve().parent
url="https://pro-api.coingecko.com/api/v3/onchain/networks/solana/trending_pools?include=base_token,quote_token&page=1"
def sample():
    included=[]; data=[]
    def token(sym,tag):
        i="solana_Illustration"+tag
        included.append(dict(type="token",id=i,attributes=dict(symbol=sym,address=i[7:])))
        return i
    quote=token('USD','Quote')
    for n,(sym,tag,res) in enumerate([('PINE','A',[31000,11000]),('PINE','B',[8400]),('DUSK','C',[28100,9000]),('RIDGE','D',[24000]),('ELM','E',[12000]),('FALLS','F',[3500])]):
        t=token(sym,tag)
        for j,v in enumerate(res):
            data.append(dict(type="pool",id='solana_pool%d%d'%(n,j),relationships=dict(base_token=dict(data=dict(id=t)),quote_token=dict(data=dict(id=quote))),attributes=dict(reserve_in_usd=str(v))))
    return dict(data=data,included=included)
def analyze(obj):
    if not isinstance(obj.get('data'),list): raise ValueError("Expected a trending pools response")
    symbols={x['id']:str(x['attributes']['symbol']).strip().upper() for x in obj.get('included',[]) if x.get('type')=='token' and x.get('attributes',{}).get('symbol')}
    groups=defaultdict(lambda:defaultdict(lambda:dict(n=0,res=Decimal(0),missing=0)))
    seen=set(); skipped=0
    for p in obj['data']:
        try:
            pid=p['id']; base=p['relationships']['base_token']['data']['id']
            if not (pid.startswith('solana_') and base.startswith('solana_') and symbols.get(base) and pid not in seen): raise ValueError()
        except (KeyError,TypeError,ValueError,AttributeError):
            skipped+=1;continue
        seen.add(pid)
        a=groups[symbols[base]][base[7:]]
        a['n']+=1
        try:
            v=Decimal(str(p['attributes'].get('reserve_in_usd')))
            if not v.is_finite() or v<0: raise InvalidOperation()
            a['res']+=v
        except (InvalidOperation,KeyError,TypeError,AttributeError):
            a['missing']+=1
    rows=[]
    for s,mm in groups.items():
        parts=[dict(mint=m,pools=a['n'],usd=float(a['res']),missing=a['missing']) for m,a in mm.items()]
        rows.append(dict(symbol=s,parts=sorted(parts,key=lambda x:-x['usd']),value=sum(p['usd'] for p in parts)))
    return dict(rows=sorted(rows,key=lambda x:(-len(x['parts']),-x['value'],x['symbol'])),skipped=skipped,pools=len(seen))
def render(o,source):
    o=analyze(o)
    if not o['rows']: raise ValueError('No usable Solana pools. Include base_token and Solana IDs.')
    o.update(source=source,stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'))
    data=base64.b64encode(json.dumps(o,allow_nan=False).encode()).decode()
    return (here/'page.html').read_text().replace('DATA_HERE',data)
if __name__=='__main__':
    how=sys.argv[1] if len(sys.argv)>1 else '--example'
    if how=='--example': o=sample();source="Illustration · synthetic data"
    elif how in ('--fetch','--demo'):
        demo=how=='--demo'
        var='COINGECKO_DEMO_API_KEY' if demo else 'COINGECKO_PRO_API_KEY'
        endpoint=url.replace('pro-api.','api.') if demo else url
        header='x-cg-demo-api-key' if demo else 'x-cg-pro-api-key'
        key=os.environ.get(var)
        if not key: sys.exit(f"Set {var} locally. No request made.")
        class Direct(urllib.request.HTTPRedirectHandler):
            def redirect_request(self,*args): return None
        req=urllib.request.Request(endpoint,headers={header:key})
        o=json.load(urllib.request.build_opener(Direct).open(req,timeout=20))
        source="CoinGecko API · fetched"
    else: o=json.loads(pathlib.Path(how).read_text());source="Local file · unverified origin"
    dst=here/('example.html' if how=='--example' else 'report.html')
    dst.write_text(render(o,source));print(dst.name)
