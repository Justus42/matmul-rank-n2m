"""Remaining cases and exact GL2 inner-coordinate orbit test."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixed import *
def inner(a,b,x):return (a if x&1 else 0)^(b if x&2 else 0)
def qvalue(p,x):a=x&1;b=x>>1;return ((p&1)*a)^(((p>>1)&1)*a*b)^(((p>>2)&1)*b)
def transform(p,a,b):
    v=qvalue(p,a);w=qvalue(p,b);return v|((qvalue(p,a^b)^v^w)<<1)|(w<<2)
def typemap(p,q,x,y,a,b):
    return inner(p,q,a),inner(p,q,b),inner(y,x,b),inner(y,x,a)
def main():
    root=Path(__file__).resolve().parent.parent
    h=[json.loads(l)for l in (root/'work/hyper.jsonl').read_text().splitlines()]
    hp={(x['model'],tuple(x['case'][1])):x['rest'] for x in map(json.loads,(root/'work/pure1.jsonl').read_text().splitlines())}
    remaining=[]
    for a in h:
        x=a['hyper']
        h0,T,plane,L,P,P3,Q,opts,R,tar=getmodel(a['model'])
        if x is None:
            if h0[0]==26:fs=hp[a['model'],tuple(a['case'][1])]
            else:fs=None
        else:fs=[r[0]for r in x['rest']]
        if fs is not None and not fs:continue
        if x is not None:assert all(r[1]==25 for r in x['rest'])
        # exact P candidates for Bs26 or Bs28; Bs27 still arbitrary pure P
        aa=dict(a);aa['forms']=fs;aa['types']=[list(opts[i][3:5])for i in a['case'][1]]
        # exact Scap bound: hyper result may give actual S; for these survivors S0 cap can be calculated.
        if fs is not None:
            _,_,_,L,P,P0,E0,W0,S0=getupper(a,a['case'])
            co=coordinate(P);ss=0
            for f in fs:
                _,B=localP(L,P,f)
                ss=max(ss,len(S0)-len(basis(red(w,B)for w in S0.values())))
            aa['Scap']=ss
        else:aa['Scap']=a['case'][3]
        remaining.append(aa)
    reps=[];orbits={}
    for i,a in enumerate(remaining):
        hs,T,plane=readmodel(a['model']);hit=None
        ts=set(map(tuple,a['types']))
        for j,b in enumerate(reps):
            ht,T2,pl2=readmodel(b['model'])
            if T!=T2 or plane!=pl2 or hs[:2]!=ht[:2]:continue
            if a['forms']!=b['forms']:continue
            for x,y in product(range(1,4),repeat=2):
                if x==y or [transform(p,x,y)for p in hs[3:]]!=ht[3:]:continue
                if {(inner(p,q,x),inner(p,q,y))for p,q in ts}!=set(map(tuple,b['types'])):continue
                # independently verify exact full raw Ω products under the map, including χN.
                def raw(k):
                    _,_,_,_,_,A,_=raw_all(k['model'])
                    out=set()
                    # raw factor reconstruction independently from the tensor bits using a nonzero left slot
                    for n,t,p,q,e in A:
                        if n and [p,q] not in k['types']:continue
                        j=(p&-p).bit_length()-1
                        x=(t>>(36*j))&((1<<18)-1);y=(t>>(36*j+18))&((1<<18)-1)
                        assert t==tensor(p,q,x,y)
                        out.add((p,q,x,y,bool(n)))
                    return out
                aa=raw(a);bb=raw(b)
                assert {(*typemap(p,q,u,v,x,y),chi)for p,q,u,v,chi in aa}==bb
                hit=(j,x,y);break
            if hit:break
        if not hit:
            j=len(reps);reps.append(a);hit=(j,1,2)
        orbits[i]=hit
        print('case',i,a['model'],'|', a['case'][:2],'rep',*hit,'forms',-1 if a['forms'] is None else len(a['forms']),'Scap',a['Scap'])
    print('total',len(remaining),'reps',len(reps))
    with open(root/'work/cases.jsonl','w') as f:
        for i,a in enumerate(remaining):a['rep']=orbits[i][0];f.write(json.dumps(a,separators=(',',':'))+'\n')
    with open(root/'work/search.txt','w') as f:
        for j,a in enumerate(reps):
            h,T,pl,L,P,*_=getmodel(a['model'])
            print(j,a['model'],file=f)
            # P basis as in Python coord; compatible scalar forms on it
            print(a['case'][0],a['case'][2],a['Scap'],len(a['types']),-1 if a['forms'] is None else len(a['forms']),file=f)
            for x,y in a['types']:print(x,y,file=f)
            print(*P.values(),file=f)
            if a['forms'] is not None:print(*a['forms'],file=f)
if __name__=='__main__':main()
