from itertools import permutations
from collections import defaultdict, Counter
from pathlib import Path
import sys
def row(l):
    a=list(map(int,l.split()))
    i,status,g,s,v,old,*a=a
    nu=tuple(a[:8]); a=a[8:]; C=[]
    for c in range(3):
        n=a[0]; C.append(tuple(a[1:n+1]));a=a[n+1:]
    assert not a
    return i,status,g,s,v,old,nu,tuple(C)
def trans(x,mp):
    z=0
    while x:
        b=x&-x;z^=mp[b.bit_length()-1];x^=b
    return z
def autos(nu):
    out=[]
    assert nu[:4]==(1,2,4,8)
    for pi in permutations(range(8)):
        mp=[nu[pi[i]] for i in range(4)]
        tab=[0]*16
        for i in range(1,16):tab[i]=trans(i,mp)
        if len(set(tab))!=16:continue
        if any(tab[nu[i]]!=nu[pi[i]] for i in range(4,8)):continue
        out.append((pi,tab))
    return out
def key(r):
    i,status,g,s,v,old,nu,C=r
    return g,s,nu,v,C
rows=[row(l) for l in Path('asym-rest-new.txt').read_text().splitlines()]
# Canonical row under coefficient automorphisms, with actual representative present in register.
cache={nu:autos(nu) for nu in sorted(set(r[6] for r in rows))}
bykey={key(r):r[0] for r in rows}; assert len(bykey)==len(rows)
groups=defaultdict(list); certificates={}
for r in rows:
    i,status,g,s,v,old,nu,C=r
    orbit=[]
    for pi,t in cache[nu]:
        mp=[1<<j for j in pi]
        D=tuple(tuple(sorted(trans(x,mp) for x in c)) for c in C)
        orbit.append(((g,s,nu,t[v],D),pi,t))
    rep=min(bykey[k] for k,_,_ in orbit if k in bykey)
    certificates[i]=next((rep,pi,t) for k,pi,t in orbit if bykey.get(k)==rep)
    groups[rep].append(i)
with open('orbit-members.txt','w') as f:
    for rep,ids in sorted(groups.items()):print(rep,*sorted(ids),file=f)
with open('orbit-cert.txt','w') as f:
    for i,(rep,pi,t) in sorted(certificates.items()):print(i,rep,*pi,*t[1:2],t[2],t[4],t[8],file=f)
rmap={r[0]:r for r in rows}
with open('rep-autos.txt','w') as f:
    for rep,ids in sorted(groups.items()):
        r=rmap[rep]; _,_,g,s,v,old,nu,C=r
        st=[]
        for pi,t in cache[nu]:
            if t[v]!=v:continue
            mp=[1<<j for j in pi]
            if tuple(tuple(sorted(trans(x,mp) for x in c)) for c in C)==C:st.append(pi)
        print(rep,len(st),*(j for pi in st for j in pi),file=f)
print('Rows',len(rows),'orbits',len(groups),'by graph',sorted(Counter(rmap[i][2] for i in groups).items()))
print('Orbit sizes',sorted(Counter(map(len,groups.values())).items()))
print('Stabilizers',sorted(Counter(int(l.split()[1]) for l in open('rep-autos.txt')).items()))
