import json,itertools,collections
from pathlib import Path
def rank(vs):
 B={}
 for v in vs:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return len(B)
def tn(p,r,d=2):return sum(r<<(d*i) for i in range(3) if p>>i&1)
def lab(a,c,e):
 ac=(a&1,a>>1&1,(a&1)^(a>>1&1))[c];b=a>>2
 return ac^(b if e[c]==1 else 2*b if e[c]==2 else 0)
def keys(e):
 return [( (p,q,p^q),a,tuple(lab(a,c,e) for c in range(3))) for p,q in itertools.permutations(range(1,8),2) for a in range(1,8) if sum(bool(lab(a,c,e)) for c in range(3))!=1]
def metrics(P,Q,e,ts,ks):
 by=collections.defaultdict(list);cross=[[],[],[]]
 for l,a,ls in ks:
  by[l].append(a)
  for c in range(3):
   ac=(a&1,a>>1&1,(a&1)^(a>>1&1))[c];b=a>>2
   r=ts[c][0];z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
   G=tn(P,r if ac else 0)^tn(Q[c],z if b else 0)
   v=next(x for x in range(4) if tn(l[c],x)==G)
   n=tn((l[1],l[0],l[1])[c],v)^tn(P,r if ((a>>1)&1 if c!=1 else a&1) else 0)^tn((Q[1],Q[0],Q[1])[c],z if b else 0)
   cross[c].append((n<<1)|b)
 return sum(rank(x) for x in by.values()),tuple(rank(x) for x in cross)
def main():
 R=[json.loads(l) for l in open('input/uone-theta1.jsonl')]
 C=collections.Counter();out=[]
 for P,Q,e,b,w,ts,t,m,cap,col in R:
  assert all(0<=x-y<=1 for x,y in zip(b,w)) and sum(b)==24 and col==-2
  assert P==Q[e.index(1)] and e.count(2)==1 and b[e.index(2)]+2<=12
  kk=keys(e);m=int(m,16)
  sel=[x for i,x in enumerate(kk) if m>>i&1];assert metrics(P,Q,e,ts,sel)[0]==cap
  single=[(a,tuple(lab(a,c,e) for c in range(3))) for a in range(1,8) if sum(bool(lab(a,c,e)) for c in range(3))==1]
  assert len(single)==1
  forb=single[0][1];D=e.index(2);assert forb[D]==3
  vv=[x for x in sel if x[2][D]!=3]
  cap,rr=metrics(P,Q,e,ts,vv)
  # pure point relation only where beta>w and hull can be >=11
  H=sum(x>y and x+1+(j==2)>=11 for x,y,j in zip(b,w,e))
  need=7
  if cap<need:C['capacity']+=1;continue
  if any(v<max(0,18+x-3*y) for v,x,y in zip(rr,b,w)):C['cross']+=1;continue
  assert any(l==tuple(Q) and a==4 for l,a,_ in vv)
  mask=sum(1<<i for i,x in enumerate(kk) if x in vv)
  C['survive']+=1
  out.append([P,Q,e,b,w,ts,t,hex(mask),cap,col])
 print(C,'unique',len(set(map(json.dumps,out))))
 U={json.dumps(r,separators=(',',':')) for r in out}
 with open('rest-eq.jsonl','w') as f:
  for line in sorted(U):print(line,file=f)
 print(sorted(collections.Counter((tuple(json.loads(x)[3]),tuple(json.loads(x)[4]),tuple(json.loads(x)[6])) for x in U).items()))
if __name__=='__main__':main()
