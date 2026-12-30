import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_output import *
from collections import defaultdict
import ast,re
# Codimension-two relation L has injective projection on (two moving blocks,xi).
# Normalize each constant column modulo the span of the two moving column pairs:
# G_i -> G_i + sum alpha_ij C_j preserves the transporter equations and ratio.
def main():
 allowed=defaultdict(set)
 for line in open('twist_hyper.txt'):
    if not line.startswith('2 '):continue
    a,b=line.split(' L ');m=re.match(r'(\d+) (\(.*?\)) (\d+) (\d+)',a)
    E,k,z=ast.literal_eval(m[2]),int(m[3]),int(m[4]);LL=ast.literal_eval(b[:b.index(' [')])
    if len(LL)==1:allowed[k|(z<<6)].add(E)
 # no moving-zero relation allowed
 assert 0 not in allowed
 poss=set(allowed);plane_set=set()
 for h,g in combinations(sorted(poss),2):
    if h^g not in poss:continue
    plane_set.add(tuple(sorted(span((h,g)))))
 planes=[(a[1],a[2])for a in sorted(plane_set)]
 print('moving planes',len(planes),flush=True)
 H=Counter();wit={};exact=[]
 for ix,B in enumerate(planes):
    h,g=B
    M1=(h&7)|((g&7)<<3);M2=((h>>3)&7)|(((g>>3)&7)<<3)
    D=basis((M1,M2));C=[]
    for e in (1,2,4,8,16,32):
       if rem(e,basis((*D,*C))):C.append(e)
    assert len(D)+len(C)==6
    for S0 in subs(tuple(1<<j for j in range(len(C)))):
      S=basis(coeff(S0,tuple(C)));r=len(S)
      # only normal forms that can have n0 at least r; keep r<=3 for first complete target,
      # broader r values can be tested too.
      # relation combinations have constant coefficient vector span determined by columns.
      E1=basis(s&7 for s in S);E2=basis(s>>3 for s in S);E3=basis((s&7)^(s>>3)for s in S)
      # core.basis not canonical row-reduced but hyper test uses same deterministic coordinate atlas
      # compare subspaces by actual span rather than echelon representation.
      if any(not any(span(E)==span(F)for F in allowed[u])for E,u in [(E1,h),(E2,g),(E3,h^g)]):H[r,'hyper']+=1;continue
      # L pair on all nonzero constant blocks, W exactly annihilator because omitted rows independent.
      d=7+3*r;L1=(h&63)|((h>>6)<<(d-1));L2=(g&63)|((g>>6)<<(d-1))
      for j,s in enumerate(S):L1|=(s&7)<<(6+3*j);L2|=(s>>3)<<(6+3*j)
      FG=((2,1),(2,4))+((1,0),)*r
      out=outputcheck(FG,(L1,L2))
      if out[-1]:
        H[r,'output',out[-1]]+=1;print('PRICE',B,S,(L1,L2),out[-1],flush=True);continue
      L,hh=close(FG,(L1,L2))
      if len(L)>2:H[r,'span']+=1;continue
      H[r,'pass']+=1;wit.setdefault(r,(B,S,L,out,hh));exact.append((B,S,L,out,hh))
    if ix%50==0:print('at',ix,'hist',sorted(H.items()),flush=True)
 print('TOTAL',sorted(H.items()),'witness',wit)
 for b in exact:print('KEEP',b)
if __name__=='__main__':main()
