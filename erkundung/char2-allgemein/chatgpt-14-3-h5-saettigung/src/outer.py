import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from saturation import *
from quotient import test,scalar
from uone import wfdata,con,vals
from check import keys
from plane import gauss

def outer(P,Q,e,C,S,extra,witness):
 pts,rr,zz,act,rank0=witness;assert len(pts)==1
 point=pts[0];D=((1,2,3),)
 W,K=wfdata(e,C,1,S,D,2);assert len(S)==len(act)
 for ell in (0,1,2,3):
  # projection N -> N/N_in, a functional on C; U has outer projection <point>.
  def proj(x):return con(ell,x,2) if False else sum(par((x>>(2*j)&3)&ell)<<j for j in range(3))
  if any(rank((point,)+tuple(proj(x)for x in W[f-1]))!=3 for f in range(1,8)if par(f&point)):continue
  ok=True
  for j,(xx,yy) in zip(S,act):
   p,q,_=keys(e)[j][0]
   from check import keytw,conv
   v=keytw(e,C,1,j);vx=proj(conv(v,1,D,0,2));vy=proj(conv(v,1,D,1,2))
   if not any((p*nu^vx,q*nu^vy)==(point*xx,point*yy)for nu in (0,1)):ok=False;break
  if ok:return ell
 return None

def main():
 ct=Counter();out=[];wits=[]
 for l in open(BASE/'ref'/'rest-u0-0.jsonl'):
  nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
  for b,*old in R:
   if len(b[1])!=6:continue
   k,S,model=b[:3];SS=tuple(keys(e)[j]for j in S);ct['branches']+=1
   for bc,_ in old[-1]:
    ex=next(c for c in range(3)if B[c]>bc[c]);passed=[]
    # enumerate all accepted quotient witnesses, not only the first found.
    from quotient import prod,pairprods,yprods
    for p in range(1,8):
     for rr,zz,act in scalar(P,Q[0],SS,ex,p):
      if any(rank((rr[c],zz[c]))>rank(ts[c])for c in range(3)if c!=ex):continue
      R=bas(pairprods(p,1,ex,1)+yprods(P,Q[0],rr,zz,1)+tuple(prod(l[0],l[1],x,y,1)for (l,_,lab),(x,y)in zip(SS,act)))
      if len(R)>7 or any(red((t<<3)|(t<<6),R)for t in (1,2,4)):continue
      ct['quotient-witness']+=1;wit=(tuple((p,)),rr,zz,act,len(R));wits.append((nm,i,k,S,bc,wit));z=outer(P,Q,e,C,S,ex,wit)
      if z is None:ct['outer-out']+=1
      else:ct['outer-pass']+=1;passed.append((wit,z))
    if passed:ct['branch-d4-pass']+=1
    else:ct['branch-d4-out']+=1
    out.append((nm,i,k,S,bc,passed))
 print('outer',dict(ct))
 with open(BASE/'ref'/'outer.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
 with open(BASE/'ref'/'outer-witnesses.jsonl','w')as f:
  for a in wits:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
