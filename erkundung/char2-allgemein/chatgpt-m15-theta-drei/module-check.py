from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
def mons(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def coords(d):
    return [(h,e) for h in range(6) for e in mons(d-(h==5)) if d>=int(h==5)]
def unit(d,h,e):
    return 1<<coords(d).index((h,e))
def times(v,d,e):
    src=coords(d); dst=coords(d+sum(e)); pos={x:i for i,x in enumerate(dst)}
    r=0
    for i,(h,m) in enumerate(src):
        if v>>i&1:r^=1<<pos[(h,tuple(a+b for a,b in zip(m,e)))]
    return r
def add(B,v):
    while v:
        i=v.bit_length()-1
        if i not in B:B[i]=v;return
        v^=B[i]
def rk(vs):
    B={}
    for v in vs:add(B,v)
    return len(B)
def rem(B,v):
    for i in sorted(B,reverse=True):
        if v>>i&1:v^=B[i]
    return v
def basis_reduce(vs,rel):
    B={}
    for v in rel:add(B,v)
    C={}
    for v in vs:add(C,rem(B,v))
    return list(C.values())
e=[(1,0,0),(0,1,0),(0,0,1)]
R1=unit(1,0,e[0])^unit(1,1,e[1])^unit(1,2,e[2])
QR=unit(2,0,(2,0,0))^unit(2,1,(0,2,0))^unit(2,2,(0,0,2))
# complement relation x2*j = x0*x1*h3
F0=unit(2,3,(1,1,0))
R2=unit(2,5,e[2])^F0
rels={1:[R1],2:[times(R1,1,v) for v in mons(1)]+[R2],3:[times(R1,1,v) for v in mons(2)]+[times(R2,2,v) for v in mons(1)]}
J=basis_reduce([1<<i for i in range(len(coords(1)))],rels[1])
sq=[times(j,1,tuple(2*a for a in v)) for v in e for j in J]
for d,expect in [(1,15),(2,29),(3,47)]:
    assert len(coords(d))-rk(rels[d])==expect
assert rk(sq+rels[3])-rk(rels[3])==45

def j(B, rr=rels[3]):
    assert rk(rels[2]+B)-rk(rels[2])==len(B)
    return 3*len(B)-(rk(rr+[times(f,2,x) for f in B for x in e])-rk(rr))
models=[
 ('rank2 outside Q',[QR,unit(2,4,(1,1,0)),unit(2,4,(1,0,1))],1),
 ('rank3 with Q',[QR,unit(2,1,(2,0,0))^unit(2,1,(1,1,0)),unit(2,2,(2,0,0))^unit(2,2,(1,0,1))],1),
 ('maximal D4',[QR]+[unit(2,4,tuple(a+b for a,b in zip(e[0],x))) for x in e],3)]
for name,B,want in models:
    assert j(B)==want
    assert all(j([QR,x])==0 for x in B[1:])
    if len(B)==3:
        assert j([QR,B[1]^B[2]])==0
        # Exact linear rank-two syzygy that avoids Q, or none.
        counts=[j([B[1],B[2]]),j([B[1],B[2]^QR]),j([B[1]^QR,B[2]]),j([B[1]^QR,B[2]^QR])]
        if name.startswith('rank3'):assert counts==[0]*4
        else: assert counts==[1,0,0,0]
    rb=rels[3]+[times(QR,2,x) for x in e]
    Bbar=B[1:]
    jb=3*len(Bbar)-(rk(rb+[times(f,2,x) for f in Bbar for x in e])-rk(rb))
    assert jb==want
    print(name,'dim',len(B),'j',j(B),'jbar',jb)
rows=json.loads((BASE/'source-rows.json').read_text())
target=[r for r in rows if r['profile']=='15.10' and r['kh']==14 and r['D']>=3]
assert len(target)==10
print('R3h',len(target),'R3e',sum(r['profile']=='15.9' and r['kh']==14 for r in rows))
for r in target:
    u,D=r['u'],r['D'];sy=[0,0,0,1,3]
    b=sy[u];a=sy[D]
    result='excluded' if (D==u==3) else 'open'
    print((u,r['do'],r['q']),'B',r['b'],'jL<=',a,'jU<=',b,'K1<=',a+b,result)
