"""Run original scripts, then fixed mutations in isolated temporary directories."""
from pathlib import Path
import tempfile,subprocess,re,sys,os
root=Path(__file__).parent
def run(args,cwd,timeout=60):
    return subprocess.run(args,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=timeout)
def unique(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new)
def main():
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)
        s=(root/'architecture.py').read_text()
        variants={
            'canonical':s,
            'no F3':unique(s,'if 2*n>m:continue','if False:continue'),
            'no K stage':unique(s,'if lo>hi or m<9*k+2*g+d+3*e:continue','if False:continue'),
            'weak K+ stage':unique(s,'if g==0 and d>0:hi-=1','if False:hi-=1'),
            'strict Q0':unique(s,'if d==0 and 6*n>S:continue','if d==0 and 6*n>=S:continue')
        }
        # The original prints intermediate counts. Compare both whole output and final JSON.
        for name,src in variants.items():
            (d/'architecture.py').write_text(src)
            a=run([sys.executable,'architecture.py'],d)
            same=a.returncode==0 and a.stdout==(root/'data/architecture.out').read_text()
            print('architecture',name,'exit',a.returncode,'same original stdout',same)
            if name in ('canonical','no F3'):assert same
            else:assert not same
        s=(root/'m19-image.cpp').read_text()
        variants={'canonical':s,
            'erase lift':unique(s,'D[N][q]=(u?b:0)^ev(q,b,a);','D[N][q]=0;'),
            'omit mixed coefficient':unique(s,'|((M^(v?a:0)^(u?b:0))<<6)',''),
            # Drop a normal only in the actual augmented row construction.
            'omit seventh normal':unique(s,'for(int N=1;N<=7;N++){\n  U E[9]','for(int N=1;N<=6;N++){\n  U E[9]')}
        for name,src in variants.items():
            (d/'m.cpp').write_text(src)
            a=run(['g++','-O3','-std=c++17','m.cpp','-o','m'],d)
            assert a.returncode==0,a.stderr
            a=run([str(d/'m')],d)
            same=a.returncode==0 and a.stdout==(root/'data/m19-image.out').read_text()
            excludes='NO FULL AUGMENTED RANK' in a.stdout
            print('m19-image',name,'exit',a.returncode,'same original stdout',same,'exclusion banner',excludes)
            if name=='canonical':assert same and excludes
            else:assert not same
            if a.returncode!=0:print(' diagnostic',a.stderr.strip().replace('\n','; '))
if __name__=='__main__':main()
