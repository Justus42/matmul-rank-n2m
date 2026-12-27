"""Find explicit binary isomorphism witnesses. No claim different reps are inequivalent."""
from polefilter import *
from random import Random
def transform(T,g):
    return [sum(lincomb([t>>(7*i)&127 for i in range(3)],v)<<(7*j) for j,v in enumerate(g)) for t in T]
def dims(T):
    return tuple(len(ker([lincomb([t>>(7*i)&127 for i in range(3)],p) for t in T],7)) for p in range(1,8))
def invariant(T):
    A=mat_rows(T)
    return tuple(sorted(Counter(rk(lincomb([m[i] for m in A],v) for i in range(3)) for v in range(1,128)).items()))
def hom(A,B,attempts=2048):
    B=basis(B);cols=[]
    for i in range(7):
      for j in range(7):
        v=0
        for k,t in enumerate(A):
            x=sum((((t>>(7*r+i))&1)<<(7*r+j)) for r in range(3))
            v|=red(x,B)<<(21*k)
        cols.append(v)
    K=mapker(cols)
    # Search only for a positive witness; failure is not an inequivalence result.
    if len(K)<=11:vals=span(K)
    else:
        rng=Random(8823)
        vals=[lincomb(K,rng.randrange(1<<len(K))) for i in range(attempts)]
    for F in vals:
        g=tuple((F>>(7*i))&127 for i in range(7))
        if rk(g)==7:
            assert basis(sum(lincomb(g,(t>>(7*r))&127)<<(7*r) for r in range(3)) for t in A)==B
            return g
    return None
def run(inp,out):
    R=[];GL=gl(3);stats=Counter()
    for x in map(json.loads,open(inp)):
        T=x['T'];inv=invariant(T);hit=False
        for i,y in enumerate(R):
            if y['inv']!=inv:continue
            for G in GL:
                A=transform(T,G)
                if dims(A)!=y['dims']:continue
                g=hom(A,y['T'])
                if g:
                    y['sources'].append(dict(T=T,G=G,g=g))
                    hit=True;break
            if hit:break
        if not hit:R.append(dict(T=T,inv=inv,dims=dims(T),sources=[dict(T=T,G=(1,2,4),g=tuple(1<<j for j in range(7)))]))
    print('representatives',len(R),'sizes',[len(y['sources']) for y in R])
    for y in R:
        print(y['T'],y['dims'],y['inv'])
    with open(out,'w') as F:
        for y in R:F.write(json.dumps(y,sort_keys=True,separators=(',',':'))+'\n')
if __name__=='__main__':run(*__import__('sys').argv[1:])
