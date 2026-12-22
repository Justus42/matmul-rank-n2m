from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from newfilter import *

# keys (p,q,t0,t1) normalised for quotient by first colour
def keys_for(bs,ws,eq,k=8,j=13):
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    assert mu[0]>3
    keys={}
    for ks in product(range(5),repeat=3):
        if any(mu[c]>(0,3,3,3,6)[ks[c]] for c in range(3)):continue
        for name,rr,D,_ in models():
            if 2*(4+D-rr)+max((j+1)//3,(max(0,12-(4+D-rr))+1)//2)>17:continue
            for d0,d1 in ds(*gammas(name)):
                K=keyset(eq,ks,name,d0,d1)
                if not test(k,bs,ws,eq,ks,K,j):continue
                kk=tuple(sorted((z[1][0],z[1][1],z[0][0],z[0][1]) for z in K))
                keys.setdefault((kk,ks), (ks,name,d0,d1))
    return keys

def pterm(P,Q,t,a,b):
    return (P if t&1 and a else 0)^(Q if t&2 and b else 0)

def gen(eq,Rstar,T,K,ks):
    P,Q=1,1 if eq else 2
    need=[t for t in (1,2,3) if trans(ks[1],P,Q,t)[1]==0]
    flags=[0]*len(need)
    vlist=[]; allowed=[[0,0] for _ in K]; features=[0]*9; zs=[0]*len(K)
    for R,S in product(range(1,8),repeat=2):
        if R==S:continue
        n=normal(R,S)
        for supp in (0,1):
            if supp and R!=Rstar:continue
            # If n annihilates both package points, the exterior span for this
            # plane needs the extra path in this slot.
            if not dot(n,P) and not dot(n,Q) and not(supp and dot(n,T)):continue
            w=supp*dot(n,T)
            st=supp*T
            for a,b,c,d,e,f in product((0,1),repeat=6):
                m1=dot(n,P)*(a^c^e);m2=dot(n,Q)*(b^d^f)
                F=[m1,m2,w]+[a*((n>>i)&1) for i in range(3)]+[b*((n>>i)&1) for i in range(3)]
                if not any(F):continue
                masks=[];zvals=[]
                for p,q,t,u in K:
                    D0=pterm(P,Q,t,a,b)
                    D1=pterm(P,Q,u,c,d)
                    D2=pterm(P,Q,t^u,e,f)
                    if D0 not in (0,p):masks.append(0);zvals.append(0);continue
                    x=int(D0==p)
                    poss=0
                    for y in (0,1):
                        if (q*y)^D1 not in (0,R):continue
                        for eps in (0,1):
                            if ((p^q)*(x^y))^D2^(st*eps) in (0,S):poss|=1<<eps
                    masks.append(poss)
                    zvals.append(dot(n,q)*x ^ (dot(n,P)*(c^e) if u&1 else 0) ^ (dot(n,Q)*(d^f) if u&2 else 0))
                extras=[pterm(P,Q,t,c,d) not in (0,R) for t in need]
                row=(tuple(F),tuple(masks),tuple(zvals),tuple(extras))
                if row in seen:continue
                seen.add(row)
                bit=1<<len(vlist);vlist.append((R,S,supp,a,b,c,d,e,f))
                for i,v in enumerate(extras):
                    if v:flags[i]|=bit
                for i,v in enumerate(F):
                    if v:features[i]|=bit
                for i,(mask,z) in enumerate(zip(masks,zvals)):
                    if mask&1:allowed[i][0]|=bit
                    if mask&2:allowed[i][1]|=bit
                    if z:zs[i]|=bit
    return vlist,allowed,features,zs,flags

def check(eq,Rstar,T,K,model):
    global seen;seen=set()
    rows,allowed,F,z,flags=gen(eq,Rstar,T,K,model[0])
    allmask=(1<<len(rows))-1
    nodes=Counter()
    ks,name,d0,d1=model
    FULL=keyset(eq,ks,name,d0,d1)
    idx={ (z[1][0],z[1][1],z[0][0],z[0][1]):z for z in FULL }
    joint=[]
    for key in K:
        ts,L,tr,n,C,C2=idx[key]
        joint.append((C[0]|(ts[1]<<6))|((C2[1]|(ts[0]<<6))<<8))
    # common two packet columns in the pair of quotients
    MM=[(1<<6)|(1<<14),(1<<7)|(1<<15)]
    shift=len(rows)
    Jm=[F[0]|(1<<(shift+6)),F[1]|(1<<(shift+7)),F[2]]
    Jz=[z[i]|((joint[i]>>8)<<shift) for i in range(len(K))]
    def fgood(mask):return rk(x&mask for x in F)>=7 and all(x&mask for x in flags)
    if not fgood(allmask):return None,0
    # order narrow first; invariant keys as distinct
    order=sorted(range(len(K)),key=lambda i:(allowed[i][0]|allowed[i][1]).bit_count())
    def search(mask,opts,ch):
        nodes[len(ch)]+=1
        bigmask=mask|(((1<<8)-1)<<shift)
        jj=[x&bigmask for x in Jm+[Jz[i] for i,e in ch]]
        if rk(jj)!=len(jj):return None
        if rk(jj+[Jz[i]&bigmask for i in opts])<11:return None
        bb=MM+[joint[i] for i,e in ch]
        if rk(bb)!=len(bb):return None
        if rk(bb+[joint[i] for i in opts])<10:return None
        if len(ch)==8:
            ks,name,d0,d1=model
            FULL=keyset(eq,ks,name,d0,d1)
            idx={ (zz[1][0],zz[1][1],zz[0][0],zz[0][1]):zz for zz in FULL }
            ksels=[idx[K[i]] for i,e in ch]
            if not test(8,(6,7,8),(6,7,8),eq,ks,ksels,13):return None
            if rk(x&mask for x in F[:3]+[z[i] for i,e in ch])>=7:
                return ch,mask
            return None
        if len(opts)<8-len(ch):return None
        # Maximal possible output rank with all still-available keys
        if rk(x&mask for x in F[:3]+[z[i] for i,e in ch]+[z[i] for i in opts])<7:return None
        live=[]
        for i in opts:
            if rk(bb+[joint[i]])<=len(bb):continue
            vv=set()
            for e in (0,1):
                m=mask&allowed[i][e]
                if m not in vv and fgood(m):vv.add(m)
            if vv:live.append((i,vv))
        if len(live)<8-len(ch):return None
        for x,(i,vv) in enumerate(live):
            if len(live)-x<8-len(ch):break
            for m in sorted(vv,reverse=True):
                eps=0 if m==(mask&allowed[i][0]) else 1
                ans=search(m,[j for j,_ in live[x+1:]],ch+[(i,eps)])
                if ans:return ans
        return None
    ans=search(allmask,order,[])
    if ans:
        ch,mask=ans
        return {'keys':[(K[i],e) for i,e in ch],'slots':[rows[i] for i in range(len(rows)) if mask>>i&1],'Rstar':Rstar,'T':T},sum(nodes.values())
    return None,sum(nodes.values())

def main():
    bs=ws=(6,7,8)
    for eq in (False,True):
        data=keys_for(bs,ws,eq)
        print('point equality',eq,'keysets',len(data),'size histogram',sorted(Counter(len(x[0]) for x in data).items()),flush=True)
        tot=0;cnt=0
        # exact symmetry check: subgroup fixes packet points and f=4.
        gp=[]
        for a,b,c in product(range(1,8),repeat=3):
            if a!=1 or (not eq and b!=2) or rk([a,b,c])!=3:continue
            g=tuple(xors((a,b,c)[i] for i in range(3) if v>>i&1) for v in range(8))
            if any(dot(4,g[v])!=dot(4,v) for v in range(8)):continue
            if all((tuple(sorted((g[p],g[q],t,u) for p,q,t,u in K)),ks) in data for K,ks in data):gp.append(g)
        pairs=[(R,T) for R,T in product(range(1,8),repeat=2) if R!=T and (R,T)==min((g[R],g[T]) for g in gp)]
        print('verified symmetry size',len(gp),'pairs',len(pairs),flush=True)
        for (K,ks),model in sorted(data.items(),key=lambda x:(-len(x[0][0]),x[0])):
            for R,T in pairs:
                ans,n=check(eq,R,T,K,model);tot+=n;cnt+=1
                if ans:
                    print('RELAXED WITNESS',model,'nodes',tot,'tests',cnt,flush=True)
                    ans['model']=model;ans['eq']=eq;print(ans,flush=True)
                    return
            if cnt%420==0:print('tests',cnt,'nodes',tot,flush=True)
        print('NO WITNESS',eq,'tests',cnt,'nodes',tot,flush=True)
if __name__=='__main__':main()
