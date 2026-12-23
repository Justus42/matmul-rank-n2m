import runpy,json
from collections import Counter,defaultdict
R=runpy.run_path('rank1-gen.py');M=runpy.run_path('pencil-gen.py');rank1cases=R['rank1cases'];Pchoices=R['Pchoices'];model2=M['model2'];model3=M['model3'];tf=M['transform_model']
mods=[('same',model2(7,7,0,0)),('diff22',model2(3,5,0,0)),('diff23',model2(3,7,0,0)),('D3-3',model3(3,0)),('D3-2-3',model3(2,3)),('D3-2-7',model3(2,7))]
J=[json.loads(line) for line in open('cut3.jsonl')];good=defaultdict(set)
for l in open('actual-cut.out'):
 a=l.split()
 if len(a)>3 and a[3]=='PASS':
  row=J[int(a[0])];name,p,d,Ls,Ps=row['key'];good[(name,p,d,tuple(Ls),tuple(Ps))].add((row['side'],row['kap']))
with open('rank1.in','w') as f:
 print(len(mods),file=f)
 for name,m in mods:
  G,sh,pts=tf(m);r=len(pts);k=7-r;seeds=[];tot=0
  for p,d,Ls,L,x,y,sh in rank1cases(m):
   # canonical outer permutations that preserve the model (only obvious same and D3 rank3/rank2 symmetric)
   if name=='same' and p not in (1,3):continue
   if name in ('D3-3','D3-2-7') and p!=3:continue
   if name=='D3-2-3' and p==6:continue
   for P,free in Pchoices(L,r,sh):
    Ps=tuple(P>>(3*i)&7 for i in range(r));ok=good.get((name,p,d,Ls,Ps));
    if not ok:continue
    mask=sum(1<<l for l in free);sides=sum(1<<(3 if side else kap-1) for side,kap in ok)
    seeds.append((p,d,L,x,y,P,mask,sides));tot+=1<<len(free)
  print(name,len(seeds),tot,Counter(p for p,*_ in seeds));print(name,r,len(seeds),file=f);print(*(x for g in G for x in g),file=f)
  for z in seeds:print(*z,file=f)
