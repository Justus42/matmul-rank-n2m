from itertools import product, permutations
from collections import Counter, defaultdict
from functools import lru_cache
from trans import sigs, get_keys, filters, rank, tn
from keil import allkeys
def main():
  masks=defaultdict(list)
  from pathlib import Path
  for line in (Path(__file__).resolve().parent/'cheap-masks.txt').read_text().splitlines():
    P,Q,h,*mm=map(int,line.split());masks[P,Q,h].append(tuple(mm))
  allsig=list(sigs())
  keys=allkeys();idx={k:i for i,k in enumerate(keys)}
  slot=[[0]*21 for _ in range(3)]
  leftmask=defaultdict(int)
  for i,(l,ts) in enumerate(keys):
      leftmask[l]|=1<<i
      for c,(p,t) in enumerate(zip(l,ts)):
          if t:slot[c][(p-1)*3+t-1]|=1<<i
  full=(1<<len(keys))-1
  @lru_cache(None)
  def km(c,mask):
      v=0
      for b in range(21):
          if mask>>b&1==0:v|=slot[c][b]
      return full^v
  for P,Q in [(1,1),(1,2)]:
    # precompute transverse permissions and vectors
    perms={}
    for typ in product(range(5),repeat=3):
        ks=get_keys(P,Q,typ)
        perms[typ]=(sum(1<<idx[l,ts] for l,ts,r in ks),{idx[l,ts]:r for l,ts,r in ks})
    fs=[]
    for f in range(1,8):
        if (P&f).bit_count()%2 or (Q&f).bit_count()%2:continue
        fs.append(sum(1<<i for i,(l,ts) in enumerate(keys) if any((p&f).bit_count()%2 for p in l)))
    @lru_cache(None)
    def metrics(typ,mask):
        if any(not (mask&f) for f in fs):return None
        rr=perms[typ][1]
        ids=[]
        t=mask
        while t:
            b=t&-t;i=b.bit_length()-1;ids.append(i);t^=b
        by=defaultdict(list)
        for i in ids:
            l,ts=keys[i]
            by[l].append(ts[0]|(ts[1]<<2))
        cap=sum(rank(a) for a in by.values())
        if cap<3:return None
        ranks=[]
        for c in range(3):
            ranks.append(min(rank(tn(keys[i][0][e],rr[i][c]) for i in ids) for e in range(3) if e!=c))
        return cap,tuple(ranks)
    out=Counter(); maxi=defaultdict(int); sigleft=set()
    for b,w,typ,t in allsig:
      h=2 if b[2]>=9 else -1
      pm=perms[typ][0]
      mu=tuple(max(0,17+bb-3*ww) for bb,ww in zip(b,w))
      for mm in masks[P,Q,h]:
        a=pm
        for c,m in enumerate(mm):a &= km(c,m)
        m=metrics(typ,a)
        if m is None:continue
        cap,rr=m
        if any(v<z for v,z in zip(rr,mu)):continue
        out[b]+=1;maxi[b]=max(maxi[b],cap);sigleft.add((b,w,typ,t))
    print(P,Q,'model combinations',out,'max capacities',dict(maxi),'surviving signatures',Counter(b for b,w,typ,t in sigleft),'cache',metrics.cache_info(),flush=True)
    print('low survivors', sorted(x for x in sigleft if x[0]==(7,8,8)))
if __name__=='__main__':main()
