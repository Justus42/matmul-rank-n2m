"""Fixed P candidates for B*=28, quotient by exact constant GL3."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixed import *
G=[(a,b,c)for a,b,c in product(range(1,8),repeat=3) if a!=b and c not in (a,b,a^b)]
def orbits(a,L,P):
    co=coordinate(P);F=set(a['forms']);seen=set();orb=[]
    pbs=[];bb={}
    for p in range(1,8):
        for e in L[p]:
            w=square(p,e)
            if add(bb,w):pbs.append((p,e))
    def solve(vals):
        piv={}
        for (p,e),y in zip(pbs,vals):
            x=co(square(p,e))
            while x:
                k=x.bit_length()-1
                if k not in piv:piv[k]=(x,y);break
                z,v=piv[k];x^=z;y^=v
            if not x:assert not y
        f=0
        for k,(x,y) in sorted(piv.items()):f|=(y^par(x&f))<<k
        return f
    def act(e,g):return (e&~7)^xor(g[i]for i in range(3)if e>>i&1)
    for f in sorted(F):
        if f in seen:continue
        O={solve([par(f&co(square(p,act(e,g))))for p,e in pbs])for g in G};assert O<=F
        seen|=O;orb.append((f,len(O)))
    assert seen==F
    return orb
def main():
    root=Path(__file__).resolve().parent.parent;seen=set();idx=0
    with (root/'work/fixed.txt').open('w')as fout,(root/'work/fixed-map.jsonl').open('w')as fmap:
        for a in map(json.loads,(root/'work/cases.jsonl').read_text().splitlines()):
            if a['rep']<4 or a['rep'] in seen:continue
            seen.add(a['rep']);h,T,pl,L,P,A,tar=raw_all(a['model'])
            assert all(not(t&(7|(7<<6)|(7<<12)))for t in T)
            assert h[1]==3
            orbs=orbits(a,L,P);print(a['rep'],'forms',len(a['forms']),'orbits',orbs,flush=True)
            for f,mul in orbs:
                N,B=localP(L,P,f);BP3=basis(x<<(54*v)for x in B.values()for v in range(3))
                Y=[]
                for p in range(1,8):
                    for e in N[p]:
                        for v in range(3):Y.append(representative(p,v,e));Y.append(tau(square(p,e)))
                YB=basis(Y);assert len(YB)==100
                sig=defaultdict(list)
                for n,z,p,q,e in A:sig[red(eps(z),BP3)|(n<<162)].append(z)
                sc=coordinate(basis(sig));yc=coordinate(basis([red(z,YB)for zs in sig.values()for z in zs]+[red(x,YB)for x in tar]))
                tt=basis(yc(red(x,YB))for x in tar);assert len(tt)==20
                print(idx,a['rep'],f,mul,len(sig),len(basis(sig)),len(tt),file=fout)
                print(*B.values(),file=fout);print(*tt.values(),file=fout)
                for s,zs in sorted(sig.items()):
                    # all raw group generators, with original raw and quotient coordinates
                    # retain a BASIS OF THE RAW SPAN with s parity on each generator:
                    # linear dependence among raw vectors automatically ensures same signature.
                    # use individual raw products chosen greedily, not reduced xor combinations!
                    rb={};zs1=[]
                    for z in zs:
                        if add(rb,z):zs1.append(z)
                    print(sc(s),len(zs1),file=fout)
                    for z in zs1:print(yc(red(z,YB)),*( (z>>(64*k))&((1<<64)-1)for k in range(4)),file=fout)
                fmap.write(json.dumps({'id':idx,'rep':a['rep'],'f':f,'mul':mul},separators=(',',':'))+'\n');idx+=1
    print('fixed candidates',idx)
if __name__=='__main__':main()
