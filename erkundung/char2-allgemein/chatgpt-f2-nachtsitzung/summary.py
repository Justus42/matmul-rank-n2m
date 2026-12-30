import ast,collections,pathlib
for fn in ['fibres-new.txt','old2_strata.txt']:
    H=collections.Counter()
    for l in open(fn):
      if 'FULLCOMMON' in l:continue
      for k,n in ast.literal_eval('['+l.split(' [',1)[1].split(' survivors ')[0]):H[k[-1]]+=n
    print(fn,sorted(H.items()))
for stage in ['stage1','stage3']:
    h=collections.Counter()
    for f in sorted(pathlib.Path(stage).glob('*.txt')):
      for l in f.read_text().splitlines():
       if not l.startswith('F '):continue
       x=l.split();h['fibres']+=1;h['survivors']+=int(x[5])
       for k in ('Y','nodes','leaves','irank','limit'):h[k]+=int(x[x.index(k)+1])
       if 'split' in x:
          i=x.index('split');h['split_calls']+=int(x[i+1]);h['split_nodes']+=int(x[i+2])
    print(stage,sorted(h.items()))
    if stage=='stage1':assert h['fibres']==1568 and h['survivors']==96 and h['limit']==0
    else:assert h['fibres']==96 and h['survivors']==0 and h['limit']==0
