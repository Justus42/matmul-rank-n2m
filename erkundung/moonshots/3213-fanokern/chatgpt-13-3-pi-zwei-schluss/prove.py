#!/usr/bin/env python3
from count import modes,rk
from gap1 import b,t,reps
from itertools import permutations, combinations, product
from collections import Counter
import json

def bits(m):return tuple(p for p in range(1,8) if m>>(p-1)&1)
def take(m,k):return combinations(bits(m),k)
def cross_rank(Y):
    Q=[[t(p,c,2) for p in M] for c,M in enumerate(Y,1)]
    assert all(Q)
    return len(b([v^R[0] for R in Q for v in R[1:]]+[Q[0][0]^Q[1][0]^Q[2][0]]))

def validate_gap(G,ns):
    H=Counter()
    for a0 in ns:
      for a in set(permutations(a0)):
       for M in G:
        for V in product(*(take(m,k) for k,m in zip(a,M))):
          H[a0,cross_rank(V)]+=1
    return H

def geometry():
    g2=set()
    for line in open('types'):
       if ' ' not in line:g2.update(permutations(tuple(map(int,line.split(',')))))
    assert len(g2)>0 and max(sum(m.bit_count() for m in Z) for Z in g2)==10
    ranks = validate_gap(g2,[(1,4,4),(2,3,4),(3,3,3)])
    # In the (5,7,11) case at least two Y, with identical left point.
    Y=Counter()
    for a0 in [(1,4,4),(2,3,4),(3,3,3)]:
      for a in set(permutations(a0)):
       for M in g2:
        for V in product(*(take(m,k) for k,m in zip(a,M))):
         if not any(sum(p in Z for Z in V)==2 for p in range(1,8)):continue
         Y[a0,cross_rank(V)]+=1
    assert ranks and Y and max(r for (_,r) in Y)<6
    print('Luecke zwei, Rang mit Y',sorted(Y.items()))
    g1=set()
    for S in combinations(range(1,8),3):
        q=reps(S); large=[x for x,v in q.items() if v.bit_count()==3]
        for x,y in combinations(large,2):
            assert q[x^y].bit_count()==2
            g1.update(permutations((q[x],q[y],q[x^y])))
    ranks1=validate_gap(g1,[(2,3,3),(3,3,3)])
    assert ranks1 and max(r for _,r in ranks1)==4
    assert not any(a==(3,3,3) for a,r in ranks1)
    print('Luecke eins, Rang',sorted(ranks1.items()))

def canon(t0,s0,a0,ys):
    t1,s1,a1=t0,s0,a0
    def m(x):return (x&4)|((x&1)<<1)|((x&2)>>1)
    U=set()
    for q in permutations(range(3)):
      def f(s):return sum(((s>>i)&1)<<q[i] for i in range(3))
      u=tuple(map(f,t1))
      aa=[0]*3
      for i,z in enumerate(a1):aa[q[i]]=z
      if all(z in (0,3,7) for z in u):U.add((u,tuple(map(f,s1)),tuple(aa),ys))
    if not U: return t0,s0,a0,ys
    return min(U)

