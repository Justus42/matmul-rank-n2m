from pathlib import Path
for i in range(24):
    lines=Path(f'data/new{i}.txt').read_text().splitlines();k,nU,n,j,num=map(int,lines[0].split());start=5+5*n
    assert len(lines)==start+num
    rr=Path(f'stage1/{i}.txt').read_text().splitlines()
    ids=[int(l.split()[1])for l in rr if l.startswith('F ')and l.split()[5]=='1']
    assert all(l.split()[-1]=='0'for l in rr if l.startswith('F ')) # no node cap
    if i<8:
        assert len(ids)==12
        lines[0]=' '.join(map(str,(k,nU,n,j,len(ids))))
        Path(f'data/small{i}.txt').write_text('\n'.join(lines[:start]+[lines[start+j]for j in ids])+'\n')
        print(i, 'rest',len(ids))
    else:
        assert not ids
        print(i,'rest',0)
