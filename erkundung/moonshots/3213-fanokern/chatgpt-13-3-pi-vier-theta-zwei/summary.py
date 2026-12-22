import sys,json
from collections import Counter
r=[json.loads(s) for s in open(sys.argv[1])]
print('Numeric rows',len(r))
print('Signatures',sum(len(x['width_signatures']) for x in r))
print('Binary allowed rows',sum(bool(x['keilmask']&3) for x in r))
print('Binary allowed signatures',sum(bool(z[3]&3) for x in r for z in x['width_signatures']))
print('Nonzero allowed signatures',sum(bool(z[3]&12) for x in r for z in x['width_signatures']))
for x in r:
 if x['kappa0']==8:
    print(x['j'],x['r'],len(x['width_signatures']),sum(bool(z[3]&3) for z in x['width_signatures']),sorted({s for z in x['width_signatures'] for _,v in z[4] for s in v}))
print('Minimum kappa row:',{k:v for k,v in r[0].items() if k!='width_signatures'})
