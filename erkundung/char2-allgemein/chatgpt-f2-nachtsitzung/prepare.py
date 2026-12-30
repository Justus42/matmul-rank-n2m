import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fibres import *

def printvec(f,v):print(*v,file=f)
def prepare(z,i,ss,out):
    src,k,d,c,p1,p2,L,*_=z
    LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p1,p2,L)
    J=frozenset.intersection(*(frozenset(M[P])for P in PTS))
    dec=decomposition(M,S)
    with open(out,'w')as f:
        print(k,3*len(U),len(V),len(J),len(ss),file=f);printvec(f,sorted(J))
        printvec(f,[maskvec(M[P])for P in PTS])
        for P,Q,x,y in Y:
            print(P,Q, x,y,file=f)
        for p,q,l,g,e,x,y in V:
            opts=sorted(set(M[p])&set(M[q]))
            print(p,q,l,len(opts),e,file=f)
            for cc in range(3):printvec(f,dec(g[cc]))
            printvec(f,opts)
        for a,rho,j0,fs,bi,cap in ss:
            print(a,rho,j0,bi,cap,*fs,file=f)

if __name__=='__main__':
    os.makedirs('data',exist_ok=True)
    for i,(z,_) in enumerate(readforms()):
        if z[0]!='new':continue
        hh,ss=scan(z,i)
        prepare(z,i,ss,f'data/new{i}.txt')
        print(i, len(ss),flush=True)
