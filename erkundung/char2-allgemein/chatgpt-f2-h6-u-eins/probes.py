import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from card import *
import json,random
def dot(x,y):return (x&y).bit_count()&1
def null(B,d):
 B=basis(B);piv={v.bit_length()-1 for v in B};out=[]
 for j in range(d):
  if j in piv:continue
  x=1<<j
  for v in reversed(B):
   if dot(x,v):x^=1<<(v.bit_length()-1)
  out.append(x)
 return tuple(out)
def inter(B,C,d):return null((*null(B,d),*null(C,d)),d)
def test79():
 raw=json.load(open(os.path.join(os.path.dirname(__file__),'pappus79.json')))['summanden'];m=16;E=48
 num=lambda L:sum(int(v)<<j for j,v in enumerate(L))
 T=[]
 for t in raw:
  p,q=(num(t['u'][j][c]for j in range(3))for c in range(2))
  x,y=(num(t['v'][c])for c in range(2));w=num(t['w'][a][b]for a in range(3)for b in range(m));T.append((p,q,x,y,w))
 for i,a,b,j in product(range(3),range(2),range(2),range(m)):
  v=reduce(xor,(w for p,q,x,y,w in T if (p,q)[a]>>i&1 and (x,y)[b]>>j&1),0)
  assert v==((1<<(i*m+j))if a==b else 0)
 T=[(p,q,y,x,w)for p,q,x,y,w in T]
 V=basis(tensor(p,x,m)|(tensor(q,y,m)<<E)|(tensor(p^q,x^y,m)<<(2*E))for p,q,x,y,_ in T)
 B=[basis(v>>(c*E)for v in inter(V,[1<<(c*E+j)for j in range(E)],3*E))for c in range(3)]
 G=[]
 for c in range(3):
  hv=null(B[c],E);G.append([null([reduce(xor,((a>>(i*m))&65535 for i in range(3)if P>>i&1),0)for a in hv],m)for P in PTS])
 O=[(p,q,x,y)for p,q,x,y,_ in T if p and q and p!=q];assert len(O)==17 and sum(map(len,B))==31
 # direct independent check of actual 79er scalar projected price, no H6-specific assumptions.
 hist=Counter()
 for eta in [1<<j for j in range(m)]+[(1<<i)^(1<<j)for i,j in combinations(range(m),2)]:
  for c in range(3):
   Eflags=[any(dot(eta,w)for w in H)for H in G[c]]
   cols=[]
   for p,q,x,y in O:
    P=(p,q,p^q)[c];w=(x,y,x^y)[c]
    assert not rem(w,basis(G[c][P-1]))
    v=rem((q,p,q)[c],(P,)) if dot(eta,w)else 0
    assert not v or Eflags[P-1]
    cols.append(v<<(3*(P-1)))
   d=2*sum(Eflags)-rank(cols);sig=2*len(B[c])-17;assert d<=sig
   hist[c,d,sig]+=1
 print('79er: 192 Brent entries; scalar prices',sum(hist.values()),'hist',sorted(hist.items()))
def shiftcheck():
 R=random.Random(8172);count=0;bad=0
 # Lift both reference representatives by pure shifts; corrected path and cross classes
 # must stay unchanged modulo maximal squares and inactive crosses.
 h=3
 S=basis(tensor(P,tensor(P,v,h),3*h)for P in PTS for v in (1,2,4))
 I=basis((*S,*(tensor(q,tensor(p,v,h),3*h)for p in PTS for q in PTS if p!=q for v in (1,2,4))))
 for _ in range(500):
  p,q=R.sample(list(PTS),2);Q,Rr=R.sample(list(PTS),2);P=R.randrange(1,8)
  a,b,x,y,z,w=[R.randrange(1<<9)for _ in range(6)]
  t=R.randrange(1,4);nu=R.randrange(8);nr=R.randrange(8);s1,s2=R.randrange(8),R.randrange(8)
  # Y p=q=P (null colour 2), Omega ref=(Q,Rr)
  for c in range(3):
   pts=(p,q,p^q);ref=(Q,Rr,Q^Rr);Y=(P,P,0)
   v=(a,b,a^b)[c];vr=(x,y,x^y)[c];vy=(z,w,z^w)[c]
   v2=v^tensor(pts[c],nu,h);vr2=vr^tensor(ref[c],nr,h);vy2=vy^tensor(P,(s1,s2,s1^s2)[c],h)
   C=tensor(pts[c],v,3*h)^(tensor(Y[c],vy,3*h)if t&1 else 0)^(tensor(ref[c],vr,3*h)if t&2 else 0)
   G=tensor(pts[c],v2,3*h)^(tensor(Y[c],vy2,3*h)if t&1 else 0)^(tensor(ref[c],vr2,3*h)if t&2 else 0)
   assert not rem(C^G,S);count+=1
  v=tensor(q,a^b,3*h)^(tensor(P,z^w,3*h)if t&1 else 0)^(tensor(Rr,x^y,3*h)if t&2 else 0)
  u=tensor(q,a^b^tensor(p^q,nu,h),3*h)^(tensor(P,z^w^tensor(P,s1^s2,h),3*h)if t&1 else 0)^(tensor(Rr,x^y^tensor(Q^Rr,nr,h),3*h)if t&2 else 0)
  assert not rem(v^u,I)
  if t&2 and rem(tensor(Q,x,3*h),S):bad+=1
 assert bad
 print('joint lift changes:',count,'path differences and 500 corrected crosses; missing Omega correction can be nonzero',bad)
 # explicit false premise: eta does not descend through a vector it detects
 assert dot(1,1)==1 and rem(1,(1,))==0
 print('mutant nonzero eta(mu): quotient is not well-defined')
if __name__=='__main__':test79();shiftcheck()
# End of controls.
