from pathlib import Path
from collections import Counter
L=[l.split() for l in Path('result.txt').read_text().splitlines()]
reps=[x for x in L if x[0]=='representative']; orbit=[x for x in L if x[0]=='orbit']; calc=[x for x in L if x[0]=='case']
assert len(reps)==len(calc)==108 and len(orbit)==444
assert {x[1] for x in reps}=={x[1] for x in calc}
assert all(x[x.index('pass')+1]=='0' and x[x.index('CAP')+1]=='0' for x in calc)
assert {int(x[1]) for x in reps+orbit}==set(range(1,553))
counts=Counter();tot=Counter();inputs=Path('input-cuts.txt').read_text().splitlines();M=Counter()
for a in calc:
    levels=[list(map(int,x.split(':'))) for x in a[a.index('levels')+1:]]
    stage=1 if levels[0][1]==0 else 2 if levels[1][1]==0 else 3
    counts[stage]+=1;tot['joined']+=int(a[a.index('joined')+1]);tot['tested']+=int(a[a.index('tested')+1]);
    for i,(tested,alive) in enumerate(levels):tot['tested'+str(i)]+=tested;tot['alive'+str(i)]+=alive
    v=inputs[int(a[1])-1].split();w=tuple(map(int,v[v.index('wp')+1:v.index('wp')+8]));M[w,stage]+=1
print('552 -> 108 -> 0; CAP 0')
print('first, second, coupled',*(counts[j] for j in (1,2,3)))
print('individual tested',tot['tested0'],tot['tested1'],'positive',tot['alive0'],tot['alive1'],'joined nodes',tot['joined'])
for w in sorted({w for w,s in M}):print('wp',*w,'first second coupled',*(M[w,j] for j in (1,2,3)))
for nr in (11,17):
    a=[l.split() for l in Path(f'optional{nr}.txt').read_text().splitlines()];c=Counter(int(x[x.index('status')+1]) for x in a)
    assert len(a)=={11:108,17:16}[nr]
    for x in a:assert (int(x[x.index('status')+1])==0)==(int(x[x.index('excluded')+1])==1)
    print('optional',nr,'excluded',c[0],'positive relaxed',c[1],'CAP',c[2])
