import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ckrow,keys
BASE=Path(__file__).resolve().parents[1]
TR={(eq,nm,j,k,tuple(S)):T for eq,nm,j,a,k,S,T in map(json.loads,open(BASE/'ref/triple-orbits.jsonl'))}
for i,(eq,nm,j,a,k,S,sing,duo) in enumerate(map(json.loads,open(BASE/'ref/scalar-orbits.jsonl'))):
 P,Q,e,B,w,ts,n,C=ckrow(a,0);cv=lambda x:7*x[0]+x[1]-1;T=TR.get((eq,nm,j,k,tuple(S)))
 print(i,P,Q[0],len(S),*(v for s in S for v in (*keys(e)[s][0][:2],keys(e)[s][1])),len(sing),len(duo),*(cv(x)for x in sing),*(v for a,b in duo for v in (cv(a),cv(b))),-1 if T is None else len(T),*(cv(v)for t in (T or ())for v in t))
