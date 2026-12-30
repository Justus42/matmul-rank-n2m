import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from inputs import *
from pathlib import Path
from itertools import product
def read(fn):
 a=iter(map(int,Path(fn).read_text().split()));get=lambda n:tuple(next(a)for _ in range(n))
 i,ix,jx,k,n,nh,du,ng,ni,ne,nmu=get(11);bs=get(3);gs=get(3);chunks=get(nh);MP=get(7);G=[(get(3),get(5))for _ in range(ng)]
 MU=[get(5)for _ in range(nmu)];I=[get(3)for _ in range(ni)];ec=[get(45)for _ in range(ne)];s=get(1)[0];S=get(s)
 Y=[(get(2),get(15),get(15))for _ in range(2)];V=[(get(3),get(15),get(15))for _ in range(ne)]
 ts=get(3);rmub=[];blocks=[]
 for c in range(3):
  rmub.append([get(5)for _ in PTS]);blocks.append([[get(15)for _ in PTS]for j in range(ne)])
 return i,ix,jx,k,n,nh,du,ng,ni,ne,nmu,bs,gs,chunks,MP,G,MU,I,ec,S,Y,V,ts,rmub,blocks
def scan(fn,cap=14,mut=False):
 i,ix,jx,k,n,nh,du,ng,ni,ne,nmu,bs,gs,chunks,MP,G,MU,I,ec,S,Y,V,ts,rmub,blocks=read(fn)
 J=basis(set.intersection(*(set(v for v in range(32)if m>>v&1)for m in MP)))
 allin=all(not rem(v,J)for p,q,v in I)
 # All symbolic degrees jointly projected into quotient by J*. For models
 # with numerous non-J coordinates use the safe cap (do not exclude).
 def pr(x):return reduce(xor,(rem((x>>(5*a))&31,J)<<(5*a)for a in range((x.bit_length()+4)//5)),0)
 vals=[(len(v),v)for (c,P,d),v in G]+[(5,v)for R in rmub for v in R]+[(15,v)for c in blocks for H in c for v in H]
 off=0;cols=[0]*(n+1)
 for w,v in vals:
  for j in range(n+1):
   x=pr(bits(a>>j&1 for a in v));cols[j]|=x<<off
  off+=w
 B=basis(cols[1:])
 if len(B)>cap:return 'cap',len(B),allin,None
 slack=[2*bs[c]-3*gs[c]+3*ts[c]+sum(not (p,q,p^q)[c]for (p,q),_,_ in Y)-17 for c in range(3)]
 def lp(P,mu,v):
  mu=basis((mu,));return reduce(xor,(tensor(rem(1<<a,(P,)),rem((v>>(5*a))&31,mu),5)for a in range(3)),0)
 H=Counter();wit=None
 for x in span(B):
  y=x^cols[0];F=[[[]for _ in PTS]for _ in range(3)]
  for (c,P,d),v in G:F[c][P-1].append(y&31);y>>=5
  mus=[[0]*7 for c in range(3)]
  for c in range(3):
   for j in range(7):mus[c][j]=y&31;y>>=5
  B0=[[[]for _ in PTS]for c in range(3)]
  for c in range(3):
   for j in range(ne):
    for P in PTS:B0[c][P-1].append(y&32767);y>>=15
  assert y==0
  loss=[]
  for c in range(3):
   cost=0
   for P in PTS:
    mu=mus[c][P-1];d=rank(rem(v,basis((mu,)))for v in F[c][P-1])
    D=[lp(P,mu,v)for v in B0[c][P-1]]
    if not allin:
     for p,q,v in I:
      if (p,q,p^q)[c]==P:D.append(lp(P,mu,tensor((q,p,q)[c],rem(v,J),5)))
    cost+=max(0,2*d-rank(D))
   loss.append(cost)
  H[tuple(loss)]+=1
  if all(a<=b for a,b in zip(loss,slack)):wit=(x,loss,slack);break
 return 'pass' if wit else 'fall',len(B),allin,(sorted(H.items()),wit)
if __name__=='__main__':
 H=Counter();forms=defaultdict(list)
 for fn in sorted(Path('data').glob('*.txt'),key=lambda f:tuple(map(int,f.stem.split('_')))):
  i=int(fn.stem.split('_')[0]);k=read(fn)[3]
  # preserve first family order
 for k in (1,0):
  for fn in sorted(Path('data').glob('*.txt'),key=lambda f:tuple(map(int,f.stem.split('_')))):
   if read(fn)[3]!=k:continue
   i=int(fn.stem.split('_')[0]);out=scan(fn);H[k,out[0],out[1],out[2]]+=1;forms[k,i].append(out[0])
   print(fn.name,k,*out,flush=True)
 for (k,i),rs in forms.items():H[k,'forms closed' if all(x=='fall'for x in rs)else 'forms rest']+=1
 print('TOTAL',sorted(H.items(),key=str))
