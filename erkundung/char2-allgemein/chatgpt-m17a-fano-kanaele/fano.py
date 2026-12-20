from itertools import product
from collections import Counter
from profile_m17 import aux_tuples

def rank(data):
    b={}
    for x in data:
        while x:
            i=x.bit_length()-1
            if i not in b:b[i]=x;break
            x^=b[i]
    return len(b)

def masks(d):
    return [sum(int(v&P==v)<<i for i,P in enumerate(range(1,8)))
        for v in range(1,8) if v.bit_count()<=d]

lin,quad,cubic=[masks(d) for d in (1,2,3)]
assert list(map(rank,(lin,quad,cubic)))==[3,6,7]
assert all(x.bit_count()%2==0 for x in quad)
print("Fano evaluation ranks:", list(map(rank,(lin,quad,cubic))), "Q2=even parity")

def sp(xs):
 v=[0]
 for x in xs:v += [z^x for z in v]
 return v

def check(K):
    def annih(A):
        return [v for v in range(1,4) if all((v&w).bit_count()%2==0 for w in A)]
    A=[annih(X) for X in K]
    R=rank(sum(v<<(2*k) for k in range(3) if P>>k&1)
             for P,T in enumerate(A,1) for v in T)
    dims=sum(len(T).bit_length() for T in A)
    if R!=dims:return False
    # Explicit case for the two-dimensional coefficient space over F2.
    codes=[xs for xs in product(*K) if __import__('functools').reduce(int.__xor__,xs,0)==0]
    D=rank(z for xs in codes for z in xs)
    assert D==2 and len(codes)==1<<(12-dims)
    for v in range(1,4):
        Q=[P for P,T in enumerate(A,1) if v in T]
        assert len(Q)==rank(Q)<=3
    return True

zero=[0];full=[0,1,2,3]
check([zero,zero,full,zero,full,full,full])
good=0
for K in product([zero,[0,1],[0,2],[0,3],full],repeat=7):
    good+=check(K)
print("Binary finite cross-check, exact rank-test-compatible tables:",good)

pr=(5,0,1,0,0,7,2)
rows=list(aux_tuples(17,83,pr,2,0,15,26))
print('Old aux tuples:',len(rows))
print('Grouped (q,dOmega,u,B,R,nu):')
for k,n in sorted(Counter((z[0],z[12],z[8],z[5],z[6],z[4]) for z in rows).items()):
    print(k,n)
assert len(rows)==56
assert all(z[0]==z[12]==1 and z[8]==z[9] for z in rows)
