"""Check both API routes with synthetic markers. No external calls."""
import io,os,runpy,json
from unittest.mock import patch
from pools import sample,here
from tempfile import TemporaryDirectory
from pathlib import Path
with TemporaryDirectory() as tmp:
    os.chdir(tmp)
    for mode in ('demo','pro'):
        with patch.dict(os.environ,{'COINGECKO_'+mode.upper()+'_API_KEY':'marker_'+mode},clear=True),patch('urllib.request.build_opener') as stub,patch('sys.argv',['pools.py','--demo' if mode=='demo' else '--fetch']):
            stub.return_value.open.return_value=io.BytesIO(json.dumps(sample()).encode())
            target=Path('pools.py')
            for name in ('pools.py','page.html'):Path(name).write_bytes((here/name).read_bytes())
            runpy.run_path(str(target),run_name='__main__')
            req=stub.return_value.open.call_args.args[0]
            assert req.host==('api.coingecko.com' if mode=='demo' else 'pro-api.coingecko.com')
            assert dict((k.lower(),v) for k,v in req.header_items())=={'x-cg-'+mode+'-api-key':'marker_'+mode}
            assert '/networks/solana/trending_pools?include=base_token,quote_token&page=1' in req.full_url
            assert 'marker_' not in Path('report.html').read_text()
            print(mode,'4 simulated request checks passed')
