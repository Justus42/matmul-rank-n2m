import colorscut as cut
import json
from pathlib import Path
for mode,pts in enumerate(((1,1),(1,2),(1,2,4))):
 c=list(cut.cases(pts));print('mode',mode,'cases',len(c));
 with open(f'cut{mode}.in','w') as f,open(f'cut{mode}.jsonl','w') as j:
  print(len(c),file=f)
  for i,(k,G,T) in enumerate(c):
   print(k[0],k[1],len(T),*T,len(G),file=f)
   for w,g in sorted(G.items()):print(w,len(g),*g,file=f)
   print(json.dumps({'id':i,'side':k[0],'p':k[1],'Y':k[2],'E_quot':k[3],'F':k[4],'test':k[5],'sig':k[6]}),file=j)
