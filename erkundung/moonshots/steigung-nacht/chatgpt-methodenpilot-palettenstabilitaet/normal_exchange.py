from local_model import *
from collections import Counter
def quotB(R,n):
    Q=null(list(R),n);return [sum(((v>>i)&1)<<j for j,v in enumerate(Q))for i in range(n)]
def prodcols(R):
    B=quotB(R,6);d=rank(B)
    A=[p|(q<<2) for p,q in frames]
    S=[ten(a,b,d)for a,b in zip(A,B)]
    return B,d,A,S
def pure_rank1(R):
    B,d,A,S=prodcols(R)
    if rank(S)<6:return None
    n1=[]
    for a in range(1,16):
        p,q=a&3,a>>2
        if p and q and p!=q:continue
        L=[a]+[1<<i for i in range(4) if i!=(a.bit_length()-1)]
        assert rank(L)==4
        Q=[(Bcoords(L,x)>>1)for x in A]
        n1.append(6-rank(ten(x,b,d)for x,b in zip(Q,B)))
    return sum(n1)
def go():
    c=Counter();examples=[]
    for R in subs0:
        k=pure(R);sigma=sum((len(x)+1).bit_length()-1 for x in k)
        if not sigma:continue
        c['pure positive']+=1
        n1=pure_rank1(R)
        if n1 is None:continue
        c['independent']+=1
        if n1:continue
        c['rank1-exchange-free']+=1
        examples.append(R)
    print('scalar 6 frames, R dim2',dict(c),'survivors',examples[:10])
    R=(3,13,14);print('XV witness rank-one direction total',pure_rank1(R));assert pure_rank1(R)>0
    return examples
def pair(R,U):
    rb=basis(R);ub=basis(U)
    S=[(r&mask[1][i])|((r&mask[0][i])<<6)for i in range(2)for r in rb]
    K2=ub+[u<<6 for u in ub]
    if rank([sum(((s&u).bit_count()%2)<<j for j,u in enumerate(K2))for s in S])!=4:return False
    def fiber(w):
        rows=[]
        for i in range(2):
            for u in ub:
                rows.append(en([((r&mask[0][i]&u).bit_count()%2)^(((r&mask[1][i]&u).bit_count()%2)*w)for r in rb]))
        return gfker([en(val(row,j)for row in rows)for j in range(2)])
    Z=fiber(2);W=fiber(3)
    return len(Z)==len(W)==1 and gf_rank(Z+W)==2
if __name__=='__main__':
    survivors=go()
    pairs=[(R,U)for R in survivors for U in subs0 if pair(R,U)]
    print('exchange-free full local pairing survivors',len(pairs),'R count',len(set(R for R,U in pairs)))
    assert len(survivors)==21 and len(pairs)==108
    if pairs:print('survivor',pairs[0],'pure',pure(pairs[0][0]))
