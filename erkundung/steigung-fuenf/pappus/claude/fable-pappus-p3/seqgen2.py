# Design-space local search: state=(lines,k,order); weights generic by sequential construction; exact score via build
import random, sys, time, json, math, numpy as np
from kp import build, rank
from seqgen import intersect, universe_reye
def construct(U,so,nst,lines,k,order,e,p,rnd):
    span=[np.zeros((0,e),dtype=np.int64) for _ in range(nst)]
    w=[None]*len(lines)
    for t in order:
        cs=so[lines[t]]
        full=[span[c] for c in cs if span[c].shape[0]>=k[c]]
        I=intersect(full,e,p)
        if I.shape[0]==0: return None
        coef=np.array([rnd.randrange(1,p) for _ in range(I.shape[0])],dtype=np.int64)
        v=(coef@I)%p; w[t]=v
        for c in cs:
            if span[c].shape[0]<k[c]:
                S=np.vstack([span[c],v])
                if rank(S,p)>span[c].shape[0]: span[c]=S
    return w
def evalstate(U,so,nst,lines,k,order,e,p,rnd):
    w=construct(U,so,nst,lines,k,order,e,p,rnd)
    if w is None: return (999,0,0,0),None
    K=build([dict(g=U[L][0],h=U[L][1],w=list(map(int,x))) for L,x in zip(lines,w)],e,p)
    return (3*K['m']-2*len(lines)+4*K['z'],K['m'],K['z'],K['D']),w
def search(ell,e,iters,seed,p=10007,T0=2.5,T1=0.4,tag=''):
    rnd=random.Random(seed)
    U,so,nst=universe_reye(p)
    Dt=(4*ell+4*e)//3
    while True:
        lines=[rnd.randrange(len(U)) for _ in range(ell)]
        slots=[0]*nst
        for L in lines:
            for c in so[L]: slots[c]+=1
        k=[min(e,(2*s)//3) for s in slots]
        if min(slots)>=2 and sum(k)>=Dt: break
    idx=[c for c in range(nst) if k[c]>1]
    while sum(k)>Dt:
        c=rnd.choice(idx); k[c]-=1
        if k[c]<=1: idx.remove(c)
    order=list(range(ell)); rnd.shuffle(order)
    cur,w=evalstate(U,so,nst,lines,k,order,e,p,rnd); best=(cur,None)
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        l2=lines[:]; k2=k[:]; o2=order[:]
        r=rnd.random()
        if r<0.35:
            l2[rnd.randrange(ell)]=rnd.randrange(len(U))
        elif r<0.6:
            a=rnd.randrange(nst); b=rnd.randrange(nst)
            if a==b or k2[a]<=1 or k2[b]>=e: continue
            k2[a]-=1; k2[b]+=1
        elif r<0.7:
            a=rnd.randrange(nst); d=rnd.choice((-1,1))
            if not (1<=k2[a]+d<=e): continue
            k2[a]+=d
        else:
            i=rnd.randrange(ell); j=rnd.randrange(ell); o2[i],o2[j]=o2[j],o2[i]
        new,w2=evalstate(U,so,nst,l2,k2,o2,e,p,rnd)
        if new[0]<=cur[0] or rnd.random()<math.exp((cur[0]-new[0])/T):
            lines,k,order,cur,w=l2,k2,o2,new,w2
            if cur[0]<best[0][0]:
                best=(cur,dict(lines=lines[:],k=k[:],order=order[:],w=[list(map(int,x)) for x in w]))
                print(tag,seed,it,cur,flush=True)
                if cur[2]==0 and cur[0]<=-e:
                    print('HIT',ell,e,json.dumps(best[1]),flush=True); return best
    print('BESTSTATE',ell,e,seed,best[0],json.dumps(best[1]),flush=True)
    return best
if __name__=='__main__':
    ell=int(sys.argv[1]); e=int(sys.argv[2]); iters=int(sys.argv[3]); seed=int(sys.argv[4])
    search(ell,e,iters,seed,tag='%d,%d'%(ell,e))
