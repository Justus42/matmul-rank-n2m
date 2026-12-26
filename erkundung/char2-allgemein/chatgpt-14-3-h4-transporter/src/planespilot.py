import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from globaltest import *
from quot import ker,red
from collections import Counter
root=Path(__file__).resolve().parents[1]
def con(f,x,d):return XOR((x>>(i*d))&((1<<d)-1)for i in range(3)if f>>i&1)
def wd(a,x,d):return XOR(tn(wedge(a,1<<i),(x>>(d*i))&((1<<d)-1),d)for i in range(3))
def mul(a,b):return XOR(a<<i for i in range(b.bit_length())if b>>i&1)
def Frank3(U):
 for L in itertools.combinations(U,3):
  v=0
  for pi in itertools.permutations(range(3)):v^=mul(mul((L[0]>>(2*pi[0]))&3,(L[1]>>(2*pi[1]))&3),(L[2]>>(2*pi[2]))&3)
  if v:return True
 return False
@lru_cache(None)
def signatures(U,W):
 B=[basis(U+v)for v in W];free=[i for i in range(6)if i not in {x.bit_length()-1 for x in U}]
 def ident(cs):
  r=0;z=0
  for f in range(1,8):
   for j,p in enumerate((1,2,4)):
    for i,a in enumerate((1,2,4)):
     r|=red(tn(a,con(f,cs[j],2),2)^(cs[i]if par(f&p)else 0),B[f-1])<<z;z+=6
  return r
 coords=tuple((j,i)for j in range(3)for i in free)
 K=ker(ident(tuple((1<<i)if j==c else 0 for c in range(3)))for j,i in coords)
 L=basis(XOR(1<<(6*j+i)for z,(j,i)in enumerate(coords)if b>>z&1)for b in K)
 shear=basis(sum(red(tn(p,1<<j,2),U)<<(i*6)for i,p in enumerate((1,2,4)))for j in range(2))
 assert all(not red(x,L)for x in shear)
 return basis(red(x,shear)for x in L)
def Ws(a,S):
 V=[three_twists(a[0],a[1],a[7],a[8],a[9],j,(1,2,3),(0,0,0),2)for j in S]
 W=[[]for _ in range(7)]
 for j,vs in zip(S,V):
  l,t=KEYS[j]
  for f in range(1,8):
   c=[c for c,p in enumerate(l)if not par(p&f)]
   if len(c)==1:W[f-1].append(vs[c[0]])
 return tuple(basis(v)for v in W)
@lru_cache(None)
def ubig(W):
 out=[]
 for U in spaces(6,4):
  U=basis(U)
  if not Frank3(U)or rank(U+W[3])!=6:continue
  if any(red(tn(p,con(f,x,2),2),basis(U+W[f-1]))for f in range(1,8)for x in U for p in (1,2,4)):continue
  L=signatures(U,W)
  for d in range(min(3,len(L))+1):
   for T in spaces(len(L),d):
    vs=[XOR(L[i]for i in range(len(L))if z>>i&1)for z in T]+[0]*(3-d)
    UB=basis(tuple(embed(x,5,2)for x in U)+tuple(tn(p,1<<(2+j),5)^embed((v>>(6*i))&63,5,2)for j,v in enumerate(vs)for i,p in enumerate((1,2,4))))
    assert len(UB)==13
    out.append(UB)
 return tuple(out)
def prod(p,q,x,y):
 return tn(p,x,15)|(tn(p,y,15)<<45)|(tn(q,x,15)<<90)|(tn(q,y,15)<<135)
def solve(t,cols):
 B={};K=[]
 for j,x in enumerate(cols):
  m=1<<j
  while x:
   i=x.bit_length()-1
   if i in B:x^=B[i][0];m^=B[i][1]
   else:B[i]=(x,m);break
  if not x:K.append(m)
 z=0
 while t:
  i=t.bit_length()-1
  if i not in B:return None
  t^=B[i][0];z^=B[i][1]
 return z,K
