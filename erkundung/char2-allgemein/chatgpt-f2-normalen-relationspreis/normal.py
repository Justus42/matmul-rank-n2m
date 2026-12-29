from itertools import combinations_with_replacement
from collections import Counter
import ast, pathlib
def rank(a):
 b={}
 for x in a:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
def dot(a,b):return (a&b).bit_count()%2
def normal(p,q):return next(n for n in range(1,8) if not dot(n,p) and not dot(n,q))
def cval(i,c):return (1 if c==0 else 2 if c==1 else 3)<<(2*i)
def read(fn):
 for line in open(fn):
  if not line.startswith("MODEL"):continue
  t,C,S=ast.literal_eval("("+line[line.index("["):].strip().replace("] [","], [")+")")
  pts=sorted({p for p,q in t})
  K=[sum(cval(i,c) for i in range(len(t)) if w>>i&1) for c in range(3) for w in C[c]]
  K += [sum(cval(i,0) for p,s in zip(pts,S) if dot(p,1<<j) for i in range(len(t)) if s>>i&1) for j in range(3)]
  yield t,C,S,K
def local(t,K):
 ans=[]
 for n in range(1,8):
  mask=sum(3<<(2*i) for i,(p,q) in enumerate(t) if normal(p,q)==n)
  ans.append(mask.bit_count()-rank(x&mask for x in K))
 return ans
def good(d, P,Q):
 return all(x<=dot(n,P)+dot(n,Q) for n,x in enumerate(d,1))
def main():
 for fname in sorted(pathlib.Path("input").glob("models*.txt")):
  N=0;good0=0;good_slots=0;hist=Counter();slots=0;inst=0;passinst=0
  examples=[]
  for t,C,S,K in read(fname):
   N+=1;d=local(t,K);hist[tuple(d)]+=1
   if any(good(d,P,Q) for P,Q in combinations_with_replacement(range(1,8),2)):good0+=1
   # exact for j=13 one independent slot, restrict if CAP=0 or dim L0=1
   if fname.stem in ('models_9_0_3','models_10_0_2'):
    ok=False
    for p in range(1,8):
     v=[x+int(not dot(n,p)) for n,x in enumerate(d,1)]
     cnt=sum(good(v,P,Q) for P,Q in combinations_with_replacement(range(1,8),2))
     slots+=1;inst+=28;passinst+=cnt
     if cnt:ok=True
    good_slots+=ok
    if ok and len(examples)<3:examples.append((d,t,C,S))
  print(fname.name, 'models',N,'survive_no_slot',good0,'survive_slot',good_slots,'anchors_slots',passinst,'/',inst,'hist',len(hist))
  print('total_dim_hist', sorted(Counter({s:sum(c for v,c in hist.items() if sum(v)==s) for s in set(map(sum,hist))}).items()))
  for e in examples:print('survivor',e)
if __name__=="__main__":main()
