import sys
from collections import defaultdict,Counter
rows=defaultdict(Counter)
for line in open(sys.argv[1]):
    if not line.startswith("N "):continue
    a,b,t,n,sc,result=map(str.strip,line.strip().split("|"))
    r=result.split()
    assert r[0]=="OUT",line
    assert int(r[2])==0,line
    key=a[2:]+" | "+b
    d=rows[key];d["pairs"]+=1;d["nodes"]+=int(r[1]);d["direct"]+=int(r[3]);d["budget"]+=int(r[4]);d["rank"]+=int(r[5]);d["max"]=max(d["max"],int(r[1]))
    s=int(sc.split()[1]);d[f"s{s}"]+=1
assert len(rows)==30
total=Counter()
for model,d in rows.items():
    c=int(model.split()[1]);assert d["pairs"]==(249 if c==4 else 1623)
    print(model,"|",*[f"{k}={d[k]}" for k in ("pairs","s0","s1","s2","nodes","max","direct","budget","rank")])
    total.update({k:v for k,v in d.items() if k!="max"});total["max"]=max(total["max"],d["max"])
assert total["pairs"]==40446
print("TOTAL",*[f"{k}={total[k]}" for k in ("pairs","s0","s1","s2","nodes","max","direct","budget","rank")])
