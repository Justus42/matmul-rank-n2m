"""Exploratory lazy Boolean rank-separation on the 21 slot spaces.
Requires system libz3; exclusions in the principal certificate do not use it."""
import os,sys,ctypes as C,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
P= range(1,8)
def OR(xs):
 xs=list(dict.fromkeys(xs));return 'false' if not xs else xs[0] if len(xs)==1 else '(or '+' '.join(xs)+')'
def AND(xs):
 xs=list(dict.fromkeys(xs));return 'true' if not xs else xs[0] if len(xs)==1 else '(and '+' '.join(xs)+')'
def XOR(xs):
 xs=list(xs);return 'false' if not xs else xs[0] if len(xs)==1 else '(xor '+' '.join(xs)+')'
def NOT(x):return '(not '+x+')'
def eq(a,b):return '(= '+a+' '+b+')'
def BV(x,n):return f'(_ bv{x} {n})'
def mem(s,v):return eq(f'((_ extract {v} {v}) H{s})','#b1')
def af(x):return XOR((['true'] if x&1 else [])+[f'u{j}' for j in range(1,x.bit_length()) if x>>j&1])
def afdot(e,d):return reduce(xor,(x for i,x in enumerate(e) if d>>i&1),0)
def evalf(f,u):return bits(dot(x,u)for x in f)
def bvec(f):return '(concat '+' '.join(f'(ite {af(x)} #b1 #b0)' for x in reversed(f))+')' # z3 nary concat
def dynamic(s,f):return eq(f'((_ extract 0 0) (bvlshr H{s} ((_ zero_extend 27) {bvec(f)})))','#b1')
def deps(rows):
 B={}
 for i,x in enumerate(rows):
  a=1<<i
  while x:
   j=x.bit_length()-1
   if j not in B:B[j]=(x,a);break
   v,b=B[j];x^=v;a^=b
  if not x:yield a
