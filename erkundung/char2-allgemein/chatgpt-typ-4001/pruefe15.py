from itertools import permutations, combinations,product
from collections import Counter
import subprocess
from functools import lru_cache

def red(B,v):
 for i in sorted(B,reverse=True):
  if v>>i&1:v^=B[i]
 return v
def add(B,v):
 v=red(B,v)
 if v:B[v.bit_length()-1]=v;return 1
 return 0
def basis(vs):
 B={}
 for v in vs:add(B,v)
 return B
def kernel(vs):
 B={};tags={};out=[]
 for i,w in enumerate(vs):
  t=1<<i
  while w:
   j=w.bit_length()-1
   if j in B:w^=B[j];t^=tags[j]
   else:B[j]=w;tags[j]=t;break
  if not w:out.append(t)
 return out
def xs(vals):
 x=0
 for v in vals:x^=v
 return x
def ten(p,v,n):return xs(v<<(j*n) for j in range(3) if p>>j&1)
def line(f):return tuple(sorted(f))
def norm(f):return next(p for p in range(1,8) if all((t&p).bit_count()%2==0 for t in f))
def tensordata(F,V,n):
 b=basis(ten(p,V[t][c],n) for t,f in enumerate(F) for c,p in enumerate(f))
 d=len(b);nc=sum(add(b,ten(f[1],V[t][0],n)) for t,f in enumerate(F))
 return d,nc
L=sorted({tuple(sorted((p,q,p^q))) for p,q in combinations(range(1,8),2)})
frames=[(p,q,p^q) for p in range(1,8) for q in range(1,8) if q!=p]
@lru_cache(None)
def loadframes(H):
 return tuple(tuple(int(x) for x in l.split()) for l in subprocess.check_output(['./frames',*map(str,H)], text=True).splitlines())

def part(a,lo=1):
 if not a:yield ()
 else:
  for i in range(lo,a+1):
   for t in part(a-i,i):yield (i,)+t

@lru_cache(None)
def project(q,req,rr,ww,ds,widths):
 for a in product(*(range(1,min(q,b-c)+1) for b,c in zip(ww,widths))):
  if min(a[i]+a[j] for i,j in combinations(range(3),2))<q:continue
  L=sum(a)-q
  if (1<<L)-1<req:continue
  if any(rr[c]-ds[c]+3*(L-a[c])<req for c in range(3)):continue
  # The right-value subspaces at the points in a full-right-rank color
  # are direct in the quotient. Count possible classes color by color.
  reject=False
  for c in (1,2):
   if rr[c]-ds[c]!=a[c]:continue
   other=min(a[i] for i in range(3) if i!=c)
   cap=max(sum(min(other,d+L-a[c],((1<<d)-1)*(1<<(L-a[c]))) for d in pp) for pp in part(a[c]))
   if cap<req:reject=True;break
  if not reject:return True
 return False

def highkernels(fs,V,n,K,maxd):
 # Every real kernel is contained in the common kernel of at least
 # three independent scalar patterns when n>=12 and wT>=12.
 eq={}
 def val(i):
  ac=sum(((b>>i)&1)<<j for j,b in enumerate(K))
  return ac
 for t,f in enumerate(fs):
  for c in range(2):
   x=V[t][c]; y=ten(f[c],val(t),len(K))
   while x:
    i=x.bit_length()-1
    if i not in eq: eq[i]=(x,y);break
    z,w=eq[i]; x^=z; y^=w
   if not x:assert not y
 assert len(eq)==n
 out=[[0]]
 for i in range(n):
  x=1<<i;y=0
  while x:
   z,w=eq[x.bit_length()-1];x^=z;y^=w
  out[0].append(y)
 ys=out[0][1:]
 triples=set()
 for a,b,c in combinations(range(1,1<<len(K)),3):
  C=(a,b,c,a^b,a^c,b^c,a^b^c)
  if min(C):triples.add(tuple(sorted(C))[:7])
 seen={(0,0)}
 for cc in triples:
  a,b,c=next(t for t in combinations(cc,3) if t[0]^t[1]^t[2])
  signs=[sum(((y>>(j*len(K)) & u).bit_count()%2)<<(3*k+j)
             for k,u in enumerate((a,b,c)) for j in range(3)) for y in ys]
  B=kernel(signs)
  els=[0]
  for x in B:els+=[v^x for v in els]
  for v in els[1:]:seen.add((v,0))
  if maxd>=2:
   for v,w in combinations(els[1:],2):
    a0,b0,_=sorted((v,w,v^w));seen.add((a0,b0))
 return sorted(seen)

