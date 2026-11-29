# S7-05: own helper script (no third-party code). Checks that the A-split flattening of <n,p,m> has rank npm.
# Rank of the A-split flattening of <n,p,m>: rows (i, (j',k)), cols (j, (i',k')), entry T[(i,j),(j',k),(i',k')].
import itertools,sys
def rk(M):
    import fractions
    M=[[fractions.Fraction(x) for x in r] for r in M]; r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
for n,p,m in [(2,3,3),(3,2,3),(3,2,4),(3,2,7),(2,3,4)]:
    rows=[(i,j2,k) for i in range(n) for j2 in range(p) for k in range(m)]
    cols=[(j,i2,k2) for j in range(p) for i2 in range(n) for k2 in range(m)]
    M=[[int(j==j2 and i==i2 and k==k2) for (j,i2,k2) in cols] for (i,j2,k) in rows]
    print((n,p,m),"size",len(rows),"x",len(cols),"rank",rk(M),"npm",n*p*m)
