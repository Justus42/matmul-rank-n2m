import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coherent import *
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
 idx,r,si,P,Us=list(map(json.loads,open(root/'work/joint-rest.jsonl')))[38]
 S=tuple(r[3]);a=ms[idx];e=etatuple(a,r)
 def opt(slots):return options(S,tuple(sorted({(k//7,k%7+1)for k in slots})))
 singles=[i for i in range(21)if opt([i])];print('singles',singles)
 edges={(i,j)for i in range(21)for j in range(i,21)if opt([i,j])};print('duos',len(edges))
 cliques=[()]
 def rec(L,lo):
  if len(L)==8:return
  for i in range(lo,21):
   if L.count(i)>=2:continue
   if all((j,i)in edges for j in L):
    v=L+(i,);cliques.append(v);rec(v,i)
 rec((),0);print('cliques',len(cliques),Counter(map(len,cliques)))
 cliques.sort()
 tr=0;cnt=Counter();out=[]
 for n0 in [()]+[(s,)for s in singles]:
  for i,L in enumerate(cliques):
   for j in range(i,len(cliques)):
    M=cliques[j]
    if not M or len(n0)+len(L)+len(M)>8:continue
    for N in cliques[j:]:
     s=len(n0)+len(L)+len(M)+len(N)
     if not 3<=s<=8:continue
     slots=n0+L+M+N
     if n0 and any(v.count(n0[0])>1 for v in (L,M,N)):continue
     if sum(x//7==2 for x in slots)<2:continue
     if any(sum(x//7==c for x in slots)>a[3][c] for c in range(3)):continue
     if not any(x%7==3 for x in slots):continue
     # every size-three circuit must be scalar feasible.
     if any(not opt((x,y,z))for x in L for y in M for z in N):continue
     tr+=1;rows=[0]*s;k=len(n0)
     for c,V in enumerate((L,M,N),1):
      for x in V:rows[k]=c;k+=1
     # actual eta word must be compatible with every point.
     Q=[];opts={}
     for w in range(1,1<<s):
      if XOR(rows[k]for k in range(s)if w>>k&1):continue
      v=tuple(slots[k]for k in range(s)if w>>k&1)
      if not opt(v):break
      opts[w]=opt(v)
     else:
      E=[w for w in opts if e in opts[w]and all(slots[k]%7==3 for k in range(s)if w>>k&1)]
      if not E:continue
      # coherent with eta: all pairs of codewords w and w xor eta have some common actual tuple.
      E=[v for v in E if all(any(t^e in opts[w^v]for t in opts[w])for w in opts if w!=v)]
      if not E:continue
      if s==3:E=[w for w in E if joint(S,slots,(w,),(e,))]
      elif s==4:E=[w for w in E if any(joint(S,slots,(w,v),(e,t))for v in opts if v!=w for t in opts[v]if t^e in opts[v^w])]
      if not E:continue
      cnt[s]+=1;out.append((slots,rows,E))
 print('prelim',tr,'survivors',sum(cnt.values()),'hist',sorted(cnt.items()))
 with open(root/'work/relaxed7-rest.jsonl','w')as f:
  for x in out:print(json.dumps(x,separators=(',',':')),file=f)
if __name__=='__main__':main()
