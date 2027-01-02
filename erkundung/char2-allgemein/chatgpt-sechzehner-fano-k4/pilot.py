from check import *
from q_models import complete
from collections import defaultdict
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def unit(m):return [(1<<(2*i+j),1<<(j*m+k),1<<(i*m+k)) for i in range(3) for j in range(2) for k in range(m)]
def transform(x,d,n,g):
    return XOR(Blin(g,(x>>(j*d))&((1<<d)-1))<<(j*n) for j in range(x.bit_length()//d+1))
def idmap(m):return [1<<i for i in range(m)]
def direct(X,m,Y,n):
    return [(a,transform(b,m,m+n,idmap(m)),transform(c,m,m+n,idmap(m)))for a,b,c in X]+[(a,transform(b,n,m+n,[1<<(m+i)for i in range(n)]),transform(c,n,m+n,[1<<(m+i)for i in range(n)]))for a,b,c in Y]
def span(T,m):return basis(ten(a,b,2*m)for a,b,c in T)
def palette(T,m):
    S=span(T,m);Sperp=null(S,12*m);M=(1<<(2*m))-1
    H={}
    for a in range(1,64):
        rows=basis(XOR((s>>(j*2*m))&M for j in range(6)if a>>j&1)for s in Sperp)
        H[a]=rows
    return H
def hspace(T,d,U,m,sat=True):
    H=palette(U,m) if sat else {a:null([b for x,b,c in U if a==x],2*m)for a in range(1,64)}
    M=(1<<d)-1;N=(1<<m)-1
    rows=[]
    for a,b,c in T:
        x=b&M;y=b>>d
        for z in H[a]:
            u=z&N;v=z>>m
            rows.append(ten(x,u,m)^ten(y,v,m))
    E=null(rows,d*m)
    return E
def cols(e,d,m):return [(e>>(m*i))&((1<<m)-1)for i in range(d)]
def idx(g):return XOR(x<<(i*len(g))for i,x in enumerate(g))
def addl(X,m,Y,n):
    return direct(X,m,Y,n)
def image_quot(T,m,e):
    g=cols(e,m,m);bs=basis(g);q=null(bs,m)
    # target projection: quotient map with rows q, image coordinate map choose any left inverse of basis.
    assert 0<len(bs)<m
    f=[Bcoords(bs,x)for x in g];assert all(x is not None for x in f)
    h=[sum(((a>>i)&1)<<k for k,a in enumerate(q))for i in range(m)]
    def cost(M,n):return rank(ten(a,transform(b,m,n,M),2*n)for a,b,c in T)
    return len(bs),cost(f,len(bs)),len(q),cost(h,len(q))
def main():
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    assert brent(T,16)
    F=unit(1)
    for X,m,tag in [(F,1,'naive1'),(unit(2),2,'naive2'),(T,16,'actual79'),(direct(T,16,F,1),17,'79+6'),(direct(T,16,T,16),32,'79+79')]:
        assert brent(X,m)
        e=hspace(X,m,X,m);p=hspace(X,m,X,m,False)
        assert idx(idmap(m)) in [Blin(e,z)for z in range(1<<len(e))] if len(e)<10 else Bcoords(e,idx(idmap(m)))is not None
        H=palette(X,m)
        print(tag,'width',m,'cost',len(span(X,m)),'End dim saturated/raw',len(e),len(p),'palette raw/saturated',sum(rank(b for x,b,c in X if x==a)for a in range(1,64)),sum(2*m-len(H[a])for a in H),flush=True)
        for U,d,k in [(F,1,'naive1'),(T,16,'79')]:
            print('  Hom',k,'->',tag,len(hspace(U,d,X,m)),flush=True)
        if m>1 and len(e)<12:
            vals=[Blin(e,z)for z in range(1<<len(e))]
            for ee in vals:
                rr=rank(cols(ee,m,m))
                if 0<rr<m:
                    w,a,v,b=image_quot(X,m,ee)
                    assert a+b<=len(span(X,m))
                    print('  singular split',w,a,v,b,flush=True);break
    for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json'):
        X,m=complete(f);e=hspace(X,m,X,m);p=hspace(X,m,X,m,False)
        print(f,'End sat/raw',len(e),len(p),'Hom79',len(hspace(T,16,X,m)),'Homnaive',len(hspace(F,1,X,m)),flush=True)
        if len(e)<12:
            for z in range(1,1<<len(e)):
                ee=Blin(e,z);rr=rank(cols(ee,m,m))
                if 0<rr<m:
                    w,a,v,b=image_quot(X,m,ee);assert a+b<=len(span(X,m))
                    print('  singular split',w,a,v,b,flush=True);break
if __name__=='__main__':main()
