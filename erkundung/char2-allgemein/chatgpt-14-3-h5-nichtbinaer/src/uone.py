import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import *
# RREF enumeration with low-index leading position; then convert to high-leading basis
@lru_cache(None)
def spaces(n,k):
 out=[]
 for p in itertools.combinations(range(n),k):
  slots=[(i,j)for i,v in enumerate(p)for j in range(v+1,n)if j not in p]
  for bits in range(1<<len(slots)):
   R=[1<<v for v in p]
   for t,(i,j) in enumerate(slots):
    if bits>>t&1:R[i]|=1<<j
   out.append(bas(R))
 return tuple(out)
def nullcoords(B,N):
 free=[i for i in range(N)if i not in {x.bit_length()-1 for x in B}]
 return lambda x:sum(((red(x,B)>>i)&1)<<j for j,i in enumerate(free))
@lru_cache(None)
def templates(n):
 R=[]
 for j in range(n):
  for J in spaces(2*n,j):
   if any(rank(x&((1<<n)-1)for x in J)<j or rank(x>>n for x in J)<j or rank((x&((1<<n)-1))^(x>>n)for x in J)<j for _ in [0]):continue
   q=nullcoords(J,2*n)
   D=tuple((q(1<<i),q(1<<(n+i)),q((1<<i)|(1<<(n+i))))for i in range(n))
   R.append((J,2*n-j,D))
 return tuple(R)
def wfdata(e,C,n,S,D,d):
 W=[[]for _ in range(7)];K=[]
 for i in S:
  v=keytw(e,C,n,i)
  if v is None:return None
  l,_,_=keys(e)[i];Y=tuple(conv(v,n,D,c,d)for c in range(3));K.append((l[0],l[1],Y[0],Y[1]))
  for f in range(1,8):
   inn=[c for c,p in enumerate(l)if not par(f&p)]
   if len(inn)==1:W[f-1].append(Y[inn[0]])
 return tuple(bas(x)for x in W),tuple(sorted(set(K)))
def con(f,x,d):
 return XOR((x>>(i*d))&((1<<d)-1)for i in range(3)if f>>i&1)
def wd(a,x,d):
 return XOR(tn(wedge(a,1<<i),(x>>(i*d))&((1<<d)-1),d)for i in range(3))
def vals(B):
 return tuple(XOR(b for i,b in enumerate(B)if m>>i&1)for m in range(1<<len(B)))
def F_rank2(U):
 # C=<1,z> inside one F direction. Rank 0,1,2,3 via 3x3 determinants
 # compute rank of polynomial vectors over F2(z) via elimination fraction-free over F2[z]
 def mul(a,b):return XOR(a<<i for i in indices(b))
 rows=[[x>>(2*i)&3 for i in range(3)]for x in U]
 k=0
 for c in range(3):
  j=next((j for j in range(k,len(rows))if rows[j][c]),None)
  if j is None:continue
  rows[k],rows[j]=rows[j],rows[k]
  p=rows[k][c]
  for j in range(k+1,len(rows)):
   a=rows[j][c]
   if a:rows[j]=[mul(p,x)^mul(a,y)for x,y in zip(rows[j],rows[k])]
  k+=1
 return k
def kermap(cols):
 bb={};K=[]
 for i,a in enumerate(cols):
  x=1<<i
  while a:
   j=a.bit_length()-1
   if j in bb:a^=bb[j][0];x^=bb[j][1]
   else:bb[j]=(a,x);break
  if not a:K.append(x)
 return bas(K)
@lru_cache(None)
def candidate_C(d,h,k,W):
 cod=3*h-14+k;wt=bas(x for B in W for x in B)
 if cod<0 or cod>len(wt)or cod>3*d:return ()
 dim=3*d-cod
 # exact enumeration restricted to d=2; for d>=3 only use rank screening below.
 if d!=2:return None
 res=[]
 for U in spaces(3*d,dim):
  if rank(U+wt)!=3*d:continue
  if h==5 and F_rank2(U)<2:continue # F-rank U >=11; three other coeff dirs (rank <=9)
  if rank(wd(a,x,d)for a in (1,2,4)for x in U)>18-3*(h-d):continue
  UW=tuple(bas(U+B)for B in W)
  if any(red(tn(a,con(f,x,d),d),UW[f-1])for f in range(1,8)for x in U for a in (1,2,4)):continue
  # all possible signatures of one common coefficient outside C; choose representatives of Q=(A⊗C)/U.
  n=3*d;free=[i for i in range(n)if i not in {x.bit_length()-1 for x in U}]
  def Lmap(cs,p):return XOR(cs[i]for i in range(3)if p>>i&1)
  def ident(cs):
   res=0;z=0
   for f in range(1,8):
    for pi,p in enumerate((1,2,4)):
     for ai,a in enumerate((1,2,4)):
      x=red(tn(a,con(f,cs[pi],d),d)^(cs[ai]if par(f&p)else 0),UW[f-1]);res|=x<<z;z+=n
   return res
  coords=[(i,j)for i in range(3)for j in free]
  B=kermap(ident(tuple((1<<j)if i==r else 0 for r in range(3)))for i,j in coords)
  L=[]
  for b in B:L.append(tuple(XOR(1<<j for r,(ii,j)in enumerate(coords)if ii==i and b>>r&1)for i in range(3)))
  # allowed pair signature quotient incl. arbitrary C component of nu (this does not require same image T yet)
  pair=[]
  for p,q in itertools.permutations(range(1,8),2):
   ws=[red(Lmap(cs,p),U)|(red(Lmap(cs,q),U)<<n)for cs in L]
   ws.extend(red(tn(p,1<<i,d),U)|(red(tn(q,1<<i,d),U)<<n)for i in range(d))
   pair.append(bas(ws))
  res.append((U,tuple(pair),len(B)))
 return tuple(res)
