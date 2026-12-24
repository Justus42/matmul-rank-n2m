"""Verifies the domain conditions for the two completion routes."""
import json
from collections import Counter
rr=json.load(open('quotient-register.json'))
seen=set(); counts=Counter()
for row in rr:
    N,j=row['N'],row['j']; R,W,rt,wt=[row[k] for k in ('R','W','rT','wT')]
    assert row['delta']==0
    assert row['p'][0]==4 and rt[0]==N-4==wt[0]
    assert sum(R)==29
    d1,d2=R[1]-rt[1],R[2]-rt[2]
    h=15-j
    assert R[1:]==W[1:] and rt[1:]==wt[1:]
    assert d1+d2==h and R[0]+1-rt[0]==16-N
    if h<=3:
        assert h in (1,3)
        assert W[0]-wt[0]==max(d1,d2)
    else:
        assert (N,j)==(9,9) and row['profile']=='C'
        assert (R,W,rt,wt)==([11,9,9],[9,9,9],[5,6,6],[5,6,6])
        assert (d1,d2)==(3,3)
        assert W[0]-wt[0]==4 and row['defn'] in (6,7)
        assert {f[0] for f in row['fr']}=={4,5,6,7}
    key=json.dumps([row['profile'],row['fr'],row['vs'],row['defn']],sort_keys=True)
    if key not in seen:
        seen.add(key);counts[row['profile'],h]+=1
print('raw rows',len(rr),'unique oriented models',len(seen))
print('coverage',sorted(counts.items()))
