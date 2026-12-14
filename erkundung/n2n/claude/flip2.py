import random, sys, time
import flip
def tens(S,n,m):
    T={}
    for a,b,c in S:
        for x in flip.bits(a):
            for y in flip.bits(b):
                T[(x,y)]=T.get((x,y),0)^c
    return {k:v for k,v in T.items() if v}
def stdnm(n,m):
    return [(1<<(i*2+k),1<<(k*m+j),1<<(i*m+j)) for i in range(n) for k in range(2) for j in range(m)]
def search(n,m,target,tmax,seed,start=None):
    flip.n,flip.m=n,m
    T0=tens(stdnm(n,m),n,m)
    rnd=random.Random(seed)
    S=list(start) if start else stdnm(n,m); best=len(S); t0=time.time(); plateau=0
    bestS=list(S)
    while time.time()-t0<tmax:
        p=rnd.randrange(3)
        groups={}
        for idx,t in enumerate(S): groups.setdefault(t[p],[]).append(idx)
        cand=[g for g in groups.values() if len(g)>1]
        if not cand or plateau>50000:
            S=list(bestS)
            i,j=rnd.sample(range(len(S)),2)
            a,b,c=S[i]; A,B,C=S[j]
            S[i]=(A,b,c); S.append((a^A,b,c)); plateau=0; continue
        g=rnd.choice(cand); i,j=rnd.sample(g,2)
        q=[x for x in range(3) if x!=p]; u,v=q if rnd.random()<0.5 else q[::-1]
        ti=list(S[i]); tj=list(S[j]); ti[u]^=tj[u]; tj[v]^=ti[v]
        S[i]=tuple(ti); S[j]=tuple(tj)
        L=len(S); S=flip.reduce(S)
        plateau = 0 if len(S)<L else plateau+1
        if len(S)<best:
            best=len(S); bestS=list(S)
            print(n,m,'rank',best,round(time.time()-t0,1),flush=True)
            assert tens(S,n,m)==T0
            if best<=target: return S
    return None
def embed(S,n0,m0,rows,cols,n,m):
    out=[]
    for a,b,c in S:
        A=0;B=0;C=0
        for x in flip.bits(a):
            i,k=divmod(x,2); A|=1<<(rows[i]*2+k)
        for y in flip.bits(b):
            k,j=divmod(y,m0); B|=1<<(k*m+cols[j])
        for z in flip.bits(c):
            i,j=divmod(z,m0); C|=1<<(rows[i]*m+cols[j])
        out.append((A,B,C))
    return out
if __name__=='__main__':
    seed=int(sys.argv[1])
    S33=None
    while S33 is None: S33=search(3,3,15,60,seed)
    S32=None
    while S32 is None: S32=search(3,2,11,30,seed)
    S23=None
    while S23 is None: S23=search(2,3,11,30,seed)
    S22=None
    while S22 is None: S22=search(2,2,7,30,seed)
    R1=[0,1,2];R2=[3,4];C1=[0,1,2];C2=[3,4]
    start=embed(S33,3,3,R1,C1,5,5)+embed(S32,3,2,R1,C2,5,5)+embed(S23,2,3,R2,C1,5,5)+embed(S22,2,2,R2,C2,5,5)
    print('start',len(start),flush=True)
    S=search(5,5,40,1500,seed,start)
    if S:
        with open(f'gf2_525_{seed}.txt','w') as f:
            for a,b,c in S: f.write(f'{a} {b} {c}\n')
        print('FOUND',flush=True)