pairs=tuple(itertools.permutations(range(1,8),2))
def visible(e,C,n,S,D,d):
 # coefficients obtained from actual simple representatives, plus cancellation of nu_b
 V=[]
 # all three native package components, weighted normal s = C[c][1].
 for c in range(3):
  for x in C[c][1]:V.append(XOR(D[j][c]for j in range(n)if x>>j&1))
 for i in S:
  v=keytw(e,C,n,i);assert v is not None
  l,_,_=keys(e)[i];Y=tuple(conv(v,n,D,c,d)for c in range(3))
  p,q=l[:2]
  # if f(p)=g(q), the two coefficient evaluations cancel the same nu.
  V.extend(con(f,Y[0],d)^con(g,Y[1],d)for f in range(8)for g in range(8)if par(f&p)==par(g&q))
 return bas(V)
@lru_cache(None)
def superspaces(d,V):
 if len(V)==d:return (V,)
 # enumerate extensions in the quotient C/V.
 free=[i for i in range(d)if i not in {x.bit_length()-1 for x in V}]
 out=[]
 for k in range(len(free)+1):
  for B in spaces(len(free),k):
   out.append(bas(V+tuple(XOR(1<<j for i,j in enumerate(free)if x>>i&1)for x in B)))
 return tuple(out)
def interdim(B,C):return len(B)+len(C)-rank(B+C)
@lru_cache(None)
def partial_models(n,J,d,W,V,k):
 # C may strictly contain the true coefficient space N. Leave all feasible C0=N intersect C.
 out=[];wt=bas(x for B in W for x in B);rmax=n-len(J)
 for C0 in superspaces(d,V):
  d0=len(C0)
  T=bas(tn(p,c,d)for p in (1,2,4)for c in C0)
  cap=interdim(T,wt)
  for v in range(max(0,4-rmax),(14-k)//3+1):
   dim=14-k-3*v
   if 0<=dim<=3*d0 and 3*d0-dim<=cap:
    out.append((C0,v,dim))
 return tuple(out)
@lru_cache(None)
def bykeys(e,C,n,S,k):
 out=[]
 for J,d,D in templates(n):
  v=wfdata(e,C,n,S,D,d)
  if v is None:continue
  W,K=v;V=visible(e,C,n,S,D,d)
  if n!=1:
   for C0,v,dim in partial_models(n,J,d,W,V,k):
    out.append((J,d,v+len(C0),'partial',((C0,v,dim),),W))
   continue
  assert len(V)==2
  wt=rank(x for B in W for x in B)
  for h in range(5,(14-k+wt)//3+1):
   cod=3*h-14+k
   if cod>3*d:continue
   C0=candidate_C(d,h,k,W)
   assert C0 is not None
   kept=[]
   for U,P,sigdim in C0:
    if all(not red(red(x,U)|(red(y,U)<<(3*d)),P[pairs.index((p,q))])for p,q,x,y in K):
     kept.append((U,sigdim))
   if kept:out.append((J,d,h,'UC',tuple(kept),W))
 return tuple(out)
def main():
 counts=defaultdict(Counter);bc=Counter()
 with open(BASE/'work'/'common-u1.jsonl','w')as f:
  for line in open(BASE/'work'/'rest-u1.jsonl'):
   name,i,a,R=json.loads(line);theta=sum(x==2 for x in a[2]);ct=counts[theta];ct['input']+=1
   P,Q,e,B,w,ts,n,C=ckrow(a,1);res=[]
   for k,S in R:
    models=bykeys(e,C,n,tuple(S),k)
    for m in models:res.append((k,S,m));bc[(theta,n,k,m[2],m[3])]+=1
   if res:
    ct['rest']+=1;ct['branches']+=len(res);print(json.dumps([name,i,a,res],separators=(',',':')),file=f)
   else:ct['out']+=1
   if i%1000==0:print('at',i,dict(ct),'cache',bykeys.cache_info(),flush=True,file=sys.stderr)
 print('counts',dict(counts),'branches',sorted(bc.items()),'cache',bykeys.cache_info(),candidate_C.cache_info(),flush=True)
if __name__=='__main__':main()
