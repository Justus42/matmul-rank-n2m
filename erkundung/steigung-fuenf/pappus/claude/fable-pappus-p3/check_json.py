# Independent checker: reads a JSON list of rank-one terms (alpha n x p, beta p x m, gamma n x m) and tests
#   A*B == sum_r <alpha_r,A> <beta_r,B> gamma_r   (i) on all pairs of matrix units (= Brent equations), (ii) on random integer matrices.
import json, sys, random
from fractions import Fraction as Fr
def load(path,mod=None):
    d=json.load(open(path)); n,p,m=d['n'],d['p'],d['m']
    def conv(x):
        f=Fr(x)
        return f if mod is None else (f.numerator*pow(f.denominator,-1,mod))%mod
    T=[([[conv(x) for x in r] for r in t['alpha']],[[conv(x) for x in r] for r in t['beta']],[[conv(x) for x in r] for r in t['gamma']]) for t in d['terms']]
    return n,p,m,T
def check(path,mod=None):
    n,p,m,T=load(path,mod)
    red=(lambda x:x) if mod is None else (lambda x:x%mod)
    bad=0; neq=0
    # (i) matrix units: A=E_{i,c}, B=E_{d,j}
    for i in range(n):
        for c in range(p):
            for d in range(p):
                for j in range(m):
                    C=[[0]*m for _ in range(n)]
                    for al,be,ga in T:
                        x=al[i][c]*be[d][j]
                        if x==0: continue
                        for a in range(n):
                            row=ga[a]
                            for b in range(m):
                                if row[b]!=0: C[a][b]=C[a][b]+x*row[b]
                    for a in range(n):
                        for b in range(m):
                            neq+=1
                            want=1 if (c==d and a==i and b==j) else 0
                            if red(C[a][b])!=red(want): bad+=1
    # (ii) random integer matrices
    rnd=random.Random(7); bad2=0
    for _ in range(3):
        A=[[rnd.randint(-9,9) for _ in range(p)] for _ in range(n)]
        B=[[rnd.randint(-9,9) for _ in range(m)] for _ in range(p)]
        AB=[[sum(A[i][c]*B[c][j] for c in range(p)) for j in range(m)] for i in range(n)]
        C=[[0]*m for _ in range(n)]
        for al,be,ga in T:
            x=sum(al[i][c]*A[i][c] for i in range(n) for c in range(p))*sum(be[c][j]*B[c][j] for c in range(p) for j in range(m))
            for a in range(n):
                for b in range(m): C[a][b]=C[a][b]+x*ga[a][b]
        bad2+=sum(1 for a in range(n) for b in range(m) if red(C[a][b])!=red(AB[a][b]))
    # shape statistics
    return dict(file=path,format=(n,p,m),terms=len(T),equations=neq,violations=bad,random_test_violations=bad2,mod=mod)
if __name__=='__main__':
    mod=int(sys.argv[2]) if len(sys.argv)>2 else None
    print(check(sys.argv[1],mod))
