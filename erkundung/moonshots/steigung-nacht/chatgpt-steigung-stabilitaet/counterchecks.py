from all_width1 import *
def main():
 assert pure_rank1((3,13,14))==1
 print('negative old XV: local rank-one exchange exists')
 # A different apparently promising halfmodel passes standard gauges, but fails an actual rank-6 palette test.
 m,T,_=construction((11,51,56),(25,34,59));Y,_=search();Q=T+Y
 f=68;W=fromC(Q,m,f);assert W and brent(W,1) and indep(W,1,2)and indep(W,1,3)
 c=rawhom(Q,m,W,1,3);b=rawhom(W,1,Q,m,2)
 assert Bcoords(c,f)is not None and not b and len(c)>0
 print('negative full DH on alternative U_C: exact width1 rank6',W,'HomC/HomB',len(c),len(b),'f',f)
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];assert brent(T,16)
 TT=direct(T,16,T,16);assert brent(TT,32)
 d=rank(span(T,16))-3*16;DD=rank(span(TT,32))-3*32
 # image of the first factor is exactly the original block, with equality at the slope.
 assert d==31 and DD==62 and d*32==DD*16
 print('negative ST2: direct double 79, dimensions',d,DD,'w/m',16,32,'equality')
if __name__=='__main__':main()
