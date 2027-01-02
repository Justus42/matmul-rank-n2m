from class_model import *
from random import Random
from itertools import permutations
rng=Random(892)
norms=list(range(1,8));lines={n:tuple(p for p in norms if not dot(n,p))for n in norms}
# all proper edge colorings for 6 points missing P (rainbow all four lines not through P)
COLS={}
for P in norms:
 pts=[p for p in norms if p!=P];res=[]
 for C in product(range(3),repeat=6):
  col=dict(zip(pts,C))
  if all(len({col[p]for p in lines[n]})==3 for n in norms if dot(n,P)):res.append(col)
 assert len(res)==6
 COLS[P]=res
# options indexed by (P,v), each gives one color frame at n, defect bits, common bit, and class residue.
opts={}
for P in norms:
 for v in norms:
  ps=[p for p in norms if p!=P]
  xi=sum(1<<(1+3*(P-1)+i)for i in range(3)if v>>i&1)
  OO=[]
  for c in COLS[P]:
   non=[p for p in ps if c[p]!=0]
   for sh in range(16):
    s=dict(zip(non,[(sh>>j)&1 for j in range(4)]));Ls=[]
    for n in norms:
     if not dot(n,P):continue
     pp=lines[n];order=tuple(c[p]for p in pp);a=dot(n,v)
     u,vv=[p for p in pp if c[p]!=0];de=(s[u]^a)|((s[vv]^a)<<1)
     e=cls(n,pp[0],pp[1],xi^a)
     Ls.append((n,order,de,a,e))
    OO.append(Ls)
  opts[P,v]=OO
def score(S):
 n=len(S)+1;groups={}
 for i,(P,v,c) in enumerate(S,1):
  for no,frame,d,a,e in opts[P,v][c]:
   h=(1<<i)|a
   w=tensor(no,h,n)|(e<<(3*n))
   groups.setdefault((no,frame),[]).append((d,w))
 B=[]
 for gg in groups.values():
  B.extend(Blin([w for d,w in gg],x)for x in Bker([d for d,w in gg]))
 r=rank(B)
 return r
def goodadd(S,P,v):
 return rank([vv for pp,vv,c in S if pp==P]+[v])>sum(pp==P for pp,vv,c in S)
def search():
 bestall={}
 for n in range(7,11):
  best=0
  for rep in range(200):
   S=[]
   while len(S)<n-1:
    P=rng.randrange(1,8);v=rng.randrange(1,8)
    if goodadd(S,P,v):S.append((P,v,rng.randrange(96)))
   sc=score(S)
   for loop in range(1000):
    i=rng.randrange(len(S));old=S[i];P,v,c=old
    if rng.random()<.2:
     P=rng.randrange(1,8);v=rng.randrange(1,8)
     if not goodadd(S[:i]+S[i+1:],P,v):continue
    S[i]=(P,v,rng.randrange(96));s=score(S)
    if s>=sc or rng.random()<.02:sc=s
    else:S[i]=old
    if sc>best:
     best=sc;bestall[n]=(best,S[:]);print('n',n,'target',3*n+3,'best',best,S,flush=True)
    if best==3*n+3:quit()
  print('complete pilot',n,best,flush=True)

if __name__=="__main__":
 import sys
 if "--search" in sys.argv:search()
 else:
  B={7: (18, [(5, 7, 32), (3, 7, 15), (3, 1, 0), (6, 4, 32), (3, 3, 63), (6, 2, 47)]), 8: (21, [(6, 6, 87), (6, 2, 85), (5, 5, 79), (5, 7, 82), (2, 2, 15), (5, 4, 59), (3, 2, 61)]), 9: (24, [(7, 1, 64), (6, 2, 47), (2, 4, 48), (5, 2, 47), (6, 3, 32), (4, 2, 48), (1, 5, 15), (3, 1, 0)]), 10: (27, [(2, 7, 15), (6, 5, 95), (3, 1, 31), (4, 2, 15), (6, 2, 80), (2, 1, 15), (1, 1, 95), (4, 1, 15), (1, 6, 0)])}
  for n,(want,S) in sorted(B.items()):
   assert score(S)==want
   print("heuristic recorded witness",n,"class rank",want,"target",3*n+3)
