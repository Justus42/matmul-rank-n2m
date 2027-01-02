from peel import *
def rebase(T,m):
    H=palette(T,m)
    Y=[]
    for a in range(1,64):
        p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3))
        if cross(p,q):continue
        Y.extend((a,b)for b in null(H[a],2*m))
    P=[(a,b)for a,b,c in T]
    Yrank=rank(ten(a,b,2*m)for a,b in Y)
    X,r=complete_products(Y+P,m)
    assert r==len(span(T,m))
    n1=sum(not cross(sum(((a>>(2*i))&1)<<i for i in range(3)),sum(((a>>(2*i+1))&1)<<i for i in range(3)))for a,b,c in X)
    # any missing rank-one basis element was unused and discarded
    assert n1<=Yrank
    return X,r-Yrank
if __name__=='__main__':
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    for X,m,tag in [(T,16,'actual79')]+[(lambda a,b:(a,b,f))(*complete(f))for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json','q_degree4_seed13.json')]:
        Y,o=rebase(X,m);print(tag,'original',stat(X,m),'rebased',stat(Y,m),'minimal Omega for full span',o,flush=True)
