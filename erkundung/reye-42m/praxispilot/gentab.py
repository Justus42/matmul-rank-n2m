import pilot
with open('tab.h','w') as f:
 for n,terms in zip(('r','l'),pilot.load()):
  for o in (0,1):
   mats=[[t[k] for t in terms] if k<2 else [[t[k][i] for t in terms] for i in range(56)] for k in range(3)]
   f.write(f'static const Layer {n}{o}[3]={{\n')
   for k,x in enumerate(mats):
    if o:nodes,rows=pilot.cse(x)
    else:nodes,rows=[],[{i:v for i,v in enumerate(row) if v} for row in x]
    offsets=[0]; ids=[]; weights=[]
    for row in nodes+rows:
     for i,v in sorted(row.items()):ids.append(i);weights.append(v if v<=2 else v-5)
     offsets.append(len(ids))
    def arr(t):return '{'+','.join(map(str,t))+'}'
    f.write('{'+','.join(map(str,(len(x[0]),len(nodes),len(rows))))+','+arr(offsets)+','+arr(ids)+','+arr(weights)+'},\n')
   f.write('};\n')
