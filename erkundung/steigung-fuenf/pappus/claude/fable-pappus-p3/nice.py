import json, random, sys, numpy as np
from exactseq import *
from kp import build
from seqgen import universe_reye
PR=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
UNI={p:universe_reye(p) for p in PR}
def badprimes(lines,w,e,mt):
    bad=[]
    for p in PR:
        U,so,nst=UNI[p]
        K=build([dict(g=U[L][0],h=U[L][1],w=[x%p for x in wt]) for L,wt in zip(lines,w)],e,p)
        if not (K['z']==0 and K['m']==mt): bad.append(p)
    return bad
if __name__=='__main__':
    d=json.loads(open(sys.argv[1]).read().strip().split(' ',3)[3]); e=int(sys.argv[2]); tries=int(sys.argv[3])
    mt=(2*len(d['lines'])-e)//3
    res=[]
    for s in range(tries):
        rnd=random.Random(1000+s)
        cf=rnd.choice([(1,-1),(1,-1,2),(1,-1,2,-2),(1,2),(1,-1,0)])
        w=seq_weights(d['lines'],d['k'],d['order'],e,rnd,coefs=cf)
        if w is None: continue
        mx=max(abs(x) for v in w for x in v)
        if mx>40: continue
        bad=badprimes(d['lines'],w,e,mt)
        if len(bad)>len(PR)-3: continue
        res.append((len(bad),mx,bad,w))
    res.sort(key=lambda x:(x[0],x[1]))
    for r in res[:8]: print(r[0],r[1],r[2],json.dumps(r[3]))
    json.dump(res[:8],open(sys.argv[4],'w'))
