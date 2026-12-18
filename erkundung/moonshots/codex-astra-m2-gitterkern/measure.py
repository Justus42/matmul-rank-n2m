"""Reconstruct local and global systems independently of C++."""
import sys
import json
from pathlib import Path
import numpy as np
from kp import rank, nullspace
from exactseq import FL, SO

p = 10007


def measure(path):
    n = int(path.split('.')[0])
    e = 4 if n == 20 else (n-3)//5
    i, z, *data = map(int, Path(path).read_text().splitlines()[-1].split())
    lines = data[12:12+n]
    a = 12+n
    weights = np.array(data[a:a+n*e]).reshape(n,e)
    extra = np.array(data[a+n*e:]).reshape(-1,n+1)
    rows = []
    normals = [nullspace(FL[l],4,p) for l in lines]
    for c in range(12):
        ids = [t for t,l in enumerate(lines) if c in SO[l]]
        assert rank(weights[ids],p) == data[c]
        for w in weights.T:
            row = np.zeros((n,2),int)
            for t in ids:
                row[t] = np.array([(0,1),(-1,0),(1,-1)][SO[lines[t]].index(c)])*w[t]
            rows.append(row.flatten())
    print(path, i, 'stars',extra[:,0].tolist())
    for step in range(len(extra)+1):
        if step:
            c, *w = extra[step-1]
            row = np.zeros((n,2),int)
            for t,l in enumerate(lines):
                if w[t]:
                    row[t] = np.array([(0,1),(-1,0),(1,-1)][SO[l].index(c)])*w[t]
            rows.append(row.flatten())
        phi = nullspace(rows,2*n,p)
        m = len(phi)
        psi = np.hstack([np.kron(np.array(rows)[:,2*t:2*t+2],N.T) for t,N in enumerate(normals)])
        Q,A,B,C = [],[],[],[]
        for t,l in enumerate(lines):
            g,h = np.array(FL[l])
            r,s = phi[:,2*t:2*t+2].T
            Q.append(np.kron(g,r))
            A.append(np.kron(g,s))
            B.append(np.kron(h,r))
            C.append(np.kron(g+h,r-s))
        dims = [rank(x,p) for x in (A,B,C)]
        span = rank(Q+A+B+C,p)
        D = sum(data[:12])+step
        assert span == rank(psi,p)+4*m-4*n and 2*n-m == D-e
        defect = n+sum(dims)-span
        print('D R Psi m P span z loss',D,2*n-m,rank(psi,p),m,dims,span,defect,3*n-D-sum(dims))
    assert z == defect
    assert rank(weights,p) == e
    if not z:
        export(path,lines,phi,Q,A,B,C)


def export(path, lines, phi, Q, A, B, C):
    """Expand a balanced control kernel using the three colour pairs."""
    from kp import rref
    n,m = len(lines),len(phi)
    basis = Q.copy()
    pairs = []
    slots = [((1,0),(1,1),(-1,1),(0,1),1),
             ((1,-1),(1,0),(0,1),(1,1),-1),
             ((1,0),(1,0),(0,1),(0,1),1)]
    terms = []
    for t,l in enumerate(lines):
        g,h = np.array(FL[l])
        r,s = phi[:,2*t:2*t+2].T
        terms.append((np.stack((g,h),axis=1),np.stack((r,s))))
        for k,(a,b) in enumerate([(g,s),(h,r),(g+h,r-s)]):
            row = np.kron(a,b)
            if rank(basis+[row],p)>len(basis):
                basis.append(row)
                pairs.append((k,a,b))
    assert len(basis)==4*m
    red,piv = rref(np.hstack((basis,np.eye(4*m,dtype=int))),p)
    assert piv==list(range(4*m))
    dual = red[:,4*m:].T
    output = list(dual[:n])
    for j,(k,a,b) in enumerate(pairs,n):
        u,v,w,x,sign = slots[k]
        terms.extend([(np.outer(a,u),np.outer(v,b)),(np.outer(a,w),np.outer(x,b))])
        coeff = np.array([A,B,C][k]) @ dual[j] % p
        output.extend([dual[j],dual[j]+sign*(coeff @ dual[:n])])
    triples = [[(x%p).tolist() for x in (a,b,c.reshape(4,m))]
               for (a,b),c in zip(terms,output)]
    header = '{"p": %d, "m": %d, "terms": [\n' % (p,m)
    body = ',\n'.join('  '+json.dumps(term) for term in triples)
    Path(path+'.json').write_text(header+body+'\n]}\n')


for path in sys.argv[1:]:
    measure(path)
