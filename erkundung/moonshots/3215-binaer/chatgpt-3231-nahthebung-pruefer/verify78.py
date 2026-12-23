from pilot import *
from private_neighbors import private_data
from graph_linear import linepriv
from graph_check import verify
P=json.load(open('private-68.json'))
# Validate rank-one spanning and all output targets, produce explicit 75-factor list
assert len(P)==len(basis(P))==75
PP,Q,R=private_data(P);st=verify(PP,Q,R);assert st==(78,32,15,0,0)
B={};terms=[]
for a,(K,pts) in R.items():
 i=(a&-a).bit_length()-1
 for z in K:
  p=comb(P,z);b=(p>>(i*30))&((1<<30)-1);assert p==prod(a,b,30)
  if insert(B,p,1<<len(terms)) is None:terms.append([a,b,0])
assert len(terms)==75
for i,p in enumerate(targets(15)):
 c=0
 while p:
  j=p.bit_length()-1;v,d=B[j];p^=v;c^=d
 for j in bititer(c):terms[j][2]^=1<<i
test(terms,15);json.dump(terms,open('private78-witness.json','w'))
orig,_,_=linepriv(load(2),1)
print("new private span",len(basis(P+orig)),"intersection",150-len(basis(P+orig)), "75-factor Brent test passed",st)
assert len(basis(P+orig))==76
