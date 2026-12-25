from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'src'))
from p26prep import *
a=next(x for x in map(json.loads,(ROOT/'work/cases.jsonl').read_text().splitlines())if x['rep']==3)
h,T,pl,L,P,*_=getmodel(a['model'])
F=list(hyperplanes27(L,P));assert len(F)==2358 and len(set(F))==2358
(ROOT/'work/p26forms.txt').write_text(''.join(str(f)+'\n'for f in F))
