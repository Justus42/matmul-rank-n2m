from itertools import permutations, combinations,product
from collections import Counter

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
frames=[f for l in L for f in permutations(l)]

def run(m,rr,ww,maxP,reps):
 for H in reps:
  cnt=Counter();hist=Counter()
  cand=[f for f in frames if f[0] in H]
  maxN=m+1-max(0,6-maxP)
  for N in range(9,maxN+1):
   for fs in combinations(cand,N):
    if len(set(map(line,fs)))<6:continue
    G={}
    for t,f in enumerate(fs):
     for i,p in enumerate(f):G.setdefault((i,p),[]).append(t)
    S=tuple(sum(i==j for i,p in G) for j in range(3))
    if S[0]!=maxP or min(map(len,G.values()))<2 or sum(S)>N+1:continue
    cnt['frame']+=1
    K=kernel([sum(1<<j for j,g in enumerate(G.values()) if i in g) for i in range(N)])
    kap=len(K)
    if False:cnt['H-rank-quotient']+=1;continue
    unrestricted= len(basis(ten(norm(f),sum(((k>>i)&1)<<j for j,k in enumerate(K)),kap) for i,f in enumerate(fs)))
    if unrestricted+(m+1-N)<9:cnt['normal']+=1;continue
    raw=lambda t,c:(1,2,3)[c]<<(2*t)
    Q=basis(xs(raw(t,c) for t in g) for (c,p),g in G.items())
    coord=[i for i in range(2*N) if i not in Q];n=len(coord)
    def dense(v):
     v=red(Q,v);return sum(((v>>j)&1)<<i for i,j in enumerate(coord))
    V=[tuple(dense(raw(t,c)) for c in range(3)) for t in range(N)]
    if tensordata(fs,V,n)[1]!=N:cnt['class']+=1;continue
    if n<N:cnt['dimension']+=1;continue
    if n>N+2 or (n>N+1 and m==15):
     print('BIG',m,H,N,n,fs,V,flush=True)
     cnt['high-nullity']+=1;hist[(N,n,'unresolved')]+=1;continue
    cnt['small-nullity']+=1
    for v in range(1<<n) if n>N else [0]:
     bit=1<<(v.bit_length()-1) if v else 0
     R=[tuple(x^v if x&bit else x for x in t) for t in V]
     d={(c,p):len(basis(R[t][c] for t in g)) for (c,p),g in G.items()}
     if any(2*d[k]<len(g) for k,g in G.items()) or any(d[c,p]!=len(g)-1 for (c,p),g in G.items() if c==0):continue
     ds=tuple(sum(v for (c,p),v in d.items() if c==i) for i in range(3))
     if any(a>b+(i==0) for i,(a,b) in enumerate(zip(ds,rr))):continue
     widths=tuple(len(basis(r[c] for r in R)) for c in range(3))
     wT=n-bool(v)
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
     if False:cnt['H-rank-realized']+=1;continue
     maxZ=len(basis(ten(norm(f),ac[t],len(B)) for t,f in enumerate(fs)))
     if False:cnt['Z-rank-realized']+=1;continue
     hist[(N,wT,ds,widths)]+=1
     if N==12 and m==14: print('TERMINAL',m,H,N,wT,ds,widths,fs,v,flush=True)
  print(m,rr,ww,H,dict(cnt), sorted(hist.items()),flush=True)
if __name__=='__main__':
 run(14,(11,8,8),(9,8,8),3,[(1,2,3),(1,2,4)])
