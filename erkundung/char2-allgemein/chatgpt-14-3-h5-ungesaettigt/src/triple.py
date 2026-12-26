import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scalar import upper
from check import ckrow,keys
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
ct=Counter();out=[]
for eq,nm,i,a,k,S,sing,duo in map(json.loads,open(BASE/'ref/scalar-orbits.jsonl')):
 kap=17-len(S)
 if kap>9:continue
 P,Q,e,B,w,ts,n,C=ckrow(a,0);SS=tuple(keys(e)[j]for j in S);opt=tuple((c,p)for c in range(3)for p in range(1,8));T=tuple(x for x in itertools.combinations_with_replacement(opt,3)if upper(P,Q[0],SS,x));ct[(eq,k,kap,len(duo),len(T))]+=1;out.append((eq,nm,i,a,k,S,T))
print('triple histogram',sorted(ct.items()))
with open(BASE/'ref/triple-orbits.jsonl','w')as f:
 for x in out:print(json.dumps(x,separators=(',',':')),file=f)
