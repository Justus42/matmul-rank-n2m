"""Independent spot check (Begleitchat) of T6: complement S of a critical direction, with the single
weight row that kills it; prints D, dim U and x = 4|S| - D - dim U. Note: this is the single-weight
kernel on S, which equals Fable's subkernel only where every point of S meets the critical class.
Usage: python3 -I begleitchat-pruefung-t6-richtung.py KERN.json a,b"""
import json,sys,subprocess
path,crit=sys.argv[1],tuple(int(x) for x in sys.argv[2].split(','))
d=json.load(open(path)); p=d['p']
if 'edges' in d:  # antigravity orbit format handled outside
    pass
A=d['weights']
def proj(v):
    v=[x%p for x in v]; i=next(i for i,x in enumerate(v) if x); inv=pow(v[i],-1,p); return tuple(x*inv%p for x in v)
S=[t for t in range(d['ell']) if proj([A[0][t],A[1][t]])!=crit]
beta=(crit[1],(-crit[0])%p)   # kills crit
row=[(beta[0]*A[0][t]+beta[1]*A[1][t])%p for t in S]
sub={'p':p,'ell':len(S),'points':[d['points'][t] for t in S],'weights':[row]}
json.dump(sub,open('/tmp/sub.json','w'))
D=len({(c,tuple(d['points'][t][c])) for t in S for c in range(3)})
out=subprocess.run(['python3','-I','/home/claude/log430/erkundung/steigung-fuenf/pappus/begleitchat-pruefung-g2-unter-14.py','/tmp/sub.json'],capture_output=True,text=True).stdout
U=int(out.split(' U ')[1].split()[0])
print(path.split('/')[-1],'S',S,'D',D,'U',U,'x',4*len(S)-D-U,'sigma_f',2*len(S)-2*D+3)
