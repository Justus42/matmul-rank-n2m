"""Deliberately wrong rank 5 in place of the required rank 4."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'src'))
from upper import *
a=next(l for l in (ROOT/'input/models.txt').read_text().splitlines() if l.startswith('26 3 125 6 2 3 | 585 2048 32912'))
x=upper(a);y=upper(a,True)
print('false base signature rank 5:',x['remaining'],'->',y['remaining'],y['hist'])
if x['remaining']==0 and y['remaining']>0:sys.exit(7)
sys.exit(0)
