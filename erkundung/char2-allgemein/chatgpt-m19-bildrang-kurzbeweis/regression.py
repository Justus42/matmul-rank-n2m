def dot(a,b):
    return (a&b).bit_count()%2
def cross(a,b):
    x=[(a>>i)&1 for i in range(3)]
    y=[(b>>i)&1 for i in range(3)]
    return sum(((x[(i+1)%3]*y[(i+2)%3]) ^
                (x[(i+2)%3]*y[(i+1)%3]))<<i for i in range(3))
def ev(q,u):
    a,b,c=[(u>>i)&1 for i in range(3)]
    mon=a+2*b+4*c+8*a*b+16*a*c+32*b*c
    return sum(dot((q>>(6*i))&63,mon)<<i for i in range(3))
points=range(1,8)
wall=local=bad=0
for q in range(1<<18):
    if q&(1|8|16): continue
    vals={u:ev(q,u) for u in points}
    err={u:cross(u,vals[u]) for u in points}
    S=[u for u in points if err[u]]
    if not S: wall+=1; continue
    if len(S)!=1: continue
    local+=1
    P=S[0]
    active=[N for N in points if dot(P,N) and
            sum(vals[U]==U for U in points if not dot(N,U))%2]
    bad+=int(len(active)!=2 or active[0]^active[1]!=err[P])
print(wall,local,bad)
assert (wall,local,bad)==(2,42,0)
