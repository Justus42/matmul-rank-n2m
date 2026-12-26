import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rest import *
from plane import signatures,sub_iter
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
def reps(a,S):
 P,Q,e,B,w,ts,n,C=ckrow(a,0);h=5;k=1;D=((1,2,3),);W7,K=wfdata(e,C,n,S,D,2);mandatory_f=tuple(f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q));UC=exact_UC(0,h,k,W7,K,mandatory_f)
 out=set();ct=Counter()
 for U in UC:
  L=signatures(U,W7,2)
  for d in range(min(3,len(L))+1):
   for T in sub_iter(len(L),d):
    cs=[XOR(l for i,l in enumerate(L)if b>>i&1)for b in T]+[0]*(3-d)
    Ubig=bas(tuple(lift(x,2,h)for x in U)+tuple(tn(p,1<<(2+j),h)^lift(unpack(cs[j],6)[i],2,h)for j in range(3)for i,p in enumerate((1,2,4))))
    ct['U']+=1
    assert len(Ubig)==13
    pts={p:tuple(v for v in range(1,32)if not red(tn(p,v,5),Ubig))for p in range(1,8)}
    av=tuple((p,q,v)for p,q in pairs for v in set(pts[p])&set(pts[q]))
    if rank(tn(p,v,5)for p,q,v in av)<12:ct['width-out']+=1;continue
    KK=tuple((keys(e)[j][0][0],keys(e)[j][0][1],lift(conv(keytw(e,C,n,j),n,D,0,2),2,h),lift(conv(keytw(e,C,n,j),n,D,1,2),2,h))for j in S)
    YY=tuple((p,c,tuple(lift(x,2,h)for x in V))for p,c,V in pkgvals(a,0,D,2))
    if not normal_check(Ubig,h,k,KK,YY,17,ct):continue
    out.add(Ubig)
 return tuple(sorted(out)),ct
if __name__=='__main__':
 src={(nm,i):a for nm,i,a,R in map(json.loads,open(BASE/'input/final-u0-0.jsonl'))};result=[];seen=set()
 for nm,i,k,S,v in map(json.loads,open(BASE/'ref/rawlofast-1.jsonl')):
  if v=='out':continue
  assert v=='pass' and k==1 and len(S)==9
  a=src[nm,i];P,Q,e,B,w,ts,n,C=ckrow(a,0);S=tuple(S);key=orbitkey(P,Q,e,B,w,ts,C,k,5,S)
  if key in seen:continue
  seen.add(key);Us,ct=reps(a,S);print(list(S),len(Us),dict(ct),flush=True);result.append((a,S,Us))
 with open(BASE/'ref/u8-models.jsonl','w')as f:
  for x in result:print(json.dumps(x,separators=(',',':')),file=f)
