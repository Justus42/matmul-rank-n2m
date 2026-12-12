#!/usr/bin/env python3
import argparse, collections as co, itertools as it, json, pathlib, hashlib
ROOT=pathlib.Path(__file__).parent
COMMIT='a5496c5f109476f95cb09bcdb898197a7651236e'
class Field:
 def __init__(self,q):self.q=q
 def scale(self,a,k):return [x*k%self.q for x in a]
 def add(self,a,b):return [(x+y)%self.q for x,y in zip(a,b)]
 def sub(self,a,b):return [(x-y)%self.q for x,y in zip(a,b)]
 def rref(self,A,n):
  A=[list(a) for a in A];p=[]
  for j in range(n):
   i=len(p);k=next((k for k in range(i,len(A)) if A[k][j]%self.q),None)
   if k is None:continue
   A[i],A[k]=A[k],A[i];A[i]=self.scale(A[i],pow(A[i][j],-1,self.q))
   for k in range(len(A)):
    if k!=i and A[k][j]:A[k]=self.sub(A[k],self.scale(A[i],A[k][j]))
   p.append(j)
   if len(p)==len(A):break
  return A[:len(p)],p
 def basis(self,A,n):return self.rref(A,n)[0]
 def rank(self,A,n):return len(self.basis(A,n))
 def ker(self,A,n):
  R,p=self.rref(A,n);out=[]
  for j in range(n):
   if j in p:continue
   a=[0]*n;a[j]=1
   for i,k in enumerate(p):a[k]=-R[i][j]%self.q
   out.append(a)
  return out
 def inter(self,spaces,n):return self.ker([r for S in spaces for r in self.ker(S,n)],n)
 def norm(self,v):return tuple(self.scale(v,pow(next(x for x in v if x),-1,self.q)))
 def cross(self,g,h):return [(g[(i+1)%3]*h[(i+2)%3]-g[(i+2)%3]*h[(i+1)%3])%self.q for i in range(3)]
 def kron(self,g,h):return [x*y%self.q for x in g for y in h]
 def extend(self,A,B,n):
  A=list(A);out=[]
  for b in B:
   if self.rank(A+[b],n)>len(A):A.append(b);out.append(b)
  return out

def load_compact():
 data=[]
 for l in (ROOT/'cores.txt').read_text().splitlines():
  z=l.split()
  if len(z)==5:
   name,q,m,r,sha=z;data.append([name,int(q),int(m),int(r),sha,[]])
  else:
   u,v=z;data[-1][-1].append((len(data[-1][-1])+1,list(map(int,u)),list(map(int,v))))
 # Fingerprints calculated on the connector-side extracted rows, before transfer.
 def fnv(u,v):
  h=2166136261
  for c in ''.join(map(str,u))+' '+''.join(map(str,v)):h=((h^ord(c))*16777619)&0xffffffff
  return format(h,'x')
 expected=[l.split() for l in (ROOT/'source-fnv.txt').read_text().splitlines()]
 assert [[fnv(u,v) for _,u,v in rec[-1]] for rec in data]==expected
 return data

def load_json(folder,metadata):
 out=[]
 for name,q,m,r,sha,_ in metadata:
  raw=(folder/name).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha,(name,'blob hash')
  j=json.loads(raw);assert (j['m'],j['rank'])==(m,r);f=Field(q);frames=[]
  for i,p in enumerate(j['products'],1):
   u=[[int(x) for x in z] for z in p['u']];v=[[int(x) for x in z] for z in p['v']]
   if f.rank(u,2)==f.rank(v,m)==2:frames.append((i,sum(u,[]),sum(v,[])))
  out.append([name,q,m,r,sha,frames])
 return out

def pstr(c):return str(c[0]+1)+':'+''.join(map(str,c[1]))
def vs(A):return '['+', '.join(''.join(map(str,a)) for a in A)+']'
def ids(J):return ','.join(str(j+1) for j in J)

