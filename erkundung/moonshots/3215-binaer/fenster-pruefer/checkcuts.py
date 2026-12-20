from kill import *
import ast,re
def get_cuts(name):
 out={}
 fp=Path(name+'.kill')
 if fp.exists():
  for i,w in json.loads(fp.read_text()):
   if w:out[i]=w
 for fn in [name+'.quot',name+'.quot2','kill.out']:
  if not Path(fn).exists():continue
  for line in Path(fn).read_text().splitlines():
   a=line.split(' ',2)
   if len(a)==3 and a[0]==name and a[2] not in ('None',''):
    try:w=ast.literal_eval(a[2])
    except SyntaxError:continue
    if w:out[int(a[1])]=w
 return out
def replay(F,G,Y,S,cache,w):
 kind,side,B,Z,nn,*extra=w
 assert kind=='scalar' and len(Z)==1
 E,_=permitted(F,S,Y,cache)
 Q=quotient(B);n=sum(y for y,e in zip(Y,E) if any(Q(v) for v in e[side]))
 C=directions(F);z=Z[0]
 n=sum(y for i,(y,e) in enumerate(zip(Y,E)) if (z&C[F[i]]).bit_count()%2 and any(Q(v) for v in e[side]))
 assert n==nn
 M=[0]*30
 for u,v,w in G:
  if not (z&C[u]).bit_count()%2:continue
  if side==0:v=Q(v)
  else:w=Q(w)
  for j in bits(v):M[j]^=w
 r=len(basis(M));assert r>n and (not extra or extra[0]==r)
 return [n,r]
if __name__=="__main__":
 for name,p,l,d,F,s,G,Y in windows():
  out=get_cuts(name);out={i:w for i,w in out.items() if w[0]=='scalar'}
  if not out:continue
  ys=[list(map(int,l.split())) for l in Path(name+'.txt.sol').read_text().splitlines()]
  S=system(F,G);cache={}
  ans=[(i,w,replay(F,G,ys[i],S,cache,w)) for i,w in sorted(out.items())]
  print(name,len(ans),flush=True)
  json.dump(ans,open(name+'.verified','w'))
