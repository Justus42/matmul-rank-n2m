from rebasis import *
from dual import indep
def compress(T,m,legs):
    # If two factors are dependent, express later factors via independent basis.
    i,j,k=legs;d=[6,2*m,3*m];D={};P=[];W=[]
    for tt in T:
        x=ten(tt[i],tt[j],d[j]);h=0
        while x:
            b=x.bit_length()-1
            if b not in D:break
            y,z=D[b];x^=y;h^=z
        if x:
            D[x.bit_length()-1]=x,h^(1<<len(P))
            P.append(tt);W.append(tt[k])
        else:
            while h:
                v=(h&-h).bit_length()-1;W[v]^=tt[k];h^=1<<v
    Y=[]
    for p,w in zip(P,W):
        if not w:continue
        row=list(p);row[k]=w;Y.append(tuple(row))
    assert brent(Y,m)
    return Y
def process(T,m):
    X=T
    hist=[]
    while True:
        old=len(X)
        for legs in [(0,1,2),(0,2,1),(1,2,0)]:
            Y=compress(X,m,legs);hist.append(len(Y));X=Y
        if len(X)==old:return X,hist
if __name__=='__main__':
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    for X,m,tag in [(T,16,'79')]+[(lambda a,b:(a,b,f))(*complete(f))for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json','q_degree4_seed13.json')]:
        print(tag,'original',stat(X,m),'pair ranks',rank(ten(a,c,3*m)for a,b,c in X),rank(ten(b,c,3*m)for a,b,c in X),flush=True)
        Y,h=process(X,m);print('  compressed',stat(Y,m),'lengths',h,flush=True)
        # after this, see whether both homogeneous pair and standard subobject tests still fail.
        print('  standard Hom',len(hspace(unit(1),1,Y,m)),len(hspace(Y,m,unit(1),1)),flush=True)
