import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ckrow,keys,bas,rank,red,tn
from rest import orbitkey
from plane import gauss
from uone import kermap,vals
from quotient import prod,yprods,pairprods
from functools import lru_cache
BASE=Path(__file__).resolve().parents[1]
# width-one linear system for native and active bits. Every local pure slot simply adds its point in its color.
@lru_cache(None)
def upper(P,Q,SS,slots):
 B=tuple(bas(p for c0,p in slots if c0==c)for c in range(3));pairs=tuple(v for c,p in slots for v in pairprods(p,1,c,1));n=5+2*len(SS)
 def image(bits):
  rr=tuple(bits>>c&1 for c in range(3));zz=(bits>>3&1,bits>>4&1,0);rows=[];terms=list(yprods(P,Q,rr,zz,1))
  for i,(l,a,lab)in enumerate(SS):
   x,y=bits>>(5+2*i)&1,bits>>(6+2*i)&1;terms.append(prod(l[0],l[1],x,y,1))
   for c,v in enumerate((x,y,x^y)):
    rows.append(red(l[c]*v ^ (P*rr[c]if lab[c]&1 else 0) ^ (Q*zz[c]if lab[c]&2 else 0),B[c]))
  return sum(v<<(3*j)for j,v in enumerate(rows)),tuple(terms)
 K=kermap(image(1<<j)[0]for j in range(n));R=bas(pairs+tuple(v for x in K for v in image(x)[1]));target=tuple((p<<3)|(p<<6)for p in (1,2,4))
 return all(not red(t,R)for t in target)

def main():
 stats=Counter() if False else __import__('collections').Counter();out=[];seen={}
 for eq in (1,0):
  for l in open(BASE/'input'/f'final-u0-{eq}.jsonl'):
   nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
   for row in R:
    b=row[0];k,S,model=b[:3];key=orbitkey(P,Q,e,B,w,ts,C,k,5,tuple(S))
    if key not in seen:
     SS=tuple(keys(e)[j]for j in S);opt=tuple((c,p)for c in range(3)for p in range(1,8));sing=tuple(x for x in opt if upper(P,Q[0],SS,(x,)));duo=tuple((x,y)for x,y in itertools.combinations_with_replacement(opt,2)if upper(P,Q[0],SS,(x,y)))
     seen[key]=(sing,duo);stats[(eq,k,17-len(S),len(sing),len(duo))]+=1
     out.append((eq,nm,i,a,k,S,sing,duo))
 print('scalar orbit histogram',sorted(stats.items()))
 with open(BASE/'ref/scalar-orbits.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
