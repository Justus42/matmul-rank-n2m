import cutbase as a, json,itertools,collections
m=18
x=json.load(open('catalog18.json'))['summanden']; y=json.load(open('pappus18.json'))['products']
S=[tuple(a.pack(z[k]) for k in 'uvw') for z in x]
T=[tuple(a.pack(z[k]) for k in 'uvw') for z in y]
assert len(S)==89 and sorted(S)==sorted(T)
a.verify(S,m)
def rows(x,n):return a.rows(x,n,m)
def ray(x,n):
 s=set(rows(x,n))-{0};return next(iter(s)) if len(s)==1 else 0
def proj(x,n,r):return sum(a.rem(y,r)<<(m*j) for j,y in enumerate(rows(x,n)))
G=collections.defaultdict(list)
for u,v,w in S:G[u].append((u,v,w))
L=set();D=set()
for g in G.values():
 for col,n,Z in ((1,2,L),(2,3,D)):
  Z.update(r for z in a.span(a.basis(t[col] for t in g)) if (r:=ray(z,n)))
la,da=min(set(range(1,1<<m))-L),min(set(range(1,1<<m))-D)
def choose(l,d):
 if l==la and d==da:return next((i,j) for i in range(1,1<<m) if i not in L for j in range(1,1<<m) if j not in D and (i&j).bit_count()%2)
 if l==la:return next((i,d) for i in range(1,1<<m) if i not in L and (i&d).bit_count()%2)
 if d==da:return next((l,j) for j in range(1,1<<m) if j not in D and (l&j).bit_count()%2)
 return (l,d) if (l&d).bit_count()%2 else None
hist=collections.Counter()
winner=None
for l,d in itertools.product(sorted(L|{la}),sorted(D|{da})):
 p=choose(l,d)
 if p is None:continue
 l,d=p
 U=[[(u,proj(v,2,l),proj(w,3,d)) for u,v,w in g] for g in G.values()]
 raw=sum(bool(v and w) for g in U for u,v,w in g)
 comp=sum(len(a.compress([(v,w) for u,v,w in g],36)) for g in U)
 aux=len(a.basis(sum(v<<(36*i) for i in a.bits(u)) for g in U for u,v,w in g if v and w))
 hist[raw,comp,aux]+=1
 if winner is None or (comp,aux,raw)<winner[0]:winner=((comp,aux,raw),l,d)
print('Brent Eingang',6*2*m*3*m,'gleichen Termmengen',len(L),len(D),'Reps',sum(hist.values()),'hist',sorted(hist.items()),'best',winner)
_,l,d=winner
p=(d&-d).bit_length()-1; inds=[j for j in range(m) if j!=p]; E=[(1<<j)^(d if l>>j&1 else 0) for j in inds]
def V(y):return sum(((y&e).bit_count()&1)<<j for j,e in enumerate(E))
def W(y):return sum(((a.rem(y,d)>>i)&1)<<j for j,i in enumerate(inds))
out=[]
for u,g in G.items():
 H=[(sum(V(x)<<(17*i) for i,x in enumerate(rows(v,2))),sum(W(x)<<(17*i) for i,x in enumerate(rows(w,3)))) for _,v,w in g]
 out.extend((u,v,w) for v,w in a.compress(H,34))
a.verify(out,17)
print('Brent Schnitt',len(out),6*2*17*3*17)
json.dump(out,open('pilot-best17.json','w'))
