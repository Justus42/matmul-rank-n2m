# Sequential-generic weights over Q for a design (lines,k,order) on Reye, then exact algorithm + Brent check
import json, random, sys
from fractions import Fraction as Fr
from math import gcd
from functools import reduce
from exact import *
from reye import reye, framed
pts,col,lines16=reye()
FL=[tuple(tuple(int(x) for x in v) for v in framed(l)) for l in lines16]
def star_ids():
    ids={}; so=[]
    for g,h in FL:
        cs=[]
        for k,v in enumerate((g,h,tuple(a+b for a,b in zip(g,h)))):
            cs.append(ids.setdefault((k,pkey(v)),len(ids)))
        so.append(cs)
    return so,len(ids)
SO,NST=star_ids()
def intersect(spaces,e):
    A=[]
    for S in spaces: A+=nullspace(S,e)
    return nullspace(A,e) if A else [[Fr(int(i==j)) for j in range(e)] for i in range(e)]
def primitive(v):
    den=reduce(lambda a,b:a*b//gcd(a,b),[Fr(x).denominator for x in v],1)
    iv=[int(Fr(x)*den) for x in v]; g=reduce(gcd,[abs(x) for x in iv]) or 1
    return [x//g for x in iv]
def seq_weights(lines,k,order,e,rnd,coefs=(1,-1,2,-2,3)):
    span=[[] for _ in range(NST)]; w=[None]*len(lines)
    for t in order:
        cs=SO[lines[t]]
        full=[span[c] for c in cs if len(span[c])>=k[c]]
        I=intersect(full,e)
        if not I: return None
        v=[Fr(0)]*e
        for b in I:
            c=rnd.choice(coefs) if len(I)>1 else 1
            v=[x+c*y for x,y in zip(v,b)]
        if not any(v): return None
        v=primitive(v); w[t]=v
        for c in cs:
            if len(span[c])<k[c] and rank(span[c]+[v])>len(span[c]): span[c]=span[c]+[v]
    return w
def primes_of(n):
    n=abs(n); ps=set(); d=2
    while d*d<=n:
        while n%d==0: ps.add(d); n//=d
        d+=1
    if n>1: ps.add(n)
    return ps
def den_primes(alg):
    ps=set()
    for U,V,W in alg:
        for M in (U,V,W):
            for r in M:
                for x in r: ps|=primes_of(Fr(x).denominator)
    return ps
if __name__=='__main__':
    d=json.loads(open(sys.argv[1]).read().strip().split(' ',3)[3]); e=int(sys.argv[2]); tries=int(sys.argv[3]); out=sys.argv[4]
    best=None
    for s in range(tries):
        rnd=random.Random(s)
        w=seq_weights(d['lines'],d['k'],d['order'],e,rnd)
        if w is None: continue
        try:
            m,alg=kernel_to_algorithm([dict(g=FL[L][0],h=FL[L][1],w=wt) for L,wt in zip(d['lines'],w)],e)
        except AssertionError as ex:
            print(s,'invalid:',ex); continue
        r=len(alg); ps=den_primes(alg)
        print(s,'m',m,'r',r,'max|w|',max(abs(x) for v in w for x in v),'denominator primes',sorted(ps),flush=True)
        if 3*m!=2*len(d['lines'])-e: continue
        key=(len(ps),max(ps) if ps else 0)
        if best is None or key<best[0]: best=(key,w,m,alg,ps)
    key,w,m,alg,ps=best
    bad=brent_check(alg,4,m)
    print('BEST weights',w,'m',m,'rank',len(alg),'Brent violations',bad,'den primes',sorted(ps))
    dump(alg,4,m,out,dict(source='Reye kernel',lines=d['lines'],weights=w,k=d['k'],order=d['order'],denominator_primes=sorted(ps)))
