from pathlib import Path
from collections import defaultdict
root=Path('ref/rest')
for nr in (11,13,17,19,14,20,23):
    cells=[]
    for r,b in ((14,24),(15,25),(15,26)):
        p=root/f'{nr}-r{r}-B{b}.txt'
        if not p.exists():cells.append('—');continue
        L=[l.split() for l in p.read_text().splitlines()]
        ts={tuple(x[x.index('|')+1:x.index('sig')]) for x in L if x[0]=='PASS'}
        cells.append(f'{len(ts)} / {len(L)}')
    print('|',nr,'|',' | '.join(cells),'|')
