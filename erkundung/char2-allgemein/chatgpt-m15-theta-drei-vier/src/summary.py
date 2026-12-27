from pathlib import Path
from collections import Counter
import json
def hist(name,fn):
    c=Counter(fn(l.split()) for l in Path(name).read_text().splitlines() if l.strip())
    print(name,len(c),sum(c.values()),sorted(c.items()))
    return c
for u in (1,2,3):
    a=hist(f'test{u}.txt',lambda x:(int(x[0]),int(x[1])))
    assert a.get((23,1),0)==0
for nr in (17,23):
    for B in (23,24):
        n=len(Path(f'final{nr}-{B}.txt').read_text().splitlines())
        print('Nr',nr,'B*',B,'marks',n)
        assert n==({17:8,23:2}[nr] if B==24 else 0)
assert not Path('general-rest.txt').read_text()
assert len(Path('c3-rest.txt').read_text().splitlines())==12
assert not Path('purefeature-rest.txt').read_text()
print('pure feature checked: 12, 0 surviving')
a=list(map(json.loads,Path('diag3-rest.jsonl').read_text().splitlines()))
assert len(a)==31
print('diagonal liftable residuals by degree',sorted(Counter(sum(x['exponents'][0]) for x in a).items()))
print('reference coarse h7 decomposition: nonliftable 196; refined dimension patterns 105')
