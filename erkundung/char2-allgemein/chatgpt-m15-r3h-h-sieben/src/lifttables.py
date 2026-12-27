"""Generate finite binary hulls from the loss-line lift normal forms."""
from liftline import *
def coord(G,x):return ev(G,x)
def table(G,E,p):
    maps=[sum(1<<(15*i+5*i+j) for i in range(3)) for j in range(5)]+[G,E]
    # X'' trace-zero; last right k mapped to p by seventh label only
    def row(x):return sum(((ev(g,x)>>k)&1)<<(7*k+j) for k in range(3) for j,g in enumerate(maps))
    A=basis([row(x) for x in X]+[pt(p,64,7)])
    assert len(A)==15
    T=ker(A,21)
    assert len(T)==6
    Ls=[ker([sum(dot(t,pt(a,1<<g,7))<<g for g in range(7)) for t in T],7) for a in range(1,8)]
    I=ker([x for L in Ls for x in ker(L,7)],7)
    return T,Ls,I,sum(map(len,Ls))-len(I)
def run(inp,out):
    hist=Counter();T={}
    for x in map(json.loads,open(inp)):
        for f in span(x['lift_extra']):
            B,L,I,cap=table(x['G'],f,x['p0'])
            hist[x['typ'],cap]+=1
            if cap<25:continue
            key=tuple(B)
            if key not in T:T[key]=dict(T=B,cap=cap,L=L,I=I,origins=[])
            # retain all sources without duplicated cut patterns
            rec=(x['typ'],x['p0'],f)
            if rec not in T[key]['origins']:T[key]['origins'].append(rec)
    print('hist',sorted(hist.items()))
    print('distinct marked tables',len(T),'capacity',sorted(Counter(x['cap'] for x in T.values()).items()))
    with open(out,'w') as F:
        for B,x in sorted(T.items()):F.write(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n')
if __name__=='__main__':run(*__import__('sys').argv[1:])
