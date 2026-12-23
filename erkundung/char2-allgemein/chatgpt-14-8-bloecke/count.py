# Independent rank control, Python integers, no imports from search.py.
from collections import Counter
def echelon(xs):
    b = {}
    for x in xs:
        while x:
            k = x.bit_length() - 1
            if k not in b:
                b[k] = x
                break
            x ^= b[k]
    return b
def kernel(xs,n):
    b=echelon(xs)
    ret=[]
    for i in range(n):
        if i in b: continue
        x=1<<i
        for k in sorted(b):
            if (x&b[k]).bit_count()%2: x|=1<<k
        ret.append(x)
    return ret
def span(bs):
    z=[0]
    for b in bs:z += [x^b for x in z]
    return z
def cross(a,b):
    return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((a>>((i+2)%3)&1)*(b>>((i+1)%3)&1)))<<i for i in range(3))
def ev(x,g):
    return sum((x>>(6*i+g)&1)<<i for i in range(3))
def tens(a,b,n):
    return sum(b<<(n*i) for i in range(3) if a>>i&1)
assert len(echelon(tens(p,p,3) for p in range(1,8)))==6
assert __import__('functools').reduce(int.__xor__,(tens(p,p,3) for p in range(1,8)))==0
h=Counter(); k=Counter()
for ln in open('product-rest.txt'):
    T=list(map(int,ln.split())); X=kernel(T,18); assert len(X)==14
    alt=[]
    for p in (1,2,4):
        for x in X:
            a=0
            for g in range(6):
                z=cross(p,ev(x,g))
                for i in range(3):a|=((z>>i)&1)<<(6*i+g)
            alt.append(a)
    h[len(echelon(alt))]+=1
    D=[]
    for p in range(1,8):
        rows=[__import__('functools').reduce(int.__xor__,((t>>(6*i))&63 for i in range(3) if p>>i&1),0) for t in T]
        D.append(kernel(rows,6))
    I=set(range(64))
    for L in D:I.intersection_update(span(L))
    pure=len(echelon(tens(p,tens(p,l,6),18) for p,L in enumerate(D,1) for l in L))
    assert pure==24==sum(map(len,D))-(len(I).bit_length()-1)
    k[len(I).bit_length()-1]+=1
assert h=={17:2448,18:29} and sum(k.values())==2477
print('Alt-Rang',sorted(h.items()))
print('gemeinsamer Labelrang',sorted(k.items()))
