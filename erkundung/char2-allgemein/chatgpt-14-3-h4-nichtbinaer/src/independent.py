import sys,json,itertools,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from globaltest import *
# independent rank via explicit span (only small spaces)
def span(xs):
 S={0}
 for x in xs:S|={v^x for v in S}
 return S

def gf_check():
 # The scalar kernel on seven Fano points, independently enumerate 128 assignments.
 C={m for m in range(128)if XOR(p for p in range(1,8)if m>>(p-1)&1)==0}
 A={sum((par(p&f)^b)<<(p-1)for p in range(1,8))for f in range(8)for b in (0,1)}
 assert C==A and len(C)==16
 print('scalar relation kernel',len(C),'exactly affine')
 # every nonzero hyperplane has full normal span: independent nullspace check via rank of wedge of coordinate basis.
 # enumerate ζ separately: nonzero Hom(F2^5,A) has wedge map of rank at least2.
 hist=collections.Counter()
 for z in range(1,1<<15):
  vals0=[]
  for p in (1,2,4):
   for j in range(5):vals0.append(wedge(p,(z>>(3*j))&7))
  hist[len(span(vals0))]+=1
 assert min(hist)>=4 and sum(hist.values())==32767
 print('normal annihilator ranks',dict(sorted(hist.items())))
 # independently reproduce fixed plane dimension condition for scalars: 6 possible overlaps, no full equality except ratio1.
 a=(1,2,3);P=[]
 for b0,b1 in itertools.permutations(range(1,8),2):
  b=(b0,b1,b0^b1);S=set(a)&set(b)
  if len(S)==1:P.append((b.index(next(iter(S))),a.index(next(iter(S)))))
 assert set(itertools.permutations(range(3),2))<=set(P)
 print('triple overlap ordered types',sorted(set(P)))

def find_counter():
 # actual incoming row surviving at least six active terms but not seven
 for i,a in masks():
  x=list(selection(a,6))
  if x and not list(selection(a,7)):
   return i,a,x[0]
 raise AssertionError('no counterprobe')

def joint_counter():
 # find an actual rank-valid local relation graph that fails only after the common lowtw join.
 ms=dict(masks())
 for line in open(BASE/'work'/'defect-selections.jsonl'):
  i,rs=json.loads(line);a=ms[i]
  if a[0]==a[1] or max(a[8:10])>1:continue
  for h,name,k,s0,W0 in rs:
   if h!=5 or k!=0:continue
   s=tuple(s0);W=tuple(tuple(v)for v in W0)
   ls=tuple(relation_patterns(a,s,c)for c in range(3));Gs=[localgraphs(ls[c],coeff(a,(1,2,3),(0,0,0),c),5,a[3][c]-a[4][c],a[3][c],0,rbar_table(a[0],a[1],a[5][c]),2,c==2)for c in range(3)]
   for G in itertools.product(*Gs):
    if not pure_overlap(G,5,0):continue
    rr=basis(x&32767 for _,_,R,_ in G for x in R)
    lt=kernelimg((part(x,5,2,False),part(x,5,2,True))for x in rr)
    if len(lt)>5:continue
    bad=[b for b in W if all(not reducev(x,lt)for x in b)]
    if not bad:continue
    # independent reconstruct low twist by explicit span of all observed right images
    S=span(x&32767 for _,_,R,_ in G for x in R)
    L={part(x,5,2,True)for x in S if not part(x,5,2,False)}
    assert L==span(lt) and span(bad[0])<=L
    # individual W!=0 is satisfied, but impossible to extend lowtw to a hyperplane complementary to W.
    assert all(len(span(b))>=2 for b in W)
    print('joint fixture row',i,'keys',s,'lower twist',sorted(L),'first bad W',sorted(span(bad[0])))
    # all nonzero linear forms on the six twist coords vanishing on L cannot detect W
    H=[f for f in range(1,64)if all(not par(f&v)for v in L)]
    assert H and not any(any(par(f&v)for v in bad[0])for f in H)
    print('joint annihilators',len(H),'none extends with W; separate rank passes')
    return
 raise AssertionError('no joint witness')

def main():
 i,a,s=find_counter()
 # deliberately weakened active count should trigger failure, not a successful ordinary run.
 if '--false' in sys.argv:
  assert not list(selection(a,6)), 'false threshold recognised'
  return
 print('active threshold fixture row',i,'six-key set',s,'min7 rejects')
 g=lambda n,d:sum((d+(1<<j)-1)//(1<<j) for j in range(n))
 assert g(2,7)==11 and g(2,9)==14
 print('Griesmer difference',g(2,7),g(2,9))
 gf_check();joint_counter()
if __name__=='__main__':main()
