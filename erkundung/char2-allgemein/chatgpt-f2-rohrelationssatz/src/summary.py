import sys
from pathlib import Path
D=Path(sys.argv[1])
for u,B,nt in [(1,133,130),(2,175,172)]:
 s=(D/f'oldrestrict{u}.log').read_text();assert f'B25 tables {B} kill {nt} rest 3' in s
 t=(D/f'tiny{u}.log').read_text();assert f'tests {12 if u==1 else 3} pass 0' in t
for n,m,k in [(11,1896,78),(17,112,40)]:
 s=(D/f'rmax-{n}-r15-B25.log').read_text();assert f'marks {m} tables {k} kill {k} killmarks {m} rest 0' in s
for nr,a,b in [(26,404,82),(28,114,82),(34,127,5),(36,17,5)]:
 assert f'nr {nr} tables {a} pass_tables {b}' in (D/'qmprice.log').read_text()
assert 'maximal exception tables 29 surviving line tables 0' in (D/'line.log').read_text()
assert 'maximal exception tables 29 surviving plane tables 0' in (D/'plane.log').read_text()
assert 'total 36768 nonzeroLift 36768 compatible 29976 survivors 29976' in (D/'lift11.log').read_text()
assert all('CAP 0' in l for l in (D/'cut11.txt').read_text().splitlines() if l.startswith('MARK'))
print('R3h B25: 308 T-Tafeln, nur 15 gekoppelte Signaturtests; Qm D2: linearer Sechserraum B*<=26 leer; Nr11 B26: zwei Reste, 29976 nicht ausgeschlossene Schnitte.')
