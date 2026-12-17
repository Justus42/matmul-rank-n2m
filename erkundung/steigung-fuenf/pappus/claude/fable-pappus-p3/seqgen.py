# Sequential-generic sampler: random multiset of framed lines + target star ranks, weights built term by term
import random, sys, time, json, numpy as np
from kp import build, rank, nullspace, rref, proj_key
def intersect(spaces,e,p):
    # spaces: list of generator matrices (k x e); return basis of intersection (rows)
    if not spaces: return np.eye(e,dtype=np.int64)
    # intersection = nullspace of stacked annihilators
    anns=[nullspace(S,e,p) for S in spaces]
    A=np.vstack([a for a in anns if a.shape[0]]) if any(a.shape[0] for a in anns) else np.zeros((0,e),dtype=np.int64)
    return nullspace(A,e,p)
def sample(U,stars_of,nst,ell,e,p,rnd,caps_mode='auto',Dt=None):
    # U: list of (g,h); stars_of[i] = 3 star ids for framed line i
    lines=[rnd.randrange(len(U)) for _ in range(ell)]
    slots=[0]*nst
    for L in lines:
        for c in stars_of[L]: slots[c]+=1
    if any(s==1 for s in slots): return None
    cap=[min(e,(2*s)//3) for s in slots]
    D=sum(cap)
    if Dt is None: Dt=(4*ell+4*e)//3
    if D<Dt: return None
    # reduce caps randomly to reach Dt (keeping >=1 where slots>0)
    k=cap[:]
    idx=[c for c in range(nst) if k[c]>1]
    while sum(k)>Dt:
        if not idx: return None
        c=rnd.choice(idx); k[c]-=1
        if k[c]<=1: idx.remove(c)
    order=list(range(ell)); rnd.shuffle(order)
    span=[np.zeros((0,e),dtype=np.int64) for _ in range(nst)]
    w=[None]*ell
    for t in order:
        cs=stars_of[lines[t]]
        full=[span[c] for c in cs if span[c].shape[0]>=k[c]]
        I=intersect(full,e,p)
        if I.shape[0]==0: return None
        coef=np.array([rnd.randrange(1,p) for _ in range(I.shape[0])],dtype=np.int64)
        v=(coef@I)%p
        w[t]=v
        for c in cs:
            if span[c].shape[0]<k[c]:
                S=np.vstack([span[c],v]); 
                if rank(S,p)>span[c].shape[0]: span[c]=S
    return lines,w,k
def run(U,stars_of,nst,ell,e,p,iters,seed,target):
    rnd=random.Random(seed); best=None; nvalid=0
    for it in range(iters):
        s=sample(U,stars_of,nst,ell,e,p,rnd)
        if s is None: continue
        lines,w,k=s; nvalid+=1
        K=build([dict(g=U[L][0],h=U[L][1],w=list(map(int,wv))) for L,wv in zip(lines,w)],e,p)
        sc=3*K['m']-2*ell+4*K['z']
        if best is None or sc<best[0]:
            best=(sc,K['m'],K['z'],K['D'],lines,[list(map(int,x)) for x in w])
            print(seed,it,nvalid,best[:4],flush=True)
            if sc<=target and K['z']==0:
                print('HIT',ell,e,json.dumps([best[4],best[5]]),flush=True); break
    return best,nvalid
def universe_reye(p):
    from reye import reye, framed
    pts,col,lines=reye()
    U=[framed(l) for l in lines]
    return finish(U,p)
def finish(U,p):
    ids={}; stars_of=[]
    for g,h in U:
        g=np.array(g);h=np.array(h)
        cs=[]
        for k,v in enumerate((g,h,g+h)):
            key=(k,proj_key(v,p)); cs.append(ids.setdefault(key,len(ids)))
        stars_of.append(cs)
    return U,stars_of,len(ids)
def universe_pg32():
    U=[]
    for g in range(1,16):
        for h in range(1,16):
            if g!=h: U.append(([(g>>i)&1 for i in range(4)],[(h>>i)&1 for i in range(4)]))
    return finish(U,2)
if __name__=='__main__':
    uni=sys.argv[1]; ell=int(sys.argv[2]); e=int(sys.argv[3]); iters=int(sys.argv[4]); seed=int(sys.argv[5])
    if uni=='reye': p=10007; U,so,nst=universe_reye(p)
    else: p=2; U,so,nst=universe_pg32()
    t=time.time()
    b,nv=run(U,so,nst,ell,e,p,iters,seed,-e)
    print('done',uni,ell,e,seed,nv,b[:4] if b else None,round(time.time()-t),flush=True)
