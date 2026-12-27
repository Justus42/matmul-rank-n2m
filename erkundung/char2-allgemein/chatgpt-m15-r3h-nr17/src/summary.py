import sys
from pathlib import Path
D=Path(sys.argv[1])
def marks(f):return [x for x in (D/f).read_text().splitlines() if x.startswith('MARK ')]
for tag,n in [('cuts26',16),('cuts25',112),('exact26',16),('exact25',112),('raw14',8),('near14',8),('nr11',108)]:
 rows=marks(tag+'.txt');assert len(rows)==n and [int(x.split()[1]) for x in rows]==list(range(1,n+1))
 if tag.startswith('exact'):assert all('unreachable 1' in x or 'pass 0 CAP 0' in x for x in rows)
 if tag.startswith('cuts'):assert all('unreachable 1' in x or 'CAP 0' in x for x in rows)
 if tag=='raw14':assert all('unreachable 1' in x or 'status 0' in x for x in rows)
 if tag=='near14':assert [int(x.split()[1]) for x in rows if 'status 1' in x]==[1,3]
 if tag=='nr11':assert [int(x.split()[1]) for x in rows if 'status 2' in x]==[16,63] and all('unreachable 1' in x or 'status 0' in x or 'status 2' in x for x in rows)
print('Nr17: 16/16, 112/112, 8/8 (letzteres bei max. zwei Verlustpunkten); breite Lockerung: 2 positive; Nr11 B26: 106/108, 2 CAP.')
