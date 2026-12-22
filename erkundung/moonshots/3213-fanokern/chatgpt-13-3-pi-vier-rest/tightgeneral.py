from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tightone import *

# rank of a binary point subspace encoded as 0-including frozenset
spaces=sorted(U,key=lambda x:(len(x),tuple(sorted(x))))
def dim(S):return len(S).bit_length()-1

def baselist(S):
    B=[]
    for p in sorted(S):
        if rk(B+[p])>len(B):B.append(p)
    return B

@lru_cache(None)
def possibilities(eq,limits,total):
    """Only keep orbits under the stabilizer of the packet points."""
    P,Q=1,1 if eq else 2
    gs=[]
    for a,b,c in product(range(1,8),repeat=3):
        if rk([a,b,c])==3 and a==1 and (eq or b==2):
            gs.append(tuple(xors((a,b,c)[i] for i in range(3) if v>>i&1) for v in range(8)))
    def canon(S):
        return min(tuple(tuple(sorted(g[x] for x in s)) for s in S) for g in gs)
    reps=[]
    for S in product(*[[s for s in spaces if dim(s)<=lim] for lim in limits]):
        if not 1<=sum(map(dim,S))<=total:continue
        if rk([P,Q]+[p for s in S for p in s])<3:continue
        # exterior pure rights must survive for every f through P,Q
        if any(not any(dot(f,p) for s in S for p in s) for f in range(1,8) if not dot(f,P) and not dot(f,Q)):continue
        if tuple(tuple(sorted(s)) for s in S)!=canon(S):continue
        reps.append(S)
    return tuple(reps)

def ybase(P,Q,bits,S):
    a,b,d,e,f,g=bits
    base=[]
    for p,x,y,z in [(P,a,d,f),(Q,b,e,g)]:
        base += [(p,p,x,y),(p,0,x,x^z),(0,p,y^z,y)]
    for c in range(3):
        for R in baselist(S[c]):
            if c==0:base += [(R,0,1,1),(R,R,1,0)]
            if c==1:base += [(0,R,1,1),(R,R,0,1)]
            if c==2:base += [(R,0,0,1),(0,R,1,0)]
    return base

@lru_cache(1024)
def local(eq,S,keys):
    P,Q=1,1 if eq else 2
    F=[mat(P,0,0,1)^mat(0,P,1,0) for P in (1,2,4)]
    results=[]
    for bits in product((0,1),repeat=6):
        base=ybase(P,Q,bits,S)
        B=[mat(*v) for v in base]
        candidates=[]
        for i,(p,q,t,u) in enumerate(keys):
            ts=t,u,t^u
            target=[pp(P,Q,ts[i],bits[2*i],bits[2*i+1]) for i in range(3)]
            poss=[]
            for x,y in product((0,1),repeat=2):
                v=paths(p,q,x,y)
                if all(v[i]^target[i] in S[i] for i in range(3)):poss.append(mat(p,q,x,y))
            if poss:candidates.append((i,tuple(poss)))
        vv=B+[v for i,ps in candidates for v in ps]
        if rk(vv+F)>rk(vv) or rk(vv)<6:continue
        results.append((bits,tuple(B),tuple(candidates)))
    return tuple(results)

def slotcheck(eq,S,K,model,bs,ws,k,j):
    N=16-k
    keys=tuple((z[1][0],z[1][1],z[0][0],z[0][1]) for z in K)
    F=[mat(P,0,0,1)^mat(0,P,1,0) for P in (1,2,4)]
    for bits,B,C in local(eq,S,keys):
        if len(C)<N:continue
        for indices in (itertools.combinations(range(len(C)),N) if sum(map(dim,S))==1 and k>=7 else [tuple(range(len(C)))]):
            kk=[K[C[i][0]] for i in indices]
            if not pass_subset(kk,model,eq,bs,ws,k,j):continue
            # Relax multiple projected rights: take all options per key.
            # Need full output span and rank>=6 even in this larger space.
            vv=list(B)+[v for i in indices for v in C[i][1]]
            if rk(vv+F)==rk(vv) and rk(vv)>=6:return True
    return False

@lru_cache(None)
def solve(k,j,bs,ws,eq,name,limits,total):
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    ss=possibilities(eq,limits,total)
    for ks in product(range(5),repeat=3):
        if any(mu[c]>(0,3,3,3,6)[ks[c]] for c in range(3)):continue
        for d0,d1 in ([(0,0)] if name=='binary' else ds(*gammas(name))):
            K=keyset(eq,ks,name,d0,d1)
            if not test(k,bs,ws,eq,ks,K,j):continue
            for S in ss:
                if slotcheck(eq,S,K,(ks,name,d0,d1),bs,ws,k,j):return True
    return False

def main():
    rows=list(map(json.loads,open('rest-code4.jsonl')))
    rows=[r for r in rows if (r['kappa0'],r['j'],r['r']) not in [(8,12,[4,8,8]),(8,13,[5,8,8])]]
    tight={ (r['kappa0'],r['j'],tuple(r['r'])):r for r in map(json.loads,open('rest-tightone.jsonl'))}
    rr=[]
    for r in sorted(rows,key=lambda r:(-r['kappa0'],-r['j'],r['r'])):
        k,j,D=r['kappa0'],r['j'],r['D'];total=9+j-D
        key=(k,j,tuple(r['r']))
        if k==8 and j==12:
            if key in tight:rr.append(tight[key])
            continue
        if j>12 or total!=1:
            rr.append(r);continue
        fits=[]
        for w,bs,ws,mask,models0 in r['width_signatures']:
            # r is an unlabelled rank triple. Each feasible assignment is tried.
            perms=[p for p in set(itertools.permutations(r['r'])) if all(w[i]<=p[i]<=bs[i] for i in range(3))]
            assert perms
            limits=[tuple(bs[i]-p[i] for i in range(3)) for p in perms]
            newmask=0;namesnew=[]
            for eq,bit in ((False,1),(True,2)):
                if mask&bit and any(solve(k,j,tuple(bs),tuple(ws),eq,'binary',lim,total) for lim in limits):newmask|=bit
                if mask&(bit<<2):
                    ns=[name for q,names in models0 if q==eq for name in names if any(solve(k,j,tuple(bs),tuple(ws),eq,name,lim,total) for lim in limits)]
                    if ns:newmask|=bit<<2;namesnew.append([eq,ns])
            if newmask:fits.append([w,bs,ws,newmask,namesnew])
        print('ROW',k,j,r['r'],'total',total,len(r['width_signatures']),'->',len(fits),flush=True)
        if fits:
            r['width_signatures']=fits;r['keilmask']=0
            for s in fits:r['keilmask']|=s[3]
            rr.append(r)
    print('REMAIN',len(rr),sum(len(r['width_signatures']) for r in rr),flush=True)
    with open('rest-general.jsonl','w') as f:
        for r in rr:print(json.dumps(r,separators=(',',':')),file=f)
if __name__=='__main__':main()
