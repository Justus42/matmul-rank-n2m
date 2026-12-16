"""Store one projected scheme from a line with d_G = 1 of the m=13 GF(3) scheme
(Lemma 1: 64 - 3 - 1 = 60 products for <3,2,12>) as JSON, re-check it with the
repo checker logic (brent_ok) after reloading the file."""
import json
from scheme import load, brent_ok
from lines import scan_lines
from project import project, to_json
P='/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
S=load(P+'3x2x13-r64-gf3-new.json')
res,_,_=scan_lines(S,verbose=False)
g=min(res)
T=project(S,[list(g)])
d=to_json(T,'3x2x12-r60-gf3-projektion','GF(3)',{'source':'opus-roentgen-pappus/beispiel.py',
  'method':'Lemma 1 projection of 3x2x13-r64-gf3-new along the line G = F g, g = '+''.join(map(str,g)),
  'created':'2026-12-16','created_by':'Claude Code'})
out='3x2x12-r60-gf3-projektion.json'
json.dump(d,open(out,'w'),indent=1)
S2=load(out); print('line g',''.join(map(str,g)),'d_G',res[g],'stored rank',S2['r'],'Brent mismatches after reload',brent_ok(S2)[0])
