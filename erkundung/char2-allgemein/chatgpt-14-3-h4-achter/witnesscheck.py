from itertools import combinations
def rank(V):
 b={}
 for x in V:
  while x:
   j=x.bit_length()-1
   if j in b:x^=b[j]
   else:b[j]=x;break
 return len(b)
def span(V):
 S={0}
 for x in V:S|={x^y for y in S}
 return S
def reduce(x,L):
 for j in sorted(L,reverse=True):
  if x>>j&1:x^=L[j]
 return x
def basis(V):
 b={}
 for x in V:
  x=reduce(x,b)
  if x:b[x.bit_length()-1]=x
 return b
def tn(p,x,d):return sum(x<<(d*i)for i in range(3)if p>>i&1)
O=[(p,q)for p in range(1,8)for q in range(1,8)if p!=q]
A=[list(map(int,l.split()))for l in open('asym-code-rest.txt')]
W=list(map(lambda l:list(map(int,l.split())),open('slot-witnesses.txt')))
slots=[list(map(int,l.split()))for l in open('asym-slots.txt')]
n=0
for r,*ori in W:
 a=A[r];nu=a[4:12];off=12;LL=[]
 for c in range(3):
  k=a[off];LL.append(a[off+1:off+1+k]);off+=1+k
 L=basis(LL[0]+[v<<8 for v in LL[1]]+[v|(v<<8)for v in LL[2]])
 assert len(L)==3 and off==len(a)
 X=[reduce(1<<j,L)for j in range(16)]
 pp=[O[i][0]for i in ori];qq=[O[i][1]for i in ori]
 E=[tn(p,nu[i],4)for i,p in enumerate(pp)]+[tn(q,nu[i],4)for i,q in enumerate(qq)]
 assert rank(E)==12
 G=[[]for i in range(21)]
 for i in range(8):
  for c,p,x in [(0,pp[i],X[i]),(1,qq[i],X[8+i]),(2,pp[i]^qq[i],X[i]^X[8+i])]:G[7*c+p-1].append(x)
 assert [sum(rank(v)for v in G[7*c:7*c+7])for c in range(3)]==[6,7,8]
 P=[tn(i%7+1,x,16)for i,v in enumerate(G)for x in v]
 assert rank(P)==21 and rank(P+[tn(q,X[i],16)for i,q in enumerate(qq)])==29
 S=[span(v)for v in G];assert all(not((x&y)-{0})for x,y in combinations(S,2))
 # Direction x in full colour 2 span, E(x) in p⊗M, no f1 collision after extension.
 s0,s1,eta=slots[a[1]];f=(eta&-eta).bit_length()-1;other=1-f;z=[s0,s1][other];p=z%7+1
 C=span([X[i]^X[8+i]for i in range(8)])
 # E mapping on formal quotient, and coincident raw vector has unique E-image.
 ev={0:0}
 for x,y in zip(X,E):
  for u,v in list(ev.items()):
   if u^x in ev:assert ev[u^x]==v^y
   else:ev[u^x]=v^y
 assert len(ev)==8192 and len(C)==256
 K=basis(P+[tn(q,X[i],16)for i,q in enumerate(qq)])
 ok=False
 for x in C-{0}:
  if ev[x] not in {tn(p,i,4)for i in range(16)}:continue
  if x in S[z] or any(x in {y^w for y in S[z]for w in S[j]}for j in range(21)if j!=z):continue
  if reduce(tn(p,x,16),K):ok=True;break
 assert ok;n+=1
print('independent exact orientation witnesses',n)
assert n==1601
