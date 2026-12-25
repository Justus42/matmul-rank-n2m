from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pure import *
def raw_all(line):
    head,T,plane,L,P,P3,Q,opts,R,tar=getmodel(line)
    Bs,c,fi,*pvec=head;pfull=[0]*c+pvec;pp=[sum(((v>>i)&1)<<g for g,v in enumerate(pfull))for i in range(3)]
    def xok(b):return all(not par(b&t)for t in T)
    A=[]
    for a,b in product(range(1,8),repeat=2):
        if a==b:continue
        N=cross(a,b)
        for e in range(64):
            x,y=pe(b,e),pe(a,e)
            if e and xok(x) and xok(y):A.append((0,tensor(a,b,x,y),a,b,e))
            if plane and par(N&(plane.bit_length()-1)):continue
            x=pe(a,pp[2])^pe(b,e);y=pe(a,e^pp[1])^pe(b,pp[0])
            if xok(x) and xok(y):A.append((N,tensor(a,b,x,y),a,b,e))
    return head,T,plane,L,P,A,tar
def localP(L,P,f):
    co=coordinate(P)
    N=[[]]+[[e for e in L[p] if not par(f&co(square(p,e)))] for p in range(1,8)]
    B=basis(square(p,e)for p in range(1,8)for e in N[p])
    assert len(B)==25
    return N,B
def calcgroups(A,B,N,tar):
    BP3=basis(x<<(54*v)for x in B.values()for v in range(3))
    Y=[]
    for p in range(1,8):
        for e in N[p]:
            for v in range(3):Y.append(representative(p,v,e));Y.append(tau(square(p,e)))
    YB=basis(Y);assert len(YB)==100
    # raw modulo Ymax(P), target residue and signatures
    sig=defaultdict(list)
    for n,z,*_ in A:sig[red(eps(z),BP3)|(n<<162)].append(red(z,YB))
    sig={s:list(basis(v).values()) for s,v in sig.items()}
    T=basis(red(x,YB) for x in tar)
    return sig,T
from collections import defaultdict
def diag():
    root=Path(__file__).resolve().parent.parent
    seen=set()
    for a in map(json.loads,(root/'work/hyper.jsonl').read_text().splitlines()):
        if not a['hyper'] or not a['hyper']['rest']:continue
        h,T,pl,L,P,A,tar=raw_all(a['model'])
        if tuple(T) in seen:continue
        seen.add(tuple(T))
        for vals in a['hyper']['rest'][:10]:
            f=vals[0];N,B=localP(L,P,f)
            sig,t=calcgroups(A,B,N,tar);print(h,T,f,'groups',len(sig),'rank',len(basis(sig)), 'raw',len(A),'target',len(t),'hist',Counter(map(len,sig.values())),flush=True)
if __name__=='__main__':diag()