def check(rec):
 name,q,m,r,sha,core=rec;f=Field(q);ell=len(core);assert [i for i,*_ in core]==list(range(1,ell+1));assert 6*m-ell==r
 frames=[];groups=co.defaultdict(list);triples=co.defaultdict(list);eta=[];corners=[[],[],[]];Q=[];Y=[[],[],[]]
 for j,(_,u,v) in enumerate(core):
  assert len(u)==6 and len(v)==2*m;g,h=u[::2],u[1::2];a,b=v[:m],v[m:];assert f.rank([g,h],3)==f.rank([a,b],m)==2
  x=[g,h,f.add(g,h)];y=[b,f.scale(a,-1),f.sub(a,b)];frames.append((g,h,a,b));T=tuple((i,f.norm(z)) for i,z in enumerate(x));triples[T].append(j);eta.append(f.cross(g,h));Q.append(f.kron(g,a))
  for i,c in enumerate(T):groups[c].append(j);Y[i].append(y[i]);corners[i].append(f.kron(x[i],y[i]))
 # Raw Eckzeilen according to Fable §1; also compute actual tensor color ranks.
 cons=[];local={};D=0;C=0
 for c,J in sorted(groups.items()):
  yy=[Y[c[0]][j] for j in J];N=f.ker(list(zip(*yy)),len(J));k=len(N);D+=k;C+=len(J)-k;local[c]=(J,N)
  for row in zip(*yy):
   z=[0]*ell
   for j,x in zip(J,row):z[j]=x
   cons.append(z)
 A=f.ker(cons,ell);e=len(A);cols=list(map(list,zip(*A))) if e else [[] for _ in range(ell)];red=C-(ell-e)
 P=[f.rank(z,3*m) for z in corners];W=f.rank(sum(corners,[]),3*m);U=f.rank(Q+sum(corners,[]),3*m);R=f.rank([v for g,h,a,b in frames for v in (a,b)],m)
 print('\n',name,'ell,e,D,red,R,P,W,U',ell,e,D,red,R,P,W,U,'A',A)
 # Pair lemma, every nonempty pair (including disjoint pairs not needed).
 pairs=[];bad=[];bad_general=[]
 for c,d in it.combinations(sorted(groups),2):
  if c[0]==d[0]:continue
  J=sorted(set(groups[c])&set(groups[d]));
  if not J:continue
  rr=f.rank([cols[j] for j in J],e);pairs.append((c,d,J,rr));
  if rr!=len(J):bad.append((c,d,J,rr))
  K,Nc=local[c];L,Nd=local[d]
  combined=[[a[K.index(j)] for j in J] for a in Nc]+[[a[L.index(j)] for j in J] for a in Nd]
  rr_general=f.rank(combined,len(J))
  if rr_general!=len(J):bad_general.append((c,d,J,rr_general))
 WT={T:f.basis([cols[j] for j in J],e) for T,J in triples.items()}
 # Local types: both geometric and coloured triple counts. If they differ, group by actual line.
 points=[];viol=[];outside=[]
 for c,(J,N) in local.items():
  k=len(N);v=f.basis([cols[j] for j in J],e);kv=len(v);delta=len(J)-2*k
  restrictions=f.basis([[a[j] for j in J] for a in A],len(J));assert all(f.rank(N+[z],len(J))==k for z in restrictions)
  if kv!=k:outside.append(c)
  ls=co.defaultdict(list)
  for j in J:ls[f.norm(eta[j])].append(j)
  gs=sorted(ls.items());ss=[f.basis([cols[j] for j in jj],e) for _,jj in gs];d=len(ss);dims=list(map(len,ss));b1=f.rank([f.kron(cols[j],eta[j]) for j in J],3*e)
  bfull=f.rank([f.kron([N[a][j0] for a in range(k)],eta[j]) for j0,j in enumerate(J)],3*k)
  K=[];T=[];pairdims=[];ok=None;detail='';trips=sum(c in t for t in triples)
  if d==2:
   ok=ss[0]==ss[1] and ss[0]==v and delta==0;detail='gleich V' if ok else 'nicht gleich V / Defekt';
  elif d==3:
   T=f.inter(ss,e);pairspaces=[f.inter([ss[i],ss[j]],e) for i,j in [(0,1),(0,2),(1,2)]];pairdims=list(map(len,pairspaces));K=[f.extend(T,S,e) for S in pairspaces];B=T+sum(K,[])
   split=len(B)==f.rank(B,e)==kv and all(f.basis(T+K[i]+K[j],e)==ss[n] for n,(i,j) in enumerate([(0,1),(0,2),(1,2)]));ok=split and delta==len(T)
   detail=f'K12={vs(K[0])}; K13={vs(K[1])}; K23={vs(K[2])}; T={vs(T)}; split={split}'
  else:
   detail='Paar-Schnitte '+str([len(f.inter([ss[i],ss[j]],e)) for i,j in it.combinations(range(d),2)])
   if d>=4:detail+='; Dreier-Schnitte '+str([len(f.inter([ss[i] for i in I],e)) for I in it.combinations(range(d),3)])
  if ok is False:viol.append(c)
  line_independent=all(len(jj)==len(S) for (_,jj),S in zip(gs,ss))
  colored=[(t,jj,WT[t],f.norm(eta[jj[0]])) for t,jj in sorted(triples.items()) if c in t]
  colored_independent=all(len(jj)==len(S) for t,jj,S,h in colored)
  # The same K/T decomposition for exactly three coloured triples, even if they are collinear together.
  colored_split=None
  if len(colored)==3:
   cs=[a[2] for a in colored];ct=f.inter(cs,e);ck=[f.extend(ct,f.inter([cs[i],cs[j]],e),e) for i,j in [(0,1),(0,2),(1,2)]];cb=ct+sum(ck,[])
   cok=len(cb)==f.rank(cb,e)==kv and all(f.basis(ct+ck[i]+ck[j],e)==cs[n] for n,(i,j) in enumerate([(0,1),(0,2),(1,2)]))
   colored_split=(cok,len(ct),ck,ct)
  points.append(dict(line_independent=line_independent,colored_independent=colored_independent,colored=colored,colored_split=colored_split,c=c,J=J,k=k,kv=kv,delta=delta,d=d,trips=trips,gs=gs,ss=ss,dims=dims,b1=b1,bfull=bfull,T=T,K=K,pairdims=pairdims,ok=ok,detail=detail))
 print('GENERAL PAIR BAD',bad_general)
 print('pairs',len(pairs),'bad',[(pstr(c),pstr(d),ids(J),rr) for c,d,J,rr in bad],'outside',list(map(pstr,outside)))
 for a in points:print(pstr(a['c']),ids(a['J']),a['k'],a['kv'],a['delta'],a['d'],a['trips'],a['dims'],a['b1'],a['bfull'],a['ok'],a['line_independent'],a['colored_independent'],a['detail'])
 return locals()