any_rest=False
def extend_three(fs,R,rr,ww,aa,alpha,kap):
 """Exact four-site extension given the full evaluation on W^T.
 Add one right basis vector in ker(E) (row rank 12 on W^T already).
 """
 eq={}
 for t,f in enumerate(fs):
  for c in range(2):
   x=R[t][c]; y=ten(f[c],aa[t],kap)
   while x:
    i=x.bit_length()-1
    if i not in eq: eq[i]=(x,y);break
    z,v=eq[i]; x^=z; y^=v
   if not x:assert not y
 assert len(eq)==14
 targets={}
 for p in range(1,8):targets[ten(p,alpha,kap)]=p
 els=[0]
 for i in range(14):
  x=1<<i;y=0
  while x:
   z,v=eq[x.bit_length()-1];x^=z;y^=v
  els += [v^y for v in els]
 pre={p:[x for i,e in enumerate(els) if targets.get(e)==p
               for x in (i, i^(1<<14))] for p in range(1,8)}
 assert all(len(v)==8 for v in pre.values())
 g={}
 for t,f in enumerate(fs):
  for c,p in enumerate(f):g.setdefault((c,p),[]).append(R[t][c])
 G={k:basis(v) for k,v in g.items()}
 opts=[]
 for p in (1,2,3):
  vs={0}
  for x in g[0,p]:vs|={v^x for v in vs}
  opts.append(sorted(vs&set(pre[p])))

 stats=Counter()
 def walk(vs,j,G0,extra,loads):
  if j==4:
   stats['ordinary-lift']+=1
   F=fs+tuple(t[0] for t in extra)
   U=R+list(t[1] for t in extra)
   rs=tuple(len(basis(ten(f[c],r[c],15) for f,r in zip(F,U))) for c in range(3))
   if rs!=rr:return
   ws=tuple(len(basis(r[c] for r in U)) for c in range(3))
   if ws!=ww:return
   stats['color-lift']+=1
   if tensordata(F,U,15)==(29,16):
    stats['class-lift']+=1
   return
  p=4+j
  for q in range(1,8):
   if p==q:continue
   r=p^q
   for u1 in pre[q]:
    u2=vs[j]^u1
    assert u2 in pre[r]
    k1=(1,q);k2=(2,r)
    B1=G0.get(k1,{}).copy();B2=G0.get(k2,{}).copy()
    a1=loads[0]+add(B1,u1);a2=loads[1]+add(B2,u2)
    if a1>rr[1] or a2>rr[2]:continue
    D=G0.copy();D[k1]=B1;D[k2]=B2
    walk(vs,j+1,D,extra+[((p,q,r),(vs[j],u1,u2))],(a1,a2))
 for a,b,c in product(*opts):
  tr=a^b^c
  for d in pre[4]:
   vs=(d,d^a^tr,d^b^tr,d^a^b)
   if len(set((a,b,c,*vs)))<7 or not all(vs):continue
   stats['affine-lift']+=1
   walk(vs,0,G,[],(8,8))
 return stats

