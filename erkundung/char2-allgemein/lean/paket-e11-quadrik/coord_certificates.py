# Außerhalb der Stufen, ungeprüft, kein Status.
# Generator for the theorem `coord` in E11Quadrik.lean (rank 13 on a plane, Astra §3).
# For each of the seven binary zeros i0 it lists the nonzero linear conditions on the
# 18 unknowns alpha, beta, solves each of the 18 target identities as a combination of the
# conditions over GF(2), and writes `linear_combination` certificates; the integer remainder
# (an even multiple) is absorbed by `h2 : (2 : K) = 0`.
# Usage: python3 coord_certificates.py OUT.lean   (needs sympy)
import sympy as sp
pts=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
A=[[sp.Symbol(f"a{n}{k}") for k in range(3)] for n in range(3)]
B=[[sp.Symbol(f"b{n}{k}") for k in range(3)] for n in range(3)]
allv=[A[n][k] for n in range(3) for k in range(3)]+[B[n][k] for n in range(3) for k in range(3)]
def leanv(s):
    s=str(s); return f"{'α' if s[0]=='a' else 'β'} {s[1]} {s[2]}"
def crs(u,v): return [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
def basis(i0):
    p=pts[i0]; d=max(k for k in range(3) if p[k]==1); a,b=[k for k in range(3) if k!=d]
    r0=[0,0,0]; r1=[0,0,0]; r0[a]=1; r1[b]=1; r0[d]=p[a]; r1[d]=p[b]
    return a,b,d,r0,r1
def vec(poly):
    P=sp.Poly(sp.expand(poly),*allv)
    return [int(P.coeff_monomial(v)) for v in allv], int(P.coeff_monomial(1))
def gf2solve(eqs, goal):
    # eqs: list of (name, intvec); find subset xor = goal mod 2
    n=len(allv)
    rows=[([x%2 for x in v], {nm}) for nm,v in eqs]
    basis_={}
    for v,s in rows:
        v=v[:]; s=set(s)
        for c in range(n):
            if v[c] and c in basis_:
                bv,bs=basis_[c]; v=[x^y for x,y in zip(v,bv)]; s^=bs
        piv=next((c for c in range(n) if v[c]),None)
        if piv is not None:
            # reduce existing
            for c2,(bv,bs) in list(basis_.items()):
                if bv[piv]:
                    basis_[c2]=([x^y for x,y in zip(bv,v)], bs^s)
            basis_[piv]=(v,s)
    g=[x%2 for x in goal]; s=set()
    for c in range(n):
        if g[c]:
            if c not in basis_: return None
            bv,bs=basis_[c]; g=[x^y for x,y in zip(g,bv)]; s^=bs
    assert not any(g)
    return s
def fmt(poly):
    poly=sp.expand(poly)
    if poly==0: return "0"
    terms=[]
    for v in allv:
        c=poly.coeff(v)
        if c!=0: terms.append((int(c),leanv(v)))
    s=""
    for c,v in terms:
        if s=="": s=(f"{v}" if c==1 else f"-{v}" if c==-1 else f"{c} * {v}")
        else: s+= (f" + {v}" if c==1 else f" - {v}" if c==-1 else (f" + {c} * {v}" if c>0 else f" - {-c} * {v}"))
    return s
out=[]
for i0 in range(7):
    a,b,d,r0,r1=basis(i0); p=pts[i0]
    eqs=[]; hyps=[]
    for i in range(7):
        P=pts[i]
        Ga=[sum(P[k]*A[n][k] for k in range(3)) for n in range(3)]
        Gb=[sum(P[k]*B[n][k] for k in range(3)) for n in range(3)]
        C0=crs(P,Ga); C1=crs(P,Gb)
        R0=sum(P[k]*r0[k] for k in range(3)); R1=sum(P[k]*r1[k] for k in range(3))
        if i==i0:
            assert R0%2==0 and R1%2==0
            for m in range(3):
                for e,C in ((0,C0[m]),(1,C1[m])):
                    if sp.expand(C)!=0:
                        nm=f"z{m}{e}"; eqs.append((nm,vec(C)[0],C)); hyps.append((nm,f"(hB {m}).{e+1}"))
        else:
            for m in range(3):
                poly=sp.expand(C0[m]*R1-C1[m]*R0)
                if poly!=0:
                    nm=f"e{i}{m}"; eqs.append((nm,vec(poly)[0],poly)); hyps.append((nm,f"hA {i} {m}"))
    f0=A[b][b]; f1=B[a][a]
    mu=[A[n][a]-(f0 if n==a else 0) for n in range(3)]
    goals=[]
    for n in range(3):
        for k in range(3):
            ga=A[n][k]-((f0 if n==k else 0)+mu[n]*r0[k])
            gb=B[n][k]-((f1 if n==k else 0)+mu[n]*r1[k])
            certs=[]
            for g in (ga,gb):
                s=gf2solve([(nm,v) for nm,v,_ in eqs], vec(g)[0])
                assert s is not None, (i0,n,k)
                comb=sum(dict((nm,pl) for nm,_,pl in eqs)[nm] for nm in s)
                Q=sp.expand(g-comb)
                Qh=sp.expand(Q/2)
                assert all(c.is_integer for c in sp.Poly(Qh,*allv).coeffs()) if Qh!=0 else True
                cert=" + ".join(sorted(s)) if s else "0"
                if Qh!=0: cert+=f" + ({fmt(Qh)}) * h2"
                certs.append(cert)
            goals.append(certs)
    out.append((i0,a,b,d,r0,r1,hyps,f0,f1,mu,goals))
# emit lean
L=[]
L.append("theorem coord (h2 : (2 : K) = 0) (i0 : Fin 7) (α β : Fin 3 → Fin 3 → K)")
L.append("    (hA : ∀ i m, crs (bpt K i) (fun n => ∑ k, bpt K i k * α n k) m * (∑ k, bpt K i k * rho1 K i0 k) =")
L.append("      crs (bpt K i) (fun n => ∑ k, bpt K i k * β n k) m * (∑ k, bpt K i k * rho0 K i0 k))")
L.append("    (hB : ∀ m, crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * α n k) m = 0 ∧")
L.append("      crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * β n k) m = 0) :")
L.append("    ∃ f₀ f₁ : K, ∃ μ : Fin 3 → K, ∀ n k, α n k = (if n = k then f₀ else 0) + μ n * rho0 K i0 k ∧")
L.append("      β n k = (if n = k then f₁ else 0) + μ n * rho1 K i0 k := by")
L.append("  fin_cases i0")
for (i0,a,b,d,r0,r1,hyps,f0,f1,mu,goals) in out:
    L.append(f"  · -- zero at binary point {i0}, basis indices {a}, {b}")
    for nm,src in hyps:
        L.append(f"    have {nm} := {src}")
    L.append("    simp only [SIMPSET] at " + " ".join(nm for nm,_ in hyps))
    mus=", ".join(fmt(x) for x in mu)
    L.append(f"    refine ⟨{leanv(f0)}, {leanv(f1)}, ![{mus}], fun n k => ?_⟩")
    L.append("    fin_cases n <;> fin_cases k")
    for (ca,cb) in goals:
        ta = "ring" if ca == "0" else f"linear_combination {ca}"
        tb = "ring" if cb == "0" else f"linear_combination {cb}"
        L.append(f"    · exact ⟨by simp only [GSET]; {ta},")
        L.append(f"        by simp only [GSET]; {tb}⟩")
txt="\n".join(L)
txt=txt.replace("SIMPSET","crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub")
txt=txt.replace("GSET","rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte")
import sys
open(sys.argv[1] if len(sys.argv) > 1 else "coord.lean", "w").write(txt + "\n")
# tables
print("ia", [o[1] for o in out]); print("ib",[o[2] for o in out])
print("rho0", [o[4] for o in out]); print("rho1",[o[5] for o in out])
print(len(L))


# Rank check: per zero i0, number of conditions and their rank over GF(2) (expected 24, 13).
def rank_check():
    pts=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
    def crs(u,v): return [ [ (u[1]*v[2][j]-u[2]*v[1][j]) for j in range(18)], [ (u[2]*v[0][j]-u[0]*v[2][j]) for j in range(18)], [(u[0]*v[1][j]-u[1]*v[0][j]) for j in range(18)]]
    def rank2(rows):
        rows=[[x%2 for x in r] for r in rows]; r=0
        for c in range(18):
            p=next((i for i in range(r,len(rows)) if rows[i][c]),None)
            if p is None: continue
            rows[r],rows[p]=rows[p],rows[r]
            for i in range(len(rows)):
                if i!=r and rows[i][c]: rows[i]=[x^y for x,y in zip(rows[i],rows[r])]
            r+=1
        return r
    def idx(e,n,k): return e*9+n*3+k
    for i0 in range(7):
        p=pts[i0]; d=max(k for k in range(3) if p[k]); a,b=[k for k in range(3) if k!=d]
        r0=[0]*3; r1=[0]*3; r0[a]=1; r1[b]=1; r0[d]=p[a]; r1[d]=p[b]
        eqs=[]
        for P in pts:
            G=[[ [0]*18 for _ in range(3)] for e in range(2)]
            for e in range(2):
                for n in range(3):
                    for k in range(3): G[e][n][idx(e,n,k)]+=P[k]
            C0=crs(P,G[0]); C1=crs(P,G[1])
            R0=sum(P[k]*r0[k] for k in range(3)); R1=sum(P[k]*r1[k] for k in range(3))
            for m in range(3):
                if R0%2==0 and R1%2==0: eqs+= [C0[m],C1[m]]
                else: eqs.append([x*R1-y*R0 for x,y in zip(C0[m],C1[m])])
        print(i0,len(eqs),rank2(eqs))

rank_check()
