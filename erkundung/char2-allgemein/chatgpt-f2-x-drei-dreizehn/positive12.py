import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
from pointlift import decompose
m,terms=load('pappus79.json')
R=full_check(m,terms);assert (m,len(R))==(16,79)
V=basis(path(*t,m)for t in terms);E=3*m
B=[tuple(z>>(E*c)for z in inter(V,tuple(1<<(E*c+j)for j in range(E)),3*E))for c in range(3)]
G=[[decompose(B,c,P,m)for P in range(1,8)]for c in range(3)]
Pures=basis(v for bc in B for v in bc)
assert len(Pures)==sum(map(len,B))==31
O=[(p,q,x,y)for p,q,x,y in terms if p and q and p!=q];assert len(O)==17
assert all(x and y and x!=y for p,q,x,y in O)
H=aligned(m,terms);h=len(H);K=null([sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in H],m)
assert len(K)==1
for p,q,x,y in O:
 X,Y,Z=[projright(v,H,m)for v in (x,y,x^y)]
 a=next(j for j in range(3)if p>>j&1);u=(X>>(h*a))&((1<<h)-1)
 assert X==tensor(p,u,h) and Y==tensor(q,u,h) and Z==tensor(p^q,u,h)
# physical and projected section ranks, including actual colour-specific normal blocks
for c in range(3):
 assert sum(map(len,G[c]))==rank(x for A in G[c]for x in A)==len(B[c])
 slack=2*len(B[c])-17;gap=0;dims=[];rr=[]
 cross=[tensor((q,p,q)[c],(x,y,x^y)[c],m)for p,q,x,y in O]
 assert rank((*B[c],*cross))-len(B[c])==17
 for P in range(1,8):
  vs=[projright(v,H,m)for v in G[c][P-1]];a=next(j for j in range(3)if P>>j&1);MP=basis((v>>(h*a))&((1<<h)-1)for v in vs)
  local=[]
  for p,q,x,y in O:
   if (p,q,p^q)[c]!=P:continue
   v=projright((x,y,x^y)[c],H,m);u=(v>>(h*a))&((1<<h)-1)
   assert not rem(u,MP) and v==tensor(P,u,h)
   local.append(tensor(rem((q,p,q)[c],(P,)),u,h))
  d=len(MP);r=rank(local);assert 0<=r<=2*d;gap+=2*d-r;dims.append(d);rr.append(r)
 assert gap<=slack
 print('79er local color',c,'beta',len(B[c]),'slack',slack,'dims',dims,'ranks',rr,'gap',gap)
# Full Brent-basis extension: pure span plus all 17 crosses covers 3m.
C=[tensor(q,x^y,m)for p,q,x,y in O]
assert rank((*Pures,*C))==3*m
print('79er pure and cross rank',len(Pures),len(C),rank((*Pures,*C)))
# Actual output coefficients checked, independently of target inclusion.
raw=json.load(open('pappus79.json'))['summanden'];ww=[sum(int(t['w'][a][b])<<(a*m+b)for a in range(3)for b in range(m))for t in raw]
n=0
for i in range(3):
 for j0 in range(2):
  for j1 in range(2):
   for b in range(m):
    q=reduce(xor,(ww[z]for z,t in enumerate(raw)if int(t['u'][i][j0])*int(t['v'][j1][b])),0)
    assert q==((1<<(i*m+b))if j0==j1 else 0);n+=1
print('Brent coefficients',n)
