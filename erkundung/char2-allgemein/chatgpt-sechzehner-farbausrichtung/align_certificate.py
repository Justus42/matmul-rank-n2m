"""Small Fano incidence and exact arithmetic checks for the alignment argument.
All linear algebra over F2; no search over algorithm width."""
from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter
from verify import basis,rank,null,inter,ten,xor

def line(n):return [p for p in range(1,8)if not(p&n).bit_count()%2]
def outside(p):return [n for n in range(1,8)if (p&n).bit_count()%2]
def sq(p):return sum(((p>>i)&1)*((p>>j)&1)<<k for k,(i,j)in enumerate((i,j)for i in range(3)for j in range(i,3)))
def incidence():
    Q=[sq(p)for p in range(1,8)]
    assert rank(Q)==6 and xor(Q)==0
    assert all(rank(Q[:j]+Q[j+1:])==6 for j in range(7))
    bad=None
    for p in range(1,8):
        points=[q for q in range(1,8)if q!=p];lines=outside(p)
        assert len(lines)==4 and rank(lines)==3 and xor(lines)==0
        pairs=[(q,q^p)for q in points if q<q^p]
        assert len(pairs)==3
        for n in lines:
            assert all(len(set(line(n))&set(pair))==1 for pair in pairs)
            outs=[q for q in range(1,8)if q not in line(n)]
            assert len(outs)==4
            # At the three vertices Q on a line, the exceptional-pair matchings
            # partition all six unordered pairs of outside vertices.
            M=[set(tuple(sorted((v,v^q)))for v in outs)for q in line(n)]
            assert list(map(len,M))==[2,2,2]
            assert set.union(*M)==set(combinations(sorted(outs),2))
            assert all(not a&b for a,b in combinations(M,2))
        good=0
        for cc in product(range(3),repeat=6):
            c=dict(zip(points,cc))
            r=sum(len({c[q]for q in line(n)})==3 for n in lines)
            if r==4:
                assert all(c[q]==c[q^p]for q in points)
                assert len({c[q]for q,r in pairs})==3
                good+=1
                # each pair of colour functions has different two-pair partitions of the four normals.
                P=[frozenset(frozenset(n for n in lines if q in line(n))for q in points if c[q]==j)for j in range(3)]
                assert all(len(x)==2 and all(len(y)==2 for y in x)for x in P)
                assert len(set(P))==3
            elif r==2 and bad is None and any(c[q]!=c[q^p]for q in points):
                bad=(p,cc)
        assert good==6
    assert bad is not None
    print('Fano squares rank6, every missing point four-normal plane has exactly 6 rainbow colourings')
    print('negative control (only two lines rainbow, opposite pairs need not agree)',bad)

def graph_negative():
    # Normal compatibility alone cannot eliminate the affine constant graph.
    def Trow(p,n):return sum(sq(p)<<(6*j)for j in range(3)if n>>j&1)
    C=[]
    for n in range(1,8):
        P=line(n)
        rows=[Trow(p,q)for p in P for q in null([p],3)]
        rows.append(xor(Trow(p,p&-p)for p in P))
        C.append(null(rows,18))
    assert list(map(len,C))==[11]*7
    N=basis(ten(n,x,18)for n,A in enumerate(C,1)for x in A)
    assert len(N)==54
    print('negative control: uncoloured graph compatibility normal span rank 54/54')

def arithmetic():
    # Units tau=m−11k; use d_R<=13/5*tau, u<=3*d_R, xi<=d_R.
    d=F(13,5);u=3*d;xi=d
    # q<=4(e−k/2)−2d_R+10u <=4*tau/3+28d_R
    q=F(4,3)+28*d
    bad=49*xi              # 42 common cuts + 6*(7/6) point cuts
    good=40*(q+bad)        # 10 cuts per P, each normal counted at 4 points
    loss=bad+42*good+126*xi
    a0upper=F(10,3)*loss
    denom=2*(a0upper+u+xi)
    assert denom<F(2300000)
    print('tau costs q, bad, alignment codim, full normal loss',str(q),str(bad),str(good),str(loss))
    print('exact reciprocal gap denominator',denom,'rounded up 2300000')
    print('D_R=0 reciprocal gap denominator',F(44800,3))
    assert F(5)-1/(F(11)+F(1,2300000))>F(54,11)
if __name__=='__main__':
    incidence();graph_negative();arithmetic()
