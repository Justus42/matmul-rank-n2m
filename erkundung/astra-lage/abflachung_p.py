# Berechnet fuer die Verfahren unter verfahren/ die Summe N der Raenge der ersten Faktoren (u, 3x2), p = N - 6m und die Zahl der Rang-zwei-Summanden.
# Aufruf: python3 -I -B abflachung_p.py <json>...
import json,sys
from fractions import Fraction
def rk(M):
    M=[[Fraction(x) for x in r] for r in M]; r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
for f in sys.argv[1:]:
    d=json.load(open(f)); m=d['m']
    rks=[rk(p['u']) for p in d['products']]
    N=sum(rks); print(d['id'],'r',len(rks),'N',N,'p',N-6*m,'rank2',rks.count(2),'m',m)
