import json
from collections import Counter
def read(p):return list(map(json.loads,open(p)))
def stats(r):
 s=[s for x in r for s in x['width_signatures']]
 return (len(r),len(s),sum(sum(len(y[1]) for y in z[-1]) for z in s),sum(bool(z[3]&1)+bool(z[3]&2) for z in s))
a=[r for r in read('input.jsonl') if (r['kappa0'],r['j'],r['r']) not in [(8,12,[4,8,8]),(8,13,[5,8,8])]]
b=read('rest-new.jsonl');c=read('rest-code4.jsonl');d=read('rest-general.jsonl')
print('row, signature, nonzero model names, binary point variants:')
for name,r in [('input',a),('coupled',b),('code4',c),('final',d)]:print(name,stats(r))
assert len(a)==71
print('remaining per kappa:',sorted(Counter(r['kappa0'] for r in d).items()))
for r in d:
 print(r['kappa0'],r['j'],','.join(map(str,r['r'])),r['D'],len(r['width_signatures']),r['keilmask'])
