"""Profile arithmetic: witnesses are integer tuples, NOT algorithms."""
import json
from pathlib import Path
from itertools import product
D=Path(__file__).parent/'data'
MS=(10,11,12,13,14,15,19)
def models(m,mut='',kmin=None):
    if kmin is None:kmin=1+(m==19)
    result=set()
    # Enumerate original DIM1 / DIM2, s=0; solve for h* and n
    for k in range(kmin,m//8+1):
        x=m-5*k
        for g in range((m-8*k)//2+1):
            for d in range((m-8*k-2*g)//3+1):
                for e in range((m-8*k-2*g-3*d)//3+1):
                    h_num=8*x-3*m-10*g-15*d-15*e
                    if h_num<0 or h_num%5:continue
                    h=h_num//5;n=x-g-2*d-2*e-h
                    if n<0:continue
                    assert m-2*n==2*k+d+e+h
                    if mut!='no F3' and 2*n>m:continue
                    S=2*m-k-g
                    if mut!='no K' and 3*n-m>g+2*d:continue
                    if mut!='weak K+' and g==0 and d>0 and 3*n-m>=2*d:continue
                    if d==0 and mut!='no Q0':
                        if (6*n>=S if mut=='strict Q0' else 6*n>S):continue
                    if mut!='no SK' and 2*g>d+e:continue
                    if mut=='SK equality' and 2*g!=d+e:continue
                    result.add((k,g,d,e,h,n))
    return result
def main():
    old=json.loads((D/'architecture-original.json').read_text())
    base={m:models(m) for m in MS}
    for m in MS:assert base[m]=={tuple(r['profile']) for r in old[str(m)] if r['SK']}
    print('architecture final profiles:',[len(base[m]) for m in MS])
    for mut in ['no F3','no K','weak K+','no Q0','strict Q0','no SK','SK equality']:
        diff=[(m,r,'added') for m in MS for r in sorted(models(m,mut)-base[m])]+[(m,r,'removed') for m in MS for r in sorted(base[m]-models(m,mut))]
        first=next(((m,r) for m in range(1,81) for r in sorted(models(m,mut,1)^models(m,'',1))),None)
        print(mut, 'changed at seven widths',len(diff),'first',diff[:1], 'first at widths 1..80',first)
    # Independent one-dimensional G3 consequence and local witnesses:
    # 3L >=6kh-3k-d-e; L<=3kh-3n.
    # This is an overmodel of G1,G2, not entire theorems.
    for de in range(7):
        rhos=[]
        n=6
        for rho in range(3*n+1):
            kh=3*n-rho
            if any(3*L>=6*kh-3-de and L<=3*kh-3*n for L in range(6*n+1)):rhos.append(rho)
        print('G1/G2 k=1 d+e',de,'max rho',max(rhos))
        assert max(rhos)==1+de//3
    # Mutation stronger than theorem: omitting <=2 while asserting rho<=1.
    n=6;de=3;kh=16;L=30
    assert 3*L==6*kh-3-de and L==3*kh-3*n
    print('G3 range extension witness n,d+e,kh,L,rho',n,de,kh,L,3*n-kh)
if __name__=='__main__':main()
