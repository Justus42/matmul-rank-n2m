from core import *
from pilot import load_support,GL
from collections import Counter
def read(fn):return {tuple(tuple(map(int,x))for x in l.strip()[2:].split(','))for l in open(fn)if l.startswith('C ')}
def canon(ts):return min(tuple(sorted((G[p],G[q])for p,q in ts))for G in GL)
def connectivity(ts):
    for a,b in combinations(range(3),2):
        es=[((a,(p,q,p^q)[a]),(b,(p,q,p^q)[b]))for p,q in ts]
        vs=set(x for e in es for x in e)
        for v in sorted(vs):
            T=vs-{v};U={min(T)}
            while True:
                A=U|{y for x,y in es for x,y in ((x,y),(y,x))if x in U and y in T}
                if A==U:break
                U=A
            yield a,b,v,U==T
def main():
    A=read('support-own.txt'); B={canon(ts)for ts,*_ in load_support()}
    assert len(A)==132 and A==B
    assert A==read('support-noc3.txt')
    H=Counter();D=Counter()
    for ts in sorted(A):
        H.update(ok for a,b,v,ok in connectivity(ts))
        D[len(ts),len({(c,(p,q,p^q)[c])for p,q in ts for c in range(3)})]+=1
    assert H[False]==0 and H[True]==2748
    print('independent canonical supports',len(A),'identical to Opus modulo GL3; without C3 identical')
    print('distribution',sorted(D.items()),'deleted vertices',sorted(H.items()))
    X=read('support-nok4.txt');bad=[ts for ts in sorted(X) if any(not ok for a,b,v,ok in connectivity(ts))]
    assert bad
    print('deliberately omitted K4',len(X),'vertex deletion failure',len(bad),'example',bad[0])
    # Explicit graph with cut vertex; a single added local word gives a nonconstant common word.
    M=15;A=(M,3);B=(3,12)
    assert len(inter(A,B,4))==2
    print('cut-vertex toy: common code dim',len(inter(A,B,4)),'extra word',3,'M',M)
if __name__=='__main__':main()
