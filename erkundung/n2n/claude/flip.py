import random, sys, time
# <n,2,m> over GF(2); A: n x 2 bits index i*2+k ; B: 2 x m index k*m+j ; C: n x m index i*m+j
import os
n,m=int(os.environ.get("NN",5)),int(os.environ.get("MM",5))
def std():
    S=[]
    for i in range(n):
        for k in range(2):
            for j in range(m):
                S.append((1<<(i*2+k), 1<<(k*m+j), 1<<(i*m+j)))
    return S
def tensor(S):
    T={}
    for a,b,c in S:
        for x in bits(a):
            for y in bits(b):
                key=(x,y); T[key]=T.get(key,0)^c
    return {k:v for k,v in T.items() if v}
def bits(v):
    r=[];i=0
    while v:
        if v&1:r.append(i)
        v>>=1;i+=1
    return r
T0=tensor(std())
def reduce(S):
    changed=True
    while changed:
        changed=False
        S=[t for t in S if t[0] and t[1] and t[2]]
        seen={}
        for idx,(a,b,c) in enumerate(S):
            for p,key in ((2,(a,b)),(1,(a,c)),(0,(b,c))):
                kk=(p,key)
                if kk in seen:
                    j=seen[kk]
                    A,B,C=S[j]
                    if p==2: S[j]=(a,b,C^c)
                    elif p==1: S[j]=(a,B^b,c)
                    else: S[j]=(A^a,b,c)
                    S.pop(idx); changed=True;break
                seen[kk]=idx
            if changed: break
    return S
def run(seed,target,tmax):
    rnd=random.Random(seed)
    S=std(); best=len(S); t0=time.time(); steps=0; plateau=0
    while time.time()-t0<tmax:
        steps+=1
        p=rnd.randrange(3)
        # find pairs with equal factor p
        groups={}
        for idx,t in enumerate(S):
            groups.setdefault(t[p],[]).append(idx)
        cand=[g for g in groups.values() if len(g)>1]
        if not cand or plateau>20000:
            # plus transition: split a random term
            i,j=rnd.sample(range(len(S)),2)
            a,b,c=S[i]; A,B,C=S[j]
            # a⊗b⊗c + A⊗B⊗C = (a-A)⊗b⊗c + A⊗(b-B)⊗c ... use: a⊗b⊗c = A⊗b⊗c + (a+A)⊗b⊗c
            S[i]=(A,b,c); S.append((a^A,b,c))
            plateau=0
            continue
        g=rnd.choice(cand); i,j=rnd.sample(g,2)
        q=[x for x in range(3) if x!=p]; u,v=q if rnd.random()<0.5 else q[::-1]
        ti=list(S[i]); tj=list(S[j])
        ti[u]^=tj[u]; tj[v]^=ti[v]
        S[i]=tuple(ti); S[j]=tuple(tj)
        L=len(S); S=reduce(S)
        if len(S)<L: plateau=0
        else: plateau+=1
        if len(S)<best:
            best=len(S); print(seed,'rank',best,'steps',steps,round(time.time()-t0,1),flush=True)
            if best<=target:
                assert tensor(S)==T0
                return S
    return None
if __name__=='__main__':
    seed=int(sys.argv[1]); S=run(seed,40,float(sys.argv[2]))
    if S:
        with open(f'gf2_525_{seed}.txt','w') as f:
            for a,b,c in S: f.write(f'{a} {b} {c}\n')
