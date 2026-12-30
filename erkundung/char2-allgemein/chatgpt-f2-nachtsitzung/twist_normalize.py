import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_rankone import *
from ledger import subs,coeff
# homogeneous degree D polynomial f(1,s), GL2(F2) acts on the two variables.
def ppow(a,n):
    r=1
    for _ in range(n):r=polmul(r,a)
    return r
def sub(f,D,a,b):
    # t-> a(1,s), s-> b(1,s)
    r=0
    for j in range(D+1):
        if f>>j&1:r^=polmul(ppow(a,D-j),ppow(b,j))
    return r
def orbit(f,g):
    D=max(deg(f),deg(g));C=set()
    for a,b in product((1,2,3),repeat=2):
        if a==b:continue
        x,y=sub(f,D,a,b),sub(g,D,a,b)
        assert gcd(x,y)==1
        C.add((x,y));C.add((x,x^y))
    return C
def main():
    allowed=set()
    for f,g in product(range(1,8),repeat=2):
        if f==g or gcd(f,g)!=1:continue
        W,h=run(f,g,1)
        if any(x&8 for x in W):allowed.add((f,g))
    O1=orbit(1,2);O2=orbit(2,5)
    assert O1.isdisjoint(O2) and O1|O2==allowed
    print('primitive degree-one orbit',sorted(O1))
    print('primitive degree-two orbit, rank two polynomial span',sorted(O2))
    F=[]
    for f in range(1,8):
        if all((pdiv(f,gcd(f,g)),pdiv(g,gcd(f,g))) in allowed for g in range(1,8)if g!=f):F.append(f)
    assert set(F)=={sub(2,2,a,b)for a in (1,2,3)for b in (1,2,3)if a!=b}
    print('rank-three polynomial span: allowed distinguished coefficient',F)
    for n in (3,4,5,6):
        B=tuple(1<<j for j in range(n));S=subs(B);H=Counter(len(s).bit_length()-1 for s in S)
        for k,r in H.items():
            a=b=1
            for j in range(k):a*=2**(n-j)-1;b*=2**(k-j)-1
            assert a==r*b
        print('subspace audit',n,len(S),sorted(H.items()))
if __name__=='__main__':main()
