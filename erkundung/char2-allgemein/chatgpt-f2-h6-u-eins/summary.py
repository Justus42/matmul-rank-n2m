from pathlib import Path
from collections import Counter
def l(n):return Path(n).read_text().splitlines()
def count(n,s):return sum(s in x for x in l(n))
W=[x for f in ['lift022.txt','lift112.txt']for x in l(f)if x.startswith('W ')]
assert len(W)==112
print('lift forms',len(W))
assert len(l('roots.txt'))==1020 and count('roots.txt','pass=0')==642
print('cards 1020, root negative 642, remaining 378')
assert len(l('scalars.txt'))==378
print('scalar',sorted(Counter(x.split()[1]for x in l('scalars.txt')).items()))
assert count('rank3.txt','pass=0')==8
assert len(l('seeds.txt'))==2900 and len(l('seedroots.txt'))==2900
assert count('seedroots.txt','pass=1')==320
assert len(l('trees400.txt'))==160 and count('trees400.txt','pass=0')==132
assert len(l('trees1500.txt'))==28 and count('trees1500.txt','pass=0')==28
assert all('cap=0' in x for x in l('rank3.txt')+l('trees1500.txt'))
assert any(x.startswith('104 110 1 ')for x in l('equiv.txt')) and any(x.startswith('105 111 1 ')for x in l('equiv.txt'))
print('8 rank-3 cards negative; scalar seeds 2900, 320 root-pass; 160 representative trees, 132 first-stage negative, 28 second-stage negative')
print('no unresolved case; 828 inherited masks relative to inputs')
