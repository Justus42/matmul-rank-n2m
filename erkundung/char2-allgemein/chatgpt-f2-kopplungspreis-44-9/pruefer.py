from itertools import product
from math import ceil

def ceildiv(a,b): return -(-a//b)

# Independent finite-field evaluation of the cubic symmetry test.
# GF(4) = GF(2)[w]/(w^2+w+1).
def mul(a,b):
    s=0
    while b:
        if b&1: s^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return s
sq=[mul(a,a) for a in range(4)]
tab=[[mul(a,b) for b in range(4)] for a in range(4)]
cubic_points=((1,2,0),(1,0,2),(0,1,2))
weights=[]
for a in cubic_points:
    weights.append([tab[a[i]][sq[a[j]]] ^ tab[sq[a[i]]][a[j]]
                    for i in range(3) for j in range(3)])
n_sym=0
for M in product(range(4),repeat=9):
    symmetric=all(M[3*i+j]==M[3*j+i] for i in range(3) for j in range(i))
    vals=[]
    for w in weights:
        v=0
        for x,y in zip(M,w): v^=tab[x][y]
        vals.append(v)
    assert (not any(vals))==symmetric
    n_sym+=symmetric
print("GF4 matrices:",4**9,"symmetric:",n_sym)

# Enumerate necessary integer budgets, not actual algorithms.
# k=savings, a=rank deficiency 3n-k_H.
cases=0
for m in range(1,121):
    for k in range(1,m//8+1):
        for g in range((m-8*k)//2+1):
            for d in range((m-8*k-2*g)//3+1):
                for e in range((m-8*k-2*g-3*d)//3+1):
                    h=m-8*k-2*g-3*d-3*e
                    n=3*k+g+d+e
                    if 2*g>d+e: continue
                    if 2*n>m: continue
                    if d==0 and 6*n>2*m-k-g: continue
                    alo=max(0,3*n-m)
                    ahi=g+2*d
                    if not g and d: ahi-=1
                    if alo>ahi: continue
                    cases+=1
                    assert m>=9*k+2*g+d+3*e
                    assert m>=9*k+1
                    if d: assert m>=9*k+2
                    assert k<=max(2*m//19,(m-2)//9)
                    if k>=5 and m==9*k+2:
                        assert (g,d,e,alo,ahi)==(0,1,0,1,1)
print("necessary integer profiles m<=120:",cases)
print("m | old (327/67 + B-040 + zero-defect filter) | new | construction bound")
for m in (13,14,15,16,17,18,19,20,24,25,26,27,28,29,30,32,35,36,37,44,45,46,54,55,64,99):
    old=max(ceildiv(327*m,67),ceildiv(24*m+7,5),5*m-max(2*m//19,(m-3)//8))
    new=max(old,5*m-max(2*m//19,(m-2)//9),ceildiv(44*m+1,9))
    print(m,old,new,5*m-m//16)

