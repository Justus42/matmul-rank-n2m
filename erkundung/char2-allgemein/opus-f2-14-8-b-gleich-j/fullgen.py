from itertools import product,combinations
from collections import Counter,defaultdict
from mu import basis,red,cross,dot,prod,pm,W,lin,minor
from sat8 import models
from field import ker_col
def pm2(p,k):
 return sum((k<<(3*j)) for j in range(3) if p>>j&1) # disjoint
def poly_mul(a,b):
 z=0
 while b:
  if b&1:z^=a
  a<<=1;b>>=1
 return z
def f4eval(a):
 v=0
 for i in range(a.bit_length()):
  if a>>i&1:v^=(1,2,3)[i%3]
 return v
def ok(L,M):return all(f4eval(poly_mul(l,n)^poly_mul(m,k)) for (l,m),(k,n) in combinations(zip(L,M),2))
def comp_basis(D,d):
 B=basis(D);V=[]
 for i in range(d):
  if red(1<<i,B):V.append(1<<i);B=basis(list(B.values())+[1<<i])
 return V
def ext(v):
 r=[0]
 for x in v:r+=[y^x for y in r]
 return r
def shape(name,pts,ids,n):
 s=len(pts)
 AA=[a for a in range(1,64) if cross(a&7,a>>3)]
 local={}
 for a in AA:
  kt=[t for t in range(64) if not dot(a&7,t&7) and not dot(a>>3,t>>3) and not (dot(a&7,t>>3)^dot(a>>3,t&7))]
  local[a]=kt
 Wlist={a:{W(a,b,pts,ids,n):b for b in range(1<<(2*n))} for a in AA}
 return AA,local,Wlist
def projected(a,b,pts,ids,n):
 return W(a,b,pts,ids,n)
def generate(name,pts,ids,n,mode):
 s=len(pts);AA,local,Wlist=shape(name,pts,ids,n)
 # mode 31 = u3 rank-one Y, linears; 40 = u4 b0, linears; 41=u4 b1, linear + quadratic
 # added (opus-f2-14-8-b-gleich-j): 32 = u3 b1 rank-one Y, linear T + quadratic P k (DVR (4));
 #                                  42 = u4 b2, two quadratics P k1 + Q k2 (DV 7.1)
 lw=3 if mode==42 else 2          # bits of first channel polynomial
 hw=3 if mode in (41,32,42) else 2 # bits of second channel polynomial
 sig=defaultdict(set)
 if mode in (31,32):
  for p in range(1,8):
   for b in range(1,1<<(2*n)):
    ds=[cross(p,a) if lin(b,i,n) else 0 for a,i in zip(pts,ids)]
    if len(set(ds)-{0})!=1:continue
    d=next(x for x in ds if x)
    L=tuple(lin(b,i,n) if ds[j] else 0 for j,i in enumerate(ids))
    nz=[x for x in L if x]
    if nz[0]!=1 or next((x for x in nz if x!=1),2)!=2:continue
    # canonical projection modulo pure directions
    for i in range(n):
     if all(a==p for a,j in zip(pts,ids) if i==j):b&=~((1<<i)|(1<<(n+i)))
    sig[L].add((p,d,b))
 elif mode==42:
  for L in product(range(8),repeat=s):
   if not any(L):continue
   sig[L].add((0,0,0))
 else:
  for L in product(range(4),repeat=s):
   if not any(L):continue
   nz=[x for x in L if x]
   if nz[0]!=1 or next((x for x in nz if x!=1),2)!=2:continue
   sig[L].add((0,0,0))
 Targs=[prod(1<<j,1<<(n+i),n)^prod(1<<(j+3),1<<i,n) for j in range(3) for i in range(n)]
 pure=[]
 for p in range(1,8):
  for b in range(1,1<<(2*n)):
   if W(p,b,pts,ids,n)==0:
    for a in (p,p<<3,p|(p<<3)):pure.append(prod(a,b,n))
 result=[]; meta=defaultdict(set)
 for L,blocks in sorted(sig.items()):
  for M in product(range(1<<hw),repeat=s):
   if not ok(L,M):continue
   if mode in (41,32):
    if M!=min(tuple(x^poly_mul(t,y) for x,y in zip(M,L)) for t in range(4)):continue
   elif mode==42:
    # basis change of K0=<k1,k2>: (P,Q) -> GL2(F2)-image; keep the lexicographic minimum
    imgs=[(tuple((x if g&1 else 0)^(y if g&2 else 0) for x,y in zip(L,M)),tuple((x if g&4 else 0)^(y if g&8 else 0) for x,y in zip(L,M))) for g in (9,6,11,13,7,14)]
    if (L,M)!=min(imgs):continue
   else:
    if M>tuple(x^y for x,y in zip(M,L)):continue
   codes=[l|(m<<lw) for l,m in zip(L,M)]
   cb=ext(comp_basis(codes,lw+hw))
   rows=[]; raw={}
   for a in AA:
    N=cross(a&7,a>>3)
    for t,t2 in product((0,N) if mode==42 else local[a], (0,N) if hw==3 else local[a]):
     def pol(l,m):return (pm2(l,t) if lw==3 else pm(l,t))^(pm2(m,t2) if hw==3 else pm(m,t2))
     w=sum(pol(l,m)<<(9*j) for j,(l,m) in enumerate(zip(L,M)))
     if w in Wlist[a]:
      b=Wlist[a][w]
      if b:
       rows.append((a,b,tuple(pol(c&((1<<lw)-1),c>>lw) for c in cb)));raw[(a,b)]=(t,t2)
   for p,d,b in sorted(blocks):
    # For rank-one Y allow both kappas, thus includes single or triple in harmless relaxation.
    Yrows=[]
    if p:
     for a0,kappa in ((p,d),(p<<3,d<<3)):
      def pol(c):return pm(c&3,kappa)
      Yrows.append((a0,b,tuple(pol(c) for c in cb)))
    B=basis(pure+[prod(a,b,n) for a,b,w in rows+Yrows])
    if not all(red(t,B)==0 for t in Targs):continue
    # de-duplicate by literal error register. Full model uses row choices, complement errors independent per F.
    key=(name,mode,len(cb),tuple(sorted(rows+Yrows)))
    result.append(key)
    meta[key].add((tuple(codes),tuple(cb),p,d,b,tuple(raw[(a0,b0)] if (a0,b0) in raw and cross(a0&7,a0>>3) else (0,0) for a0,b0,w in key[-1])))
 # dedup exact ordered card using sort row data, skip symmetry assumptions
 result=sorted(set((a,m,k,tuple(sorted(v))) for a,m,k,v in result))
 print(name,mode,len(result),flush=True)
 return [(x,sorted(meta[x])) for x in result]
