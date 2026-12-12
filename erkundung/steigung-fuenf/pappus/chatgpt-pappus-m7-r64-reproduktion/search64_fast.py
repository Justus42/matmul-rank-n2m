import itertools as it, collections as co, numpy as np, json, pathlib, hashlib, time, sys
OUT=pathlib.Path(__file__).parent
class Field:
 def __init__(self,q):
  self.q=q; self.binary=q in (4,8)
  self.add=np.array([[a^b if self.binary else (a+b)%q for b in range(q)] for a in range(q)],dtype=np.uint8)
  def mul(a,b):
   if not self.binary:return a*b%q
   c=0; poly={4:7,8:11}[q]
   while b:
    if b&1:c^=a
    b>>=1;a<<=1
    if a&q:a^=poly
   return c
  self.mul=np.array([[mul(a,b) for b in range(q)] for a in range(q)],dtype=np.uint8)
  self.neg=np.array([next(b for b in range(q) if self.add[a,b]==0) for a in range(q)])
  self.inv=np.array([0]+[next(b for b in range(1,q) if self.mul[a,b]==1) for a in range(1,q)])
 def sum(self,a,axis=0):return np.bitwise_xor.reduce(a,axis=axis) if self.binary else np.sum(a,axis=axis)%self.q
 def mat(self,a,b):return self.sum(self.mul[a[:,:,None],b[None,:,:]],1).astype(np.uint8)
 def rref(self,a):
  a=np.array(a,dtype=np.uint8,copy=True); p=[]; r=0
  for j in range(a.shape[1]):
   hits=np.flatnonzero(a[r:,j]);
   if not len(hits):continue
   k=r+hits[0]; a[[r,k]]=a[[k,r]]; a[r]=self.mul[a[r],self.inv[a[r,j]]]
   fac=self.neg[a[:,j]].copy();fac[r]=0
   a=self.add[a,self.mul[fac[:,None],a[r][None,:]]];p.append(j);r+=1
   if r==len(a):break
  return a,p
 def rank(self,a):return len(self.rref(a)[1])
 def norm(self,v):
  v=np.asarray(v,dtype=np.uint8);return tuple(map(int,self.mul[v,self.inv[v[np.flatnonzero(v)[0]]]]))
 def quotient(self,N):
  R,p=self.rref(N); free=[i for i in range(N.shape[1]) if i not in p]; T=np.zeros((N.shape[1],len(free)),np.uint8);T[free]=np.eye(len(free),dtype=np.uint8)
  T[p]=self.neg[R[:len(p),free]];return T
 def kron(self,x,y):return self.mul[x[:,None],y[None,:]].ravel()
 def inverse(self,B):
  R,p=self.rref(np.concatenate([B,np.eye(len(B),dtype=np.uint8)],1));assert p==list(range(len(B)));return R[:,len(B):]

def geometry(F):
 q=F.q; P=sorted({F.norm(v) for v in it.product(range(q),repeat=3) if any(v)}); ix={v:i for i,v in enumerate(P)}; p=np.array(P,np.uint8)
 seeds=[]
 for t,v in it.product(range(2,q),repeat=2):
  A=[(1,0,0),(0,0,1),(v,F.add[F.add[t,v],F.neg[1]],1)]
  B=[(0,1,0),(1,t,1),(F.mul[t,v],F.mul[t,v],1)]
  C=[(1,1,0),(0,t,1),(v,F.mul[t,v],1)]
  abc=[[ix[F.norm(x)] for x in L] for L in (A,B,C)]
  S=tuple(sorted((abc[0][i],abc[1][j],abc[2][(i+j)%3]) for i,j in it.product(range(3),repeat=2) if (i,j)!=(2,2)))
  assert all(len(set(e))==3 and F.rank(p[list(e)])==2 for e in S)
  seeds.append((t,v,S))
 return p,ix,seeds

