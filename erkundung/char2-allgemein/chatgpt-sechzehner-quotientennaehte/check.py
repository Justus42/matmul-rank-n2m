from line_cut import *
from exception_lines import calc
from scalar_k import k_models,pr
from cut_search2 import opt as opt4
from cut_g2 import precompute,opt as opt2
from cut_local import optlocal
from old_cert import setup as old_setup,small_density
from normal_check import check as normal
def verify():
 m,T=load('s0.json');R,F,A,B=old_setup(T,m)
 small_density(B)
 # all possible right-line kernels by Gray code; exact rank and no line enumeration on saturated label spaces
 P=[[red(1<<(2*m*j+c*m+i),R)for i in range(m)]for j in range(6)for c in range(2)]
 H=Counter();p4=[];val=[0]*12;last=0
 for s in range(1,1<<m):
  v=s^(s>>1);i=(v^last).bit_length()-1;last=v
  val=[a^b[i]for a,b in zip(val,P)]
  d=12-rank(val);H[d]+=1
  if d==4:p4.append((d,v))
 assert H=={3:65454,4:81}
 print('right line kernel histogram',sorted(H.items()))
 json.dump(p4,open('line-cuts.json','w'))
 ex=calc(T,m)
 E={v:sum(rank(w for aa,w in L if aa==a)for a in {a for a,w in L})for v,L in ex.items()}
 assert Counter(E.values())=={1:1704,2:759,3:12,4:10,61:81}
 # four-dimensional cut spaces: exact old label losses and equality of saturation
 H=Counter();models=k_models();H0=Counter()
 for d,v in p4:
  Q=canonical(fk([xor(x for j,x in enumerate(U)if v>>j&1)for U in P]));assert Q in models
  H0[models[Q]]+=1
  A,S,V=cut(T,m,v);old=sum(rank(b for p,b in A if p==a)for a in range(1,64));sat=sum(map(len,V.values()))
  assert old==sat==77
  cost,W,base,b,U2=opt4(T,m,v);assert cost==75
  H[cost,base,b]+=1
 print('p4 scalar models represented',len(H0),'p4 exact cost histogram',sorted(H.items()))
 # g2 (h=5) cases, dense spaces + exact linear solvability for all sections and 6 new coefficient bases
 HH=precompute(T,m);assert len(HH)==145
 K=Counter()
 for v,g in sorted(E.items()):
  if g!=2:continue
  hit,C=opt2(T,m,v,HH);assert not hit;K.update(C)
 print('g2 exact tests',sorted(K.items()))
 # scalar compatibility across block gauges
 H=Counter()
 for A,B in combinations(models,2):
  assert len(fi(A,B))==3
  g=sum(len(fi(canonical(pr(a,x)for x in A),canonical(pr(a,x)for x in B)))-3 for a in range(1,64))
  H[g]+=1
 print('distinct p4 block types: mixed new generator counts',sorted(H.items()))
 # final genuine exceptional lines; heuristic only, not a certificate of impossibility
 J=sorted((v,g)for v,g in E.items()if g in (3,4))
 print('unresolved lines sorted',J)
 # check actual saturation and actual coefficient search, deterministic 100 restarts
 K=Counter()
 for v,g in J:
  A,S,V=cut(T,m,v);assert len(S)==76 and sum(map(len,V.values()))==79+g
  K[g,optlocal(T,m,v,restarts=100)]+=1
 print('local heuristic on remaining 22',sorted(K.items()))
 assert sum(H.values())==210
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json'):
  m,T=load(p);normal(T,m,p)
 print('OK')
if __name__=='__main__':verify()
