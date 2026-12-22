from pathlib import Path
import tempfile,subprocess,re,os
from collections import Counter
P=Path(__file__).resolve().parent
s=(P/'input/quot.cpp').read_text()
assert s.count('for(int n:{1,2,3})')==1
s=s.replace('for(int n:{1,2,3})','for(int n:{2})')
old='leftsmall=(L.n<=2);'
new='leftsmall=(L.n<=2); if(leftsmall){ int yr=0; for(int a=1;a<64;a++) if(!om(a)&&!L.red(a))yr++; cout<<"REL "<<sy<<" "<<so<<" "<<L.n<<" "<<yr<<"\\n"; }'
assert s.count(old)==1;s=s.replace(old,new)
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'test.cpp';p.write_text(s);exe=Path(td)/'test';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(p),'-o',str(exe)],check=True)
 out=subprocess.check_output([str(exe)],text=True)
rel=Counter(tuple(map(int,l.split()[1:])) for l in out.splitlines() if l.startswith('REL '))
assert rel=={(9,3,2,2):144}
print('PV full projection cases, v=1, n=2; (Y groups rank, Omega groups rank, left relation rank, Y matrices in left span):',dict(rel))
rows=[list(map(int,l.split())) for l in out.splitlines() if re.fullmatch(r'\d+( \d+){8}',l)]
# printed rows: loss, col, ny, group rank, cases, max rank, full, group>target, !leftsmall
full=[r for r in rows if r[0]==1 and r[6]>0]
assert sum(r[6] for r in full if r[3]==11)==288
assert sum(r[6] for r in full if r[3]==12)==144
assert all(r[3] in (11,12) and r[-1]==0 for r in full)
print('G=11, rank 11:',288,'G=12, rank 11:',144)
