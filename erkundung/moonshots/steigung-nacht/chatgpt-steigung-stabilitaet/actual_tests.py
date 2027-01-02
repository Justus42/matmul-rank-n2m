from dualcap import *
from pathlib import Path

def load(f):
 J=json.loads(Path(f).read_text());m=J.get('m') or J['format'][2];P=J.get('products')or J['summanden'];
 T=[tuple(sum((int(v)%2)<<j for j,v in enumerate(sum(t[k],[])))for k in ('u','v','w'))for t in P];assert brent(T,m);assert indep(T,m,2)and indep(T,m,3);return T,m
if __name__=='__main__':
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();Q=T+Y
 for f in sorted(Path('.').glob('3x2x*.json')):
  A,d=load(f)
  compare(A,d,Q,m,str(f)+'->half');compare(Q,m,A,d,'half->'+str(f))
  # direct sums with naive factors for missing widths, zero hom follows blockwise.
 T79=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];assert brent(T79,16)
 compare(T79,16,Q,m,'79->half');compare(Q,m,T79,16,'half->79')
