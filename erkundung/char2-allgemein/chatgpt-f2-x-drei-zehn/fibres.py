# Exact coefficient-fibre loss budget, no physical m-dimensional factor list.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from slot import *
from ownership import decomposition
import ast,sys,time
from functools import lru_cache

def readforms():
    valid={}
    for fn in ('normold.txt','normnew.txt'):
        for line in open(fn):
            if ' results ' not in line: continue
            z,res=line.split(' results ')
            valid[ast.literal_eval(z)]=[r for r in ast.literal_eval(res) if r[2]>=0]
    for line in open('slot.txt'):
        if not line.startswith('PASS'):continue
        z=ast.literal_eval(line.split(' cap ')[0][5:])
        if z[0]=='zero' and int(line.split(' cap ')[1].split()[0])<6:continue
        yield z,valid.get(z,[])

def codim_spaces(M, loss):
    B=basis(M);d=len(B)
    for S in subs(tuple(1<<i for i in range(d))):
        if len(S)!=1<<(d-loss):continue
        yield frozenset(coeff(S,B)) # basis; convert below

@lru_cache(None)
def allsubs(M):
    B=basis(M);d=len(B)
    s=defaultdict(list)
    for F in subs(B):
        V=frozenset(span(coeff(F,B)))
        s[d-(len(V).bit_length()-1)].append(V)
    return dict(s)

def fibres(M,budget,j0,J):
    # loss exactly budget; choose subspaces containing or not common intersection
    domains=[allsubs(tuple(M[P])) for P in PTS]
    def rec(i,left,V,C):
        if i==7:
            if left==0 and len(C)==1<<j0:yield V
            return
        for loss in range(left+1):
            for W in domains[i].get(loss,[]):
                CC=C&W
                if len(CC)<1<<j0:continue
                yield from rec(i+1,left-loss,V+(W,),CC)
    yield from rec(0,budget,(),J)

def setrank(vals):return len(vals).bit_length()-1

def maskvec(s):return sum(1<<v for v in s)

def makeoptions(M,Y,V):
    # Full affine linear variation of active key and both common references.
    # This layout is also usable for exact common-Y tests later.
    w=15
    Yopts=[]
    for p,q,x,y in Y:
        P=p or q
        B=basis(M[P])
        if not p: cols=[(0,tensor(P,v,5)) for v in B]+[(tensor(P,v,5),tensor(P,v,5))for v in B]
        elif not q: cols=[(tensor(P,v,5),0) for v in B]+[(tensor(P,v,5),tensor(P,v,5))for v in B]
        else: cols=[(tensor(P,v,5),0) for v in B]+[(0,tensor(P,v,5))for v in B]
        Yopts.append((p,q,x,y,cols))
    paths=lambda p,q,x,y:(tensor(p,x,w),tensor(q,y,w),tensor(p^q,x^y,w))
    psi=lambda p,q,x,y:tensor(q,x^y,w)
    data=[]
    for p,q,l,g,e,x,y in V:
        shifts=[]
        for v in basis(set(M[p])&set(M[q])):
            dx,dy=tensor(p,v,5),tensor(q,v,5)
            shifts.append((*paths(p,q,dx,dy),psi(p,q,dx,dy)))
        for j,(P,Q,a,b,opts) in enumerate(Yopts):
            if l>>j&1:
                for dx,dy in opts:shifts.append((*paths(P,Q,dx,dy),psi(P,Q,dx,dy)))
        data.append((p,q,l,(*g,e),tuple(shifts)))
    return data

def exact_key(B, base, shifts):
    # Solve affine membership in B for all three corrected paths simultaneously.
    # Carry the e-coordinate along elimination, no enumeration of lifts.
    code=lambda a:(rem(a[0],B)|(rem(a[1],B)<<45)|(rem(a[2],B)<<90),a[3])
    piv={}; kernel=[]
    for row in shifts:
        x,e=code(row)
        while x:
            t=x.bit_length()-1
            if t not in piv:piv[t]=(x,e);break
            y,f=piv[t];x^=y;e^=f
        if not x:kernel.append(e)
    x,e=code(base)
    while x:
        t=x.bit_length()-1
        if t not in piv:return None
        y,f=piv[t];x^=y;e^=f
    return (e,*basis(kernel))

def allowed_count(V):
    return sum(min(2,n)for n in Counter((p,q)for p,q,*_ in V).values())

def scan(z, nr, relaxed=False,maxloss=None,onlyj=None):
    src,k,d,c,p,r,L,*_=z
    LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
    J=frozenset.intersection(*(frozenset(M[P])for P in PTS)); jstar=setrank(J); bs=len(S)
    nU=3*len(U);D0=makeoptions(M,Y,V)
    info=Counter(); survivors=[]
    # Full necessary budget, not restricted by the old normalcheck beyond capacity.
    for a in range(max(0,25-bs),3*k+1):
      g=bs-25+a
      for rho in ((0,) if k==0 else (0,1)):
        for j0 in range(jstar+1):
            if onlyj is not None and j0!=onlyj:continue
            if rho==1 and j0==0:continue
            if k==0 and j0!=0:continue
            t=a+rho-j0; loss=g+jstar-j0
            if not 0<=t<=3*k or loss<0 or (maxloss is not None and loss>maxloss):continue
            # At least 5 active, at most cap. In the new 24 use the sharper Part VIII six.
            minact=6 if src in ('new','zero') else 5
            maxact=min(K,12)
            if rho==1 and src=='new':minact=7
            if minact>maxact:continue
            for F in fibres(M,loss,j0,J):
                info[a,rho,j0,'input']+=1
                B=basis(tensor(P,tensor(P,v,5),15)for P,W in zip(PTS,F) for v in basis(W));assert len(B)==25-a
                Inact=basis(tensor(q,tensor(p,v,5),15)for p,q in FR2 for v in basis(F[p-1]&F[q-1]&F[(p^q)-1]))
                BI=basis((*B,*Inact))
                if len(BI)+maxact<nU:
                    info[a,rho,j0,'inactive rank']+=1;continue
                # Every key independently feasible; allowing separate Y on each key is a relaxation.
                val=[];E=[]
                for p,q,l,b0,ds in D0:
                    ee=exact_key(B,b0,ds)
                    if ee is not None:val.append((p,q,l));E.extend(ee)
                cap=allowed_count(val)
                if cap<minact or len(BI)+cap<nU:
                    info[a,rho,j0,'key capacity']+=1;continue
                if len(basis((*BI,*E)))<nU:
                    info[a,rho,j0,'total span']+=1;continue
                info[a,rho,j0,'pass']+=1
                survivors.append((a,rho,j0,tuple(maskvec(W)for W in F),len(BI),cap))
    return sorted(info.items()),survivors

if __name__=='__main__':
    args=sys.argv[1:]; want=args[0]if args else 'new'
    for i,(z,res) in enumerate(readforms()):
        if z[0]!=want or (len(args)>1 and z[1]!=int(args[1])):continue
        if len(args)>2 and i!=int(args[2]):continue
        hh,ss=scan(z,i,maxloss=int(args[3])if len(args)>3 else None)
        print(i,z,hh,'survivors',len(ss),ss[:2],flush=True)