def fullmodels(name,pts,ids,n):
 s=len(pts);f=7-s;shift=3*f;nx=shift+n
 if name=='shared':
  for M,tt in models():
   for c in range(4):yield nx,tuple(t|(((c>>j)&1)<<shift) for j,t in enumerate(tt))
 elif s==2:
  tt=[1<<(4*i) for i in range(3)]
  bits=[(i,j) for i in range(3) for j,a in enumerate(pts) if a>>i&1]
  for choice in range(1<<len(bits)):
   T=tt[:]
   for v,(i,j) in enumerate(bits):
    if choice>>v&1:T[i]^=1<<(shift+j)
   yield nx,tuple(T)
 else:
  if name=='D3-3':T=(1|(2<<3)|(4<<6))
  else:
   n0=3 if name=='D3-2-3' else 7
   vv=list(basis(k for k in range(1,8) if not dot(k,n0)).values());assert len(vv)==2
   T=vv[0]|(vv[1]<<3)
  for c in range(8):yield nx,(T|(c<<shift),)
def main():
 shapes=[('same',[7,7],[0,1],2),('diff22',[3,5],[0,1],2),('diff23',[3,7],[0,1],2),('D3-3',[1,2,4],[0,1,2],3),('D3-2-3',[1,2,4],[0,1,2],3),('D3-2-7',[1,2,4],[0,1,2],3),('shared',[1,2],[0,0],1)]
 import sys
 modes=list(map(int,sys.argv[1:])) or [32,42]
 cards=[];metas=[];mod=[]
 for name,pts,ids,n in shapes:
  si=len(mod)
  mm=list(fullmodels(name,pts,ids,n))
  mod.append((name,pts,ids,n,mm))
  for mode in modes:
   if name=='shared' and mode!=31:continue
   for (_,m,k,v),meta in generate(name,pts,ids,n,mode):cards.append((si,m,k,v));metas.append(meta)
 with open('full.in','w') as f:
  print(len(mod),file=f)
  for name,pts,ids,n,mm in mod:
   print(name,len(pts),n,len(mm),file=f);print(*pts,*ids,file=f)
   for nx,rr in mm:print(nx,len(rr),*rr,file=f)
  print(len(cards),file=f)
  for si,mode,k,v in cards:
   print(si,mode,k,len(v),file=f)
   for a,b,w in v:print(a,b,*w,file=f)
 import json
 with open('fullmeta.json','w') as f:json.dump(metas,f)
 print('total cards',len(cards),'metadata',sum(map(len,metas)))
if __name__=='__main__':main()
