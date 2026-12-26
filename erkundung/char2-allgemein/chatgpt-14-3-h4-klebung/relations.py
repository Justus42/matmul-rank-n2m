import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import *
from functools import lru_cache,reduce
XOR=lambda it:reduce(int.__xor__,it,0)
def wedge(p,q):
 return (( ((p>>1)&1)*((q>>2)&1)^((p>>2)&1)*((q>>1)&1)) | ((((p>>2)&1)*(q&1)^(p&1)*((q>>2)&1))<<1) | ((((p&1)*((q>>1)&1)^((p>>1)&1)*(q&1)))<<2))
def affine(vals,p):return vals[0]^XOR(vals[i+1]for i in range(3)if p>>i&1)
AFF={}
for vs in itertools.product(range(8),repeat=4):
 r=tuple(affine(vs,p)for p in range(1,8));key=tuple(wedge(p,v)for p,v in enumerate(r,1))
 if not (r[0]&1):
  assert key not in AFF;AFF[key]=r
assert len(AFF)==2048

def coefficient_models(a,h):
 P,Q,_,b,w,typ,t,g,d1,d2,hmin,hmax,mask=a
 # triples of gamma/lambda. Two binary directions iff delta1 or delta2 >=2.
 ga=(1,2,3)
 if max(d1,d2)<2:
  yield ('one',2,ga,(0,0,0),3)
 elif h>=6:
  # disjoint independent F-lines (rank 2, constant dimensions 2)
  yield ('disjoint',4,ga,(4,8,12),2)
  # six ratios: b_c=a_d, c != d; choose a fresh bit for either other c
  for c,d in itertools.permutations(range(3),2):
   gb=[0]*3;gb[c]=ga[d];j=next(j for j in range(3)if j!=c);gb[j]=4;gb[3-c-j]=gb[c]^gb[j]
   yield (f'intersect{c}{d}',3,ga,tuple(gb),3)

def coeff(a,ga,gb,c):
 g=a[7];g1=int(g!='only2');g2=int(g!='only1');d1,d2=a[8:10]
 def v(n):return (ga[c]if n&1 else 0)^(gb[c]if n&2 else 0)
 S1=(0,v(g1),v(d1));S2=(0,v(g2),v(d2)) if a[0]==a[1] else (v(g2),0,v(d2))
 return tuple(tuple((S1[i]if l&1 else 0)^(S2[i]if l&2 else 0)for i in range(3)) for l in range(4))

def relation_patterns(a,s,c):
 pts={(a[0],1),(a[1],2)}|{(KEYS[j][0][c],KEYS[j][1][c])for j in s if KEYS[j][1][c]}
 ls=tuple(tuple(basis(t for p,t in pts if p==q))for q in range(1,8))
 return ls

def rr(ls):
 ps=[(p,t) for p in range(7)for t in ls[p]]
 rs=[]
 for m in range(1,1<<len(ps)):
  r=[0]*7
  for j,(p,t)in enumerate(ps):
   if m>>j&1:r[p]^=t
  if XOR(r)==0:rs.append(sum(t<<(2*p)for p,t in enumerate(r)))
 bb=basis(rs);return tuple(XOR(bb[j]for j in range(len(bb))if m>>j&1)for m in range(1<<len(bb)))

@lru_cache(None)
def templates(ls,C,h,price):
 R=rr(ls);out=[]
 for ind,r in enumerate(R):
  L=[(r>>(2*p))&3 for p in range(7)];pure=[p for p in range(1,8)if not L[p-1]]
  v0=[0]*7
  for j in range(h):
   pat=tuple(sum(((C[t][i]>>j)&1)<<i for i in range(3))for t in L)
   vs=AFF.get(pat)
   if vs is None:return None
   for p in range(7):v0[p]^=tn(vs[p],1<<j,h)
  vecs=[]
  for n in range(1<<h):
   v=tuple(v0[p-1]^tn(p,n,h)for p in range(1,8))
   nz=[p for p in pure if v[p-1]]
   if len(nz)-rank(p|8 for p in nz)>price:continue
   vecs.append((n,v))
  if not vecs:return None
  out.append(tuple(vecs))
 return tuple(out)

@lru_cache(None)
def local(ls,C,h,price,beta,k):
 R=rr(ls);T=templates(ls,C,h,price)
 if T is None:return False
 n=len(R).bit_length()-1
 # patterns represented as bitsets of choices; T affine section linear, so n map must be linear
 vv=[dict(z)for z in T];allowed=[set(z)for z in vv]
 # Build joint actual pure images from a basis and each relation. Test tensor-rank minus right-rank price.
 def rec(vals):
  j=(len(vals)).bit_length()-1
  if j==n:return True
  for x in sorted(allowed[1<<j]):
   ex=[y^x for y in vals]
   if any(y not in allowed[(1<<j)+i]for i,y in enumerate(ex)):continue
   new=vals+ex
   pure=[]
   for i in range(1,len(new)):
    r=R[i];v=vv[i][new[i]]
    pure.extend((p,v[p-1])for p in range(1,8)if not ((r>>(2*(p-1)))&3) and v[p-1])
   tdim=rank(tn(p,v,3*h)for p,v in pure);rdim=rank(v for p,v in pure)
   if tdim>beta or tdim-rdim>price+k:continue
   if rec(new):return True
  return False
 return rec([0])

def main():
 C=collections.Counter();R=[];sub=[];branches=collections.Counter()
 for i,a in masks():
  S=list(selection(a)); C['input']+=1
  if not S:C['key']+=1;continue
  hm=range(max(a[10],6 if max(a[8:10])>1 else 5),a[11]+1)
  if not hm:C['h']+=1;continue
  rem=[]
  for h in hm:
   for name,d,ga,gb,n0 in coefficient_models(a,h):
    for k in range(3):
     # h=5 implies at most 5 twist+3 const; h=6 rank1 use 3-dimensional twist line; not assuming degree-one.
     for s in S:
      if all(local(relation_patterns(a,s,c),coeff(a,ga,gb,c),h,a[3][c]-a[4][c],a[3][c],k)for c in range(3)):
       rem.append((h,name,k,s))
  if rem:
   R.append((i,a));sub.append((i,rem));branches[(a[0]==a[1],max(a[8:10])>1)]+=1
  else:C['relations']+=1
 print('filter',C,'rest',len(R),'branches',branches,'selection-branches',sum(len(v)for i,v in sub),'cache',local.cache_info())
 with open(BASE/'work'/'local-rest.jsonl','w')as f:
  for i,a in R:print(json.dumps([i,a],separators=(',',':')),file=f)
 with open(BASE/'work'/'local-selections.jsonl','w')as f:
  for i,rs in sub:print(json.dumps([i,rs],separators=(',',':')),file=f)
if __name__=='__main__':main()
