from pathlib import Path
import tempfile,subprocess,sys,os,shutil
P=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
 D=Path(td);shutil.copytree(P/'input/pi2local',D/'src');D=D/'src'
 p=D/'edge788trans.py';s=p.read_text();repls=[('if m+3-k+1+u<(m+4)//2:','if (lambda j:{0:0,1:2,2:4}.get(j,2*j-1))(m+3-k+1+u)<m+2:'),('if m-kk+1+u<(m+2)//2:','if (lambda j:{0:0,1:2,2:4}.get(j,2*j-1))(m-kk+1+u)<m:')]
 for a,b in repls:assert s.count(a)==1;s=s.replace(a,b)
 p.write_text(s)
 p=D/'purecut.py';s=p.read_text();a='if f>max(0,2*nker-1):';assert s.count(a)==1;p.write_text(s.replace(a,'if f>{0:0,1:2,2:4}.get(nker,2*nker-1):'))
 env=os.environ.copy();env['PYTHONPATH']=str(D)
 out=subprocess.check_output([sys.executable,str(D/'edge788trans.py')],cwd=D,env=env,text=True)
 print(out,end='')
 assert '788 direkt, transvers: {1: 10, 4: 10, 5: 54}' in out
