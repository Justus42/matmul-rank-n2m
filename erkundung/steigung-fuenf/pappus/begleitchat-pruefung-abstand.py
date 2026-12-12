"""Independent check (Begleitchat): max number of weight columns in a hyperplane of K^e
(prime field), i.e. ell - minimum distance of the weight code M. Usage: python3 -I begleitchat-pruefung-abstand.py KERN.json"""
import json, sys, itertools
d=json.load(open(sys.argv[1])); p=d.get('p',d.get('q')); A=d['weights']; e=len(A); L=len(A[0])
best=0
for beta in itertools.product(range(p),repeat=e):
    nz=[x for x in beta if x]
    if not nz or beta[next(i for i,x in enumerate(beta) if x)]!=1: continue
    k=sum(1 for t in range(L) if sum(beta[i]*A[i][t] for i in range(e))%p==0)
    best=max(best,k)
print(sys.argv[1].split('/')[-1],'p',p,'e',e,'ell',L,'max in hyperplane',best,'min distance',L-best,'Satz K (>=8):',L-best>=8)