def run(m,rr,ww,maxP,reps):
 global any_rest
 for H in reps:
  cnt=Counter();hist=Counter()
  cand=[f for f in frames if f[0] in H]
  maxN=m+1-max(0,6-maxP)
  for N in range(9,maxN+1):
   for inds in loadframes(H):
    if len(inds)!=N:continue
    fs=tuple(cand[i] for i in inds)
    if len(set(map(line,fs)))<6:continue
    G={}
    for t,f in enumerate(fs):
     for i,p in enumerate(f):G.setdefault((i,p),[]).append(t)
    S=tuple(sum(i==j for i,p in G) for j in range(3))
    if S[0]!=maxP or min(map(len,G.values()))<2 or sum(S)>N+1:continue
    cnt['frame']+=1
    K=kernel([sum(1<<j for j,g in enumerate(G.values()) if i in g) for i in range(N)])
    kap=len(K)
    if 3*kap+m-N<12:cnt['H-rank-quotient']+=1;continue
    unrestricted= len(basis(ten(norm(f),sum(((k>>i)&1)<<j for j,k in enumerate(K)),kap) for i,f in enumerate(fs)))
    if unrestricted+(m+1-N)<12:cnt['normal']+=1;continue
    raw=lambda t,c:(1,2,3)[c]<<(2*t)
    Q=basis(xs(raw(t,c) for t in g) for (c,p),g in G.items())
    coord=[i for i in range(2*N) if i not in Q];n=len(coord)
    def dense(v):
     v=red(Q,v);return sum(((v>>j)&1)<<i for i,j in enumerate(coord))
    V=[tuple(dense(raw(t,c)) for c in range(3)) for t in range(N)]
    if tensordata(fs,V,n)[1]!=N:cnt['class']+=1;continue
    if n<N:cnt['dimension']+=1;continue
    if N==14:
     assert maxP==4
     cnt["six-point-saturation"]+=1;continue
    if n>N+1:
     assert (N,n)==(12,14)
     choices=highkernels(fs,V,n,K,n-N)
     cnt['high-nullity']+=1
     cnt['high-choices']+=len(choices)
    else:
     cnt['small-nullity']+=1
     choices=[(v,0) for v in range(1<<n)] if n>N else [(0,0)]
    for v,u in choices:
     BQ=basis(x for x in (v,u) if x)
     R=[tuple(red(BQ,x) for x in t) for t in V]
     d={(c,p):len(basis(R[t][c] for t in g)) for (c,p),g in G.items()}
     if any(2*d[k]<len(g) for k,g in G.items()) or sum(len(g)-d[k] for k,g in G.items() if k[0]==0)>m-rr[0]:continue
     ds=tuple(sum(v for (c,p),v in d.items() if c==i) for i in range(3))
     if any(a>b+(i==0) for i,(a,b) in enumerate(zip(ds,rr))):continue
     widths=tuple(len(basis(r[c] for r in R)) for c in range(3))
     wT=n-len(BQ)
     if any(w>ceil or w+(m+1-N)<ceil for w,ceil in zip(widths,ww)):continue
     if any(wT+ww[i]+ww[j]-widths[i]-widths[j]<m for i,j in combinations(range(3),2)):continue
     if tensordata(fs,R,n)!=(sum(ds),N):continue
     # Constraints on H's scalar values on the marked terms: both independent right values per term.
     qrows=[R[t][c] for t in range(N) for c in range(2)]
     rightrels=kernel(qrows)
     scalar_rows=[]
     for j in rightrels:
      v3=[0,0,0]
      for t,f in enumerate(fs):
       for c in range(2):
        if j>>(2*t+c)&1:
         for h in range(3):
          if f[c]>>h&1:v3[h]^=1<<t
      scalar_rows+=v3
     B=kernel([sum(((v>>i)&1)<<j for j,v in enumerate(scalar_rows)) for i in range(N)])
     ac=[sum(((b>>i)&1)<<j for j,b in enumerate(B)) for i in range(N)]
     maxH=len(basis(ten(f[c],ac[t],len(B)) for t,f in enumerate(fs) for c in (0,1)))
     if maxH+m-wT<12:cnt['H-rank-realized']+=1;continue
     maxZ=len(basis(ten(norm(f),ac[t],len(B)) for t,f in enumerate(fs)))
     if maxZ+(m+1-N)<12:cnt['Z-rank-realized']+=1;continue
     q=m-wT
     req=3*q-(sum(rr)-sum(ds))
     # e.g. for three lines at q=2 only a single nonzero tuple is available.
     if req>0 and not project(q,req,rr,ww,ds,widths):
      cnt['quotient-class-cap']+=1;continue
     if N==9 and wT==9 and ds==widths and tuple(ww[i]-widths[i] for i in range(3))==(4,3,3) and tuple(rr[i]-ds[i] for i in (1,2))==(3,3):
      cnt['six-cosets']+=1;continue
     if N==11 and wT==12 and ds==widths and sorted(ww[i]-widths[i] for i in range(3))==[1,2,2] and all(rr[i]==ww[i] for i in (1,2)) and sum(ds)==22:
      cnt['cut-12-14']+=1;continue
     if wT==13 and ds==widths and tuple(ww[i]-widths[i] for i in range(3))==(1,1,1) and all(rr[i]==ww[i] for i in (1,2)) and sum(ds)==24:
      cnt['right-cut-13']+=1;continue
     if N==12 and maxP==3:
      assert H==(1,2,3) and len(B)>=3
      # Six points require six unmarked sites. With seven points all four
      # unmarked sites are outside H; each of the 3 marks uses only its G.
      assert wT==14 and len(B)==5
      passed=[]
      for kill in range(1,1<<len(B)):
       C=basis([kill])
       aa=[red(C,u0) for u0 in ac]
       groups=[]
       for k,g in G.items():
        if k[0]!=0:continue
        opts={0}
        for t in g:opts|={x^aa[t] for x in opts}
        groups.append(opts-{0})
       for alpha in sorted(set.intersection(*groups)):
        normal= [ten(norm(f),aa[t],len(B)) for t,f in enumerate(fs)]
        add=[ten(p,alpha,len(B)) for p in (1,2,4)]
        if len(basis(normal+add))<12:continue
        right=[ten(f[c],aa[t],len(B)) for t,f in enumerate(fs) for c in (0,1)]
        if len(basis(right+add))<12:continue
        passed.append((kill,alpha,len(basis(normal)),len(basis(right))))
      if not passed:
       cnt['three-groups-seven']+=1;continue
      assert n==14 and v==0 and u==0 and ds==widths==(9,8,8)
      sums=Counter()
      for kill,alpha,_,_ in passed:
       C=basis([kill]); aa=[red(C,u0) for u0 in ac]
       sums.update(extend_three(fs,R,rr,ww,aa,alpha,len(B)))
      print('three-group extension',rr,len(passed),dict(sorted(sums.items())),flush=True)
      if not sums['class-lift']:
       cnt['three-groups-complete-lift']+=1;continue
     if N==12 and maxP==4 and min(len(g) for k,g in G.items() if k[0]==0)==3:
      assert all(len(g)==3 for k,g in G.items() if k[0]==0)
      # Six-point case: all four exceptional mark groups would require
      # nonzero values evaluating to zero; not possible in these triples.
      assert wT>=13
      if rr==(11,9,9) and ds in ((8,8,9),(8,9,8)):
       full = next(c for c in (1,2) if ds[c]==9)
       assert {f[full] for f in fs} == set(range(1,8))-set(H)
       assert {f[3-full] for f in fs} == set(H)
       cnt['no-seven-points']+=1;continue
      # Seven-point case: at least three groups of color zero receive
      # no unmarked site, so share a nonzero scalar on an actual 4-flat.
      assert len(B)>=4
      groups=[tuple(ac[t] for t in g) for k,g in G.items() if k[0]==0]
      viable=False
      for gg in combinations(groups,3):
       for a,b,c in product(*gg):
        U0=basis([a^b,a^c])
        if len(U0)>len(B)-4:continue
        viable=True;break
       if viable:break
      if not viable:
       cnt['seven-common-scalar']+=1;continue
      print('REST',rr,ww,wT,ds,len(B),fs,(v,u),groups,flush=True)
     hist[(N,wT,ds,widths)]+=1
     any_rest=True
  print(m,rr,ww,H,dict(cnt), sorted(hist.items()),flush=True)

from sys import argv
for r,w,P in [((11,8,10),(9,8,9),3),((11,8,10),(9,8,10),3),((11,9,9),(9,9,9),3),((12,8,9),(10,8,9),3),((11,8,10),(9,8,9),4),((11,8,10),(9,8,10),4),((11,9,9),(9,9,9),4)]:
 run(15,r,w,P, [(1,2,3),(1,2,4)] if P==3 else [(1,2,3,4),(1,2,4,7)])

assert not any_rest, 'A residual branch exists'