def local(F,edges,weights):
 ell=len(edges); W=np.array(weights,np.uint8); N=[];D=0; memberships={}
 for i in range(3):
  for x in sorted({e[i] for e in edges}):
   ids=[j for j,e in enumerate(edges) if e[i]==x]; memberships[i,x]=ids
   red,p=F.rref(W[:,ids]);D+=len(p)
   for rr in red[:len(p)]:
    a=np.zeros(2*ell,np.uint8)
    for j,c in zip(ids,rr):
     if i==0:a[2*j+1]=c
     elif i==1:a[2*j]=F.neg[c]
     else:a[2*j]=c;a[2*j+1]=F.neg[c]
    N.append(a)
 return np.array(N),D,memberships

def block(F,points,edges,W):
 N,D,mem=local(F,edges,W);T=F.quotient(N);ell=len(edges);m=T.shape[1];colors=[[],[],[]];Q=[];frames=[]
 for j,(a,b,c) in enumerate(edges):
  g=points[a];h=next(F.mul[points[b],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[points[b],s]])==tuple(points[c]));r,s=T[2*j:2*j+2]; z=F.add[g,h];d=F.add[r,F.neg[s]]
  frames.append((g,h,r,s));Q.append(F.kron(g,r))
  for i,(x,y) in enumerate(((g,s),(h,r),(z,d))):colors[i].append(F.kron(x,y))
 Q=np.array(Q);colors=list(map(np.array,colors));allw=np.concatenate(colors);U=np.concatenate([Q,allw]);rk=[F.rank(x) for x in colors];rw=F.rank(allw);ru=F.rank(U);eps=(3*ell-rw)-(2*ell-m);sig=3*m-ru
 Mconstraints=[];Dactual=0
 for (i,x),ids in mem.items():
  Y=np.array([T[2*j+1] if i==0 else F.neg[T[2*j]] if i==1 else F.add[T[2*j],F.neg[T[2*j+1]]] for j in ids]);Dactual+=len(ids)-F.rank(Y)
  for col in Y.T:
   a=np.zeros(ell,np.uint8);a[ids]=col;Mconstraints.append(a)
 eactual=ell-F.rank(np.array(Mconstraints));minrr=min(F.rank(T[2*j:2*j+2]) for j in range(ell))
 stats=(ell,m,D,Dactual,eactual,eps,sig,*rk,rw,ru,minrr)
 return stats,frames,T,Q,colors

def complete(F,stats,frames,Q,colors,filename):
 ell,m=stats[:2]; basis=list(Q); selected=[]
 for i in range(3):
  for j,w in enumerate(colors[i]):
   if F.rank(np.array(basis+[w]))>len(basis):basis.append(w);selected.append((i,j))
 assert len(basis)==3*m
 B=np.array(basis); R,p=F.rref(np.concatenate([B,np.eye(3*m,dtype=np.uint8)],axis=1));assert p==list(range(3*m)); Binv=R[:,3*m:]; dual=Binv.T
 coeff=[F.mat(c,Binv) for c in colors]; assert all(not np.any(c[:,:ell]) for c in coeff)
 products=[]
 def append(u,v,w):products.append({'u':np.array(u).astype(str).tolist(),'v':np.array(v).astype(str).tolist(),'w':np.array(w).reshape(3,m).astype(str).tolist()})
 for j,(g,h,r,s) in enumerate(frames):append(np.stack([g,h],axis=1),np.stack([r,s]),dual[j])
 for k,(i,j) in enumerate(selected,ell):
  g,h,r,s=frames[j]; x,y=((g,s),(h,r),(F.add[g,h],F.add[r,F.neg[s]]))[i]; zeroX=np.zeros(3,np.uint8);zeroY=np.zeros(m,np.uint8)
  correction=F.sum(F.mul[coeff[i][:,k,None],dual[:ell]],0).astype(np.uint8)
  if i==0:
   append(np.stack([x,F.neg[x]],1),np.stack([zeroY,y]),F.neg[F.add[dual[k],correction]])
   append(np.stack([x,zeroX],1),np.stack([y,y]),dual[k])
  elif i==1:
   append(np.stack([zeroX,x],1),np.stack([y,y]),F.add[dual[k],F.neg[correction]])
   append(np.stack([x,F.neg[x]],1),np.stack([y,zeroY]),dual[k])
  else:
   append(np.stack([zeroX,x],1),np.stack([zeroY,y]),F.add[dual[k],correction])
   append(np.stack([x,zeroX],1),np.stack([y,zeroY]),dual[k])
 ring={4:'GF(4), polynomial x^2+x+1, 2=x, 3=x+1',8:'GF(8), polynomial x^3+x+1, binary polynomial encoding'}.get(F.q,f'GF({F.q})')
 data={'format_version':1,'id':filename.stem,'n':3,'k':2,'m':m,'rank':len(products),'ring':ring,'origin':{'source':'search64.py','method':'overlapping Pappus supports','created':'2026-12-12','created_by':'ChatGPT'},'products':products}
 assert len(products)==6*m-ell
 filename.write_text(json.dumps(data,indent=2)+'\n');verify(F,filename)

