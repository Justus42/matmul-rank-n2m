# independent literal lift of the deliberate false-b witness.
from refine import load
from mu import basis,red,cross,dot,prod,pm,W
from sat8 import solve_cols,ker
from field import ker_col
shapes,cards,meta=load()
idx,mid,mi,ll=36,0,26,23
si,mode,k,rows=cards[idx];name,pts,ids,n,mm=shapes[si]
nx,R=mm[mi]
codes,cb,p,d,b,keys=meta[idx][mid]
f=7-len(pts)
shift=3*f;mask=(1<<nx)-1
G=[]
for i in range(f):G.append([1<<(3*i+j) for j in range(3)])
for a,i in zip(pts,ids):G.append([((a>>j)&1)<<(shift+i) for j in range(3)])
def gap(a,x,y,g):
 v=sum(dot(z,x)<<j for j,z in enumerate(g));w=sum(dot(z,y)<<j for j,z in enumerate(g))
 return cross(a&7,v)|((cross(a&7,w)^cross(a>>3,v))<<3)|(cross(a>>3,w)<<6)
def val(a,xy):
 x,y=xy&mask,xy>>nx
 v=sum(dot(r,x)<<j for j,r in enumerate(R))|sum(dot(r,y)<<(len(R)+j) for j,r in enumerate(R))
 return v|sum(gap(a,x,y,g)<<(2*len(R)+9*j) for j,g in enumerate(G))|(((x>>shift)|(y>>shift)<<n)<<(2*len(R)+63))
def lift(a,b,want,proj):
 C=[val(a,1<<i) for i in range(2*nx)]
 if proj:
  t=sum(w<<(2*len(R)+9*j) for j,w in enumerate(want))|(b<<(2*len(R)+63))
 else:
  C=[z&((1<<(2*len(R)+63))-1) for z in C]
  t=sum(w<<(2*len(R)+9*j) for j,w in enumerate(want))
 v=solve_cols(C,t)
 if v is None:return None,[]
 return v,ker_col(C)
sp={0,40,192,232,325,365,389,429}
Yb=basis([d,d<<3])
KK=[red(t,Yb)|(t2<<6) for t,t2 in keys]
out=[];live=[]
for a in range(1,64):
 omega=bool(cross(a&7,a>>3))
 v,K=lift(a,0,[0]*7,omega)
 assert v==0
 out.extend(prod(a,z,nx) for z in K)
for (a,b,*ww),key in zip(rows,KK):
 if key not in sp:continue
 q=ll;P=[]
 for i in range(f):P.append(ww[q%k]);q//=k
 P += [W(a,b,pts,ids,n)>>(9*i)&511 for i in range(len(pts))]
 v,K=lift(a,b,P,True)
 if v is None:continue
 assert val(a,v)==sum(w<<(2*len(R)+9*j) for j,w in enumerate(P))|(b<<(2*len(R)+63))
 out.extend(prod(a,z,nx) for z in [v]+[v^h for h in K])
 if cross(a&7,a>>3):live.append((a,key))
B=basis(out)
Ts=[prod(1<<j,x<<nx,nx)^prod(1<<(j+3),x,nx) for x in ker(R,nx) for j in range(3)]
assert all(red(t,B)==0 for t in Ts)
gen=list(basis(k for a,k in live).values());assert set(sp)==set(__import__('sat8').span(gen))
rr=[]
for a,k in live:
 c=solve_cols(gen,k);assert c is not None
 for x in (a&7,a>>3):rr.append(sum(c<<(len(gen)*j) for j in range(3) if x>>j&1))
bv=3*len(gen)-len(basis(rr));assert bv>0
print('independent mutant literal lift',len(Ts),'targets',len(B),'product rank',len(live),'active row types','visible b',bv)
