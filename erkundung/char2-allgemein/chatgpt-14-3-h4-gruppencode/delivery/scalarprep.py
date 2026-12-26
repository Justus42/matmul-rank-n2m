import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eta import *
D=list(map(json.loads,open('input/plane-rest.jsonl')))
for a in map(json.loads,open('input/qregister.jsonl')):
 i,g,t,d,slots,cols,models=a
 if g!=9 or t!=9 or slots!=[17] or d!=0:continue
 assert len(models)==1 and models[0][0]==1
 S=D[i][1][3]; assert len(S)==8
 print(i,models[0][1],*(v for k in S for v in (KEYS[k][0][0],KEYS[k][0][1],KEYS[k][1][0],KEYS[k][1][1])))
