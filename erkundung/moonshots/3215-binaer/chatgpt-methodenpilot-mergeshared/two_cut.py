from merge import *

def nextbest(T,m):
 G,L,D=cards(T,m);lm={l:sum(len(B).bit_length()-1 for B in V.values()) for l,V in L.items()};dm={d:sum(len(B).bit_length()-1 for B in V.values()) for d,V in D.items()}
 best=0;arg=None;candidate=0
 # A positive loss in one side can always be combined with a direction
 # on the other side. For one-sided generic include an actual witness.
 for X,Y,side in [(lm,dm,0),(dm,lm,1)]:
  for x,n in X.items():
   if n<=best:continue
   pivot=(x&-x).bit_length()-1
   basis=[(1<<j)^((1<<pivot) if x>>j&1 else 0) for j in range(m) if j!=pivot]
   # Enumerate at most |Y|+1 distinct compatible vectors, via the basis
   # of ker x. No scan up to 2^m, even if the pivot has a high index.
   def compat(i):
    z=1<<pivot
    for j in range(i.bit_length()):
     if i>>j&1:z^=basis[j]
    return z
   y=next((compat(i) for i in range(min(len(Y)+1,1<<(m-1))) if compat(i) not in Y),None)
   if y is not None:best=n;arg=(x,y) if side==0 else (y,x)
 for l,ld in sorted(lm.items(),key=lambda x:-x[1]):
  for d,dd in sorted(dm.items(),key=lambda x:-x[1]):
   if ld+dd<=best:break
   if (l&d).bit_count()%2:
    v,r=loss(L[l],D[d]);assert v==ld+dd
    n=v-r;candidate+=1
    if n>best:best=n;arg=(l,d)
 return best,arg,(len(L),len(D),max(lm.values(),default=0),max(dm.values(),default=0),candidate)
if __name__=='__main__':
 for f in ['s0','s2','s3','s4','s5']:
  T=load(f);G,L,D=cards(T);ds=[d for d,B in D.items() if sum(len(x).bit_length()-1 for x in B.values())==3];ct=collections.Counter();best=None;big=0
  for l,d in itertools.product(L,ds):
   if (l&d).bit_count()%2:
    U=merge_axis(project(T,16,l,d));assert len(U)==75
    score,arg,stats=nextbest(U,15);ct[score]+=1
    if score>big:big=score;best=l,d,arg,stats
    if score>=6:
     V=merge_axis(project(U,15,*arg));verify(V,14);print('FOUND',f,l,d,score,arg,len(V));json.dump(V,open('found14.json','w'));raise SystemExit
  print('single cuts then second',f,ct,'best',best,flush=True)
 for f in ['s0','s2','s3','s4','s5']:
  T=load(f);G,L,D=cards(T);sig=lambda V:tuple(sorted((a,tuple(sorted(B))[1:]) for a,B in V.items()));ds=[d for d,B in D.items() if sum(len(x).bit_length()-1 for x in B.values())==3];ct=collections.Counter();W=direct(T,T,16,16);pool=[]
  for d,l1,l2 in itertools.product(ds,L,L):
   if sig(L[l1])!=sig(L[l2]) or ((l1^l2)&d).bit_count()%2!=1:continue
   pool.append((l1,l2,d))
  rng=random.Random(123);rng.shuffle(pool)
  for l1,l2,d in pool[:12]:
   U=merge_axis(project(W,32,l1|(l2<<16),d|(d<<16)));assert len(U)==154
   score,arg,stats=nextbest(U,31);ct[score]+=1
   if score>=6:
    V=merge_axis(project(U,31,*arg));verify(V,30);print('FOUND MIXED',f,l1,l2,d,score,arg,len(V));json.dump(V,open('found30.json','w'));raise SystemExit
  print('mixed cuts then second',f,ct,flush=True)
