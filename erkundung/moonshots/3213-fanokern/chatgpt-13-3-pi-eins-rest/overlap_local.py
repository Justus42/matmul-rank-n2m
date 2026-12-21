from localblock import basis,offspaces,proj,out,mv
from itertools import product
from functools import lru_cache

def solve(rows,n):
 P={}
 mask=(1<<n)-1
 for x in rows:
  while x&mask:
   k=(x&mask).bit_length()-1
   if k in P:x^=P[k]
   else:P[k]=x;break
  else:
   if x:return
 free=[d for d in range(n) if d not in P]
 for o in range(1<<len(free)):
  x=sum(1<<s for j,s in enumerate(free) if o>>j&1)
  for k,r in sorted(P.items()):
   if (r&x).bit_count()%2 != r>>n:x|=1<<k
  yield x
def vec(T,B):
 pr=proj(T)
 i=next(x for x in range(8) if pr[x]==1);j=next(x for x in range(8) if pr[x]==2)
 g=len(B)
 return out(i,B)|(out(j,B)<<g),mv(i,B)|(mv(j,B)<<g
 )
@lru_cache(None)
def cost(T,B,z):
 pr=proj(T);Phi,H=vec(T,B)
 return next((r for r,V,I in offspaces(len(B)) if Phi in V and H in V and z in I[pr[1]]),100)
def test():
 Q=tuple(range(2,8));P=1;n=15
 count=0; H={}
 for l in open('overlap.txt'):
  if not l.startswith('DATA '):continue
  L=[]
  for s in l.split()[1:]:
   t,a=s.split(':');L.append((int(t),basis([int(b) for b in a.strip(',').split(',')])))
  def mask(q,b):return b<<(3*(q-1)) if q else 0
  E=[]
  for T,B in L:
   i=next(j for j,q in enumerate(Q) if q!=T)
   for j,q in enumerate(Q):
    if i==j or q==T:continue
    for v in B:
     b=v>>3;a=v&7
     E.append(mask(i,b)^mask(j,b)^(((a&(Q[i]^q)).bit_count()%2)<<n))
  ok=False
  for s in solve(E,n):
   alpha=(0,)+tuple(s>>(3*j)&7 for j in range(5))
   W=0
   for T,B in L:
    i=next(j for j,q in enumerate(Q) if q!=T)
    h=mv(alpha[i],B)^out(Q[i],B)
    z=mv(alpha[Q.index(T)],B)^h if T in Q else 0
    W+=cost(T,B,z)
   if W<=7:
    ok=True
    H[W]=H.get(W,0)+1
  if ok:
   count+=1
   if count<=2:print('Zeuge eines lokalen Rests',L)
 print('Ueberlappende Blockdaten',count,'Bemaßungsloesungen',H)
if __name__=='__main__':test()
