#!/usr/bin/env python3
"""Check of chatgpt-13-3-pi-zwei.md §4 (arithmetic part): for kappa0 <= 10
the budget inequalities (taken over from chatgpt-straffe-kette-13-3.md §2.2)
  r_c >= ceil(k/2), sum r <= min(23, 3j-k, f_j), D = sum(r_c+e_c) >= sum r,
  b >= k-D+j, 7b <= 3k-D, 6b <= 2k-j
leave no b >= 2.  For b = 1 list (k, j, sum r) with r_c+e_c <= k-3 and
Lemma P (e_c > 0 => 2 r_c - k >= 6) and report whether any e_c > 0 survives."""
def f(j): return {11:20,12:22}.get(j, 2*j-1 if j>0 else 0)
bad=[]; b1=set(); epos=[]
for k in range(0,11):
  lo=-(-k//2)
  for j in range(0,14):
    for b in range(0,4):
      for r in [(x,y,z) for x in range(lo,k+1) for y in range(x,k+1) for z in range(y,k+1)]:
        if sum(r)>min(23,3*j-k,f(j)): continue
        for e in [(a,c,d) for a in range(0,k+1) for c in range(0,k+1) for d in range(0,k+1)]:
          if any(rc+ec>k for rc,ec in zip(r,e)): continue
          D=sum(r)+sum(e)
          if b<k-D+j or 7*b>3*k-D or 6*b>2*k-j: continue
          if b>=2: bad.append((k,j,r,e,b))
          if b==1:
            if any(rc+ec>k-3 for rc,ec in zip(r,e)): continue
            if any(ec>0 and 2*rc-k<6 for rc,ec in zip(r,e)): continue
            b1.add((k,j,sum(r)))
            if any(e): epos.append((k,j,r,e))
print('b>=2 Zeilen:',len(bad))
print('b=1 (k,j,Summe r):',sorted(b1))
print('b=1 mit e>0:',epos[:5],len(epos))
