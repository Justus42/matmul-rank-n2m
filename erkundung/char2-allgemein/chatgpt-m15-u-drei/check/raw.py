"""Independent raw-factor check of six form classes. No import from generator.
Enumerate right factors by the explicit equations in Fable §1.5, not by
the C++ kernel/typeSig routines. All integers encode F_2 vectors.
"""
from functools import lru_cache
import sys
from itertools import product

def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def par(x):return x.bit_count()&1
def red(x,B):
    for k in sorted(B,reverse=True):
        if x>>k&1:x^=B[k]
    return x
def add(B,x):
    x=red(x,B)
    if not x:return False
    B[x.bit_length()-1]=x
    return True
def basis(xs):
    B={}
    for x in xs:add(B,x)
    return B
def joint(xs):
    return xor(xs)
def pe(p,e):return xor(e<<(6*i) for i in range(3) if p>>i&1)
def ax(p,b):return xor(b<<(18*i) for i in range(3) if p>>i&1)
def square(p,e):return ax(p,pe(p,e))
def cross(a,b):
    return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((b>>((i+1)%3)&1)*(a>>((i+2)%3)&1)))<<i for i in range(3))
def tensor(a,b,x,y):
    # blocks by inner-left, left point, inner-right, right coordinate.
    return xor((z<<(36*(3*j+i)+18*k)) for j,p in enumerate((a,b)) for i in range(3) if p>>i&1 for k,z in enumerate((x,y)))
def eps(raw):
    out=[0,0,0]
    while raw:
        i=(raw&-raw).bit_length()-1;raw^=1<<i
        j,p=divmod(i//36,3); k,z=divmod(i%36,18)
        for v,(v0,v1) in enumerate(((1,0),(0,1),(1,1))):
            if (v0,v1)[j] and (v1,v0)[k]:out[v]^=1<<(18*p+z)
    return xor(w<<(54*v) for v,w in enumerate(out))
def sigsum(e):return xor((e>>(54*v))&((1<<54)-1) for v in range(3))
def tau(w):
    return xor(tensor(1<<p,0,(w>>(18*p))&((1<<18)-1),0)^tensor(0,1<<p,0,(w>>(18*p))&((1<<18)-1)) for p in range(3))
def wof(x):return xor(((x>>(36*p))&((1<<18)-1))<<(18*p) for p in range(3))
def restricted_kernel(pairs):
    B={};out=[]
    for x,y in pairs:
        while x:
            k=x.bit_length()-1
            if k not in B:B[k]=(x,y);break
            v,w=B[k];x^=v;y^=w
        if not x:out.append(y)
    return out
def representative(p,v,e):
    V=((1,0),(0,1),(1,1));K=((0,1),(1,0),(1,1))
    a,b=[i for i in range(3) if i!=v];z=pe(p,e)
    return tensor(p*K[a][0],p*K[a][1],z*K[b][1],z*K[b][0])

def readmodel(line):
 a,b,c=map(str.strip,line.strip().split('|')); head=list(map(int,a.split())); T=list(map(int,b.split())); plane=int(c.split()[1]);return head,T,plane
def explore(line,relax=False):
 head,T,plane=readmodel(line);Bs,c,fi,*pvec=head;pfull=[0]*c+pvec;pp=[sum(((v>>i)&1)<<g for g,v in enumerate(pfull)) for i in range(3)]
 def xok(b):return all(not par(b&t) for t in T)
 L=[[]]+[[e for e in range(64) if xok(pe(p,e))] for p in range(1,8)]
 P=basis(square(p,e) for p in range(1,8) for e in L[p]);assert len(P)==Bs
 P3=basis(w<<(54*v) for w in P.values() for v in range(3))
 Q=[];opts=[]
 for a in range(1,8):
  for b in range(1,8):
   if a==b:continue
   N=cross(a,b);os=[]
   for e in range(64):
    x,y=pe(b,e),pe(a,e)
    if e and xok(x) and xok(y):Q.append(tensor(a,b,x,y))
    if par(N & (plane.bit_length()-1)):continue
    x=pe(a,pp[2])^pe(b,e);y=pe(a,e^pp[1])^pe(b,pp[0])
    if xok(x) and xok(y):os.append(tensor(a,b,x,y))
   if os:
    es={red(eps(z),P3) for z in os};assert len(es)==1
    opts.append((N,next(iter(es)) | N<<162,os[0]))
 # target mod universal Y + all Q 
 Y=[]
 for p in range(1,8):
  for e in L[p]:
   for v in range(3):Y.append(representative(p,v,e));Y.append(tau(square(p,e)))
 R=basis(Y+Q)
 tar=[tau(ax(p,x)) for p in (1,2,4) for x in basis([x for x in range(1<<18) if xok(x)]).values()] if False else []
 # avoid full 2^18 generation via kernel
 X=restricted_kernel((sum(par((1<<i)&t)<<j for j,t in enumerate(T)),1<<i) for i in range(18));assert len(X)==15
 tar=[tau(ax(p,x)) for p in (1,2,4) for x in X]
 tr=basis(red(x,R) for x in tar); maxrank=len(basis(s for n,s,z in opts))
 n=len(opts); good=0; hist={}
 for mask in range(1<<n):
  sel=[x for i,x in enumerate(opts) if mask>>i&1]
  sig=basis(s for n,s,z in sel)
  if (not relax and len(sig)>3) or len(basis(n for n,s,z in sel))<2:continue
  rr=basis(red(z,R) for n,s,z in sel)
  if any(red(x,rr) for x in tr.values()):continue
  good+=1;hist[len(sig)]=hist.get(len(sig),0)+1
 print(' '.join(map(str,head)),T,'types',n,'sigmax',maxrank,'targetneed',len(tr),'good',good,hist,flush=True);return good

lines=open(sys.argv[1]).read().splitlines()
if len(sys.argv)>2 and sys.argv[2]=='--false':
    x=next(l for l in lines if l.startswith('27 ') and int(l.split()[-1]))
    if explore(x,True):sys.exit(7)
    sys.exit(0)
for line in lines:
    if line.startswith('27 ') and int(line.split()[-1]):assert explore(line)==0