def verify(F,filename):
 d=json.loads(filename.read_text());m=d['m'];u=np.array([p['u'] for p in d['products']],np.uint8).reshape(-1,6);v=np.array([p['v'] for p in d['products']],np.uint8).reshape(-1,2*m);w=np.array([p['w'] for p in d['products']],np.uint8).reshape(-1,3*m);err=pairs=0
 for a in range(6):
  for b in range(2*m):
   got=F.sum(F.mul[F.mul[u[:,a],v[:,b]][:,None],w],0); want=np.zeros(3*m,np.uint8)
   if a%2==b//m:want[(a//2)*m+b%m]=1
   ne=np.count_nonzero(got!=want);err+=ne;pairs+=bool(ne)
 print('JSON',filename.name,'sha256',hashlib.sha256(filename.read_bytes()).hexdigest(),'pairs',12*m,'failed_pairs',pairs,'Brent',36*m*m,'errors',err,flush=True);assert err==0

# Normalize an ordered pair of distinct colored triples in a projective frame.
# If B is the resulting basis, the first triple is (e1,e2,e1+e2).
# The first point of the second triple outside that line fixes e3, and
# a mixed point fixes its scale relative to e1,e2. Equal keys iff projectively equivalent.
def pairframe(F,P,e,f):
 g=P[e[0]];h=next(F.mul[P[e[1]],s] for s in range(1,F.q) if F.norm(F.add[g,F.mul[P[e[1]],s]])==tuple(P[e[2]]))
 for x in f:
  B=np.stack([g,h,P[x]],1)
  if F.rank(B)==3:break
 else:raise ValueError('same line')
 inv=F.inverse(B); coords=F.mat(P[list(f)],inv.T)
 for a in coords:
  if a[2] and (a[0] or a[1]):
   scale=F.mul[a[2],F.inv[a[0] or a[1]]];break
 else:raise ValueError('no mixed point')
 B[:,2]=F.mul[B[:,2],scale]; inv[2]=F.mul[inv[2],F.inv[scale]]
 key=tuple(F.norm(a) for a in F.mat(P[list(f)],inv.T))
 return key,B,inv

def fastD(F,edges,weights):
 # Local columns are projective directions of 2-vector weights.
 dirs=list(zip(*weights))
 return sum(min(2,len(ss)) for i in range(3) for ss in groups(edges,dirs,i).values())
def groups(edges,dirs,i):
 d=co.defaultdict(set)
 for e,w in zip(edges,dirs):d[e[i]].add(w)
 return d

