import sys
from pathlib import Path
B=Path(__file__).resolve().parent.parent/'work';ref=B.parent/'ref'
# default: rerun every exclusion, plus one actual LIMIT as control. FULL=1 runs all cases.
want=set(map(int,(ref/'decisive-ids.txt').read_text().split())) if '--full' not in sys.argv else None
L=(B/'lift.txt').read_text().splitlines();i=0;z=[];allids=[]
while i<len(L):
 h=L[i].split();n=int(h[2]);id=int(h[0]);allids.append(id);h[1]='50000'if id<=2 else '10000';L[i]=' '.join(h)
 if want is None or id in want:z.append('\n'.join(L[i:i+n+4])+'\n')
 i+=n+4
assert i==len(L) and (want is None or want<=set(allids))
(B/'lift-0.txt').write_text(''.join(z[::2]));(B/'lift-1.txt').write_text(''.join(z[1::2]));print('raw graph tests to run',len(z),'of',len(allids))
