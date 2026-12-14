# Ausserhalb der Stufen, ungeprueft, kein Status. Unabhaengige Gegenpruefung des Begleitchats (Leaps-Konvention nach erkundung/chatgpt-definitionsabgleich-leaps.md).
import sys, re, yaml
from fractions import Fraction as F
from itertools import product
def check(path):
    d=yaml.safe_load(open(path))
    n,m,p=map(int,d['constant'].split('-')[2:5])
    rows=[l for l in d['witness']['data'].strip().split('\n') if l.strip()]
    T={}
    for l in rows:
        U,V,W=[[F(x) for x in s.split()] for s in l.split(';')]
        assert len(U)==n*m and len(V)==m*p and len(W)==p*n
        for i,j,j2,k,k2,i2 in product(range(n),range(m),range(m),range(p),range(p),range(n)):
            c=U[i*m+j]*V[j2*p+k]*W[k2*n+i2]
            if c: T[(i,j,j2,k,k2,i2)]=T.get((i,j,j2,k,k2,i2),0)+c
    bad=0
    for key in product(range(n),range(m),range(m),range(p),range(p),range(n)):
        i,j,j2,k,k2,i2=key
        want=1 if (j==j2 and k==k2 and i==i2) else 0
        if T.get(key,0)!=want: bad+=1
    return len(rows), d['value'], bad
for f in sys.argv[1:]:
    print(f.split('/')[-1], check(f))
