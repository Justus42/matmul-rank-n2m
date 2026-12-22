from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer,carrier,pencil
from collections import Counter
import json
M=[json.loads(l) for l in open("models-stage1.jsonl")]
H=Counter();Q=Counter();out=[]
for m in M:
    c=m["cls"];assert c in (7,9,10) and m["P"]==1 and m["Q"]==2
    assert len(m["normals"])==2 and m["normals"][0]==[0,0]
    U=next(U for U in range(4,8) if tuple(m["normals"][1])==(pencil.cross(1,U),pencil.cross(2,U)))
    m["carrier_point"]=U
    # Sigma=0 needs a separate argument in class 7 (beta_max=9).
    if c==7:
        assert m["t"]==[2,1,0] and m["n"][1]==3
        assert (3,3) in map(tuple,m["local"][1]["labels"])
        roles=[(a,d) for a in range(1,4) for d in range(1,8)
               if all(carrier.val((1,2),a&t) in (0,p,d,p^d) for p,t in m["local"][2]["labels"])]
        assert set(roles)=={(1,1),(2,2),(3,U)}
    else:assert max(x[0] for x in pruefer.CLASSES[c-1])<=8
    # Exactly two evaluation-carrier certificates.
    cert=[carrier.test(m,d) for d in (1,2)]
    assert all(r[0] for r in cert)
    clean=all(not t for a in m["local"] for p,t in a["labels"] if p==U)
    H[c,tuple(m["t"]),clean]+=1
    for eps in pencil.EPS:
        r=pencil.scalar_check(m,eps);Q[r]+=1
        assert min(r)<2
    out.append(dict(id=m["id"],cls=c,t=m["t"],U=U,certificates=[x[1] for x in cert]))
print("CARRIER COUNTS",sorted(H.items()))
print("SCALAR RANK TRIPLETS",sorted(Q.items()))
pruefer.write("carrier-proof.jsonl",out)
# Independent pencil test must be run *before* register, see run.sh.
