"""Common raw Brent upper span for every surviving seven-leaf model.
No statement about capped coefficient rows."""
from collections import Counter
from itertools import product
import sys
class Basis:
 def __init__(self, vals=()):
  self.b={}
  for v in vals:self.add(v)
 def red(self,x):
  for j in sorted(self.b,reverse=True):
   if x>>j&1:x^=self.b[j]
  return x
 def add(self,x):
  x=self.red(x)
  if not x:return False
  self.b[x.bit_length()-1]=x;return True
 def __len__(self):return len(self.b)
 def copy(self):return Basis(self.b.values())
def tn(p,x,d):return sum(x<<(d*i) for i in range(3) if p>>i&1)
def prod(p,q,x,y):return tn(p,x,14)|(tn(p,y,14)<<42)|(tn(q,x,14)<<84)|(tn(q,y,14)<<126)
def pure(c,p,x):
 if c==0:return [prod(p,0,x,x),prod(p,p,x,0)]
 if c==1:return [prod(0,p,x,x),prod(p,p,0,x)]
 return [prod(p,0,0,x),prod(0,p,x,0)]
def convert(x,g):
 y=0;e=0
 for a in range(3):
  b=x>>(5*a)&31;assert b<4
  y|=((g if b&2 else 0)<<(4*a))
  if b.bit_count()%2:e|=1<<a
 return y,e
def native(x,g):
 y,e=convert(x,g);assert e in (0,4);return y|((e!=0)<<13)
class Eq:
 def __init__(self):self.b={};self.r={}
 def add(self,x,y):
  while x:
   j=x.bit_length()-1
   if j not in self.b:self.b[j]=x;self.r[j]=y;return True
   x^=self.b[j];y^=self.r[j]
  return y==0
 def lift(self,x,h):
  for j in sorted(self.b):
   if ((x&self.b[j]).bit_count()%2)^(h*self.r[j]):x^=1<<j
  return x
O=[(p,q) for p in range(1,8) for q in range(1,8) if p!=q]
def graph():
 a=iter(map(int,open('symkeys.txt').read().split()))
 for _ in range(6):
  assert next(a)==1;gid=next(a);N=[next(a)for i in range(6)]
  R=[(next(a),[[next(a)for i in range(3)]for j in range(7)])for _ in range(next(a))]
  K=[[next(a)for i in range(8)]for _ in range(next(a))]
  if gid==909:return N,R,K
