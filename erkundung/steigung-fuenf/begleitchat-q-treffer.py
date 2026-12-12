"""Independent check of the F_3 hit with l = 8 from codex-epsilon.md (C7): ranks of R, W, P_i, Q, epsilon, sigma, and (a_u, b_u) for every term. Run from the repository root after the Codex report is on main."""
P=3
L=[l.split() for l in (l for l in open('erkundung/steigung-fuenf/codex-epsilon.md').read().split('HIT F 3 ell m P W T eps sig 8 8')[1].splitlines()[1:9]) if l[0].isdigit()]
T=[[list(map(int,x)) for x in l[1:]] for l in L]
def rank(rows):
  a=[[x%P for x in r] for r in rows];k=0
  for j in range(len(a[0]) if a else 0):
    p=next((i for i in range(k,len(a)) if a[i][j]),None)
    if p is None: continue
    a[k],a[p]=a[p],a[k];iv=pow(a[k][j],P-2,P);a[k]=[x*iv%P for x in a[k]]
    for i in range(len(a)):
      if i!=k and a[i][j]: t=a[i][j];a[i]=[(x-t*y)%P for x,y in zip(a[i],a[k])]
    k+=1
  return k
o=lambda x,y:[a*b for a in x for b in y]
ad=lambda u,v,s=1:[(a+s*b)%P for a,b in zip(u,v)]
P1=[o(g,s) for g,h,r,s in T];P2=[o(h,r) for g,h,r,s in T];P3=[o(ad(g,h),ad(r,s,-1)) for g,h,r,s in T];Q=[o(g,r) for g,h,r,s in T]
W=P1+P2+P3;R=[r for g,h,r,s in T]+[s for g,h,r,s in T]
l=len(T);dR,dW=rank(R),rank(W)
print('l',l,'R',dR,'W',dW,'P',rank(P1),rank(P2),rank(P3),'Q',rank(Q),'W+Q',rank(W+Q),'eps',l+dR-dW,'sig',3*dR-dW-l)
for u in range(l):
  Wu=[P1[u],P2[u],P3[u]];Wo=[v for t in range(l) if t!=u for v in (P1[t],P2[t],P3[t])]
  Ru=[T[u][2],T[u][3]];Ro=[v for t in range(l) if t!=u for v in (T[t][2],T[t][3])]
  a=rank(Ru)+rank(Ro)-rank(Ru+Ro);b=rank(Wu)+rank(Wo)-rank(Wu+Wo)
  print(u,(a,b),end=' ')
print()
