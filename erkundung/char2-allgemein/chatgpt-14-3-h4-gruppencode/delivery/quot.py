import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import KEYS,basis,rank,tn
from collections import Counter
from functools import lru_cache,reduce
root=Path(__file__).resolve().parents[1]
def red(x,B):
 for b in B:
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def ker(vs):
 B={};K=[]
 for j,x in enumerate(vs):
  s=1<<j
  while x:
   i=x.bit_length()-1
   if i in B:
    x^=B[i][0];s^=B[i][1]
   else:B[i]=(x,s);break
  if not x:K.append(s)
 return K
# Product block order p*x,p*y,q*x,q*y; independent of scalar CPP implementation
def product(p,q,x,y,d):
 out=0
 for i in range(2):
  for j in range(2):
   for a in range(3):
    if (p,q)[i]>>a&1:out|=(x,y)[j]<<(d*(6*i+3*j+a))
 return out
def pure(c,p,v,d):
 return ((product(p,0,v,v,d),product(p,p,v,0,d))if c==0 else (product(0,p,v,v,d),product(p,p,0,v,d))if c==1 else (product(p,0,0,v,d),product(0,p,v,0,d)))
def packet(p,r,d):
 x,y,z=r
 return product(0,p,y^z,y,d),product(p,0,x,x^z,d),product(p,p,x,y,d)
@lru_cache(None)
def upper(S,slots,V,d):
 if not d:return True
 B=tuple(basis(tn(x%7+1,v,d)for x,v in zip(slots,V)if x//7==c)for c in range(3));nb=6+2*len(S);M=(1<<d)-1
 def image(bits):
  rr=tuple((bits>>(i*d))&M for i in range(3));zz=tuple((bits>>((i+3)*d))&M for i in range(3))
  E=0;T=list(packet(1,rr,d)+packet(2,zz,d))
  for i,key in enumerate(S):
   l,t=KEYS[key];x=(bits>>((6+2*i)*d))&M;y=(bits>>((7+2*i)*d))&M;T.append(product(l[0],l[1],x,y,d))
   for c,z in enumerate((x,y,x^y)):
    r=tn(l[c],z,d)^(tn(1,rr[c],d)if t[c]&1 else 0)^(tn(2,zz[c],d)if t[c]&2 else 0)
    E|=red(r,B[c])<<(3*d*(3*i+c))
  return E,T
 sol=ker(image(1<<j)[0]for j in range(nb*d));R=basis(tuple(v for x,vec in zip(slots,V)for v in pure(x//7,x%7+1,vec,d))+tuple(t for s in sol for t in image(s)[1]))
 return all(not red(tn(p,1<<z,d)<<(3*d)|tn(p,1<<z,d)<<(6*d),R)for p in (1,2,4)for z in range(d))
def quotient(s,rels):
 B=basis(rels);piv={x.bit_length()-1 for x in B};free=tuple(i for i in range(s)if i not in piv)
 return tuple(sum(((red(1<<j,B)>>i)&1)<<z for z,i in enumerate(free))for j in range(s)),len(free)
def poss(S,slots,d,sing):
 if d==0:choices=[()]
 elif d==1:choices=[((1<<len(slots))-1,)]+[(((1<<len(slots))-1)^(1<<j),)for j,x in enumerate(slots)if x in sing and len(slots)>1]
 else:raise ValueError(d)
 return tuple(r for r in choices if upper(tuple(S),tuple(slots),*quotient(len(slots),r)))
def main():
 sing={}
 for l in open(root/'work/scalar.out'):
  a=list(map(int,l.split()));sing[a[0]]=tuple(a[2:2+a[1]])
 ct=Counter();out=[]
 for idx,r,i,PP in map(json.loads,open(root/'work/slot-rest.jsonl')):
  res=[]
  for g,t,d,pats in PP:
   if d>=2:res.append((g,t,d,pats));continue
   pnew=[]
   for slots in pats:
    v=poss(r[3],slots,d,sing[i]);ct['pattern']+=1
    if v:pnew.append(slots)
   if pnew:res.append((g,t,d,pnew))
  ct[(17-len(r[3]),r[2],bool(res))]+=1
  if res:out.append((idx,r,i,res))
 print('quotient test',dict(ct),'remaining',len(out),len({x[0]for x in out}),'cache',upper.cache_info())
 with open(root/'work/quot-rest.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
