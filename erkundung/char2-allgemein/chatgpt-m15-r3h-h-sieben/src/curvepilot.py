from curveaut import *
from polefilter import local as polelocal
import time
M6=sum(1<<(2*i) for i in range(7))
def mul2(x):
 a=x&M6;b=(x>>1)&M6
 return b|((a^b)<<1)
def mm(x,c):
 if c==0:return 0
 if c==1:return x
 if c==2:return mul2(x)
 return x^mul2(x)
def rank(rows):
 b={}
 for x in rows:
    while x:
        k=(x.bit_length()-1)//2;c=(x>>(2*k))&3
        if k not in b:
            b[k]=mm(x,1 if c==1 else 3 if c==2 else 2);break
        x^=mm(b[k],c)
 return len(b),b
def kernel1(rows):
 r,B=rank(rows)
 if r!=5:return 0
 k=next(i for i in range(6) if i not in B)
 x=1<<(2*k)
 # pivot ordering from high down means each row smaller entries; solve from low
 for p,r in sorted(B.items()):
    v=0
    for j in range(p):
        a=(r>>(2*j))&3;b=(x>>(2*j))&3
        v^=mm(a,b)
    x|=v<<(2*p)
 return x
def test(N1,N2,T):
    rows=(*N1,*N2)
    # pure line necessary
    good=[]
    for p in range(1,8):
        a=lincomb(N1,p);b=lincomb(N2,p)
        if not a or not b or any(a==mm(b,c) for c in (1,2,3)):good.append(p)
    if not good:return 0
    x=kernel1(rows)
    if not x:return 0
    # rank of 3 core rows over F4, 7 length; use simpler gf_rref
    R=[[lincomb([((x>>(2*t))&3) for t in range(6)],sum(((r>>(7*i+j))&1)<<t for t,r in enumerate(T))) for j in range(7)] for i in range(3)]
    if rank([sum(v<<(2*j) for j,v in enumerate(row)) for row in R])[0]!=3:return 0
    return sum(1<<p for p in good)
def dual(C,D):
    E=(*C,*D)
    return [ker([x for j,x in enumerate(E) if j!=i],7)[0] for i in range(7)]
def contractions(T,x):return tuple(sum(dot(x,(t>>(7*j))&127)<<(2*i) for i,t in enumerate(T)) for j in range(3))
def run(inp,out,i=1):
    x=list(map(json.loads,open(inp)))[i];T=x['T']
    n,Dm,w=next(correction_planes(T));D=Dlabels(T,n);rr,_=reps(T,D)
    pats=[]
    for P in product(subspaces(2),repeat=3):
        if sum(map(len,P))==2 and rk(d for L in P for d in L)==2 and P==tuple(sorted(P)) and polelocal(Dm,w,P)==0:pats.append(P)
    print('rep',i,'H0',len(rr),'patterns',pats,flush=True)
    total=Counter();keep=[]
    # poles ordered at 0, infinity, 1 in bundle code? sorted P first empty.
    # use colours 0, infinity, 1; evaluation functions normalized at 0:
    # f_inf=z; f_1=z/(z+1) gives at omega 2 and 3? 2/3=3 (2*2=3).
    for H0 in rr:
        Q=dual(H0,D);b1,b2=(contractions(T,c) for c in Q[5:])
        vals=[contractions(T,lincomb(Q[:5],f)) for f in range(32)]
        for P in pats:
            marks=[(j,d) for j,L in enumerate(P) for d in L]
            for f,g in product(range(1,32),repeat=2):
                if marks[0][0]==marks[1][0] and f==g:continue
                N=[list(b1),list(b2)]
                for (j,d),v in zip(marks,(f,g)):
                    c=(0,2,3)[j]
                    for k in range(2):
                        if d>>k&1:
                            N[k]=[a^mm(b,c) for a,b in zip(N[k],vals[v])]
                total['all']+=1
                good=test(*N,T)
                if good:total['F4']+=1;keep.append((H0,P,f,g,good))
        print('H0',H0,dict(total),flush=True)
    print('RESULT',i,dict(total))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x)+'\n')
if __name__=='__main__':run(*sys.argv[1:])
