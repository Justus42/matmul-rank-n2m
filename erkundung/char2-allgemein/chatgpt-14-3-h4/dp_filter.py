from itertools import product
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path
from trans import sigs,get_keys,filters,rank,tn
from keil import allkeys
from dp import direct_masks
from dp_more import onemore
def main():
  dest=Path(__file__).resolve().parent/'dp-survivors.jsonl'
  outf=dest.open('w')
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
    out=Counter(); maxcap=defaultdict(int); sigleft=set()
    for b,w,typ,t in sigs():
      pm=perms[typ][0]
      mu=tuple(max(0,17+bb-3*ww) for bb,ww in zip(b,w))
      vals={pm}
      for c in range(3):
          d=b[c]-w[c]
          masks=direct_masks(P,Q,typ[c],w[c]) if d==0 else onemore(P,Q,typ[c],w[c]) if d==1 else [(1<<21)-1]
          sub={pm & km(c,m) for m in masks}
          vals={a&k for a in vals for k in sub if a&k}
      for a in sorted(vals):
        m=metrics(typ,a)
        if m is None:continue
        cap,rr=m
        # kappa<=11 for all direct rights
        if cap<(6 if b==w else 3):continue
        if any(v<z for v,z in zip(rr,mu)):continue
        out[b]+=1;maxcap[b]=max(maxcap[b],cap);sigleft.add((b,w,typ,t))
        outf.write(json.dumps([P,Q,b,w,typ,t,hex(a),cap],separators=(',',':'))+'\n')
    print(P,Q,'DP key sets',out,'max capacities',dict(maxcap),'surviving signatures',Counter(b for b,w,typ,t in sigleft),'cache',metrics.cache_info(),flush=True)
  outf.close()
if __name__=='__main__':main()
