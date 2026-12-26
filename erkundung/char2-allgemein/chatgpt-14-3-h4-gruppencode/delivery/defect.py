import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from relations import *
def component(p,x,h):return XOR((x>>(i*h))&((1<<h)-1)for i in range(3)if p>>i&1)
def wedgevec(p,x,h):return XOR(tn(wedge(p,1<<i),(x>>(i*h))&((1<<h)-1),h)for i in range(3))
def sv(C,t,h):return sum(x<<(i*h)for i,x in enumerate(C[t]))
@lru_cache(None)
def twists(a0,C,h): # a0=(p,q,labels); C uses gamma normalization color0; solve each coordinate separately
 l,ts=KEYS[a0];x=0
 for j in range(h):
  pat=[sum(((C[t][i]>>j)&1)<<i for i in range(3))for t in ts]
  ss=[v for v in range(8)if all(wedge(p,v)==k for p,k in zip(l,pat))]
  if len(ss)!=1:return None
  x^=tn(ss[0],1<<j,h)
 return x
# convert normal coordinate coefficients to abstract gamma-space: use binary labels 1,2 for coefficient dirs
@lru_cache(None)
def key_twist(P,Q,g,d1,d2,i):
 a=(P,Q,None,None,None,None,None,g,d1,d2);C=coeff(a,(1,1,1),(2,2,2),0)
 return twists(i,C,2)
def three_twists(P,Q,g,d1,d2,i,ga,gb,tw):
 x=key_twist(P,Q,g,d1,d2,i)
 if x is None:return None
 return tuple(XOR(tn(1<<j,(ga[c]if ((x>>(2*j))&1)else 0)^(gb[c]if ((x>>(2*j))&2)else 0),tw)for j in range(3))for c in range(3))
def cutrank(P,Q,g,d1,d2,S,ga,gb,tw,h,k):
 V=[three_twists(P,Q,g,d1,d2,i,ga,gb,tw)for i in S]
 if None in V:return False,(),()
 ff=[f for f in range(1,8)if not par(f&P)and not par(f&Q)]
 W=[]
 for f in ff:
  Wf=[];C=[]
  for i,v in zip(S,V):
   l,ts=KEYS[i];zc=[c for c,p in enumerate(l)if not par(p&f)]
   if len(zc)==1:Wf.append(v[zc[0]])
   # exact label-corrected cross value from H4 modulo U:
   # subtract reference sum of packet label t1 and contract p,q with f.
   # compute using inner color ν contraction determined by labels plus f(ℓ)ν.
   # rely on KM exact Δ; no weaker Z* claim needed.
  W.append(basis(Wf))
  if len(W[-1])<3*h-14+k:return False,(),()
 return True,tuple(W),tuple(V)
# all subspaces by RREF (small ambient twist rank<=9); use dual annihilators of dimension short
@lru_cache(None)
def spaces(n,d):
 # span of RREF pivot basis rows in low pivot convention
 out=[]
 for piv in itertools.combinations(range(n),d):
  free=[j for j in range(n)if j not in piv]
  slots=[(i,j)for i,p in enumerate(piv)for j in free if j>p]
  for bits in range(1<<len(slots)):
   R=[1<<p for p in piv]
   for s,(i,j)in enumerate(slots):
    if bits>>s&1:R[i]|=1<<j
   out.append(tuple(R))
 return tuple(out)
@lru_cache(None)
def admissible(tw,dim,W):
 n=3*tw
 if tw>3:return None # don't enumerate 12D; retention only
 d=n-dim
 if not 0<=d<=n:return ()
 # choose annihilator of dimension d. U_sigma + W_f = full iff restriction to W_f injective on its annihilator.
 out=[]
 for H in spaces(n,d):
  if all(rank(sum(par(x&w)<<j for j,x in enumerate(H))for w in B)==d for B in W):out.append(H)
 return tuple(out)

def main():
 ms=dict(masks());C=collections.Counter();R=[];sub=[];branches=collections.Counter();ks=collections.Counter()
 for l in open(BASE/'work'/'local-selections.jsonl'):
  i,rs=json.loads(l);a=ms[i];rem=[]
  for h,name,k,s0 in rs:
   s=tuple(s0);m=next(m for m in coefficient_models(a,h)if m[0]==name);_,d,ga,gb,n0=m;tw=h-n0
   ok,W,V=cutrank(a[0],a[1],a[7],a[8],a[9],s,ga,gb,tw,h,k)
   if not ok:continue
   dim=14-k-3*n0
   # no need expensive U_sigma enumeration yet: output all W and k for next test
   rem.append((h,name,k,s,W))
  if rem:
   R.append((i,a));sub.append((i,rem));branches[(a[0]==a[1],max(a[8:10])>1)]+=1;ks[tuple(sorted({(x[0],x[1],x[2])for x in rem}))]+=1
  else:C['defect']+=1
 print('filter',C,'rest',len(R),'branches',branches,'selection-branches',sum(len(v)for i,v in sub),'k cases',ks)
 with open(BASE/'work'/'defect-rest.jsonl','w')as f:
  for i,a in R:print(json.dumps([i,a],separators=(',',':')),file=f)
 with open(BASE/'work'/'defect-selections.jsonl','w')as f:
  for i,rs in sub:print(json.dumps([i,rs],separators=(',',':')),file=f)
if __name__=='__main__':main()
