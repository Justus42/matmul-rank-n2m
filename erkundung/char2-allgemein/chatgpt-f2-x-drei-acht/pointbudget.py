from model import *
from ast import literal_eval
H=Counter()
for l in open('model.txt'):
 if not l.startswith('PASS'):continue
 a=l.split();t,d,c,p,r=map(int,a[1:6]);L=tuple(map(int,a[6:a.index('S')]));val,_=local(t,d,L,c,p,r);T,U,M,S,cap,jp=val
 # full free directions contribute no normal annihilators (outside points span A)
 dn=tuple(len(U)-rank(tensor(P,n,d)for P,ns in M.items()if dot(f,P)for n in ns) for f in range(1,8));i=tuple(dot(f,p)+dot(f,r)for f in range(1,8));ok=all(a<=b for a,b in zip(dn,i));H[t,c,ok]+=1
 if ok:print('KEEP',t,d,c,p,r,*L,'S',S,'cap',cap,'dn',dn,'i',i,'jp',jp)
for k,v in sorted(H.items()):print(k,v)
