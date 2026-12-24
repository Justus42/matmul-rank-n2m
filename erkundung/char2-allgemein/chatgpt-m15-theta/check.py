import json,sys,itertools
from collections import Counter
from pathlib import Path
src=json.loads(Path(__file__).with_name('source-architecture.json').read_text())
def local(d):
 out=[]
 for kh in (14,15):
  L=27 if kh==14 else 29
  rho=15-kh
  for u,do,q in itertools.product(range(2*d+1),range(d+1),range(d+1)):
   D=do+q
   if not rho<=u<=D or (rho and rho>=D) or D+u==0:continue
   out.append((kh,L,u,do,q,D-u))
 return out
# Verify local arithmetic against pinned architecture, independently of its loop.
rows=[]
for d,name in [(1,'15.9'),(2,'15.10')]:
 original=next(r for r in src['15'] if r['id']==name)['local']
 original=[tuple(r) for r in original if sum(r[2:5])>0]
 data=local(d)
 assert sorted(original)==sorted(data)
 for kh,L,u,do,q,l0 in data:
  D=do+q
  # The mathematical pure-one theorem, not an unexplained rank threshold.
  drop=(D==1 and u==1)
  if '--mutate-pure' in sys.argv:drop=(D==1 and u==0)
  # C dimensional and complement price; cubic kernel extra (0 or 1)
  hp3=(45+d,) if kh==15 else tuple(range(42+d,45)) if d==2 else (43,44)
  assert hp3 in ((46,),(47,),(44,),(43,44))
  e=2-d
  j=lambda b: 0 if b==0 else {1:0,2:1,3:3,4:4}[b]+e
  B0=j(u);B1=j(D);K1=B0+B1;c=max(0,5-K1)
  hmax=min(5+K1,5+B0) if not l0 else 5+K1
  codes=[]
  if kh==14:codes.append('R3')
  else:codes.append('Q3')
  if d==2 and kh==14 and D==2:codes.append('Lstar')
  if d==2 and D==1 and u==0:codes.append('constant')
  if D==1 and u==0:codes.append('Q-pencil-if-constant')
  if d==1 and D==1 and u==0 and q==0:codes.append('sat28')
  if l0==0:codes.append('pure')
  result='excluded' if drop else 'open'
  # max number (lower bound) of independent pair or triple block directions
  b=29-d-q;eps=2*d-u-do+q
  assert b>=0 and eps>=0 and 2*b+eps==58-u-D
  rows.append(dict(profile=name,kh=kh,L=L,u=u,do=do,q=q,l0=l0,D=D,hp3=hp3,
                   cmin=c,hmax=hmax,K0max=B0,K1max=K1,b=b,eps=eps,
                   codes=codes,result=result))
 print(name,'tuples',len(data),'excluded',sum(r['result']=='excluded' and r['profile']==name for r in rows))
assert len(rows)==51
print('remaining',sum(r['result']=='open' for r in rows))
for r in rows:
 print(r['profile'],r['kh'],(r['u'],r['do'],r['q']),r['result'],r['codes'],
       'HP3',r['hp3'],'K0/K1',r['K0max'],r['K1max'],'c/h',r['cmin'],r['hmax'],'pure block directions',r['b'])
if '--json' in sys.argv:
 Path('rows.json').write_text(json.dumps(rows,indent=2)+'\n')
# Shadow bounds: connected subsets of at most 4 distinct monomials with overlap
# have a gcd-normalized total degree <= 3*(b-1) <= 9.
sh=[None,99,99,99,99]
for deg in range(10):
 mon=[(i,j,deg-i-j) for i in range(deg+1) for j in range(deg-i+1)]
 nxt=sorted({tuple(x+(i==a) for i,x in enumerate(m)) for m in mon for a in range(3)})
 idx={m:i for i,m in enumerate(nxt)}
 masks=[sum(1<<idx[tuple(x+(i==a) for i,x in enumerate(m))] for a in range(3)) for m in mon]
 for b in range(1,5):
  for C in itertools.combinations(masks,b):
   U=0
   for x in C:U|=x
   sh[b]=min(sh[b],U.bit_count())
print('shadow minima degrees 0..9',sh[1:])
assert sh[1:]==[3,5,6,8]
# Different vector-components and disconnected pieces have disjoint shadows:
for b in range(2,5):
 for i in range(1,b):assert sh[i]+sh[b-i]>=sh[b]
