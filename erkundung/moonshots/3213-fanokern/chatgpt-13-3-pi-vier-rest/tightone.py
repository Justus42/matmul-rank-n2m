from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from newfilter import *

def mat(p,q,x,y):
    # left 6 bits, right 2 bits
    a=p|(q<<3)
    return (a if x else 0)|((a if y else 0)<<6)
def paths(p,q,x,y):return(p*x,q*y,(p^q)*(x^y))
def pp(P,Q,t,a,b):
    return (P*a if t&1 else 0)^(Q*b if t&2 else 0)

def ys_for(P,Q,bits,c):
    a,b,d,e,f,g=bits # 2 package bits per colour
    base=[]
    for p,x,y,z in [(P,a,d,f),(Q,b,e,g)]:
        base += [(p,p,x,y),(p,0,x,x^z),(0,p,y^z,y)]
    R=4
    if c==0:base += [(R,0,1,1),(R,R,1,0)]
    if c==1:base += [(0,R,1,1),(R,R,0,1)]
    if c==2:base += [(R,0,0,1),(0,R,1,0)]
    return base

def cut_bound(products):
    # G independent projected products grouped by equal left matrix.
    # A minimum-weight basis of dependencies gives an upper rank for the
    # cut tensor. Weight = rank of supporting left matrices (safe).
    by={}
    for p,q,x,y in products:
        if x or y:by.setdefault(p|(q<<3),set()).add(x|(y<<1))
    L=[];V=[]
    for a,rs in sorted(by.items()):
        bb=[]
        for r in sorted(rs):
            if rk(bb+[r])>len(bb):bb.append(r)
        for r in bb:
            L.append(a);V.append((a if r&1 else 0)^((a if r&2 else 0)<<6))
    piv={};rels=[]
    for i,v in enumerate(V):
        b=1<<i
        while v:
            t=v.bit_length()
            if t not in piv:piv[t]=(v,b);break
            w,c=piv[t];v^=w;b^=c
        if not v:rels.append(b)
    G=len(V);r=len(piv)
    assert r+len(rels)==G
    if 64-G+2*len(rels)>58:return 64-G+2*len(rels) # lower bound on our upper-bound formula, safe for rejection decision
    words=[0]
    for v in rels:words += [x^v for x in words]
    cost=[];basis=[]
    for w in words[1:]:
        cost.append((rk(L[i] for i in range(G) if w>>i&1),w))
    for k,w in sorted(cost):
        if rk([v for _,v in basis]+[w])>len(basis):basis.append((k,w))
    return 64-G+sum(k for k,w in basis)

def pass_subset(K,model,eq,bs,ws,k,j):
    ks,name,d0,d1=model
    if not test(k,bs,ws,eq,ks,K,j):return False
    if name=='binary':return True
    P,Q=1,1 if eq else 2
    _,rr,D,a=next(x for x in models() if x[0]==name)
    ims=ys(P,Q,D,a)
    for ts,L,*_ in K:
        im=key_image(P,Q,4,D,a,ts,L)
        ims.append((*im,ts[0]|(ts[1]<<2)))
    qmin=3*(D-rr)-1
    rks=[rk(cross^xors(gs[i] for i in range(3) if mask>>i&1) for gs,cross,label in ims) for mask in range(8)]
    cap=rk((cross<<4)|label for gs,cross,label in ims)-rk(label for gs,cross,label in ims)
    return min(min(rks),cap)>=qmin

def slots(c,K,model,bs,ws,k,j):
    P,Q=1,2
    N=16-k
    for bits in product((0,1),repeat=6):
        base=ys_for(P,Q,bits,c)
        B=[mat(*v) for v in base]
        F=[mat(P,0,0,1)^mat(0,P,1,0) for P in (1,2,4)]
        candidates=[]
        for z in K:
            ts,L=z[:2];p,q=L[:2]
            target=[pp(P,Q,ts[i],bits[2*i],bits[2*i+1]) for i in range(3)]
            poss=[]
            for x,y in product((0,1),repeat=2):
                v=paths(p,q,x,y)
                if all(v[i]^target[i] in ((0,4) if i==c else (0,)) for i in range(3)):
                    poss.append((p,q,x,y))
            assert len(poss)<=1
            if poss:candidates.append((z,poss[0]))
        if len(candidates)<N:continue
        vs=B+[mat(*v) for z,v in candidates]
        if rk(vs+F)>rk(vs) or rk(vs)<6:continue
        # exact subset; as soon as one survives a local test, stop on its model
        for ix in itertools.combinations(range(len(candidates)),N):
            kk=[candidates[i][0] for i in ix]
            if not pass_subset(kk,model,False,bs,ws,k,j):continue
            pp0=base+[candidates[i][1] for i in ix]
            vs=[mat(*v) for v in pp0]
            rr=rk(vs)
            if rr<6 or rk(vs+F)>rr:continue
            if cut_bound(pp0)<=58:continue
            return bits,tuple((z[1][:2],z[0][:2]) for z in kk),rr
    return None

def main():
    rows=list(map(json.loads,open('rest-code4.jsonl')))
    targets=[r for r in rows if r['kappa0']==8 and r['j']==12 and r['r']!=[4,8,8]]
    out=[]
    for r in targets:
        fits=[]
        for w,bs,ws,mask,models0 in r['width_signatures']:
            cs=[i for i in range(3) if sorted([bs[j]-(i==j) for j in range(3)])==r['r'] and all(w[j]<=bs[j]-(i==j) for j in range(3))]
            assert cs
            mu=tuple(max(0,16+b-3*W) for b,W in zip(bs,ws))
            masknew=0;namesnew=[]
            for name in (['binary'] if mask&1 else [])+[n for eq,ns in models0 if not eq for n in ns]:
                found=None
                for ks in product(range(5),repeat=3):
                    if any(mu[i]>(0,3,3,3,6)[ks[i]] for i in range(3)):continue
                    for d0,d1 in ([(0,0)] if name=='binary' else ds(*gammas(name))):
                        K=keyset(False,ks,name,d0,d1)
                        if not test(8,bs,ws,False,ks,K,12):continue
                        found=next((v for c in cs if (v:=slots(c,K,(ks,name,d0,d1),bs,ws,8,12))),None)
                        if found:break
                    if found:break
                print('case',r['r'],w,bs,ws,name,'survives',bool(found),flush=True)
                if found:
                    if name=='binary':masknew|=1
                    else:masknew|=4;namesnew.append(name)
            if masknew:fits.append([w,bs,ws,masknew,[[False,namesnew]] if namesnew else []])
        print('ROW',r['r'],len(r['width_signatures']),'->',len(fits),flush=True)
        if fits:
            r['width_signatures']=fits;r['keilmask']=0
            for z in fits:r['keilmask']|=z[3]
            out.append(r)
    with open('rest-tightone.jsonl','w') as f:
        for r in out:print(json.dumps(r,separators=(',',':')),file=f)
if __name__=='__main__':main()