N,BR,KEY=graph();assert len(KEY)==10
CT=Counter()
def raw(g,nu,ori,slotmask):
 p=[O[i][0]for i in ori];q=[O[i][1]for i in ori]
 E=[tn(p[i],nu[i],4)for i in range(7)]+[tn(q[i],nu[i],4)for i in range(7)]
 assert len(Basis(E))==12
 ker=[]
 for d in range(1,1<<14):
  x=0
  for i,e in enumerate(E):
   if d>>i&1:x^=e
  if not x:ker.append(d)
 assert len(ker)==3
 for d in ker:
  CT['relation-lines']+=1
  d2=next(k for k in ker if k!=d)
  f=next(f for f in range(1,1<<14)if not (f&d).bit_count()%2 and (f&d2).bit_count()%2)
  X=[e|((f>>i&1)<<12)for i,e in enumerate(E)]
  baseG=[Basis()for _ in range(21)]
  for i in range(7):
   for c,pp,x in [(0,p[i],X[i]),(1,q[i],X[i+7]),(2,p[i]^q[i],X[i]^X[i+7])]:baseG[7*c+pp-1].add(x)
  # Seven in each of the three colors, each group retains its full rank.
  if [sum(len(G)for G in baseG[7*c:7*c+7]) for c in range(3)]!=[7,7,7]:continue
  # all seven candidate shapes have two color-2 slots, at least one at point 4.
  for sid,sp in slotmask:
   for eta in (0,1) if sp==4 else (0,):
    for a,b,k in product(range(16),range(16),range(2)):
     CT['slot-trials']+=1
     G=[B.copy()for B in baseG]
     G[17].add((1<<13)|tn(4,a,4));G[14+sp-1].add((eta<<13)|tn(sp,b,4)|(k<<12))
     if [sum(len(G)for G in G[7*c:7*c+7])for c in range(3)]!=[7,7,9]:continue
     if [len(Basis(x for G0 in G[7*c:7*c+7] for x in G0.b.values()))for c in range(3)]!=[7,7,9]:continue
     if any(len(Basis(list(G[i].b.values())+list(G[j].b.values())))!=len(G[i])+len(G[j])for i in range(21)for j in range(i)):continue
     Bc=[Basis()for _ in range(3)];P=Basis();Base=Basis()
     for i,B0 in enumerate(G):
      c,pp=divmod(i,7);pp+=1
      for x in B0.b.values():
       Bc[c].add(tn(pp,x,14));P.add(tn(pp,x,14))
       for v in pure(c,pp,x):Base.add(v)
     if len(P)!=23:continue
     if not all(P.add(tn(q[i],X[i],14))for i in range(7)):continue
     for i in range(7):Base.add(prod(p[i],q[i],X[i],X[i+7]))
     assert len(Base)==53;CT['local']+=1

     # Independent column method; construct the entire vector of residuals
     # by evaluating the actual label equations at 0 and the 90 unit vectors.
     nat0=[native(x,g)for x in N]
     AA=[]
     for i,(_,pp,qq,t0,t1,xx,yy,zz) in enumerate(KEY):
      pts=[pp,qq,pp^qq];ts=[t0,t1,t0^t1];cv=[convert(x,g)for x in (xx,yy,zz)]
      aa=[a for a in (0,1)if all((e^(a*r))in(0,4)for r,(_,e)in zip(pts,cv))];assert len(aa)==1
      rr=[x|((e^(aa[0]*r)!=0)<<13)for r,(x,e)in zip(pts,cv)]
      assert rr[0]^rr[1]==rr[2]
      AA.append((pts,ts,rr))
     def residual(w):
      nat=[nat0[c]^tn(1 if c<3 else 2,(w>>(5*c))&15,4)^(((w>>(5*c+4))&1)<<12)for c in range(6)]
      out=0
      for i,(pts,ts,rr)in enumerate(AA):
       v=w>>(30+6*i)&63
       x=rr[0]^tn(pts[0],v&15,4)^((v>>4&1)<<12)
       y=rr[1]^tn(pts[1],v&15,4)^((v>>5&1)<<12)
       for c,z in enumerate([x,y,x^y]):
        t=ts[c];r=tn(pts[c],z,14)
        if t&1:r^=tn(1,nat[c],14)
        if t&2:r^=tn(2,nat[3+c],14)
        out|=Bc[c].red(r)<<(42*(3*i+c))
      return out
     b0=residual(0)
     C=Basis(residual(1<<j)^b0 for j in range(90))
     assert C.red(b0),'column elimination finds an unexpected solution'
     CT['column-negative']+=1
     return False

 return False

S={a[0]:a for a in (list(map(int,l.split()))for l in open('symshapes.txt'))}
models=0;ok=0
for l in open('orbit-models.txt'):
 a=list(map(int,l.split()));assert a[0]==9;g=a[1];nu=a[2:9];ori=a[9:16];m=a[16:32]
 # Only the fully traversed second code; first code is capped.
 if nu!=[1,2,4,8,3,5,9]:continue
 slots=[]
 for j,w in enumerate(m):
  for k in range(64):
   if w>>k&1:
    ss=S[64*j+k][2]&~(1<<17);sp=(ss&-ss).bit_length()-1 if ss else 17
    slots.append((64*j+k,sp%7+1))
 models+=1;ok+=raw(g,nu,ori,slots)
print('models',models,'upper-positive',ok,'counts',sorted(CT.items()))
assert models>0
