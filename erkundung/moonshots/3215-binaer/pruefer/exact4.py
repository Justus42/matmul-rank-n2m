from pilot4counts import *
def feasible(A,b,s):
 # For each subset S, B(S) <= total count on S <= s-B(complement S).
 low={}
 for row,x in zip(A,b):
  I=sum(int(z)<<i for i,z in enumerate(row));low[I]=max(low.get(I,0),int(x))
 full=(1<<15)-1
 low[full]=s
 K=[]
 for I in low.keys()|{full^I for I in low}:
  K.append((list(bits(I)),low.get(I,0),s-low.get(full^I,0)))
 nodes=0
 def visit(L,U):
  nonlocal nodes
  nodes+=1
  while True:
   changed=False
   for I,lo,hi in K:
    a=sum(L[i] for i in I);c=sum(U[i] for i in I)
    if a>hi or c<lo:return None
    for i in I:
     l=max(L[i],lo-c+U[i]);u=min(U[i],hi-a+L[i])
     if l>u:return None
     if l!=L[i] or u!=U[i]:
      a+=l-L[i];c+=u-U[i];L[i]=l;U[i]=u;changed=True
   if not changed:break
  j=min((i for i in range(15) if L[i]!=U[i]),key=lambda i:U[i]-L[i],default=-1)
  if j==-1:return L
  for x in range(L[j],U[j]+1):
   a=L[:];b=U[:];a[j]=b[j]=x
   ans=visit(a,b)
   if ans is not None:return ans
  return None
 ans=visit([0]*15,[s]*15)
 assert ans is None or sum(ans)==s and np.all(A@np.array(ans)>=b)
 return ans,nodes
if __name__=="__main__":
 import pilot4counts as pc
 pc.sub4={d:sorted({tuple(sorted(span(x)[1:])) for x in itertools.combinations(range(1,16),d) if len(basis(x))==d}) for d in range(1,5)}
 for p in (f"s{i}.json" for i in [0,2]):
  S=read(p);l,d=read_cuts(p)["best"][0]
  P=induced(S,l,d);G=collections.defaultdict(list)
  for u,v,w in P:
   if all((u,v,w)):G[u].append((v,w))
  R={u:fact(g) for u,g in G.items()}
  ns=collections.Counter()
  count=0
  for F,s,lb,su in json.load(open(p+".4")):
   A,b=system(R,F); b[0]=s-1
   ans,n=feasible(A,b,s-1);ns[n]+=1;count+=1
   assert ans is None
  print(p,count,sum(n*c for n,c in ns.items()),dict(sorted(ns.items())),flush=True)
