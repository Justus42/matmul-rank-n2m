from itertools import product
from ortools.sat.python import cp_model
from verify import t,A,B,C,factors,restore,check
R=factors(A,B,C)
m=cp_model.CpModel()
sign=[]
for s,term in enumerate(R):
    S=[]
    for f,vec in enumerate(term):
        vs=[m.NewBoolVar(f's{s}_{f}_{i}') if v else None for i,v in enumerate(vec)]
        if f<2:m.Add(next(v for v in vs if v is not None)==0)
        S.append(vs)
    sign.append(S)
for p,k,l in product(range(4),range(len(t)),range(len(t))):
    if p==t[k]^2 or p==t[l]^1: continue
    target=int(k==l and p==t[k])
    terms=[]
    for s,term in enumerate(R):
        if term[0][p] and term[1][k] and term[2][l]:
            v=m.NewBoolVar(f'e{p}_{k}_{l}_{s}')
            m.AddBoolXOr([sign[s][0][p],sign[s][1][k],sign[s][2][l],v.Not()])
            terms.append(v)
    assert (len(terms)-target)%2==0
    m.Add(sum(terms)==(len(terms)-target)//2)
s=cp_model.CpSolver();s.parameters.num_workers=1
res=s.Solve(m);print(s.StatusName(res))
if res in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    R=[tuple([0 if v is None else (-1 if s.Value(v) else 1) for v in vs] for vs in S) for S in sign]
    print('signed residual',R)
    out=restore(R,mod=0)
    check(out,mod=0)
    for i,term in enumerate(out,1):print(i,*term)
