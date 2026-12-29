from core import *
from duals import *
from quotprice import local_terms
from itertools import product,combinations
from collections import Counter,defaultdict

def rankone(f,g,d):return tensor(f,g,d)
def models(t):
 # C=two coordinates; external coordinate 4 if restriction forms coincide.
 out=set()
 if t==2:
  for c in (1,2,3):
   for f,g in combinations(range(1,8),2):out.add((2,basis([tensor(f,c,2),tensor(g,c,2)])))
  for c,e in product((1,2,3),repeat=2):
   d=2 if c!=e else 3
   v=e if c!=e else e|4
   for f,g in product(range(1,8),repeat=2):
    z=basis([tensor(f,c,d),tensor(g,v,d)])
    if rank((x&3)|((x>>d&3)<<2)|((x>>(2*d)&3)<<4)for x in z)!=t:continue
    out.add((d,z))
 if t==3:
  for c,e in product((1,2,3),repeat=2):
   d=2 if c!=e else 3;v=e if c!=e else e|4
   for P,g in product(range(1,8),repeat=2):
    f,h=basis(f for f in range(1,8)if not dot(f,P))
    z=basis([tensor(f,c,d),tensor(h,c,d),tensor(g,v,d)])
    if len(z)!=3 or rank((x&3)|((x>>d&3)<<2)|((x>>(2*d)&3)<<4)for x in z)!=t:continue
    out.add((d,z))
 return sorted(out)

def local(t,d,L,c,p,r,minS=None):
 T,U,M=local_terms(L,d,c,p,r);w=3*d;U=tuple(basis(U));
 Pspan=basis(tensor(P,tensor(P,n,d),w)for P,ns in M.items()for n in ns)
 if rank(tensor(P,n,d)for P,ns in M.items()for n in ns)!=len(U):return None,'pure'
 if rank(n for ns in M.values()for n in ns)!=d:return None,'coeff'
 S=len(Pspan)+6*(5-d)
 if S<(25-(1 if t==2 else 3) if minS is None else minS):return None,'sym'
 K={}
 Y=set()
 for a,b,x,y,l in T:
  if l:
   if a and b and a!=b:K.setdefault((a,b),set()).add(l)
   else:Y.add(l)
 cap=sum(min(2,len(v)) for v in K.values())
 if cap<5:return None,'cap'
 if Y!={1,2}:return None,'Y'
 R=basis(prodv(a,b,x,y,w)|(l<<(12*w))for a,b,x,y,l in T)
 if any(rem(tau(a,x,w),R)for a in (1,2,4)for x in U):return None,'brent'
 # test DK closure in full core
 D=delta(keys(0,c));Crows=[(z&3)|((z>>d&3)<<2)|((z>>(2*d)&3)<<4)for z in L]
 Dfull=tuple(basis((z&3)|((z>>2&3)<<d)|((z>>4&3)<<(2*d))for z in DD)for DD in D)
 for f in range(1,8):
  B=basis((*U,*Dfull[f]));Mf=basis(ev(x,f,d)for x in U)
  if any(rem(tensor(a,n,d),B)for a in (1,2,4)for n in Mf):return None,'KM'
 jp=[(P,z)for P in range(1,8)for z in null([ev(x,f,d)for x in U for f in range(1,8)if not dot(f,P)],d)]
 return (T,U,M,S,cap,jp),'pass'
if __name__=='__main__':
 H=Counter()
 for t in (2,3):
  print('MODELS',t,len(models(t)))
  for d,L in models(t):
   for c,p,r in product(range(2),(2,4),(1,4)):
    val,reason=local(t,d,L,c,p,r);H[t,c,reason]+=1
    if val:
     T,U,M,S,cap,jp=val
     print('PASS',t,d,c,p,r,*L,'S',S,'cap',cap,'jp',jp)
 for k,v in sorted(H.items()):print(k,v)
