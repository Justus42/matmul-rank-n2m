"""Reproduce the two TSV tables from the immutable reference transcript."""
from pathlib import Path
import sys
lines=Path(sys.argv[1]).read_text().splitlines()
dest=Path(sys.argv[2]);dest.mkdir(parents=True,exist_ok=True)
with (dest/'h6-filter.tsv').open('w') as f:
 print('t0\tt1\tt2\tt3\tBstar\tYtarget\tnormalrank\tu1\tu2\tu3',file=f)
 for line in lines:
  if line.startswith('T ') and ' Y ' in line:
   t=line.split();print('\t'.join(t[1:5]+[t[6],t[8],t[10]]+list(t[12])),file=f)
with (dest/'h6-u1-punktpreis.tsv').open('w') as f:
 print('t0\tt1\tt2\tt3\tBstar\tnormalrank\tu1',file=f)
 for line in lines:
  if line.startswith('T ') and ' Y ' not in line and ' ok ' in line:
   t=line.split();print('\t'.join(t[1:5]+[t[6],t[8],t[10][0]]),file=f)
