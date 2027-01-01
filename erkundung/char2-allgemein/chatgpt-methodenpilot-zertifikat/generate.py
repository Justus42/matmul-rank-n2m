import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scalar import read
from pathlib import Path
from functools import reduce
from operator import xor
from collections import Counter
import json

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('cards')
def pack(path):
    i,j,k,n,b,g,MP,F,EC,Y,A,t,mu,B=read(path)
    J=reduce(lambda x,y:x&y,MP)
    if k or J.bit_count()!=16:return None
    eta=next(e for e in range(1,32) if all(not ((e&v).bit_count()&1) for v in range(32) if J>>v&1))
    L0=[P for P in range(1,8) if MP[P-1].bit_count()==32];assert len(L0)==3
    assert L0[0]^L0[1]==L0[2]
    z=[];idx={}
    def add(w):
        w=tuple(w);assert len(w)==5
        if w not in idx:idx[w]=len(z);z.append(w)
        return idx[w]
    fs=[[[add(w) for w in c[P-1]] for P in L0] for c in F]
    mm=[[add(c[P-1]) for P in L0] for c in mu]
    bb=[[[[add(col[P-1][i:i+5]) for i in (0,5,10)] for P in L0] for col in c] for c in B]
    ec=[[add(w[i:i+5]) for i in range(0,45,5)] for w in EC]
    js=[sum(not ((p,q,p^q)[c]) for p,q,*_ in Y) for c in range(3)]
    sig=[2*b[c]-3*g[c]+3*t[c]+js[c]-17 for c in range(3)]
    extra=[a[2]&1 for a in A]
    raw=[reduce(xor,(v for j,v in enumerate(w) if eta>>j&1),0) for w in z]
    l=next((x&~1 for x in raw if x&~1),0)
    assert all(x in [0,1,l,l^1] for x in raw)
    return dict(eta=eta,lam=l,rows=[list(r) for r in z],pts=L0,f=fs,mu=mm,bs=bb,ec=ec,extra=extra,js=js,sig=sig)

def lean_literal(x):
    if isinstance(x,list):return '['+','.join(map(lean_literal,x))+']'
    return str(x)
def carddef(name,d):
    return 'def c'+name+' : Card := { '+', '.join(k+' := '+lean_literal(v) for k,v in d.items())+' }\n'
def theorem(name,good):
    n='c'+name
    if good:
        return f'theorem checked_{name} : check {n} = true := by decide\n'
    return f'theorem control_{name} : check {n} = false := by decide\n'
if __name__=='__main__':
    C=Counter();groups=[]
    for line in Path('scalars.txt').read_text().splitlines():
        name,res,*_=line.split()
        data=pack(root/(name+'.txt'))
        if data is None:assert res=='skip';C['skip']+=1;continue
        C[res]+=1;groups.append((name,res,data))
    print('cards',sorted(C.items()),'raw coefficient rows',sum(len(d['rows']) for _,_,d in groups))
    files=[];Path('Generated').mkdir(exist_ok=True)
    for k in range(0,len(groups),15):
        name=f'Batch{k//15:02d}'; files.append(name)
        chunk=groups[k:k+15]
        s='import Check\nopen H6Scalar\nset_option maxRecDepth 100000\nset_option maxHeartbeats 0\nnamespace H6Scalar.Generated\n'
        for card,res,d in chunk:
            s+=carddef(card,d)+theorem(card,res=='fail')
        s+='end H6Scalar.Generated\n'
        Path('Generated',name+'.lean').write_text(s)
    s=''.join('import Generated.'+f+'\n' for f in files)
    s+='open H6Scalar H6Scalar.Generated\nset_option maxRecDepth 100000\nset_option maxHeartbeats 0\n'
    s+='def certificates : List {c : Card // check c = true} := ['+','.join('⟨c'+n+',checked_'+n+'⟩' for n,res,d in groups if res=='fail')+']\n'
    s+= __import__("textwrap").dedent("""
    def negativeCards : List Card := certificates.map Subtype.val
    theorem allChecked (c : Card) (hc : c ∈ negativeCards) : check c = true := by
      obtain ⟨entry, _, he⟩ := List.mem_map.mp hc
      rw [← he]
      exact entry.property

    theorem pilot (c : Card) (hc : c ∈ negativeCards) (ev : Nat → Bool) (he : IsEvaluation ev) (e : Nat) (hn : e < 512) :
        feasible c (values c ev) e = false := sound c (allChecked c hc) ev he e hn

    #print axioms pilot
    """)
    Path('All.lean').write_text(s)
    Path('batches.txt').write_text('\n'.join(files)+'\n')
