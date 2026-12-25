import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coupled import *
from defect import *

def reducev(x,B):
 for b in B:
  if x>>(b.bit_length()-1)&1:x^=b
 return x

def kernelimg(pairs):
 # span of payloads whose first component sums to zero
 bb={};K=[]
 for a,b in pairs:
  while a:
   i=a.bit_length()-1
   if i in bb:a^=bb[i][0];b^=bb[i][1]
   else:bb[i]=(a,b);break
  if not a:K.append(b)
 return basis(K)

def part(x,h,tw,out_tw=True):
 if out_tw:return sum(((x>>(h*i))&((1<<tw)-1))<<(tw*i)for i in range(3))
 return sum(((x>>(h*i+tw))&((1<<(h-tw))-1))<<((h-tw)*i)for i in range(3))

def embed(x,h,tw):return sum(((x>>(tw*i))&((1<<tw)-1))<<(h*i)for i in range(3))

def fbound(j):return (0,1,3)[j] if j<=2 else (2*j-1 if j<=11 else (24 if j==12 else (26 if j==13 else 27)))
# IH: for j=12, residual m=2 rank11 => 69-36-11=22, j13 residual m=1 rank6=>24
# use loose bound above for j>=12 (not needed for small cuts; safe upper)
def cutdim(Ds,cut,h):
 cut=basis(cut);dim=0;lab=[];n=3*h;M=(1<<n)-1
 for D in Ds:
  F=kernelimg((sum(reducev((x>>(n*j))&M,cut)<<(n*j)for j in range(3)),x)for x in D)
  dim+=len(F);lab += [v>>(3*n)for v in F]
 return dim-rank(lab)

def pure_overlap(G,h,k):
 dd=0;VV=[]
 for B,D,RV,pr in G:
  for p,Q in enumerate(B,1):dd+=len(Q);VV.extend(tn(p,x,3*h)for x in Q)
 return dd-rank(VV)<=3*k

def common(a,ls,h,name,k,s,W,stats):
 # exact chief twist direction and P budget when h=5,k=0; for larger cases only safe necessary bounds
 _,d,ga,gb,n0=next(m for m in coefficient_models(a,h)if m[0]==name);tw=h-n0
 graphs=[]
 for c in range(3):
  g=localgraphs(ls[c],coeff(a,ga,gb,c),h,a[3][c]-a[4][c],a[3][c],k,rbar_table(a[0],a[1],a[5][c]),tw,c==2)
  if not g:return False
  graphs.append(g)
 a0=0;omega=0
 if name=='one':
  C=coeff(a,(1,1,1),(0,0,0),0)
  ns=[sum(v<<j for j,v in enumerate(C[t]))for t in (1,2)]
  a0=next(p for p in range(1,8)if all(not par(p&n)for n in ns))
  omega=sum(key_twist(a[0],a[1],a[7],a[8],a[9],j) not in (0,tn(a0,1,2))for j in s)
 for G in itertools.product(*graphs):
  # constants normalized only in color2; all possibilities of colors0/1 retained.
  if not pure_overlap(G,h,k):stats['pure']+=1;continue
  rr=basis(x&((1<<(3*h))-1)for _,_,R,_ in G for x in R)
  lowtw=kernelimg((part(x,h,tw,False),part(x,h,tw,True))for x in rr)
  cod=3*h-14+k
  if len(lowtw)>3*tw-cod:stats['lowrank']+=1;continue
  if any(rank(reducev(x,lowtw)for x in B)<cod for B in W):stats['defectjoint']+=1;continue
  # all forced relation images reside in U; also common cuts on their right spaces.
  Ds=[g[1] for g in G]
  # cut through forced low twist image, full graph right span, individual image right line and pairs
  cuts={basis(rr),basis(embed(x,h,tw)for x in lowtw)}
  for _,_,_,pr in G:
   cuts.add(basis(x for _,x,_ in pr))
   cuts.update((x,)for _,x,_ in pr if x)
  prrights={x for _,_,_,pr in G for _,x,_ in pr if x}
  # test all two independent observed directions; tensors in common cuts satisfy nullsum labels.
  if len(prrights)<=25:cuts.update(basis((x,y))for x,y in itertools.combinations(sorted(prrights),2))
  bad=False
  for cut in cuts:
   j=len(cut)+k
   if j>=14:continue
   if cutdim(Ds,cut,h)>fbound(j):bad=True;break
  if bad:stats['cut']+=1;continue
  # For type (3,1), k=0, omega=0: equality in P including simultaneous twist intersection.
  if name=='one' and h==5 and k==0 and omega==0:
   # U has codim1 and A0⊗J not subset of U by KM. Hence dim(U∩A0J)=1.
   # lower image hules overlap at least sum dim-rank; T∩sum lower hules likewise.
   Bs=[basis(v&((1<<(9*h))-1)for v in D)for D in Ds];S=basis(v for B in Bs for v in B)
   delta=sum(map(len,Bs))-len(S)
   T=basis(tn(p,tn(a0,j,h),3*h)for p in (1,2,4)for j in (1,2))
   it=len(S)+len(T)-rank(S+T)
   if delta+it>1:stats['P']+=1;continue
  stats['pass']+=1;return True
 return False

def main():
 ms=dict(masks());C=collections.Counter();R=[];sub=[];branches=collections.Counter();ks=collections.Counter();cache={}
 for l in open(BASE/'work'/'defect-selections.jsonl'):
  i,rs=json.loads(l);a=ms[i];rem=[]
  for h,name,k,s0,W0 in rs:
   s=tuple(s0);W=tuple(tuple(v)for v in W0)
   ls=tuple(relation_patterns(a,s,c)for c in range(3));key=(tuple(a[:3]),tuple(a[3]),tuple(a[4]),tuple(a[5]),a[7],a[8],a[9],ls,h,name,k,s,W)
   if key not in cache:cache[key]=common(a,ls,h,name,k,s,W,C)
   if cache[key]:rem.append((h,name,k,s,W))
  if rem:
   R.append((i,a));sub.append((i,rem));branches[(a[0]==a[1],max(a[8:10])>1)]+=1;ks[tuple(sorted({(x[0],x[1],x[2])for x in rem}))]+=1
  if i%50==0:print('progress',i,len(R),C,flush=True)
 print('filter',C,'rest',len(R),'branches',branches,'selection-branches',sum(len(v)for i,v in sub),'k cases',ks)
 with open(BASE/'work'/'global-rest.jsonl','w')as f:
  for i,a in R:print(json.dumps([i,a],separators=(',',':')),file=f)
 with open(BASE/'work'/'global-selections.jsonl','w')as f:
  for i,rs in sub:print(json.dumps([i,rs],separators=(',',':')),file=f)
if __name__=='__main__':main()
