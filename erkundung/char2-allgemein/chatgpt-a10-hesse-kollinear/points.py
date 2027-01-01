#!/usr/bin/env python3
# Independent rank computation by evaluating actual point rows, rather than
# binary path frames or integer minors. Includes geometry/counting test.
from itertools import product,combinations
from collections import Counter
class Field:
 def __init__(self,p,ext=False):self.p=p;self.q=p*p if ext else p;self.ext=ext
 def add(self,a,b):
  p=self.p
  return (a+b)%p if not self.ext else (a%p+b%p)%p+p*((a//p+b//p)%p)
 def neg(self,a):
  p=self.p
  return -a%p if not self.ext else (-a%p)%p+p*((-(a//p))%p)
 def sub(self,a,b):return self.add(a,self.neg(b))
 def mul(self,a,b):
  p=self.p
  if not self.ext:return a*b%p
  x,y=a%p,a//p;z,w=b%p,b//p
  return (x*z-y*w)%p+p*((x*w+y*z-y*w)%p)
 def inv(self,a):
  assert a
  return next(b for b in range(1,self.q) if self.mul(a,b)==1)
 def scale(self,k,a):return self.mul(k%self.p,a)
 def sum(self,X):
  y=0
  for x in X:y=self.add(x,y)
  return y
 def dot(self,a,b):return self.sum(self.mul(x,y) for x,y in zip(a,b))
 def cross(self,a,b):return tuple(self.sub(self.mul(a[(i+1)%3],b[(i+2)%3]),self.mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3))
 def normal(self,a):
  w=self.inv(next(x for x in a if x));return tuple(self.mul(w,x) for x in a)
 def rank(self,M):
  # Eliminate by row insertion, no shared code with uniform.py.
  B={}
  for v in M:
   v=list(v)
   while any(v):
    j=next(i for i,x in enumerate(v) if x)
    if j not in B:
     t=self.inv(v[j]);B[j]=[self.mul(t,x) for x in v];break
    k=v[j];v=[self.sub(x,self.mul(k,y)) for x,y in zip(v,B[j])]
  return len(B)
 def pts(self):return [(1,x,y) for x,y in product(range(self.q),repeat=2)]+[(0,1,x) for x in range(self.q)]+[(0,0,1)]

def geometry(F):
 q=F.q;mul=F.mul;add=F.add;neg=F.neg;sub=F.sub
 mu=[a for a in range(q) if mul(mul(a,a),a)==1];assert len(mu)==3
 # original Hesse coordinates x,y,z (not X0,X1,X2)
 L=[((0,1,0),(0,1)),((0,0,1),(0,1))]
 for a,b in product(mu,repeat=2):
  if a!=b:L.append(((1,a,b),(1,F.scale(-3,mul(a,b)))))
 pts=F.pts();Ns=[n for n,h in L];C=[]
 for n,h in L:
  rows=[]
  for P in pts:
   if F.dot(n,P):continue
   x,y,z=P;X0=y;X1=x;X2=add(y,z);a=(X0,X1,X2)
   f1=mul(h[0],F.sum([F.scale(3,mul(X0,X0)),F.scale(-3,mul(X0,X2)),mul(X2,X2)]))
   f2=add(neg(mul(h[0],mul(X1,X1))),mul(h[1],sub(mul(X0,X0),mul(X0,X2))))
   assert X1 or X2
   g=mul(f1,F.inv(X1)) if X1 else mul(f2,F.inv(X2));assert mul(X1,g)==f1 and mul(X2,g)==f2
   r=[mul(s,t) for s in a for t in h]+[g];rows.append([mul(s,t) for s in a for t in r])
  assert F.rank(rows)==3;C.append(rows)
 I={tuple(i for i,n in enumerate(Ns) if F.dot(n,P)==0) for P in pts}
 assert Counter(len(x) for x in I if len(x)>=2)=={2:4,3:8}
 r=Counter(F.rank(sum([C[i] for i in range(8) if i not in D],[])) for D in I)
 assert set(r)=={13};print('field',q,'incidence masks',len(I),'off-point ranks',sorted(r.items()))
 # Four classes, two ordinary lines apiece, organize them by h direction.
 hc=[F.normal(h) for n,h in L]; assert len(set(hc))==4
 # K=4 with no three collinear and two projected defect directions:
 # exactly four of the eight common Hesse points, check every such cap.
 base=[P for P in pts if sum(not F.dot(n,P) for n in Ns)==3]
 caps=[]
 for I in combinations(range(len(base)),4):
  if any(F.dot(base[k], F.cross(base[i],base[j]))==0 for i,j,k in combinations(I,3)):continue
  cap=[base[i] for i in I];sq=lambda P:[F.mul(P[i],P[j]) for i in range(3) for j in range(i,3)]
  S=[sq(P) for P in cap];assert F.rank(S)==4
  assert [P for P in pts if F.rank(S+[sq(P)])==4]==[P for P in pts if P in cap]
  caps.append(I)
 print('K4 basis-point caps',len(caps),'quadratic closure checked')
 # counterprobe: three collinear + one outside does not have isolated quadratic closure.
 ll=[P for P in pts if P[0]==0];out=next(P for P in pts if P[0]!=0)
 S=[sq(P) for P in ll[:3]+[out]];assert F.rank(S)==4
 assert F.rank(S+[sq(ll[3])])==4
 print('counterprobe three collinear: fourth line point in square span')
 return pts,Ns,hc

def count(F):
 pts,Ns,hc=geometry(F);q=F.q;idx={P:i for i,P in enumerate(pts)};li=[idx[F.normal(n)] for n in Ns]
 # cache projective intersections of all triangle lines
 N=len(pts);cross={}
 for i,j in combinations(range(N),2):cross[i,j]=idx[F.normal(F.cross(pts[i],pts[j]))]
 def meet(i,j):return cross[min(i,j),max(i,j)]
 cnt=Counter();minimum={};counter={}
 for tri in combinations(range(N),3):
  corners={meet(i,j) for i,j in combinations(tri,2)}
  if len(corners)!=3:continue
  # D0/incidence: three intersections along every noncoincident genuine.
  good={i:{meet(l,t) for t in tri} for i,l in enumerate(li) if l not in tri}
  if all(len(x)==3 for x in good.values()):
   conflict=False
   for P in set().union(*good.values()):
    if len({hc[i] for i,x in good.items() if P in x})>1:conflict=True;break
   if not conflict:
    assert len(good)==8 # coincidence argument independent of dimension count
    assert len(set().union(*good.values()))>=20
    cnt['D0 count']+=1
   else:cnt['D0 conflict']+=1
  else:cnt['D0 corner']+=1
  if q>7:continue
  for d,lD in enumerate(li):
   others=[i for i in range(8) if hc[i]!=hc[d]];opp=next(i for i in range(8) if i!=d and hc[i]==hc[d]);Kline={i for i,P in enumerate(pts) if F.dot(pts[lD],P)==0}
   # Non-D noncoincident paths need three triangle intersections.
   g={i:{meet(li[i],t) for t in tri} for i in others if li[i] not in tri}
   if any(len(P)!=3 for P in g.values()):cnt['D3 corner']+=1;continue
   off=set().union(*g.values())-Kline if g else set()
   if any(len({hc[i] for i,S in g.items() if P in S})>1 for P in off):cnt['D3 conflict']+=1;continue
   # Proof of coincidence exclusion for non-D uses both base triples
   # on special D-line. The two other non-D paths through each off-Kline
   # basepoint on L' also forbid L' coincident.
   assert len(g)==6
   assert li[opp] not in tri
   b=set().union(*g.values())&Kline
   assert all(sum(P in S for S in g.values())==2 for P in b)
   c=len(corners&Kline)
   # other ordinary D line needs two nonzero projected off-LD directions,
   # cannot share the distinct h directions off-line.
   free={meet(li[opp],t) for t in tri}-Kline-off
   if len(free)<2:cnt['D3 opposite capacity']+=1;continue
   lower=len(off)+len(b)+3+2+(4 if lD in tri else 3-c)
   assert lower>=20
   cnt['D3 count']+=1;minimum['D3']=min(minimum.get('D3',999),lower)
   # counterprobe: dropping the 3 actual defect dimensions weakens count
   if lower-3<=19:counter['omit defect dimensions']=counter.get('omit defect dimensions',0)+1
 print('triangles',q,sorted(cnt.items()),'D3 min',minimum,'counterprobes',counter)
if __name__=='__main__':
 for F in (Field(2,True),Field(7),Field(13),Field(5,True)):
  if F.q<=7:count(F)
  else:geometry(F)
