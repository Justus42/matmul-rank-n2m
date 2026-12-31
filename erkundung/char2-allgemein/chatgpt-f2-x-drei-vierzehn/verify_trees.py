"""Independent audit of required inactive-frame orbits and exact tree receipts."""
import os,sys,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gauge13 import auts
from audit12 import read
from itertools import product
from pathlib import Path
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
C=[('231_2_0.txt',(6,3,7),52,'2'),('231_3_0.txt',(5,6,7),35,'3')]
def reg(s):
    return {k:int(v)for k,v in re.findall(r'(\w+)=(\d+)',s)}
for f,fl,mask,n in C:
    z=read('data/'+f);MP=z[7];I=z[9]
    J={v for v in range(32)if all(m>>v&1 for m in MP)}
    L=[P for P in range(1,8)if MP[P-1].bit_count()==32]
    pp=[(p,q)for p in L for q in L if p!=q]
    req=[pq for i,pq in enumerate(pp)if mask>>i&1]
    choices=[sorted(v for p,q,v in I if (p,q)==pq and v not in J)for pq in req]
    assert len(choices)==3 and all(set(vs)==set(range(32))-J for vs in choices)
    As=list(auts(MP));assert len(As)==1344
    # Inactive input set is invariant, including J and fixed orientations.
    S=set(I)
    assert all({(p,q,A[v])for p,q,v in S}==S for A in As)
    alltuples=set(product(*choices));assert len(alltuples)==4096
    oo={}
    for T in (f'tree{n}.txt',f'weak{n}.txt'):
        rs=[];nodes=0;ok=0;sub=0;last=0
        for line in (OUT/T).read_text().splitlines():
            if line.startswith('MANDATORY total'):
                r=reg(line);assert r==dict(total=51,dead=46,open=5,covered=4096)
            elif line.startswith('MANDATORY'):
                assert not last
                a=line.split();rs.append(tuple(map(int,a[1:4])));last=reg(line)['pass'];ok+=last
            elif line.startswith('SUBTREE'):
                assert last;last=0;r=reg(line)
                assert r['pass']==r['cap']==r['exactleaves']==r['points']==0 and r['nodes']<=1500
                sub+=1;nodes+=r['nodes']
        assert len(rs)==51 and ok==sub==5 and not last
        remaining=set(alltuples)
        for t in rs:
            orb={tuple(A[v]for v in t)for A in As}
            assert orb<=remaining
            remaining-=orb
        assert not remaining
        print(f,T,'orbit coverage',len(alltuples),'all 51 representatives excluded; continuation nodes',nodes)
d=(OUT/'direct.txt').read_text().splitlines()
assert reg(d[0])['pass']==1 and reg(d[1])['pass']==reg(d[1])['cap']==0 and reg(d[2])['total']==1
print('literal no-symmetry replay',d[1])
