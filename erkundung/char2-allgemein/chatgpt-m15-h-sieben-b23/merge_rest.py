from pathlib import Path
import json
from collections import Counter
def read(name):return [json.loads(x) for x in Path(name).read_text().splitlines()]
a=read('core-color-rest-u3.jsonl');b=read('core-color-rest-u12.jsonl')
R=[x for x in a if x['u']==3]+[x for x in b if x['u']!=3]
def key(r):return(tuple(r['m']),r['mode'],r['u'],r['P'],r['Q'])
R.sort(key=key)
assert len({key(r) for r in R})==len(R)
old=read('core-color-rest.jsonl')
assert set(map(key,R))<=set(map(key,old))
print('rest',len(R),'additional exhausted',len(old)-len(R))
print('by model mode u status',sorted((str(k),v) for k,v in Counter((tuple(r['m']),r['mode'],r['u'],r['status']) for r in R).items()))
Path('core-final-rest.jsonl').write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in R))