def pv(P,v):return tensor(P,tensor(P,v,5),15)
def iv(p,q,v):return tensor(q,tensor(p,v,5),15)
def main(name,lim):
 z=read('data/'+name);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,block=z;assert not k and not any(g)
 opts={int(a[1]):list(map(int,a[2:])) for line in Path('opts/'+name).read_text().splitlines() if (a:=line.split())[0]=='OPT'}
 assert len(opts)==21
 dll=C.CDLL('libz3.so.4');ptr=C.c_void_p
 def bind(name,ret,*args): f=getattr(dll,name);f.restype=ret;f.argtypes=args;return f
 cfg=bind('Z3_mk_config',ptr)();ctx=bind('Z3_mk_context',ptr,ptr)(cfg)
 ev=bind('Z3_eval_smtlib2_string',C.c_char_p,ptr,C.c_char_p)
 def run(x):
  out=ev(ctx,x.encode()).decode()
  assert 'error' not in out.lower(),out
  return out
 def ass(x):return '(assert '+x+')'
 cmd=['(set-option :timeout 5000)','(set-option :random-seed 123)','(set-logic QF_BV)']
 cmd += [f'(declare-const u{j} Bool)'for j in range(1,n+1)]
 for s in range(21):
  cmd += [f'(declare-const H{s} (_ BitVec 32))',f'(declare-const d{s} (_ BitVec 6))']
  bydim={}
  for h in opts[s]:bydim.setdefault(h.bit_count().bit_length()-1,[]).append(eq(f'H{s}',BV(h,32)))
  cmd.append(ass(OR(AND([eq(f'd{s}',BV(d,6)),OR(o)])for d,o in bydim.items())))
  cmd.extend(ass(dynamic(s,f))for f in F[s%3][s//3])
 for c in range(3):cmd.append(ass(eq('(bvadd '+' '.join(f'd{3*(p-1)+c}' for p in P)+')',BV(b[c],6))))
 for p in P:
  a=3*(p-1);m=MP[p-1]
  vs=[[v for v in range(32)if any(h>>v&1 for h in opts[a+c])]for c in range(3)]
  for x,y in product(vs[0],vs[1]):
   if not (x or y) or (x^y not in vs[2]):continue
   cmd.append(ass(NOT(AND([mem(a,x),mem(a+1,y),mem(a+2,x^y)]))))
 # Nonzero active rights, actual linear cards.
 for _,x,y in VV:
  for f in (x,y,tuple(a^b for a,b in zip(x,y))):cmd.append(ass(OR(af(v)for v in f)))
 run('\n'.join(cmd));print(name,'initial',len(cmd),flush=True)
 total=Counter()
 fullU=basis(tensor(p,v,5)for p in P for v in range(32)if MP[p-1]>>v&1)
 target=basis(tensor(p,v,15) for p in (1,2,4)for v in fullU);assert len(target)==42
 all_pures=[(s,v,pv(s//3+1,v)) for s in range(21)for v in range(1,32) if any(h>>v&1 for h in opts[s])]
 all_I=[(p,q,v,iv(p,q,v))for p,q,v in I if all(any(h>>v&1 for h in opts[3*(t-1)+c])for c,t in enumerate((p,q,p^q)))]
 def imem(p,q,v):return AND(mem(3*(t-1)+c,v)for c,t in enumerate((p,q,p^q)))
 for step in range(lim):
  r=run('(check-sat)').strip()
  if r!='sat':print('STOP',step,r,dict(total),flush=True);return
  out=run('(get-value ('+' '.join([f'H{s}'for s in range(21)]+[f'u{j}'for j in range(1,n+1)])+'))')
  masks=[int(v,16)for v in re.findall(r'\(H\d+ #x([0-9a-f]+)\)',out)];assert len(masks)==21
  u=1|sum(1<<int(j)for j,v in re.findall(r'\(u(\d+) (true|false)\)',out)if v=='true')
  G=[basis(v for v in range(1,32) if mask>>v&1)for mask in masks]
  pure=[(s,v,pv(s//3+1,v))for s,A in enumerate(G)for v in A]
  cuts=[]
  for c in range(3):
   rr=[(s,v,tensor(s//3+1,v,5)) for s,A in enumerate(G)if s%3==c for v in A]
   for d in deps(x for s,v,x in rr):cuts.append(NOT(AND(mem(s,v)for j,(s,v,x)in enumerate(rr)if d>>j&1)));total['right']+=1
  for d in deps(x for s,v,x in pure):cuts.append(NOT(AND(mem(s,v)for j,(s,v,x)in enumerate(pure)if d>>j&1)));total['pure']+=1
  # The global E8 common subspace: reconstruct its unique representation at each point.
  lookup=[]
  for p in P:
   vals=[[v for v in range(32)if masks[3*(p-1)+c]>>v&1]for c in range(3)]
   lookup.append({a^b^c:(a,b,c)for a,b,c in product(*vals)})
   assert len(lookup[-1])==len(vals[0])*len(vals[1])*len(vals[2])
  common=set.intersection(*(set(d)for d in lookup))-{0}
  for v in common:cuts.append(NOT(AND(mem(3*(p-1)+c,w)for p in P for c,w in enumerate(lookup[p-1][v])if w)));total['common']+=1
  B=basis(x for s,v,x in pure);AA=[evalf(f,u)for f in EC];ii=[x for p,q,v,x in all_I if all(masks[3*(t-1)+c]>>v&1 for c,t in enumerate((p,q,p^q)))]
  Q=basis((*B,*AA,*ii))
  for lam in null(Q,45):
   if not any(dot(lam,w)for w in target):continue
   cuts.append(OR([mem(s,v)for s,v,x in all_pures if dot(lam,x)]+[imem(p,q,v)for p,q,v,x in all_I if dot(lam,x)]+[af(afdot(f,lam))for f in EC]));total['Brent']+=1
  for dd in deps([x for s,v,x in pure]+AA):
   ac=dd>>len(pure)
   if not ac:continue
   f=tuple(reduce(xor,(EC[j][h]for j in range(len(AA))if ac>>j&1),0)for h in range(45))
   w=reduce(xor,(x for j,(s,v,x)in enumerate(pure)if dd>>j&1),0)
   cuts.append(OR([NOT(mem(s,v))for j,(s,v,x)in enumerate(pure)if dd>>j&1]+[af(x^((w>>h)&1))for h,x in enumerate(f)]));total['actdep']+=1
  if not cuts:
   print('candidate',step,'u',u,'H',masks,'rank',len(Q),flush=True);return
  if step%20==0:print(step,'rank',len(Q),'pure',len(B),'counts',dict(total),flush=True)
  run('\n'.join(ass(x)for x in cuts))
 print('CAP',lim,dict(total),flush=True)
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
