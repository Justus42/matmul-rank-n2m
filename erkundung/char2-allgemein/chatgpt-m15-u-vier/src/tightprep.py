"""Fixed P for the nine tight codim-two spaces at B*=27."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixed import *
def main():
    root=Path(__file__).resolve().parent.parent
    a=next(x for x in map(json.loads,(root/'work/cases.jsonl').read_text().splitlines())if x['rep']==3)
    h,T,pl,L,P,A,tar=raw_all(a['model'])
    masks=[list(map(int,l.split()[1:]))for l in (root/'work/p27target.out').read_text().splitlines()if l.startswith('tight ')and not l.startswith('tight unique')]
    assert len(masks)==9
    with (root/'work/tight.txt').open('w')as fout:
      for i,m in enumerate(masks):
        N=[[]]+[[e for e in range(64)if v>>e&1]for v in m]
        B=basis(square(p,e)for p in range(1,8)for e in N[p]);assert len(B)==25
        BP3=basis(x<<(54*v)for x in B.values()for v in range(3))
        Y=[]
        for p in range(1,8):
            for e in N[p]:
                for v in range(3):Y.append(representative(p,v,e));Y.append(tau(square(p,e)))
        YB=basis(Y);assert len(YB)==100
        sig=defaultdict(list)
        for n,z,p,q,e in A:sig[red(eps(z),BP3)|(n<<162)].append(z)
        sc=coordinate(basis(sig));yc=coordinate(basis([red(z,YB)for zs in sig.values()for z in zs]+[red(x,YB)for x in tar]))
        tt=basis(yc(red(x,YB))for x in tar);assert len(tt)==20
        print(i,3,0,1,len(sig),len(basis(sig)),len(tt),file=fout)
        print(*B.values(),file=fout);print(*tt.values(),file=fout)
        for s,zs in sorted(sig.items()):
            rb={};zs1=[]
            for z in zs:
                if add(rb,z):zs1.append(z)
            print(sc(s),len(zs1),file=fout)
            for z in zs1:print(yc(red(z,YB)),*((z>>(64*k))&((1<<64)-1)for k in range(4)),file=fout)
    print('tight P',len(masks))
if __name__=='__main__':main()