def cases(F,a,b):
 common=sorted(a&b);ov=len(common)
 # 2: identify both. 3: identify two and leave one geometrically coincident pair distinct.
 for shared in it.combinations(common,2):
  edges=sorted(a|b)+[x for x in common if x not in shared]
  # last copies belong exclusively to second seed
  w1=[int(x in a) for x in edges[:len(a|b)]]+[0]*(ov-2)
  w2=[int(x in b and (x not in a or x in shared)) for x in edges[:len(a|b)]]+[1]*(ov-2)
  for ratio in (1,2):
   w2a=w2.copy();w2a[edges.index(shared[1])]=ratio
   yield tuple(edges),(tuple(w1),tuple(w2a)),shared,ratio

def search(q):
 F=Field(q); P,ix,seeds=geometry(F);n=len(P); t0=time.monotonic();print('FIELD',q,'points',n,'seeds',len(seeds),flush=True)
 # Precompute all pair frames of all second seeds and color permutations.
 # Deduplicate EXACT normalized full 8-term sets in each key, so no PGL loop.
 index=co.defaultdict(set); cache={}
 def pf(e,f):
  if (e,f) not in cache:cache[e,f]=pairframe(F,P,e,f)
  return cache[e,f]
 def transform(S,B):
  z=F.mat(P[np.array(S).ravel()],B.T)
  nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
  return tuple(sorted(tuple(ix[tuple(v)] for v in z[j:j+3]) for j in range(0,24,3)))
 for t,v,S in seeds:
  for cp in it.permutations(range(3)):
   s=tuple(tuple(e[i] for i in cp) for e in S)
   for e,f in it.permutations(s,2):
    key,B,inv=pf(e,f); index[key].add(transform(s,inv))
 print('INDEX keys',len(index),'normalized sets',sum(map(len,index.values())),'pairframes',len(cache),'seconds',round(time.monotonic()-t0,3),flush=True)
 total=co.Counter()
 for t,v,S in seeds:
  if len(sys.argv)>2 and sys.argv[2].startswith("t=") and t!=int(sys.argv[2][2:]):continue
  a=set(S); images=set()
  for e,f in it.permutations(S,2):
   key,B,inv=pf(e,f)
   z=F.mat(P,B.T);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
   perm=[ix[tuple(v)] for v in z]
   for s in index[key]:images.add(tuple(sorted(tuple(perm[x] for x in e2) for e2 in s)))
  hist=co.Counter(); ds=co.Counter(); stats_hist=co.Counter();tested=set()
  for b in sorted(images):
   b=set(b);ov=len(a&b);hist[ov]+=1;assert ov>=2
   if ov not in (2,3):continue
   for edges,W,shared,ratio in cases(F,a,b):
    tag=(edges,W)
    if tag in tested:continue
    tested.add(tag);D=fastD(F,edges,W);ds[ov,D]+=1 if ratio==1 else q-2
    if D!=17:continue
    for rr in ([1] if ratio==1 else range(2,q)):
     w2=list(W[1]);w2[edges.index(shared[1])]=rr;WW=(W[0],tuple(w2))
     stats,frames,T,Q,colors=block(F,P,edges,WW);assert stats[2]==D;stats_hist[ov,stats]+=1
     if stats[:7]==(14,13,17,17,2,2,0) and sum(stats[7:10])==stats[10]==25 and stats[11]==39 and stats[12]==2:
      print('HIT',q,t,v,'edges',edges,'points',P.tolist(),'weights',WW,'stats',stats,flush=True)
      complete(F,stats,frames,Q,colors,OUT/f'3x2x13-r64-gf{q}.json');return True
  print('SEED',t,v,'overlap',sorted(hist.items()),'D',sorted(ds.items()),'ranks',sorted(stats_hist.items()),'seconds',round(time.monotonic()-t0,3),flush=True)
  total.update({('overlap',k):v for k,v in hist.items()});total.update({('D',k):v for k,v in ds.items()});total.update({('rank',k):v for k,v in stats_hist.items()})
 print('TOTAL',q,sorted(total.items()),'seconds',round(time.monotonic()-t0,3),flush=True);return False
if __name__=='__main__':
 for q in map(int,[x for x in sys.argv[1:] if not x.startswith('t=')] or ['4','5','7','8']):search(q)
