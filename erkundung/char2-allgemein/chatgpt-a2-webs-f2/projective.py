"""Finite projective gauges; exact F4 enumeration and raw polynomial quotients."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ff_frames as f
from web import cross,E
from itertools import product
from collections import Counter
def binary_ray(xs):
    return len(set(xs)-{0})<=1
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
def main():
    F=(0,1,188,189)
    for d in (2,3):
        hist=Counter()
        for row in product(F,repeat=3*d):
            a,b,c=row[:d],row[d:2*d],row[2*d:]
            # cross(e0,R) and cross(e1,R) have two nonzero row slots
            if not (binary_ray(b+c) and binary_ray(a+c)):continue
            if f.rank([a,b,c],d)<2:continue
            hist['eligible']+=1
            if binary_ray(row):hist['common scalar']+=1
            else:
                hist['varying']+=1
                assert not any(c) and f.rank([a,b],d)==2
            # Third distinct point either collinear (e0+e1) or independent (e2).
            if binary_ray(c+xor(a,b)):
                hist['third collinear']+=1
                assert binary_ray(row)
            if binary_ray(a+b):
                hist['third independent']+=1
                assert binary_ray(row)
        print('F4 projective gauge',d,dict(hist))
    # For rank2 A, rational proportionality of ell×p and ell×u
    # tested as a vector-valued polynomial identity in v.
    V=list(product((0,1),repeat=3))
    def pcl(a,b,c,d):
        # (a+z*b)×(c+z*d)
        return cross(a,c)+list(xor(cross(a,d),cross(b,c)))+cross(b,d)
    ct=Counter()
    for a,b in product(V,repeat=2):
        if f.rank([a,b],3)!=2:continue
        for p,u in product(V[1:],repeat=2):
            A,B=cross(a,p),cross(b,p)
            C,D=cross(a,u),cross(b,u)
            proportional=not any(pcl(A,B,C,D))
            if not proportional:continue
            inside=f.rank([a,b,p],3)==2
            assert inside or p==u
            if inside:assert f.rank([a,b,u],3)==2
            ct['inside' if inside else 'outside']+=1
            if p!=u:
                assert inside
                # Both coefficient vectors normal; numerator and denominator
                # nonzero binary linear forms, different, thus Möbius.
                N=cross(a,b);j=N.index(1)
                k=A[j]+2*B[j];l=C[j]+2*D[j]
                assert k and l and k!=l
                ct['nonconstant ratio']+=1
    print('local rational proportionality',dict(ct))
def filter_pairs():
    P,Q=E[0],E[1]
    normal=cross(P,Q)
    V=list(product((0,1),repeat=3))
    cnt=Counter();keycnt=Counter()
    for a0,a1 in product(V,repeat=2):
        rk=f.rank([a0,a1],3)
        if not rk:continue
        for b0,b1 in product((0,1),repeat=2):
            # L_*(z)=b1*z0+b0*z1, W_{P phi}=z0*T_p,
            # W_{Q phi}=z1*T_q.
            a=not any(cross(a1,P)) or not b0
            b=not any(cross(a0,Q)) or not b1
            if not (a and b):continue
            cnt[(rk,b0,b1)]+=1
            assert not (b1 and f.dot(a0,normal))
            assert not (b0 and f.dot(a1,normal))
            chi=(b0*f.dot(a0,normal))^(b1*f.dot(a1,normal))
            if chi:
                assert rk==2 or (b0+b1)==1 # Y support restriction enforced separately below.
            if rk==2:keycnt[(b0,b1,chi)]+=1
    print('two-point special-color filter rank2 counts',[(b0,b1,cnt[2,b0,b1]) for b0,b1 in product((0,1),repeat=2)])
    print('normal-key counts rank2',sorted(keycnt.items()))
    assert [cnt[2,b0,b1] for b0,b1 in product((0,1),repeat=2)]==[42,6,6,1]
    # Nonconstant projective gauges really occur (in a local algebraic model).
    # At p=e0 use L_p=v1, at q=e1 L_q=v0, R(v)=diag(1/v0,1/v1) on p,q.
    # The normalized maps are binary at each of these two points but no common scalar.
    z=188;a=[f.div(1,z),0];b=[0,1];c=[0,0]
    assert binary_ray(tuple(b+c)) and binary_ray(tuple(a+c)) and not binary_ray(tuple(a+b+c))
    print('two-point local countermodel: rank2, both point restrictions binary up to different nonzero scalars')
if __name__=='__main__':main();filter_pairs()
