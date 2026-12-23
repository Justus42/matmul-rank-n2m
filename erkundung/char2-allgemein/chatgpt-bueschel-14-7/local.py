"""Small algebra and capacity checks for the rank-three branch."""
from itertools import product
from collections import Counter
def cross(x,y):
    a,b,c=x;d,e,f=y
    return (b*f^c*e,c*d^a*f,a*e^b*d)
def vec(i):return tuple((i>>j)&1 for j in range(3))
def rank(xs):
    a={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in a:x^=a[j]
            else:a[j]=x;break
    return len(a)
pairs=0
for G,R in product(map(vec,range(8)),repeat=2):
    # N x g contraction of the normal decoder, for a single summand
    for j in range(3):
        e=vec(1<<j)
        # normal column of the decoder is e x G, convention harmless in char2
        found=cross(cross(e,G),R)
        expect=tuple((G[i]*R[j])^(e[i]*sum(x*y for x,y in zip(G,R))%2) for i in range(3))
        assert found==expect
    pairs+=1
print("normal contraction",pairs,"basis-bit cases")
# exhaustive arithmetic bound for four-dimensional constant-label space
cnt=Counter()
for a,b,c,d,e in product(range(16),repeat=5):
    if not (a or b or c):continue
    cost=sum(bool(x) for x in (c^a,c^b,c^a^b))
    cost+=sum(rank((x,y))==2 for x,y in ((a,d),(b,e),(a^b,d^e)))
    diff=rank((a,b,c,d,e))-cost
    assert diff<=0
    cnt[diff]+=1
print("pure span rank minus cost",sorted(cnt.items()))