def algebra(z):
 f=z['f'];e=z['e'];WT=z['WT'];q=f.q;constraints=[]
 for W in WT.values():
  for a in W:
   for b in f.ker(W,e):constraints.append(f.kron(b,a))
 basis=f.ker(constraints,e*e);dim=len(basis);print('ALGEBRA',dim,basis)
 def matmul(a,b):return [sum(a[i*e+k]*b[k*e+j] for k in range(e))%q for i in range(e) for j in range(e)]
 I=[int(i==j) for i in range(e) for j in range(e)];zero=[0]*(e*e);assert f.rank(basis+[I],e*e)==dim
 assert all(f.rank(basis+[matmul(a,b)],e*e)==dim for a in basis for b in basis)
 idems=[];count=0
 for coeff in it.product(range(q),repeat=dim):
  a=[sum(k*b[j] for k,b in zip(coeff,basis))%q for j in range(e*e)];count+=1
  if matmul(a,a)==a:idems.append((a,f.rank([a[i*e:(i+1)*e] for i in range(e)],e)))
 print('ALGEBRA enumerated',count,'idempotents',idems)
 return dict(basis=basis,dim=dim,count=count,idems=idems,I=I)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--json-dir',type=pathlib.Path);p.add_argument('--report',type=pathlib.Path);args=p.parse_args();data=load_compact();data=load_json(args.json_dir,data) if args.json_dir else data
 zz=[check(rec) for rec in data];alg=algebra(zz[-1]);
 if args.report:
  from report import write_report
  write_report(args.report,zz,alg)
