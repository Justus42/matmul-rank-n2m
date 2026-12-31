from wedge_test import *
import importlib.util,json
spec=importlib.util.spec_from_file_location('ver','../deliver/check.py');ver=importlib.util.module_from_spec(spec);spec.loader.exec_module(ver)
spec=importlib.util.spec_from_file_location('blocks','../deliver/blocks.py')
# pair defined inline to avoid module collisions
def pair(B,C):
 A=[a for a in B if B[a][1]and C[a][2]]
 V=[ten(a,ten(x,y,48),32*48)for a in A for x in B[a][1]for y in C[a][2]]
 return len(V)==rk(V)
C=json.load(open('certsmall.json'));C.update(json.load(open('cert5w.json')))
S=subspaces();out={};hist=Counter()
Ts={f:load(f)for f in NAMES}
for F in sorted(S[4],key=lambda x:tuple(sorted(x))):
 L={f:[t for t in Ts[f]if t[0]in F]for f in NAMES}
 if any(all(ver.easy(L[f],F,32,48,axes=(z,))for f in NAMES)for z in [1,2]):continue
 ks=[f+':'+','.join(map(str,sorted(F)))for f in ('s0','s2')]
 done=False
 for k in ks:
  if k not in C:continue
  try:B={f:ver.cert(L[f],F,C[k],32,48,returnpins=True)for f in NAMES}
  except AssertionError:continue
  if all(pair(B[f],B[h])for f,h in product(NAMES,NAMES)):done=True;break
 if done:continue
 # search genuinely common balance; intersect tests in both main alpha families.
 R=[{r[0]:r for r in wedge_rows(L[f],F)}for f in ('s0','s2')]
 rows=[]
 for U in R[0]:
  if U not in R[1]:continue
  x,y=R[0][U],R[1][U];test=sorted(set((v[1],v[2])for v in x[3])&set((v[1],v[2])for v in y[3]))
  if test:rows.append((U,x[1],x[2]+y[2],test))
 if not rows:hist['no shared tests']+=1;continue
 w=balanced(rows,sorted(F-{0}),len(L['s0'])+len(L['s2']))
 if not w:hist['no common balance']+=1;print('NOBAL',tuple(sorted(F)),flush=True);continue
 D=sum(r[2]*v for r,v in zip(rows,w))//(len(L['s0'])+len(L['s2']))
 data=[[(tuple(sorted(r[0])),v,r[3])for r,v in zip(rows,w)if v],D]
 try:B={f:ver.cert(L[f],F,data,32,48,returnpins=True)for f in NAMES}
 except AssertionError:hist['invalid variant']+=1;continue
 if all(pair(B[f],B[h])for f,h in product(NAMES,NAMES)):
  hist['new']+=1;out[','.join(map(str,sorted(F)))]=data;print('NEW',tuple(sorted(F)),flush=True)
 else:
  hist['mixed kernel']+=1;print('MIXED',tuple(sorted(F)),[(f,h)for f,h in product(NAMES,NAMES)if not pair(B[f],B[h])],flush=True)
print(hist,flush=True);json.dump(out,open('certcommon_extra.json','w'))
