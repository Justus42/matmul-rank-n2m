from itertools import product
from collections import Counter,defaultdict
from functools import lru_cache
import json
import sys
from pathlib import Path
from trans import TYPES,get_keys,rank,tn
from keil import allkeys,gamma_models,delta_models,allowed_keil,ndot,projected
BASE=Path(__file__).resolve().parent
def main():
  allcheap='--allcheap' in sys.argv
  keys=allkeys();idx={k:i for i,k in enumerate(keys)}
  slot=[[0]*21 for _ in range(3)]
  for i,(l,ts) in enumerate(keys):
      for c,(p,t) in enumerate(zip(l,ts)):
          if t:slot[c][(p-1)*3+t-1]|=1<<i
  full=(1<<len(keys))-1
  @lru_cache(None)
  def km(c,mask):
      v=0
      for b in range(21):
          if mask>>b&1==0:v|=slot[c][b]
      return full^v
  cheap=defaultdict(set)
  for line in (BASE/'cheap-masks.txt').read_text().splitlines():
    P,Q,h,*mm=map(int,line.split());cheap[P,Q,h].add(km(0,mm[0])&km(1,mm[1])&km(2,mm[2]))
  dp=defaultdict(list)
  for line in (BASE/'dp-survivors.jsonl').read_text().splitlines():
    P,Q,b,w,typ,t,mask,cap=json.loads(line);dp[P,Q].append((tuple(b),tuple(w),tuple(typ),tuple(t),int(mask,16),cap))
  with (BASE/('rest-allcheap.jsonl' if allcheap else 'rest.jsonl')).open('w') as fout:
    for P,Q in [(1,1),(1,2)]:
      perms={}
      for typ in product(range(5),repeat=3):
        ks=get_keys(P,Q,typ)
        perms[typ]={idx[l,ts]:r for l,ts,r in ks}
      fs=[]
      for f in range(1,8):
        if (P&f).bit_count()%2 or (Q&f).bit_count()%2:continue
        fs.append(sum(1<<i for i,(l,ts) in enumerate(keys) if any((p&f).bit_count()%2 for p in l)))
      @lru_cache(None)
      def metrics(typ,mask):
        if any(not (mask&f) for f in fs):return None
        rr=perms[typ]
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
      def valid(b,w,typ,mask):
        m=metrics(typ,mask)
        if m is None:return False
        cap,rr=m
        if cap<(6 if b==w else 3):return False
        return all(v>=max(0,17+x-3*y) for v,x,y in zip(rr,b,w))
      kmodes=[]
      for name,g1,g2,ga,gb,d,r in gamma_models():
        hmin=4+d-r
        for d1,d2 in delta_models(rank((g1,g2))):
          S=allowed_keil(P,Q,g1,g2,d1,d2)
          if S is None:continue
          zd={}
          for i,key in enumerate(keys):
            l,ts=key
            if any(ndot(p,S[t]) for p,t in zip(l,ts)):continue
            z=projected(P,Q,ga,gb,d,key)
            if z is not None:zd[i]=z
          if rank(zd.values())<3*hmin-14:continue
          kmodes.append((name,d1,d2,hmin,sum(1<<i for i in zd),zd))
      bm=set();nm=set()
      for b,w,typ,t,mask,cap in dp[P,Q]:
        for aa in cheap[P,Q,2 if b[2]>=9 and not allcheap else -1]:
          m=mask&aa
          if valid(b,w,typ,m):bm.add((b,w,typ,t,m))
        for name,d1,d2,hmin,mm,zz in ([] if allcheap else kmodes):
          m=mask&mm
          if not valid(b,w,typ,m):continue
          zr=rank(z for i,z in zz.items() if m>>i&1)
          hmax=min(8,(14+zr)//3)
          if hmax<hmin:continue
          nm.add((b,w,typ,t,name,d1,d2,hmin,hmax,m))
      print(P,Q,'binary residuals',Counter(v[0] for v in bm),'nonbinary residuals',Counter(v[0] for v in nm),flush=True)
      print(P,Q,'binary signatures',sorted({v[:4] for v in bm}),flush=True)
      print(P,Q,'nonbinary signatures',sorted({v[:4] for v in nm}),flush=True)
      print(P,Q,'nonbinary h intervals',Counter((v[7],v[8]) for v in nm),flush=True)
      for v in sorted(bm):
        fout.write(json.dumps([P,Q,'bin',*v[:-1],hex(v[-1])],separators=(',',':'))+'\n')
      for v in sorted(nm):
        fout.write(json.dumps([P,Q,'nonbin',*v[:-1],hex(v[-1])],separators=(',',':'))+'\n')
if __name__=='__main__':main()
