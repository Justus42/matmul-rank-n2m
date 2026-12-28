from pathlib import Path
import json,re
from collections import Counter
def read(p):return [json.loads(l) for l in Path(p).read_text().splitlines()]
def sharded(prefix):return [a for k in (0,1) for a in read(f'{prefix}-rest-{k}.jsonl')]
def keys(R):return {(a['index'],tuple(a['c']),a.get('mark',-1),tuple(a.get('S',()))) for a in R}
def counts(R):
    by=Counter((tuple(rows[i]['m']),rows[i]['u']) for i in {a['index'] for a in R})
    return tuple(sorted(by.items()))
rows=read('data/core-final-rest.jsonl')
U=read('universal-rest.jsonl');B=read('full-blocks-safe.jsonl');expanded=read('full-blocks-rest.jsonl')
D=read('dual-rest.jsonl');P=sharded('paired3');S=sharded('saturation');E=sharded('extra')
assert len(rows)==81 and len(U)==97 and len({a['index'] for a in U})==81
assert len(B)==435 and len(expanded)==549
assert len(D)==176 and len(P)==74 and len(S)==32 and not E
assert len(keys(D))==len(D) and len(keys(P))==len(P) and len(keys(S))==len(S)
assert keys(P)<=keys(D) and keys(S)<=keys(P) and keys(E)<=keys(S)
for prefix,R,n in [('paired3',D,176),('saturation',P,74),('extra',S,32)]:
    tested=0
    for p in (0,1):
        txt=Path(f'{prefix}-{p}.log').read_text()
        match=re.search(r"\('tested', (\d+)\)",txt)
        assert match
        tested+=int(match.group(1))
    assert tested==n
assert "('signature', 435)" in Path('dual.log').read_text() and "('tested', 435)" in Path('dual.log').read_text()
assert Path('endu2-rest.jsonl').stat().st_size==0
assert "('tested', 3)" in Path('endu2.log').read_text()
for name,R in [('Eingang',[dict(index=i) for i in range(len(rows))]),('Universal',U),('Blockklassen',B),('Kern-Dual',D),('ein freies Label',P),('plus Saettigung',S),('mit Ausnahmefarben',E)]:
    print(name,len(R),'Marken',len(set(a['index'] for a in R)),'Zeilen',counts(R), 'Status',sorted(Counter(a.get('status','-') for a in R).items()))
print('Nr.14 / Nr.20: alle 81 Kernzeilen ausgeschlossen; kein finales CAP.')
Path('rest.jsonl').write_text('')
