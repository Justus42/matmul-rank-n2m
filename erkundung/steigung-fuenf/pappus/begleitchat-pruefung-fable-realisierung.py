"""Begleitchat check of the faithful two-parameter realization in claude/fable-kernsatz.md section 5.3: 27 net incidences vanish identically, the 54 other values factor only into b, b-1, t, t+1. Needs sympy."""
import sympy as sp, itertools
b,t=sp.symbols('b t')
P={'A1':(1,0,0),'A2':(0,0,1),'A3':(b,b+t*(b-1),t),'B1':(0,1,0),'B2':(b,1,-1),'B3':(1,1,t),
   'C1':(1,1,0),'C2':(0,1,-1),'C3':(b,1,t)}
L={'11':((0,0,1),'A1 B1 C1'),'12':((0,1,1),'A1 B2 C2'),'13':((0,t,-1),'A1 B3 C3'),
   '21':((1,-1,0),'A2 B3 C1'),'22':((1,0,0),'A2 B1 C2'),'23':((1,-b,0),'A2 B2 C3'),
   '31':((1,-1,b-1),'A3 B2 C1'),'32':((-1-t,1,1),'A3 B3 C2'),'33':((t,0,-b),'A3 B1 C3')}
bad=[];factors=set()
for k,(n,pts) in L.items():
    on=pts.split()
    for x,v in P.items():
        val=sp.expand(sum(a*c for a,c in zip(n,v)))
        if x in on:
            if val!=0: bad.append((k,x,val))
        else:
            if val==0: bad.append((k,x,'zero'))
            for f,_ in sp.factor_list(val)[1]: factors.add(f)
# net structure: j = k - i + 1 mod 3
for i in range(1,4):
  for k in range(1,4):
    j=(k-i+1-1)%3+1
    assert set(L[f'{i}{k}'][1].split())=={f'A{i}',f'B{j}',f'C{k}'},(i,k)
print('bad',bad); print('factors',sorted(map(str,factors)))
for (bb,tt,p) in [(2,1,3),(2,2,5),(2,2,7)]:
    ok=all((sp.expand(sum(a*c for a,c in zip(n,v))).subs({b:bb,t:tt})%p!=0) for k,(n,pts) in L.items() for x,v in P.items() if x not in pts.split())
    print('b,t,p',bb,tt,p,ok)
