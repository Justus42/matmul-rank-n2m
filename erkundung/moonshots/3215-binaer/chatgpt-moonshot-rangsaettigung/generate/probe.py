import json,collections,itertools

def mask(a):return sum(int(x)<<i for i,x in enumerate(sum(a,[])))
def rk(A):
 d={}
 for x in A:
  while x:
   i=x.bit_length()-1
   if i in d:x^=d[i]
   else:d[i]=x;break
 return len(d)
def sparse(v,m,k):
 rows=[(v>>(i*m))&((1<<m)-1) for i in range(k)]
 s=set(rows)-{0}
 if len(s)!=1:return None
 return next(iter(s)),sum(bool(x)<<i for i,x in enumerate(rows))
def bitspan(A):
 S=[0]
 for x in A:S += [x^y for y in S]
 return S

def cards(T,m=16):
 G=collections.defaultdict(list)
 for a,b,c in T:G[a].append((b,c))
 L=collections.defaultdict(dict);D=collections.defaultdict(dict)
 for a,B in G.items():
  vs,ws=zip(*B);assert rk(vs)==rk(ws)==len(B)
  for X,V,k in [(L,vs,2),(D,ws,3)]:
   for i,x in enumerate(bitspan(V)):
    if i and (v:=sparse(x,m,k)):
     l,b=v;X[l].setdefault(a,{0:0})[b]=i
 return G,L,D

def loss(L,D):
 v=sum(len(B).bit_length()-1 for B in L.values())+sum(len(B).bit_length()-1 for B in D.values())
 p=0
 for a in L.keys()&D.keys():
  B=L[a];C=D[a];p+=rk([sum(((x&y).bit_count()%2)<<j for j,y in enumerate(C.values())) for x in B.values()])
 return v,p
if __name__=='__main__':
 for f in ['s0','s2','s3','s4','s5']:
  T=[tuple(mask(a[k]) for k in ('u','v','w')) for a in json.load(open(f+'.json'))];G,L,D=cards(T)
  lm={l:sum(len(B).bit_length()-1 for B in V.values()) for l,V in L.items()};dm={d:sum(len(B).bit_length()-1 for B in V.values()) for d,V in D.items()}
  C=collections.Counter();best=[]
  for l,d in itertools.product(L,D):
   if (l&d).bit_count()%2:
    v,r=loss(L[l],D[d]);C[v,r]+=1
    if v>=5:best.append((l,d,v,r))
  print(f,'dirs',len(L),len(D),'maxdim',max(lm.values()),max(dm.values()),'hist L',collections.Counter(lm.values()),'D',collections.Counter(dm.values()),'compat',sorted(C.items()),'potential>=5',len(best),best[:10])
