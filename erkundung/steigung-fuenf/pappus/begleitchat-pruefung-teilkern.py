"""Independent check (Begleitchat): exact shortened subkernel on S = Omega \\ T (Fable, Satz B):
N'_c = { beta o a restricted to Omega_c, beta in annihilator of V_c^T }.  Prints D', e', sigma_f, dim U, x.
Usage: python3 -I begleitchat-pruefung-teilkern.py KERN.json S (comma separated term indices)"""
import json, sys
def nullspace(rows, n, p):
    rows=[[x%p for x in r] for r in rows]; piv=[]; r=0
    for c in range(n):
        f=next((i for i in range(r,len(rows)) if rows[i][c]),None)
        if f is None: continue
        rows[r],rows[f]=rows[f],rows[r]; iv=pow(rows[r][c],-1,p); rows[r]=[x*iv%p for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]: z=rows[i][c]; rows[i]=[(x-z*y)%p for x,y in zip(rows[i],rows[r])]
        piv.append(c); r+=1
    out=[]
    for fc in [c for c in range(n) if c not in piv]:
        v=[0]*n; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-rows[i][fc])%p
        out.append(v)
    return out
def rank(rows,n,p): return n-len(nullspace(rows,n,p)) if rows else 0
d=json.load(open(sys.argv[1])); p=d['p']; A=d['weights']; e=len(A)
S=[int(x) for x in sys.argv[2].split(',')]; T=[t for t in range(d['ell']) if t not in S]
col=lambda t:[A[i][t] for i in range(e)]
L=len(S); n=2*L; idx={t:i for i,t in enumerate(S)}
groups={}
for t in range(d['ell']):
    for c,z in enumerate(d['points'][t]): groups.setdefault((c,tuple(z)),[]).append(t)
def unit(i,c):
    v=[0]*n
    if c==0: v[2*i+1]=1
    elif c==1: v[2*i]=-1
    else: v[2*i],v[2*i+1]=1,-1
    return v
N=[];D=0
for (c,z),ids in groups.items():
    sid=[t for t in ids if t in idx]
    if not sid: continue
    ann=nullspace([col(t) for t in ids if t not in idx],e,p) if any(t not in idx for t in ids) else [[int(i==j) for j in range(e)] for i in range(e)]
    rows=[[sum(b[i]*col(t)[i] for i in range(e))%p for t in sid] for b in ann]
    D+=rank(rows,len(sid),p)
    for r in rows: N.append([sum(r[k]*unit(idx[t],c)[j] for k,t in enumerate(sid))%p for j in range(n)])
rN=rank(N,n,p); m=n-rN; eS=D-rN
ann_glob=nullspace([col(t) for t in T],e,p)
def kron(a,b): return [x*y%p for x in a for y in b]
def ei(i): return [int(k==i) for k in range(n)]
NN=[kron(x,v) for x in ([1,0,0],[0,1,0],[0,0,1]) for v in N]; U=[]
for t in S:
    a,b,c=d['points'][t]; i=idx[t]
    k,l=next((k,l) for k in range(1,p) for l in range(1,p) if all((k*x+l*y-z)%p==0 for x,y,z in zip(a,b,c)))
    g=[k*x%p for x in a]; h=[l*x%p for x in b]
    U+=[kron(z,v) for z in (g,h) for v in (ei(2*i),ei(2*i+1))]
dU=rank(NN+U,3*n,p)-rank(NN,3*n,p) if NN else rank(U,3*n,p)
print('|S|',L,"D'",D,"e'",eS,'e_global',len(ann_glob),'sigma_f',2*L-2*D+3*eS,'m',m,'dimU',dU,'x',4*L-D-dU)
