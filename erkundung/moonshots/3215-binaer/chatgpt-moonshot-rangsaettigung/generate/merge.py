import json,collections,itertools,random,time
from probe import mask,rk,sparse,bitspan,cards,loss

def transform_rows(x,n,k,rows):
 return sum((__import__('functools').reduce(int.__xor__,[(x>>(j*n))&((1<<n)-1) for j in range(k) if r>>j&1],0))<<(i*n) for i,r in enumerate(rows))
def spanmap(A):
 S=bitspan(A);assert len(set(S))==len(S);return {x:i for i,x in enumerate(S)}
def compress1(P):
 G={}
 for v,w in P:
  if not w:continue
  while v:
   i=v.bit_length()-1
   if i not in G:G[i]=[v,w];break
   b,c=G[i];v^=b;G[i][1]=c^w
 return [(v,w) for v,w in G.values() if w]
def compress(P):return [(w,v) for v,w in compress1([(w,v) for v,w in compress1(P)])]
def merge_axis(T,axis=0):
 order=[axis]+[i for i in range(3) if i!=axis];G=collections.defaultdict(list)
 for t in T:
  if all(t):G[t[axis]].append((t[order[1]],t[order[2]]))
 out=[]
 for a,B in sorted(G.items()):
  for v,w in compress(B):
   t=[0,0,0];t[axis]=a;t[order[1]]=v;t[order[2]]=w;out.append(tuple(t))
 return out

def project_row(v,m,l,d,k,dual):
 r=[];pivot=d.bit_length()-1;n=m-1
 for i in range(k):
  x=(v>>(i*m))&((1<<m)-1)
  if dual:
   if (x&d).bit_count()%2:x^=l
  else:
   if x>>pivot&1:x^=d
  r.append((x&((1<<pivot)-1))|((x>>(pivot+1))<<pivot))
 return sum(t<<(i*n) for i,t in enumerate(r))
def project(T,m,l,d):
 assert (l&d).bit_count()%2
 return [(a,project_row(b,m,l,d,2,True),project_row(c,m,l,d,3,False)) for a,b,c in T]
def embed(v,n,m,off,k):return sum(((v>>(j*n))&((1<<n)-1))<<(j*m+off) for j in range(k))
def direct(T,S,n,m):
 return [(a,embed(b,n,n+m,0,2),embed(c,n,n+m,0,3)) for a,b,c in T]+[(a,embed(b,m,n+m,n,2),embed(c,m,n+m,n,3)) for a,b,c in S]
def verify(T,m):
 V=[[0]*(2*m) for _ in range(6)]
 for a,b,c in T:
  for i in range(6):
   if a>>i&1:
    for j in range(2*m):
     if b>>j&1:V[i][j]^=c
 assert all(V[i][j]==(1<<((i//2)*m+j%m) if i%2==j//m else 0) for i in range(6) for j in range(2*m))

def groupcards(T,axis=0):
 G=collections.defaultdict(list);order=[axis]+[i for i in range(3) if i!=axis]
 for t in T:
  if all(t):G[t[axis]].append((t[order[1]],t[order[2]]))
 return {a:tuple(spanmap(V) for V in zip(*compress(B))) for a,B in G.items()}
def shared(T,orient=False):
 S=groupcards(T);out=[]
 for a,b in itertools.combinations(sorted(S),2):
  X=S[a][0].keys()&S[b][0].keys()-{0};Y=S[a][1].keys()&S[b][1].keys()-{0}
  if not X or not Y:continue
  pa=pb=None
  for v in sorted(X):
   for w in sorted(Y):
    p=(S[a][0][v]&S[a][1][w]).bit_count()%2;q=(S[b][0][v]&S[b][1][w]).bit_count()%2
    if p and q:return (a,b,v,w) if not orient else ('hit',a,b,v,w)
    if p and pa is None:pa=(v,w)
    if q and pb is None:pb=(v,w)
  if pa or pb:out.append((a,b,pa,pb))
 return out if orient else None

def gl(k):
 for rows in itertools.product(range(1,1<<k),repeat=k):
  if rk(rows)==k:yield rows

def trans(A,k):return tuple(sum(((A[j]>>i)&1)<<j for j in range(k))for i in range(k))
def invmat(A,k):
 T=[r|(1<<(k+i)) for i,r in enumerate(A)]
 for i in range(k):
  j=next(j for j in range(i,k) if T[j]>>i&1);T[i],T[j]=T[j],T[i]
  for j in range(k):
   if j!=i and T[j]>>i&1:T[j]^=T[i]
 return tuple(r>>k for r in T)
def act_u(a,P,Q):
 # P a Q (row-major).
 v=transform_rows(a,2,3,P);qt=trans(Q,2)
 return sum(sum(((v>>(2*i))&r).bit_count()%2<<j for j,r in enumerate(qt))<<(2*i) for i in range(3))
def isotopy(T,m,P,Q):
 QI=invmat(Q,2);PTI=trans(invmat(P,3),3)
 return [(act_u(a,P,Q),transform_rows(b,m,2,QI),transform_rows(c,m,3,PTI)) for a,b,c in T]

def load(f):return [tuple(mask(t[k]) for k in ('u','v','w')) for t in json.load(open(f+'.json'))]
if __name__=='__main__':
 T0=load('s0');verify(T0,16);P=(5,3,4);Q=(3,2);verify(isotopy(T0,16,P,Q),16)
 for f in ['s0','s2','s3','s4','s5']:
  T=load(f);G,L,D=cards(T);ds=[d for d,B in D.items() if sum(len(x).bit_length()-1 for x in B.values())==3];count=0;ori=collections.Counter();h=[]
  for l,d in itertools.product(L,ds):
   if (l&d).bit_count()%2:
    U=merge_axis(project(T,16,l,d));assert len(U)==75;verify(U,15);o=shared(U,True)
    if o and o[0]=='hit':h.append((l,d,o))
    else:
     ori[len(o)]+=1
     if o:print('orientation example',f,l,d,o[:2])
    count+=1
  print(f,'best cuts',count,'orient',ori,'hits',h[:1])
 # same-type mixed cuts full loss, exact no cross factor claims yet
 for f in ['s0','s2','s3','s4','s5']:
  T=load(f);G,L,D=cards(T);sig=lambda V:tuple(sorted((a,tuple(sorted(B))[1:]) for a,B in V.items()));ds=[d for d,B in D.items() if sum(len(x).bit_length()-1 for x in B.values())==3];ct=collections.Counter();opts=[]
  W=direct(T,T,16,16)
  for d,l1,l2 in itertools.product(ds,L,L):
   if sig(L[l1])!=sig(L[l2]) or ((l1^l2)&d).bit_count()%2!=1:continue
   U=merge_axis(project(W,32,l1|(l2<<16),d|(d<<16)));assert len(U)==154;verify(U,31);o=shared(U,True)
   if o and o[0]=='hit':print('MIXED HIT',f,l1,l2,d,o);raise SystemExit
   ct[len(o)]+=1
   if o:opts.append((l1,l2,d,o[:2]))
  print('MIXED',f,ct,'orient example',opts[:1],flush=True)
