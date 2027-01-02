from gale_profile2 import *
def subs(O,w):
 o=len(O);WP=[[]for _ in range(8)]
 for row in O:
  for p,x in row:WP[p].append(x)
 dp=rank(ten(p,x,w)for row in O for p,x in row);wp=sum(rank(WP[p])for p in range(1,8));delta=wp-dp;L=3*o-wp
 D0=rows(O,w,0); # A0 rows output-by-input; columns A0 into T0
 def cols(D):
  rr=rows(O,w,D);return [sum(((r>>j)&1)<<i for i,r in enumerate(rr))for j in range(w*len(mons(D)))]
 A0=basis(cols(0));A1=basis(cols(1));R=null(A1,3*o)
 # G0 multiplication by variable → G1 (per line substitute v_i = p_i s+q_i t)
 M=[]
 for t,row in enumerate(O):
  p,q=row[0][0],row[1][0]
  for c in range(2):
   vs=[]
   for i in range(3):
    z=(((p>>i)&1)<<(3*t+c))^(((q>>i)&1)<<(3*t+c+1))
    vs.append(sum(((r&z).bit_count()%2)<<j for j,r in enumerate(R)))
   M.append(sum(vs[i]<<(i*len(R))for i in range(3)))
 soc=2*o-rank(M)-len(A0)
 G=[o*(d+2)-rank(rows(O,w,d))for d in range(6)]
 K=[kern(O,w,d)for d in range(6)];gen=[len(K[d])-(rank(times(v,d-1,j,w)for v in K[d-1]for j in range(3))if d else 0)for d in range(6)]
 return o,w,dp,delta,L,soc,G,gen
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];A=[(T,16,'79')]+[(lambda a,b:(a,b,f))(*data(f))for f in sorted(glob.glob('*gf2.json'))]
 for T,m,f in A:
  O,w=load(T,m);o,w,dp,delta,L,soc,G,gen=subs(O,w);print(f,'delta,L,soc',delta,L,soc,'G',G,'gens',gen,'formula',3*delta+L-G[0]+soc);assert gen[3]==3*delta+L-G[0]+soc and gen[4:]==[0,0]
