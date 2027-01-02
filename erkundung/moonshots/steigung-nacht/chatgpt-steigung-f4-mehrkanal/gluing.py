from multichannel import *
cons=[]
for j,row in enumerate(Frow):
 ix=[i for i,(_,S)in enumerate(G)if S>>j&1]
 if ix:
  cons.extend((row<<(30*ix[0]))^(row<<(30*i))for i in ix[1:])
K=gfker([en([val(f,j)for f in cons])for j in range(15*len(G))])
print('all 14 compatibility global rank',len(K),'global common',15)
types=Counter();classes={}
for r in range(len(G)):
 vec=tuple((h>>(30*r))&((1<<30)-1)for h in K);classes.setdefault(vec,[]).append(r)
print('classes',list(classes.values()))
# Pair separation if any kernel vector differs.
print('all pair distinct?',len(classes)==len(G))
