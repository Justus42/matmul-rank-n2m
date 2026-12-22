from itertools import product
from functools import lru_cache
from collections import Counter
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contract import dot,rk,tp,key_image,models
from filter import trans,top,U,normal

def gammas(name):
    if name=='only1':return 1,0
    if name=='only2':return 0,1
    if name=='equal':return 1,1
    return 1,2
def ds(g1,g2):
    G=sorted({0,g1,g2,g1^g2})
    return list(product(G,G))+[(4,x) for x in G]+[(x,4) for x in G]+[(4,4^x) for x in G]+[(4,8)]
def ys(P,Q,D,a):
    out=[]
    for p,k in ((P,0),(Q,1)):
        for c in range(3):
            ls=[0 if i==c else p for i in range(3)]
            gs=[tp(ls[i],a[k][i],D) for i in range(3)]
            out.append((gs,tp(ls[1],a[k][0],D),(0 if c==0 else 1<<k)|((0 if c==1 else 1<<k)<<2)))
    return out

@lru_cache(None)
def tables(eq,name,ds0,ds1,ks):
    P,Q=1,1 if eq else 2
    f=4 # through P,Q or one of the three through P
    _,rankD,D,a=next(x for x in models() if x[0]==name)
    g1,g2=gammas(name)
    if eq and ((ds0==ds1==0) or (ds0==g1 and ds1==g2)):return None
    n1=(0,g1,ds0);n2=(g2,0,ds1) if not eq else (0,g2,ds1)
    # A common binary normal for the whole skew image is impossible.
    for f0 in range(1,8):
        if all(all(n[i]==(next((x for x in n if x),0) if f0>>i&1 else 0) for i in range(3)) for n in (n1,n2)):
            return None
    def ann(p,t):
        return True if not t else not xors((n1[i] if t&1 else 0)^(n2[i] if t&2 else 0) for i in range(3) if p>>i&1)
    fs=[f for f in range(1,8) if not dot(f,P) and not dot(f,Q)]
    out=[]
    ims=ys(P,Q,D,a)
    for t,u in product(range(4),repeat=2):
        if not(t or u):continue
        ts=(t,u,t^u)
        tr=[trans(ks[c],P,Q,ts[c]) for c in range(3)]
        if any(d<0 for p,d in tr):continue
        m=sum(1<<c for c,(p,d) in enumerate(tr) if d)
        for x,y in product(range(1,8),repeat=2):
            if x==y:continue
            L=(x,y,x^y)
            if any(d and p!=L[c] for c,(p,d) in enumerate(tr)):continue
            if any(not ann(L[c],ts[c]) for c in range(3)):continue
            im=key_image(P,Q,f,D,a,ts,L)
            if im is None:continue
            out.append((ts,L,tr,m,normal(x,y)))
            ims.append((*im,t|(u<<2)))
    if not out:return None
    qmin=3*(D-rankD)-1
    # Fixed scalar combination of diagonal blocks with one cross block
    rks=[rk(cross^xors(gs[i] for i in range(3) if mask>>i&1) for gs,cross,label in ims) for mask in range(8)]
    labelcap=rk((cross<<4)|label for gs,cross,label in ims)-rk(label for gs,cross,label in ims)
    if min(min(rks),labelcap)<qmin:return None
    if any(not any(any(dot(f,l) for l in L) for _,L,_,_,_ in out) for f in fs):return None
    cross=[[[] for _ in range(3)] for _ in range(3)]
    for ts,L,tr,m,n in out:
        for c,(p,d) in enumerate(tr):
            if d:
                for e in range(3):
                    if e!=c:cross[c][e].append((L[e] if d&1 else 0)^((L[e] if d&2 else 0)<<3))
    cr=tuple(min(rk(cross[c][e]) for e in range(3) if e!=c) for c in range(3))
    C=[Counter((m&i).bit_count() for _,_,_,m,_ in out) for i in range(8)]
    E={f:[Counter((m&i).bit_count() for _,L,_,m,_ in out if dot(f,L[0]) or dot(f,L[1])) for i in range(8)] for f in fs}
    N=Counter(n for *_,n in out)
    cap=[sum(min(4,N[p]) for p in range(1,8) if p not in s) for s in U]
    return len(out),cr,C,E,cap,min(min(rks),labelcap)

def xors(xs):
    a=0
    for x in xs:a^=x
    return a

@lru_cache(None)
def possible(k,jwidth,bs,ws,eq,tight):
    if eq and tight:return ()
    N=16-k
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    I=[sum(mu[c] for c in range(3) if j>>c&1) for j in range(8)]
    names=[]
    K=[ks for ks in product(range(5),repeat=3) if not any((ks[c]>0 and ws[c]==13) or mu[c]>(0,3,3,3,6)[ks[c]] for c in range(3))]
    for name,rankD,D,_ in models():
        if 2*(4+D-rankD)+max((jwidth+1)//3, (max(0,12-(4+D-rankD))+1)//2)>17:
            continue
        g1,g2=gammas(name)
        found=False
        for ks in K:
            for d0,d1 in ds(g1,g2):
                T=tables(eq,name,d0,d1,ks)
                if T is None:continue
                length,cr,C,E,cap,_=T
                if length<N or any(a>b for a,b in zip(mu,cr)):continue
                if any(min(N,z)+k<4*(3-(len(s).bit_length()-1)) for z,s in zip(cap,U)):continue
                if any(top(C[j],N)<I[j] for j in range(1,8)):continue
                ok=True
                for ext in E.values():
                    for j in range(1,8):
                        z=max(ext[j])
                        tab=C[j].copy();tab[z]-=1
                        if z+top(tab,N-1)<I[j]:ok=False;break
                    if not ok:break
                if ok:found=True;break
            if found:break
        if found:names.append(name)
    return tuple(names)

def main():
    rows=[json.loads(s) for s in open(sys.argv[1])]
    H=Counter();N=Counter();out=[]
    for z,r in enumerate(rows):
        k,j,D=r['kappa0'],r['j'],r['D']
        tight=j in (10,11,12) and D==j+8
        fits=[]
        for w,b,W,K in r['width_signatures']:
            mask=K&3;nm=[]
            for eq,bit in ((False,1),(True,2)):
                if not K&(bit<<2):continue
                v=possible(k,j,tuple(b),tuple(W),eq,tight)
                nm.append([eq,v])
                if v:mask|=bit<<2
                for n in v:N[n]+=1
            if mask:fits.append([w,b,W,mask,nm])
        if fits:
            r['width_signatures']=fits;r['keilmask']=0
            for w,b,W,m,_ in fits:r['keilmask']|=m
            out.append(r);H[k]+=1

    print('Rows:',len(out),'by kappa',sorted(H.items()))
    print('Masks:',sorted(Counter(r['keilmask'] for r in out).items()))
    print('Models:',sorted(N.items()))
    print('Surviving signatures:',sum(len(r['width_signatures']) for r in out))
    for r in out:
        if r['kappa0']==max(H):print({k:v for k,v in r.items() if k!='width_signatures'},'signatures',len(r['width_signatures']))
    with open(sys.argv[2],'w') as f:
        for r in out:print(json.dumps(r,separators=(',',':')),file=f)
if __name__=='__main__':main()

