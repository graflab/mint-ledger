from pools import sample,analyze
def run():
    obj=sample(); results=analyze(obj)
    assert results['pools']==8 and len(results['rows'])==5
    assert sum(len(r['parts']) for r in results['rows'])==6
    assert results['rows'][0]['value']==50400
    obj['data'].append(obj['data'][0])
    obj['data'].append(dict(id='eth_bad'))
    obj['data'][0]['attributes']['reserve_in_usd']=None
    a=analyze(obj)
    assert a['skipped']==2 and a['pools']==8
    assert a['rows'][0]['value']==19400 and a['rows'][0]['parts'][0]['missing']==1
    print('6 checks passed')
run()
