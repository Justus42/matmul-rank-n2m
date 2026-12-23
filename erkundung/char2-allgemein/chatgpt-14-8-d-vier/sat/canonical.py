exec(open('formal.py').read().split('c=Counter()')[0])
def rank1(L):
 rows=[sum(((L>>(2*(3*h+i)))&3)<<(2*h) for h in range(5)) for i in range(3)]
 if m.rank(rows)!=1:return None
 w=next(x for x in rows if x)
 p=0
 for i,x in enumerate(rows):
  a=next(j for j in range(4) if m.mul(j,w)==x);p|=a<<(2*i)
 a=next((p>>(2*i))&3 for i in range(3) if p>>(2*i)&3)
 p=m.mul(m.inv(a),p)
 return p
def projective(bs):
 S=[0]
 for x in bs:
  yield from (x^y for y in S)
  S += [m.mul(a,x)^y for a in range(1,4) for y in S[:len(S)]]
cnt=Counter()
for ln in open('joint-high.txt'):
 *v,B,d=map(int,ln.split())
 st=calc(v,d)
 if d!=2 or st[3]!=4:continue
 X=[]
 for p,r in enumerate(v,1):
  ls=m.null(m.extend({},[(r>>(10*j))&1023 for j in range(5) if (r>>(10*j))&1023]),5)
  X.append([sum(((l>>(2*h))&3)<<(2*(3*h+i)) for h in range(5) for i in range(3) if p>>i&1) for l in ls])
 L0=[];pts=[]
 for i,p in enumerate(range(1,8)):
  L=m.null(m.extend({},[x for j,xs in enumerate(X) if j!=i for x in xs]),15)
  if len(L)>1:
   pts += [p]*(len(L)-1);L0+=L
 bs=list(m.extend({},L0).values());assert len(bs)==3
 Rs=[r for x in projective(bs) if (r:=rank1(x)) is not None]
 pp=tuple(sorted(Rs))
 assert len(Rs)==3 and m.rank(Rs)==3 and all(not (x&42) for x in Rs)
 a,b=[sum(m.gf_dot(m.pack(p),r)<<i for i,r in enumerate(Rs)) for p in pts]
 cnt[tuple(sorted((a.bit_count(),b.bit_count()))),a==b]+=1
print(cnt)
