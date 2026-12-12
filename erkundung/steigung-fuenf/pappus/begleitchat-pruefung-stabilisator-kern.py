"""Independent check (Begleitchat): stabiliser algebra {X : X W_tau <= W_tau} of a kernel JSON
(points, weights); W_tau = span of weight columns of the terms on one coloured triple.
Usage: python3 -I begleitchat-pruefung-stabilisator-kern.py KERN.json"""
import json,sys
d=json.load(open(sys.argv[1]));p=d['p'];A=d['weights'];e=len(A);L=d['ell']
def ns(rows,n):
    rows=[[x%p for x in r] for r in rows];piv=[];r=0
    for c in range(n):
        f=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if f is None: continue
        rows[r],rows[f]=rows[f],rows[r];iv=pow(rows[r][c],-1,p);rows[r]=[x*iv%p for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]: z=rows[i][c];rows[i]=[(x-z*y)%p for x,y in zip(rows[i],rows[r])]
        piv.append(c);r+=1
    out=[]
    for fc in [c for c in range(n) if c not in piv]:
        v=[0]*n;v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-rows[i][fc])%p
        out.append(v)
    return out
groups={}
for t,tri in enumerate(d['points']): groups.setdefault(json.dumps(tri),[]).append(t)
eqs=[]
for ids in groups.values():
    B=[[A[i][t] for i in range(e)] for t in ids]
    for a in B:
        for b in ns(B,e): eqs.append([b[i]*a[j]%p for i in range(e) for j in range(e)])
print(sys.argv[1][-30:],'tripel',len(groups),'dim stab',len(ns(eqs,e*e)))
