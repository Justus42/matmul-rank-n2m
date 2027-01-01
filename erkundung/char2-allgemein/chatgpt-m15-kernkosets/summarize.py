#!/usr/bin/env python3
from pathlib import Path
def counts(path):
    out={}
    for line in Path(path).read_text().splitlines():
        p=line.split()
        if p[:2]==['CASE','15']:
            out[tuple(p[2:4])]=tuple(map(int,p[4:]))
    return out
def pals(path):
    return {tuple(l.split()[1:]) for l in Path(path).read_text().splitlines() if l.startswith('PAL15 ')}
old=counts('scan-old.ref');new=counts('scan-new.ref');hist=counts('aligned_original.txt')
assert old==hist and pals('scan-old.ref')==pals('aligned_original.txt')
assert old.keys()==new.keys() and all(old[k][:-1]==new[k][:-1] and old[k][-1]>=new[k][-1] for k in old)
for k in sorted(old):
    print(*k,old[k][-1],new[k][-1])
print('all rows',sum(v[-1] for v in old.values()),sum(v[-1] for v in new.values()))
p0,p1=pals('scan-old.ref'),pals('scan-new.ref')
assert len(p0)==16 and len(p1)==7 and p1<=p0
for p in sorted(p0):print('PAL',*p,'survives' if p in p1 else 'excluded')
