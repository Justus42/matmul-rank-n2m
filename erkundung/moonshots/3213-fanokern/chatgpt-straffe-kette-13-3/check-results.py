from pathlib import Path
import ast, re
P=Path('ausgabe')
assert (P/'rahmen.txt').read_text().splitlines()==[
'S=14:', 'S=15: M=11 n=1008', 'S=16: M=11 n=36288',
'S=17: M=11 n=598752 M=12 n=80640']
assert (P/'a13-anschluss.txt').read_text().rstrip().endswith('Quotient branch: 5')
A=[ast.literal_eval(l) for l in (P/'markierte-daten.txt').read_text().splitlines()]
assert [sum(len(x[0])==n for x in A) for n in range(9,13)]==[33,144,48,18]
L=(P/'volle-markierung.txt').read_text().splitlines()
assert len(L)==18 and all(z.endswith('[]') for z in L)
assert (P/'lift1.txt').read_text().strip()=="48 [('systems', 35136), ('w tested', 2112), (('product rank', 61), 2112)]"
res={name:[int(x) for x in re.findall(r'=(\d+)',(P/name).read_text().splitlines()[-1])] for name in ('quotient3.txt','quotient4.txt','quotient4-extra.txt')}
assert res['quotient3.txt'][-1]==0 and res['quotient3.txt'][5]==48
assert res['quotient4.txt'][-1]==0
assert res['quotient4-extra.txt'][-2:]==[0,0]
assert 'True' not in (P/'quotient1-alle.txt').read_text()
print("Alle Abschlussbedingungen reproduziert.")
