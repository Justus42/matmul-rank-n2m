from joint import *
from slot import make
import ast,sys
# Restriction: all active corrected paths must be pure. This is stronger than former T_hat.
def process(z):
    src,k,d,c,p,r,L,l,de,s,DN,cap,b=z
    _,UU,MM,SS,II,SI,YY,V,bad,K=make(k+1,d,c,p,r,L)
    allowed={(p,q,t) for p,q,t,*_ in V}
    Z,P,Y,ma,cap,S=known_data(k+1,d,c,p,r,L)
    Tterms,U,*_=local(k+1,d,L,c,p,r,25-3*k)[0]
    ma &= sum(1<<j for j,key in enumerate(C.KEYS) if key in allowed)
    Tterms=[a for a in Tterms if not(a[4] and a[0] and a[1] and a[0]!=a[1]) or (a[0],a[1],a[4]) in allowed]
    bounds=tuple(dot(n,p)+dot(n,r)for n in range(1,8));base=tuple(map(len,Z))
    out=[]
    for a in range(max(0,25-S),3*k+1):
        gap=S-25+a;resmax=3*k-a
        for need in ([6] if src=='zero' else sorted({5,min(K,6),min(K,7),K})):
            if need<5:continue
            mx=-1; witness=None
            dims0=[]
            for dims in product(*(range(v,w+1)for v,w in zip(base,bounds))):
                if sum(dims)>6:continue
                excess=tuple(max(0,x-y-gap)for x,y in zip(dims,base))
                if resmax==0 and any(excess):continue
                if resmax==1 and sum(excess)>1:continue
                if max(excess,default=0)>resmax or rank(n for n,v in enumerate(excess,1)if v)>resmax:continue
                dims0.append(dims)
            for dims in sorted(dims0,key=lambda d:((sum(d) if src=='zero' else -sum(d)),d)):
                stats=Counter();R=solve2(dims,p,r,c,Z,P,Y,ma,need,Tterms,U,stats)
                if R:
                    mx=sum(dims);witness=(dims,R);break
            out.append((a,need,mx,witness))
    return out
if __name__=='__main__':
    H=Counter()
    for line in open('slot.txt'):
        if not line.startswith('PASS'):continue
        z=ast.literal_eval(line.split(' cap ')[0][5:])
        if len(sys.argv)>1 and z[0]!=sys.argv[1]:continue
        out=process(z)
        print(z,'results',out,flush=True)
        H[z[0],z[1],'total']+=1;H[z[0],z[1],'pass']+=any(a[2]>=0 for a in out)
    print('summary',sorted(H.items()))
