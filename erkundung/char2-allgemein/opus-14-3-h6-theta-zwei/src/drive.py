"""Run search3 on all binary rows with dominance: a row whose every colour
parameter (dim D_c, gap, transversal labels, point bound) is at least as loose
as that of an excluded row of the same group is excluded as well."""
import subprocess, sys, os
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
BIN=sys.argv[1]; ROWS=sys.argv[2]; OUT=sys.argv[3]; NP=int(sys.argv[4]) if len(sys.argv)>4 else 2
extra=sys.argv[5:]
rows={};groups=defaultdict(list)
for line in open(ROWS):
    a=list(map(int,line.split()))
    i,u,th,O,ny=a[:5];P=tuple(a[5:5+ny]);rest=a[5+ny:]
    cm=tuple(rest[:4]);nat=tuple(rest[4:7]);col=tuple(tuple(rest[7+4*c:11+4*c]) for c in range(3))
    rows[i]=line;groups[(u,th,O,P,cm,nat)].append((i,col))
def dom(a,b):
    return all(x[0]>=y[0] and x[1]>=y[1] and (x[2]&~y[2])==0 and x[3]>=y[3] for x,y in zip(a,b))
def run(ids,tag):
    if not ids: return {}
    chunks=[ids[k::NP] for k in range(NP)]
    def one(k):
        inp=''.join(rows[i] for i in chunks[k])
        r=subprocess.run([BIN]+extra,input=inp,capture_output=True,text=True,check=True)
        return r.stdout
    res={}
    with ThreadPoolExecutor(NP) as ex:
        for out in ex.map(one,range(NP)):
            for l in out.splitlines():
                a=l.split(' ',2);res[int(a[0])]=l
    return res
maxi=[];rest=[]
for g,rs in groups.items():
    for i,c in rs:
        (maxi if not any(d!=c and dom(d,c) for _,d in rs) else rest).append(i)
maxi.sort()
res=run(maxi,'max')
excl=defaultdict(list)
for i in maxi:
    if ' EXCL' in res[i]:
        a=list(map(int,rows[i].split()));ny=a[4];r=a[5+a[4]:]
        excl[tuple([a[1],a[2],a[3],tuple(a[5:5+ny]),tuple(r[:4]),tuple(r[4:7])])].append(tuple(tuple(r[7+4*c:11+4*c]) for c in range(3)))
todo=[];bydom=0
for g,rs in groups.items():
    for i,c in rs:
        if i in res: continue
        if any(dom(d,c) for d in excl.get(g,[])): bydom+=1;res[i]=f"{i} EXCL dominated"
        else: todo.append(i)
res.update(run(sorted(todo),'rest'))
with open(OUT,'w') as f:
    for i in sorted(res): f.write(res[i]+'\n')
ns=sum(1 for v in res.values() if ' SURV ' in v)
print(f"rows {len(rows)} maximal {len(maxi)} dominated-excluded {bydom} searched-rest {len(todo)} survivors {ns}")
