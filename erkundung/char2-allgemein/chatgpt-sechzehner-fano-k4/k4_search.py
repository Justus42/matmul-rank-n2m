from matroid_colour import *
def spanint(X,Y,d):return null(null(X,d)+null(Y,d),d)
def setup(A,B,t):
 S={}
 for p in [1,2,3]:S[p,0]=basis(range(1,1<<t)) if t<=10 else [1<<i for i in range(t)];S[p,1]=S[p,2]=[]
 for i,p in enumerate(range(4,8)):S[p,0]=[];S[p,1]=null(A[i],t);S[p,2]=null(B[i],t)
 F=[]
 for n,fr in FR:
  U=null([v for c,p in enumerate(fr)for v in null(S[p,c],t)],t)
  for a in U:F.append((n,fr,a))
 return F

def prop(T,m):
 D=[basis(ten(p,x,m)for row in T for p,x in [row[c]])for c in range(3)];dp=rank(sum(D,[]));ss=sum(map(len,D));return D,dp,2*m-ss

def sat(D,m,existing=[]):
 # candidate triples, greedily choose class representatives mod D0
 Ns=[null(d,3*m)for d in D];WP={(p,c):null([XOR((a>>(j*m))&((1<<m)-1)for j in range(3)if p>>j&1)for a in Ns[c]],m)for p in range(1,8)for c in range(3)}
 B=basis(sum(D,[]));nn=len(B);P=[]
 def add(row):
  x=ten(row[0][0],row[1][1],m)
  for v in sorted(B,reverse=True):
   if x>>(v.bit_length()-1)&1:x^=v
  if x:B.append(x);P.append(row)
 for row in existing:add(row)
 for n,fr in FR:
  X,Y,Z=[WP[p,c]for c,p in enumerate(fr)];L=X+Y+Z
  for v in Bker(L):
   x=Blin(X,v&((1<<len(X))-1));y=Blin(Y,(v>>len(X))&((1<<len(Y))-1))
   add([(fr[0],x),(fr[1],y),(fr[2],x^y)])
 return len(B)-nn,3*m-nn,P

def test(A,B,t):
 # exact central restriction at each edge, and at least all six active normals full
 for i,j in itertools.combinations(range(4),2):
  if len(spanint(A[i]+B[j],B[i]+A[j],t)):return None
 F=setup(A,B,t)
 if any(rank(a for n,fr,a in F if n==k)<t for k in range(1,8)if k!=4):return None # missing n=4
 m,T=get_terms(F,t);D,dp,k=prop(T,m)
 if k<=0:return None
 r,c,P=sat(D,m,T)
 return (m,len(F),k,dp,r,c),T,D,P

def run():
 rng=random.Random(938);best=(0,None);hist=Counter();N=0
 # form one circuit of four deficits, then overlay independently chosen a/b subspaces; also pure random
 for t in range(2,9):
  for it in range(8000):
   A=[[]for i in range(4)];B=[[]for i in range(4)]
   if t>=3 and it%2==0:
    # generate one four-circuit sitting in A or B and then small random modifications
    W=[]
    while len(W)<3:
     x=rng.randrange(1,1<<t)
     if rank(W+[x])>len(W):W.append(x)
    W.append(XOR(W));p=rng.randrange(2)
    for i,x in enumerate(W):[A,B][p][i].append(x)
   for _ in range(rng.randrange(max(1,t-4),2*t+1)):
    C=rng.choice([A,B]);i=rng.randrange(4);x=rng.randrange(1,1<<t)
    C[i]=basis(C[i]+[x])
   if sum(map(len,A+B))<t or sum(map(len,A+B))>2*t:continue
   rr=test(A,B,t)
   if rr is None:continue
   z,T,D,P=rr;m,o,k,dp,r,c=z;N+=1
   if r==c:
    hist[(t,m,k)]+=1;s=k/m
    if s>best[0]:best=s,(A,B,t,z);print('new best',best,'ratio',5-s,'tried',N,flush=True)
    if 16*k>m:
     print('COUNTERMODEL FULL',best,flush=True);json.dump({'m':m,'terms':P,'A':A,'B':B,'t':t,'D':D},open('counterconstruct.json','w'));return
  print('done t',t,'positive',N,'hist',sorted(hist.items())[-15:],flush=True)
 print('best',best)
if __name__=='__main__':run()
