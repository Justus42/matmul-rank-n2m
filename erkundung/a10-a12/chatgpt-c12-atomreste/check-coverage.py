from pathlib import Path
import re
all_done={}
for p in sorted(Path('shards').glob('*.txt'))+sorted(Path('finish').glob('*.txt')):
    data=p.read_text()
    assert 'FULL RANK' not in data, p
    if re.search(r'^seed ',data,re.M):
        assert 'normalized projected references 8, common bank 13' in data, p
    for m in re.finditer(r'^seed (\d+) mask (\d+) completed (\d+) best slots (\d+) best exact lift rank (\d+)',data,re.M):
        all_done[int(m[1])]=(p,*map(int,m.groups()[1:]))
assert set(all_done)==set(range(126))
assert max(r[-1] for r in all_done.values())==10
assert max(r[-2] for r in all_done.values())==19
with open('seed-index.txt','w') as f:
    for j,r in sorted(all_done.items()):print(j,*r,file=f)
print('126/126 Seeds; maximale Kandidatenzahl 19; maximaler geprüfter Ausgaberang 10.')
