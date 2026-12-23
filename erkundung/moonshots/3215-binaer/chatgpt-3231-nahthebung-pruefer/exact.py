from pilot import *
M=31
def subspace_intersection(A,B):
 # coordinates on same ambient, return basis of intersection
 return [comb(A,x&((1<<len(A))-1)) for x in kernel(A+B) if x&((1<<len(A))-1)]
def restrict(P,R):
 # E -> P by columns; rel = kernel. sigma sends T to E via a right inverse
 ar=list(R);parts=[R[a] for a in ar];off=[0]
 for x in parts:off.append(off[-1]+len(x))
 cols=sum(parts,[]);K=kernel(cols);T=coordinates(P,targets(M))
 B={}
 for i,c in enumerate(cols):insert(B,c,1<<i)
 def lift(v):
  x=0
  while v:
   p=v.bit_length()-1;q,c=B[p];v^=q;x^=c
  return x
 S=[lift(t) for t in T]
 # each local dual vector sends (K,S) -> mask
 # first k bits are relations, remaining bits are target eval
 k=len(K);ev=K+S
 local=[[sum(((x>>i)&1)<<j for j,x in enumerate(ev)) for i in range(off[h],off[h+1])] for h in range(len(ar))]
 # p -> affine space of possible target restrictions, with witnesses f_A
 data=[]
 for vv in local:
  B={};nul=[]
  for i,v in enumerate(vv):
   c=insert(B,v&((1<<k)-1),1<<i)
   if c is not None:nul.append(c)
  nulv=[comb(vv,c)>>k for c in nul]
  if len(basis(nulv))<len(nul):
   c=comb(nul,kernel(nulv)[0]); # local f kills all K and T
   return ar,parts,K,T,("single",len(data),c)
  ds={}
  for p in range(1,1<<k):
   c=0;w=p
   while w:
    i=w.bit_length()-1
    if i not in B:break
    b,d=B[i];w^=b;c^=d
   if w==0:ds[p]=(comb(vv,c)>>k,c,nulv,nul)
  data.append(ds)
 return ar,parts,K,T,data
def f_for_circuit(P,ar,parts,K,data,choices):
 # choices list (group,p), minimal relation
 opts=[data[i][p] for i,p in choices]
 col=sum([x[2] for x in opts],[])
 rhs=0
 for x in opts:rhs^=x[0]
 B={}
 for i,v in enumerate(col):insert(B,v,1<<i)
 c=0
 while rhs:
  i=rhs.bit_length()-1
  if i not in B:return None
  b,d=B[i];rhs^=b;c^=d
 n=0;fa=[]
 for i,p in choices:
  o=data[i][p];m=len(o[2]);fa.append((i,o[1]^comb(o[3],(c>>n)&((1<<m)-1))));n+=m
 return fa
def findf(P,R):
 ar,parts,K,T,data=restrict(P,R);k=len(K)
 if isinstance(data,tuple):
  fs=[(data[1],data[2])]
 else:
  # enumerate group-pattern minimal circuits; uniform exact, k small
  domains=[(i,p) for i,d in enumerate(data) for p in d]
  fs=None;num=0
  def rec(start,chs,span,s):
   nonlocal fs,num
   if fs:return
   for ii in range(start,len(domains)):
    i,p=domains[ii]
    if chs and i<=chs[-1][0]:continue
    if p==s:
     num+=1
     cand=f_for_circuit(P,ar,parts,K,data,chs+[(i,p)])
     if cand:fs=cand;return
    elif p not in span and len(chs)<k:
     rec(ii+1,chs+[(i,p)],span|{x^p for x in span},s^p)
     if fs:return
  rec(0,[],{0},0)
  if not fs:return None,k,num
 # get functional f on P by solving restrictions
 N=len(P);rows=[]
 for i,S in enumerate(parts):
  val=dict(fs).get(i,0)
  rows.extend(x|(((val>>j)&1)<<N) for j,x in enumerate(S))
 B={}
 for x in rows:insert(B,x&((1<<N)-1),x>>N)
 f=0
 for j,(b,c) in sorted(B.items()):
  if dot(f,b)!=c:f^=1<<j
 assert all(not dot(f,t) for t in T)
 assert f and len(trial(R,f))==N-1
 return f,k,0
if __name__=='__main__':
 ss={i:load(i) for i in [0,2,3,4,5]}
 for i,S in ss.items():test(S,16)
 stats=collections.Counter();stats2=collections.Counter();n=0
 # all same-coordinate seams, and same shared line with different seed versions and arbitrary coordinate
 for i in ss:
  for j in range(16):
   for k in ss:
    if k<i:continue
    for l in range(16):
     if i==k and l<j:continue
     P=glued(ss[i],ss[k],j,l)
     if len(P)>154:continue
     R=ownrank(P)
     if len(P)<=153:
      assert solve(P,R,0,'hit153.json');raise SystemExit
     f,kk,nn=findf(P,R);n+=1
     stats[kk]+=1;stats2[nn]+=1
     if f is not None:
      print("FOUND PAIR",i,j,k,l,"k",kk,flush=True)
      assert solve(P,R,f,'hit153.json');raise SystemExit
     if n%100==0:print("progress",n,stats,stats2,flush=True)
 print("TOTAL",n,"relation dimensions",stats,"circuits histogram",stats2,flush=True)
