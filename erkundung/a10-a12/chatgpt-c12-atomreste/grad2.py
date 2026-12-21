from itertools import combinations, product
from collections import Counter, defaultdict

def cr(a,b):
    r=0
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        r|=(((a>>j&1)*(b>>k&1))^((a>>k&1)*(b>>j&1)))<<i
    return r
def det(a,b,c):
    return (cr(a,b)&c).bit_count()%2
def detpoly(*v):
    o=0
    for i,j,k in product(range(2),repeat=3):
        o ^= det(v[0][i],v[1][j],v[2][k])<<(i+j+k)
    return o

bank=defaultdict(set)
for a,b in product(range(1,8),repeat=2):
    if a==b:continue
    for x,y in product(range(8),repeat=2):
        u=(cr(a,x),cr(a,y)^cr(b,x),cr(b,y))
        sig=(cr(2,u[0]),cr(2,u[1])^cr(1,u[0]),
             cr(2,u[2])^cr(1,u[1]),cr(1,u[2]))
        if any(sig):bank[sig].add((a,b))
hist=Counter()
for frames in bank.values():
    r=3 if any(detpoly(*v) for v in combinations(frames,3)) else 2
    hist[len(frames),r]+=1
assert len(bank)==125 and sum(n for (_,r),n in hist.items() if r==2)==12
for (m,r),n in sorted(hist.items()):print("compatible frames",m,"rank",r,"signatures",n)
