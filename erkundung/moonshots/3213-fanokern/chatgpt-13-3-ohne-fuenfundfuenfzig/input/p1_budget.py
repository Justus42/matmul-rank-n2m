from itertools import combinations_with_replacement, product
from collections import Counter

def opts(beta,w,a,theta,point_filter=False):
    # T = transverse. N = unique null colour of all active Y, if any.
    # Enumerate just the LEFT matrices, encoded by two binary points.
    for T in (None,0,1,2):
        for N in (None,0,1,2):
            if N is not None and (theta==2 or N==T): continue
            for y in range(1,3) if N is not None else (0,):
                if a-y > (42 if T is None else 6): continue
                if T is not None and y>1: continue
                L=[max(0,39-3*w[c]-24+beta[c]) for c in range(3)]
                cap=[3 if c==T else y if c==N else 0 for c in range(3)]
                if any(x>z for x,z in zip(L,cap)): continue
                if point_filter:
                    mins=[max(0,(15+b-z+2)//3) for b,z in zip(beta,cap)]
                    maxpts=[1 if c==T else 2 if b==lo else 3 if b==lo+1 else 7
                            for c,(b,lo) in enumerate(zip(beta,mins))]
                    can=0
                    if theta==2:
                        can=min(maxpts[i]*maxpts[j] for i,j in [(0,1),(0,2),(1,2)])
                    else:
                        for inactive in (N,) if N is not None else (0,1,2):
                            if inactive==T:continue
                            ii=[i for i in range(3) if i!=inactive]
                            can=max(can,maxpts[ii[0]]*maxpts[ii[1]])
                    if a>can:continue
                yield T,N,y

def f(j): return {0:0,11:20,12:22}.get(j,2*j-1)

def numeric(k):
    if k==11:
        for r in [(6,7,11),(6,8,10),(6,9,9),(7,7,10),(7,8,9),(8,8,8)]:
            yield 13,0,r,r
        return
    for j in range(14):
        for r in combinations_with_replacement(range((k+1)//2,k+1),3):
            D=sum(r)
            if D>min(24,f(j),3*j-k): continue
            for b in range(k+1):
                if b<k+j-D or 7*b>3*k-D or 6*b>2*k-j: continue
                if b and max(r)>k-3: continue
                for beta in product(*(range(ri,25) for ri in r)):
                    if sum(beta)!=24: continue
                    if any(r[i]+r[jj]<j for i,jj in [(0,1),(0,2),(1,2)]): continue
                    yield j,b,r,beta

if __name__=='__main__':
    for k in range(11,-1,-1):
        for theta in (1,2):
            count=Counter(); leaves=[]
            for j,b,r,bt in numeric(k):
                count['Start']+=1
                op=tuple(opts(bt,bt,16-k,theta))
                if op:count['Querkanal']+=1
                op=tuple(opts(bt,bt,16-k,theta,True))
                if op:
                    count['Punktzahl']+=1
                    leaves.append((j,b,r,bt,op))
            print('kappa=%2d theta=%d Start=%4d Querkanal=%4d Punktzahl=%4d' % (k,theta,count['Start'],count['Querkanal'],count['Punktzahl']))
            if k==11:
                for j,b,r,bt in numeric(k):
                    print(' ',r,tuple(opts(bt,bt,16-k,theta,True)))
            elif k==10:
                print('  kleinste Zeile:', leaves[0] if leaves else 'keine')

