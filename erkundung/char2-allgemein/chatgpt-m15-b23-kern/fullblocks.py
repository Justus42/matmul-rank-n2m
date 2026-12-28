from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import extend as ex
from blocks import *
from lin import *
def main():
    rows,models=ex.load();ext={}
    for m,(F,V,*_) in models.items():
        n,ff,vv=ex.extended_model(m,F,V,2)
        ext[m]=(n,ff,vv,{a:ex.Wcols(a,n,vv) for a in range(1,64)})
    out=[]
    for i,r in enumerate(rows):
        m=tuple(r['m']);I,reps=ex.norms(r)
        for cs in reps:
            gap,info=ex.prepare(r,models[m],cs,ext[m])
            if gap:print(i,cs,'universal gap',gap);continue
            pure,pos,marked,tests,cut=exact_blocks(info,r)
            print(i,tuple(r['m']),r['u'],r['P'],r['Q'],cs,'marks',marked,'spaces',tests,'cut',cut,'pos',len(pos),flush=True)
            for v in pos:out.append(dict(index=i,c=cs,**v))
    print('positive marks',len(out),'rows',len(set(r['index'] for r in out)),flush=True)
    Path('full-blocks-rest.jsonl').write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in out))
if __name__=='__main__':main()