def image(U,m):return XOR(x for i,x in enumerate(U)if m>>i&1)
def yspan(U,p,C,e,c):
 cs=[i for i in range(3)if i!=c];cols=tuple(wd(p,x,5)for x in U);a,b=(solve(sv(C[i],e,5),cols)for i in cs)
 if a is None or b is None:return None
 x,xx=image(U,a[0]),tuple(image(U,m)for m in a[1]);y,yy=image(U,b[0]),tuple(image(U,m)for m in b[1])
 def g(x,y):
  if c==2:return prod(p,p,x,y)
  if c==1:return prod(p,0,x,x^y)
  return prod(0,p,x^y,x)
 return (g(x,y),)+tuple(g(z,0)for z in xx)+tuple(g(0,z)for z in yy)
@lru_cache(maxsize=3000)
def baseprod(U,d1,d2):
 B=[];valsP={p:tuple(nu for nu in range(32)if not red(tn(p,nu,5),U))for p in range(1,8)}
 for p,vs in valsP.items():
  for v in basis(vs):
   x=tn(p,v,5)
   B.extend((prod(p,0,x,x),prod(p,p,x,0),prod(0,p,x,x),prod(p,p,0,x),prod(p,0,0,x),prod(0,p,x,0)))
 for p,q in itertools.permutations(range(1,8),2):
  for nu in basis(set(valsP[p])&set(valsP[q])):B.append(prod(p,q,tn(p,nu,5),tn(q,nu,5)))
 a=(1,2,None,None,None,None,None,'equal',d1,d2)
 C=tuple(coeff(a,(1,2,3),(0,0,0),c)for c in range(3))
 for e,p in ((1,1),(2,2)):
  for c in range(3):
   Y=yspan(U,p,C,e,c)
   if Y is None:return ()
   B.extend(Y)
 return basis(B)
# projected normal & length witness on fixed U, with all possible product pairs and native Y.
def upper(a,S,U):
 B,w=a[3:5];C=tuple(coeff(a,(1,2,3),(0,0,0),c)for c in range(3))
 valsP={p:tuple(nu for nu in range(32)if not red(tn(p,nu,5),U))for p in range(1,8)}
 PR=basis(tn(p,nu,5)for p in valsP for nu in valsP[p]);N=basis(wd(p,x,5)for p in (1,2,4)for x in U)
 if len(PR)<13:return 'purewidth'
 if rank(tn(p,tn(p,nu,5),15)for p in valsP for nu in valsP[p])<23-3:return 'pureprice'
 IN=basis(tn(wedge(p,q),nu,5)for p,q in itertools.permutations(range(1,8),2)for nu in set(valsP[p])&set(valsP[q]))
 if len(IN)+len(S)<len(N):return 'normalprice'
 ACT=[];AP=[]
 for j in S:
  p,q,_=KEYS[j][0];v=three_twists(1,2,a[7],a[8],a[9],j,(1,2,3),(0,0,0),5)
  V=[nu for nu in range(32)if not red(tn(p,nu,5)^v[0],U)and not red(tn(q,nu,5)^v[1],U)]
  if not V:return 'active'
  ACT.append(basis(tn(wedge(p,q),nu,5)for nu in V));AP.extend(prod(p,q,tn(p,nu,5)^v[0],tn(q,nu,5)^v[1])for nu in V)
 if rank(IN+tuple(x for v in ACT for x in v))<len(N):return 'normalspan'
 # actual Y visible simple rights must have corresponding native keil, can choose independently.
 for e,p in ((1,1),(2,2)):
  for c in range(3):
   target=sv(C[c],e,5);image=basis(wd(p,x,5)for x in U)
   if red(target,image):return 'nativeY'
 RB=basis(baseprod(U,a[8],a[9])+tuple(AP))
 if any(red((t<<45)|(t<<90),RB)for p in (1,2,4)for x in U for t in (tn(p,x,15),)):return 'Brent'
 return 'pass'
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')));stats=Counter();out=[]
 for i,r,j,P,ids in list(map(json.loads,open(root/'input/raw-reps.jsonl')))[int(os.environ.get('START','0')):int(os.environ.get('END','39'))]:
  assert r[2]==1
  a=ms[i];W=Ws(a,r[3]);U0=ubig(W);U=[]
  for u in U0:
   v=upper(a,r[3],u);stats[v]+=1
   if v=='pass':U.append(u)
  print(i,r[3],len(U0),len(U),flush=True)
  out.append((i,r,j,P,U))
 print('stats',dict(stats),'U cache',ubig.cache_info(),flush=True)
 with open(root/('work/plane-'+os.environ.get('START','0')+'.jsonl'),'w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
