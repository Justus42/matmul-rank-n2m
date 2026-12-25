import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from eq import *
from local import local,lbit
# independently perform the three conditions in one pass on each original input.
R=[json.loads(l) for l in open('input/uone-theta1.jsonl')]
out=set();survive=[];hist=collections.Counter()
for i,row in enumerate(R):
 P,Q,e,b,w,ts,t,m,cap,col=row
 D=e.index(2);kk=keys(e);m=int(m,16)
 base=[j for j,x in enumerate(kk) if m>>j&1 and x[2][D]!=3]
 # all remaining local double-label possibilities with no single-color mixed representative.
 ml=local((P,Q[D]),tuple(ts[D]),b[D],w[D])
 keep=set()
 for mm in ml:
  for native in (1,2):
   jj=[j for j in base if (not kk[j][2][D] or mm&lbit(kk[j][0][D],kk[j][2][D])) and (kk[j][2][D]!=native or kk[j][0][D]==(P if native==1 else Q[D]))]
   vv=[kk[j] for j in jj]
   if not any(l==tuple(Q) and a==4 for l,a,_ in vv):continue
   c,rr=metrics(P,Q,e,ts,vv)
   if c<7 or any(v<max(0,18+x-3*y) for v,x,y in zip(rr,b,w)):continue
   mask=sum(1<<j for j in jj)
   new=json.dumps([P,Q,e,b,w,ts,t,hex(mask),c,col],separators=(',',':'))
   keep.add(new)
 if keep:
  survive.append(i);out.update(keep)
  hist[tuple(e),tuple(b),tuple(w),tuple(t)]+=1
print('original rows',len(R),'remaining original rows',len(survive),'excluded original rows',len(R)-len(survive),'final masks',len(out))
assert out==set(Path('rest-foreign.jsonl').read_text().splitlines())
print('direct pass matches staged pass')
for k,c in sorted(hist.items()):print(k,c)
Path('surviving-original-indices.txt').write_text(''.join(f'{i}\n' for i in survive))
