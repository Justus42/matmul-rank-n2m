exec(open('formal.py').read().split('c=Counter()')[0])
mon3=[(i,j,k) for i in range(3) for j in range(i,3) for k in range(j,3)]
def mult3(L,a):
 out=0
 for h in range(5):
  for i,t in enumerate(mon):
   for j in range(3):
    if a>>j&1:out^=((L>>(2*(6*h+i)))&3)<<(2*(10*h+mon3.index(tuple(sorted((*t,j))))))
 return out
R3=[mult3(l,1<<i) for l in R2 for i in range(3)]
cnt=Counter()
for ln in open('joint-high.txt'):
 *v,B,d=map(int,ln.split())
 st=calc(v,d)
 if d!=2 or st[3]!=4:continue
 X=[]
 for p,r in enumerate(v,1):
  ls=m.null(m.extend({},[(r>>(10*j))&1023 for j in range(5) if (r>>(10*j))&1023]),5)
  X.append([sum(((l>>(2*h))&3)<<(2*(3*h+i)) for h in range(5) for i in range(3) if p>>i&1) for l in ls])
 E=[]
 for i,p in enumerate(range(1,8)):
  L=m.null(m.extend({},[x for j,xs in enumerate(X) if j!=i for x in xs]),15)
  for l in L:
   for a in m.Vs[p]:E.append(mult(l,a))
 rk=m.rank(R3+[mult3(e,1<<i) for e in E for i in range(3)])-m.rank(R3)
 cnt[st[2],12-rk]+=1
print(cnt)
