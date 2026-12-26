import sys,itertools,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import bas,rank,red,tn,par,ckrow
from uone import vals,spaces
from collections import Counter,defaultdict
BASE=Path(__file__).resolve().parents[1]
# GL3 and S3; each relation support is marked. First-stage line reps are already GL3 complete.
GL=[]
for a,b,c in itertools.product(range(1,8),repeat=3):
 if rank((a,b,c))==3:GL.append(tuple((a if p&1 else 0)^(b if p&2 else 0)^(c if p&4 else 0)for p in range(8)))
PERM=tuple(itertools.permutations(range(3)))
OR=tuple((p,q,p^q)for p in range(1,8)for q in range(1,8)if p!=q)
def canon(pat,m):
 # normalize support separately from complement; lexicographic orientation multiset.
 return min((tuple(sorted(tuple(g[t[c]]for c in s)for t in pat[:m])),tuple(sorted(tuple(g[t[c]]for c in s)for t in pat[m:])))for g in GL for s in PERM)
def orbit_patterns():
 seen=set();reps=[]
 for m in (9,10):
  sup=[];seen_s=set()
  for line in open(BASE/'ref'/f'pattern{m}.txt'):
   pat=tuple(tuple(map(int,t))for t in line.split());p=canon(pat,m)[0]
   if p not in seen_s:seen_s.add(p);sup.append(p)
  for p in sup:
   stabilizer=tuple((g,s)for g in GL for s in PERM if tuple(sorted(tuple(g[t[c]]for c in s)for t in p))==p)
   for extra in itertools.combinations_with_replacement(OR,10-m):
    z=tuple(sorted(extra))
    if z!=min(tuple(sorted(tuple(g[t[c]]for c in s)for t in z))for g,s in stabilizer):continue
    reps.append((m,p+z))
  print('relation',m,'support-orbits',len(sup),'extended-orbits',sum(a[0]==m for a in reps),flush=True)
 return reps
# quotient linear coordinates: retain every nonpivot bit
# raw X0 universal group relation on 2m independent symbols; projected coefficient quotient on 11 symbols.
def quotient(B,n):
 f=tuple(j for j in range(n)if j not in {x.bit_length()-1 for x in B})
 return lambda v:sum(((red(v,B)>>j)&1)<<i for i,j in enumerate(f))
def prepare(m,pat):
 g=[0]*21;raw=[0]*21
 for i,p in enumerate(pat[:m]):
  for c,v in enumerate(p):
   g[c*7+v-1]^=1<<i;raw[c*7+v-1]^=(1,2,3)[c]<<(2*i)
 B=bas(g);BR=bas(raw);d=10-len(B);r=20-len(BR)
 q=quotient(B,10);qr=quotient(BR,20)
 return d,r,tuple(q(1<<i)for i in range(10)),tuple((qr(1<<(2*i)),qr(2<<(2*i)))for i in range(10))
def kernelmaps(X,Y,imdim,rdim):
 # map from universal right space to image; affine lift up to a single common shear.
 B={};K=[]
 for x,y in zip(X,Y):
  while y:
   j=y.bit_length()-1
   if j in B:y^=B[j][1];x^=B[j][0]
   else:B[j]=(x,y);break
  if not y:K.append(x)
 K=bas(K);assert len(K)==rdim-len(B)
 # fix basis x of independent images, and use dual linear forms on K.
 row=bas(tuple(x for x,y in B.values())+K);assert len(row)==rdim
 # Build coefficients relative to basis of [section | kernel]
 bb={}
 for i,x in enumerate(tuple(x for x,y in B.values())+K):
  s=1<<i
  while x:
   j=x.bit_length()-1
   if j in bb:x^=bb[j][0];s^=bb[j][1]
   else:bb[j]=(x,s);break
 def co(x):
  s=0
  while x:
   j=x.bit_length()-1;x^=bb[j][0];s^=bb[j][1]
  return s>>len(B)
 return len(K),tuple(co(x)for x in X)
def geometry(pat,vs,X,dim,k):
 G=[[]for _ in range(21)];C=[];pair=[];gr=[];rights=[]
 for i,(p,q,r) in enumerate(pat):
  x,y=X[2*i:2*i+2];z=x^y
  if not x or not y or not z:return 'zero',None
  rights.extend((x,y));pair.append(x|(y<<dim));C.append(tn(q,x,dim))
  z0=0
  for c,(p,v)in enumerate(zip((p,q,r),(x,y,z))):
   G[c*7+p-1].append(v);z0|=v<<(dim*(c*7+p-1))
  gr.append(z0)
 if rank(gr)!=9:return 'group',None
 G=tuple(bas(g)for g in G);b=sum(map(len,G));r=rank(rights)
 if b-r not in (9,10) or not 9<=r<=14 or (r<=11 and b>2*r-1) or (r==12 and b>22) or (r==13 and b>24) or b>24:return 'sat',None
 # f1: same right cannot appear in different groups
 seen=set()
 for V in G:
  S=set(vals(V))-{0}
  if seen&S:return 'f1',None
  seen|=S
 PT=tuple(tn(i%7+1,v,dim)for i,T in enumerate(G)for v in T)
 if rank(PT)!=b:return 'direct',None
 if rank(PT+tuple(C))!=b+10:return 'K4',None
 bcs=tuple(sum(map(len,G[7*c:7*c+7]))for c in range(3));wcs=tuple(rank(v for T in G[7*c:7*c+7]for v in T)for c in range(3));dc=tuple(x-y for x,y in zip(bcs,wcs))
 if not 9-sum(dc)<=rank(pair)<=min(9,10-sum(dc)):return 'pair',None
 # All width cut prices, for every sum of point-group subspaces (later refines).
 # r bound from saturation; exact color surplus preserved by independent pure extension.
 if any(x>1 for x in dc)or sum(dc)>1:return 'surplus',None
 return 'pass',(G,bcs,wcs,r,dc,tuple(C),tuple(PT))

def main():
 ct=Counter();out=[];seen=set();hist=Counter();pats=orbit_patterns()
 for m,pat in pats:
  d,r,nu,raw=prepare(m,pat);XX=tuple(x for v in raw for x in v)
  for Kdim in range(d+1):
   dim=d-Kdim
   if dim>5 or 3*dim+1<9:continue
   for K in spaces(d,Kdim):
    q=quotient(K,d);vs=tuple(q(x)for x in nu)
    if not all(vs):ct['nu-zero']+=1;continue
    YY=tuple(tn(p,v,dim)for t,v in zip(pat,vs)for p in t[:2]);j=rank(YY)
    if j<8:ct['image-width']+=1;continue
    e,LL=kernelmaps(XX,YY,3*dim,r)
    for k in (0,1):
     if j+k<9:continue
     for f in range(1<<e)if k else (0,):
      X=tuple(y|(par(f&l)<<(3*dim))for y,l in zip(YY,LL));rs,dat=geometry(pat,vs,X,3*dim+k,k);ct[(k,rs)]+=1
      if dat is None:continue
      G,b,w,j,dc,C,PT=dat
      rec=(m,pat,dim,vs,k,X,b,w,j,dc)
      out.append(rec);hist[(k,m,tuple(sorted(b)),tuple(sorted(dc)),j,dim)]+=1
 print('checks',dict(sorted(ct.items(),key=str)),flush=True)
 print('counts',len(out),flush=True)
 for key,n in sorted(hist.items()):print(key,n)
 with open(BASE/'ref'/'relation10.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
