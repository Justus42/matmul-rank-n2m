from pilot import *
def line_hist(T,m,exhaustive=False):
    S=span(T,m);E=null(S,12*m);X=1<<m
    # slice h_j(v): one h row evaluation for each equation of S-annihilator
    tab=[[sum(((e>>(j*m+i))&1)<<k for k,e in enumerate(E))for i in range(m)] for j in range(12)]
    cnt=Counter();bad=None
    vals=range(1,X)if exhaustive else sorted(set([1<<j for j in range(m)]+[random.Random(521+i).randrange(1,X)for i in range(1000)]))
    for v in vals:
        rr=12-rank(Blin(row,v)for row in tab)
        assert rr>=3
        cnt[rr-3]+=1
        if rr>4 and bad is None:bad=v
    return dict(sorted(cnt.items())),bad
if __name__=='__main__':
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    for X,m,tag,full in [(unit(2),2,'naive2',True),(T,16,'79',True),(direct(T,16,unit(1),1),17,'79+6',False),(direct(T,16,T,16),32,'79+79',False)]:
        print(tag,'binary line quotient dims',line_hist(X,m,full),'all lines',full,flush=True)