A=(6,8,9); B=(7,7,9); C=(7,8,8); D=(5,8,10)
def check():
 for n,signatures in [(10,[(A,(6,8,8))]),(9,[]),(8,[])]:
    Q={tuple(sorted(zip(beta,W))) for k,j,r,e,b0,V in map(json.loads,open('input.jsonl')) if 18-k==n for w,R in V for beta,W in R}
    K={}
    for Z in sorted(Q):
      beta,W=map(tuple,zip(*Z))
      M=set(canon(*entry) for entry in modes(beta,W,n,3))
      assert M
      K[beta,W]=M
      print('Moden',n,beta,W,len(M))
      for x in sorted(M): print(' ',x)
    if n==10:
      assert set(K)=={(A,(6,8,8))}
      # Other displayed numerical modes already handled in pi-zwei-rest.md §4.
      assert ((3,0,0),(3,5,6),(2,3,5),(1,0,1)) in K[A,(6,8,8)]
    if n==9:
      assert set(K)=={((5,7,11),(5,7,9)),((5,7,11),(5,7,10)),(D,(5,7,9)),(D,(5,8,9)),((5,9,9),(5,8,8)),((6,6,11),(6,6,9)),(A,(6,8,8)),(B,(7,7,8)),(C,(7,7,8)),(C,C)}
      for bw in [((5,7,11),(5,7,10)),(D,(5,7,9)),(D,(5,8,9))]:
        assert all(a==(3,3,3) and t==(7,0,0) and s==(7,0,7) for t,s,a,y in K[bw])
      assert all(t==(7,0,0) and s==(7,0,7) and y==(0,2,0) and tuple(sorted(a)) in [(1,4,4),(2,3,4),(3,3,3)] for t,s,a,y in K[(5,7,11),(5,7,9)])
      assert all(a==(3,3,3) and t==(7,0,0) and y==(0,1,1) and s[1] in (3,5,6) and s[2] in (3,5,6) and s[1]!=s[2] for t,s,a,y in K[(5,9,9),(5,8,8)])
      assert all(t in [(3,5,0),(3,6,0),(5,3,0),(5,6,0),(6,3,0),(6,5,0)] and y==(1,1,0) and sorted(a)==[1,4,4] and s[:2]==t[:2] and s[2] in (t[0]^t[1],7) for t,s,a,y in K[(6,6,11),(6,6,9)])
      assert all(t==(0,0,0) and s==(0,7,7) and y==(2,0,0) for t,s,a,y in K[C,C])
    if n==8:
      assert all(t==(7,0,0) and s==(7,0,7) and sorted(a)==[2,3,3] for t,s,a,y in K[D,(5,8,9)])
      assert all(t==(3,0,0) and a==(2,2,4) and y==(1,0,0) for t,s,a,y in K[A,A])

    if n in (8,9):
      for t,s,a,y in K[A,(6,8,8)]:
       assert t==(3,0,0) and s in ((3,5,6),(3,7,5)) and y in ((1,0,1),(2,0,1))
       if s==(3,7,5):
        assert min(a[:2])>=2 or (y[0]==2 and a[2]>=5)
       elif y[0]==2:
        assert a[2]>=5
       elif max(a[1:])<5 and a[1]<3:
        assert n==8 and a==(2,2,4)
      for t,s,a,y in K[B,(7,7,8)]:
       c=t.index(3);o=1-c
       assert s[c]==7 and s[o]==3 and s[2] in (5,6) and y[o]==2 and y[2]==1
       assert a[2]>=5 or a==(2,2,4)
      for t,s,a,y in K[C,(7,7,8)]:
       if t==(0,3,0):
        assert s[0] in (0,3) and s[1]==7 and min(a[:2])==max(a[:2])==2 and (s[0]!=0 or s[2]==7) and y==(2,0,0)
       else:assert n==8 and t==(3,0,0) and s==(7,0,7) and a==(2,2,4) and y==(0,3,0)
    if n==8:
      assert all(t in ((0,3,0),(3,0,0)) and a==(2,2,4) and s[t.index(3)]==7 and s[1-t.index(3)]==0 and s[2]==7 for t,s,a,y in K[B,B])

def rows():
 Cnt=Counter(); out=[]
 for row in map(json.loads,open('input.jsonl')):
  k,j,r,e,b0,V=row
  Cnt[k]+=1
  if k==10 and r in ([6,8,9],[7,8,8]):
   ex=[(w,[(B,W) for B,W in F if B==W]) for w,F in V]
   ex=[z for z in ex if z[1]]
   assert ex
   # Last two direct configurations are handled by test689-direct-local.py
   # (with the lemma of the report) and both edge788 passes.
   assert (k,j,e,b0)==(10,13,[0,0,0],0)
 assert Cnt=={8:22,9:14,10:5}
 print('Numerische Eingabezeilen',sum(Cnt.values()))
 print('Verbleibend nach allen Beweisen und Teilpruefern',len(out))
 with open('rest.jsonl','w') as f:
  for row in out:print(json.dumps(row,separators=(',',':')),file=f)

if __name__=='__main__':geometry();check();rows()
