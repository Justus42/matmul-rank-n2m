from source import *
from itertools import product
import ctypes as C,re,json,sys
def bpartition(n):
 for i in range(n+1):
  for j in range(n-i+1):yield i,j,n-i-j
def profiles():
 P=set()
 for r in bpartition(13):
  for k in product(range(6),repeat=3):
   if 2<=sum(k)<=5 and all(5-b<=a<=13-3*b for a,b in zip(r,k)):
    P.add(tuple(sorted(zip(r,k))))
 return sorted(P,key=lambda x:(-sum(k for r,k in x),max(r for r,k in x),x))
def canonical(prof):
 r,k=map(tuple,zip(*prof));K=[];P=[]
 for j,n in enumerate(k):K.append(list(range(sum(k[:j]),sum(k[:j])+n)))
 R=[];U=[0]*5
 for j,n in enumerate(r):
  begin=sum(r[:j]);R.append(((1<<n)-1)<<begin)
  for b,i in enumerate(x for x in range(5) if x not in K[j]):U[i]|=1<<(begin+b)
 return R,U,[[U[i] for i in a] for a in K]
def env():
 Z=C.CDLL('libz3.so.4')
 def p(n,t,*a):f=getattr(Z,n);f.argtypes=a;f.restype=t;return f
 P=C.c_void_p
 cf=p('Z3_mk_config',P)()
 ctx=p('Z3_mk_context',P,P)(cf);p('Z3_del_config',None,P)(cf)
 return ctx,p('Z3_eval_smtlib2_string',C.c_char_p,P,C.c_char_p),p('Z3_del_context',None,P)
def xor(z):return "false" if not z else z[0] if len(z)==1 else "(xor "+" ".join(z)+")"
def ands(*z):
 if 'false' in z:return 'false'
 z=[x for x in z if x!='true']
 return 'true' if not z else z[0] if len(z)==1 else "(and "+" ".join(z)+")"
def solve(prof,ms=5000,previous=(),seed=0):
 R,U,K=canonical(prof);m=13;O=[];D=[]
 for j in range(3):
  C=[1<<i for i in range(m) if not R[j]>>i&1]
  Y=[right(j,c,R,m) for c in C]
  # For K total 5, G_j=H tensor K_j; isolate these pure H outputs on the K_j slice.
  W=[c<<(2*m) for c in C]+K[j]+[u<<m for u in K[j]]
  S=[]
  for t in range(len(W)):
   names=lambda q,n:[f'{q}{j}_{t}_{i}' for i in range(n)]
   a,b,c=names('a',4),names('b',len(Y)),names('c',len(W))
   D+=a+b+c;S.append((a,b,c))
  O.append((Y,W,S,C))
 E=[]
 def constrain(v,b):E.append(f"(assert (= {v} {'true' if b else 'false'}))")
 for i in range(6):
  # full normal axis can be done separately in each color: identity on Y_j.
  if i>=4:continue
  for B in U+[u<<m for u in U]:
   desired=brent(1<<i,B,m)
   for o in range(3*m):
    X=[]
    for Y,W,S,_ in O:
     for a,b,c in S:
      q=ands(a[i],xor([z for z,y in zip(b,Y) if dot(B,y)]),xor([z for z,w in zip(c,W) if w>>o&1]))
      if q!='false':X.append(q)
    constrain(xor(X),desired>>o&1)
 for j,(Y,W,S,C0) in enumerate(O):
  for z in range(len(Y)):
   for o,w in enumerate(W):
    constrain(xor([ands(b[z],c[o]) for a,b,c in S]),w==C0[z]<<(2*m))
  def v(b):return "(concat "+" ".join("(ite "+x+" #b1 #b0)" for x in b[::-1])+")"
  for a,b,c in S:
   E.append("(assert (or "+" ".join(b)+"))")
   active=xor([]) if not K[j] else "(or "+" ".join(xor([z for z,w in zip(b,Y) if dot(w,beta(j,u,m))]) for u in K[j])+")"
   for off in (0,2):
    rule=("="+f" {a[off+1]} false" if j==0 else "="+f" {a[off]} false" if j==1 else "="+f" {a[off]} {a[off+1]}")
    E.append(f"(assert (=> {active} ({rule})))")
  for (a,b,_),(a2,b2,_) in zip(S,S[1:]):E.append(f"(assert (bvult {v(a+b)} {v(a2+b2)}))")
 for D0 in previous:
  E.append("(assert (or "+" ".join("(not "+x+")" if D0[x] else x for x in D if x[0] in 'ab')+"))")
 base=f"(set-option :timeout {ms})\n(set-option :sat.random_seed {seed})\n"+"\n".join(f"(declare-const {x} Bool)" for x in D)+"\n"+"\n".join(E)+"\n(check-sat)\n"
 ctx,f,end=env()
 out=f(ctx,base.encode()).decode().strip()
 if out!='sat':end(ctx);return out,None,base
 vals=f(ctx,("(get-value ("+" ".join(D)+"))").encode()).decode()
 end(ctx)
 A={x:s=='true' for x,s in re.findall(r'\((\w+) (false|true)\)',vals)};assert len(A)==len(D)
 return 'sat',extract(prof,A,O),base
def extract(prof,A,O):
 from functools import reduce
 L=[]
 for j,(Y,W,S,C0) in enumerate(O):
  for a,b,c in S:
   u=sum(A[z]<<i for i,z in enumerate(a))|((j+1)<<4)
   v=reduce(int.__xor__,[w for z,w in zip(b,Y) if A[z]],0)
   w=reduce(int.__xor__,[w for z,w in zip(c,W) if A[z]],0)
   L.append(Term(j,u,v,w))
 return A,L
if __name__=="__main__":
 P=profiles()
 print('profiles',len(P),flush=True)
 for ix,p in enumerate(P):
  if sum(k for r,k in p)!=5 or (len(sys.argv)>1 and ix not in map(int,sys.argv[1:])):continue
  result,data,inp=solve(p,12000)
  open(f'p{ix}.smt2','w').write(inp)
  print(ix,p,result,flush=True)
  if data:
   A,O=data
   json.dump([A,[(t.j,t.left,t.right,t.out) for t in O]],open(f'p{ix}.outer','w'))
