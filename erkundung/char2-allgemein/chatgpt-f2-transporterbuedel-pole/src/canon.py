"""Canonical comparison of JSONL registers; order of solution lists ignored."""
import hashlib,json,sys
def canon(x):
    if isinstance(x,dict):
        y={k:canon(v) for k,v in x.items()}
        for k in ('keep','price'):
            if k in y and isinstance(y[k],list):
                y[k]=sorted(y[k],key=lambda a:json.dumps(a,sort_keys=True,separators=(',',':')))
        return y
    if isinstance(x,list):return [canon(v) for v in x]
    return x
def digest(p):
    data=[]
    for line in open(p):
        if line.strip():data.append(json.dumps(canon(json.loads(line)),sort_keys=True,separators=(',',':')))
    return len(data),hashlib.sha256(("\n".join(sorted(data))+"\n").encode()).hexdigest()
for p in sys.argv[1:]:
    n,h=digest(p);print(p.rsplit('/',1)[-1],n,h)
