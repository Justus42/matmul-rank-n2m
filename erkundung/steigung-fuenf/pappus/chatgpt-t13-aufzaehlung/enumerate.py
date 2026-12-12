#!/usr/bin/env python3
"""T13/T15. Python 3 + g++ C++17. No field or projective coordinate search."""
from itertools import combinations_with_replacement, product
from collections import Counter
from functools import lru_cache
from pathlib import Path
import subprocess, argparse, json, re

ROOT=Path(__file__).resolve().parent
@lru_cache(None)
def colors(l):
    out=[]
    for n2 in range(l//4+1):
        for n1 in range(l//2-2*n2+1):
            if not n1+n2: continue
            for a in combinations_with_replacement(range(1,l+1),n2):
                for b in combinations_with_replacement(range(1,l+1),n1):
                    if sum(a)+sum(b)==l:
                        out.append(tuple((2,d) for d in a)+tuple((1,d) for d in b))
    return sorted(out)

def profiles(l):
    groups={d:[] for d in range(1,l//2+1)}
    for p in colors(l): groups[sum(r for r,d in p)].append(p)
    for d1 in groups:
        for d2 in range(d1,l//2+1):
            d3=l+3-d1-d2
            if not d2<=d3<=l//2: continue
            for a,b,c in product(groups[d1],groups[d2],groups[d3]):
                if (d1==d2 and a>b) or (d2==d3 and b>c): continue
                yield a,b,c

def first(p):
    if any(d<2*r for c in p for r,d in c): return 'Mindestgrad'
    if any(d>(len(b) if r==1 else sum(s for s,_ in b)) for i,a in enumerate(p) for r,d in a for j,b in enumerate(p) if i!=j): return 'F4'
    return 'F4_bestanden'

def encode(p):
    return ' '.join(str(x) for a in p for x in (len(a),*(x for rd in a for x in rd)))

def canonical(p):
    return tuple(sorted((tuple(sorted(a,key=lambda x:(-x[0],x[1]))) for a in p),key=lambda a:(sum(r for r,d in a),a)))

def verify(T,dirs,expected=None):
    l=len(T); assert len(dirs)==l
    assert len(set(dirs))>=2 and max(Counter(dirs).values())<=l-8
    p=[]
    for f in range(3):
        a=[]
        for i in sorted(set(t[f] for t in T)):
            ts=[t for t in range(l) if T[t][f]==i]
            a.append((min(2,len(set(dirs[t] for t in ts))),len(ts)))
        p.append(a)
    assert sum(r for a in p for r,d in a)==l+3
    assert all(sum(r for r,d in a)<=l//2 for a in p)
    assert first(p)=='F4_bestanden'
    for f,g in [(0,1),(0,2),(1,2)]:
        buckets={}
        for t,(x,y) in enumerate((v[f],v[g]) for v in T): buckets.setdefault((x,y),[]).append(t)
        for (x,y),ts in buckets.items():
            assert len(ts)<=min(p[f][x][0],p[g][y][0])
            assert len(set(dirs[t] for t in ts))==len(ts)
    if expected is not None: assert canonical(p)==canonical(expected)
    return canonical(p)

def read_witnesses(path):
    data=path.read_text().splitlines();i=0
    while i<len(data):
        line=data[i];i+=1
        if not line.startswith('SURVIVOR'): continue
        m=re.fullmatch(r'SURVIVOR (\d+) profile (\d+) special=(\d+)',line); assert m
        l,idx,sp=map(int,m.groups());p=[]
        for f in range(3): p.append([tuple(map(int,x.split(':'))) for x in data[i+f].split()])
        i+=3;T=[]
        for t in range(l):
            prefix,trip=data[i+t].split(': ');assert int(prefix)==t
            T.append(tuple(map(int,trip.split(','))))
        i+=l;dirs=[-1]*l;k=0
        while i<len(data) and data[i].startswith('class'):
            for t in map(int,data[i].split()[1:]): assert dirs[t]==-1;dirs[t]=k
            k+=1;i+=1
        assert min(dirs)>=0
        yield idx,sp,verify(T,dirs,p),T,dirs

# Abstract equality/direction labels decoded from the fixed control JSON, not coordinates.
CONTROL_T=[(0,0,0),(1,1,0),(1,2,1),(1,0,2),(2,1,2),(2,0,1),(0,3,2),(2,3,0),(0,1,1),(2,2,2),(1,3,1),(2,0,1),(0,0,0),(1,0,2)]
CONTROL_DIR=[0,1,2,1,1,1,3,3,1,2,3,3,1,0]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=ROOT/'reproduction');ap.add_argument('--widths',nargs='+',type=int,default=list(range(9,15)));args=ap.parse_args()
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    exe=out/'search';subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'search.cpp'),'-o',str(exe)],check=True)
    for l in args.widths:
        assert 9<=l<=14
        counts=Counter();pfile=out/f'profiles{l}.txt'
        with pfile.open('w') as f:
            for p in profiles(l):
                reason=first(p);counts[reason]+=1
                if reason=='F4_bestanden': print(encode(p),file=f)
        print(l,dict(counts),flush=True)
        with pfile.open() as f,(out/f'out{l}.txt').open('w') as w,(out/f'log{l}.txt').open('w') as err:
            subprocess.run([str(exe),str(l)],stdin=f,stdout=w,stderr=err,check=True)
        result=(out/f'out{l}.txt').read_text();print(result.splitlines()[-1],flush=True)
        (out/f'counts{l}.json').write_text(json.dumps(counts,indent=2)+'\n')
        witnesses=list(read_witnesses(out/f'out{l}.txt'))
        if l<14 and witnesses:
            print('ABBRUCH: witness',witnesses[0]);return
        assert len(witnesses)==len(set(w[2] for w in witnesses))
        if l==14:
            cp=verify(CONTROL_T,CONTROL_DIR)
            assert cp in {w[2] for w in witnesses}
            print('Control profile:',cp,'profile ID:',next(w[0] for w in witnesses if w[2]==cp))
if __name__=='__main__':main()
