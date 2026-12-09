Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung durch Opus: `chatgpt-a9-r-hoechstens-sechs.md` (A₉, ρ = 3, r ≤ 6)

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. RS1, RS2 | trägt (Prosa und Rechenprobe der Kontraktion) | keine; Abhängigkeit von LR10 ausdrücklich als Eingang führen |
| 2. RS3, RS4, RS5 | trägt | keine; RS5-Obergrenze ist zusätzlich t − max(0, h − e) |
| 3. RS6 | trägt (Prosa; Zufallsproben über GF(4), GF(8) ohne Ausnahme) | Minimalität wird im Rang-zwei-Fall nicht gebraucht; die Aussage gilt für jede Menge von höchstens vier konkurrenten Geraden |
| 4. §1.4 Fallliste | trägt; „bei r ≤ 3 keine Einheitsrelation" folgt aus RS6 | Spalte „Träger höchstens" ist h + 1 = 8 − r, korrekt umgerechnet |
| 5. RS7 und §1.5 | trägt; Nichtübertragbarkeit von RE8 lässt sich verschärfen | bei dim C_Δ ≥ 3 gibt es zu jedem Punktpaar ein c ∈ C_Δ ∖ 0 mit b_P = b_Q (§5); fehlender Satz für (6,3,1) ist richtig gefasst, sollte aber als Ausschluss des Falls „alle drei g_H ≠ 0" formuliert werden, Unterfall g_E = 0 nennen |

Lesestand: `main` bei `1c66485`. Gelesen: `CLAUDE.md`; `claude/chatgpt-a9-r-hoechstens-sechs.md` ganz; `claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §0, §1.1, §1.4; `claude/chatgpt-a9-lambda-rho3.md` §3; `claude/chatgpt-a9-mischrelation.md` §1.3; `claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3 (alle unter `erkundung/char2-allgemein/`). Keine weitere Datei geöffnet, insbesondere nicht BW, DQ, OZ oder Prüfdateien. Kein eingeblendeter Projektkontext mit Befunden. Ein Rechenblock (unter einer Minute Laufzeit), keine Subagenten, keine Fremdmodelle.

**übernommen (Quelle)** — Rahmen wie in der Vorlage §0 (SC/FE, DQ, LR10, dim V∞ = 8, ker B = Fk, U′ der Dimension sieben, R = ker(F^Ω → U′) der Dimension drei). Diese Eingänge sind ungeprüft und werden hier nicht kontrolliert; insbesondere stützen sich RS2 und RS3 vollständig auf LR10 (`chatgpt-a9-lambda-rho3.md` §3), und die Aussage „mindestens fünf Punkte auf K" in §1.5 auf BW Rang 9, das ich nicht gelesen habe.

## 1. RS1, RS2

**hergeleitet (Prosa)** — RS1 nachgerechnet. Auf V gilt π₀A_i = π_{e_i} blockweise, weil π_n(P² ⊗ g) = n(P)·(P ⊗ g) und P₀ = 1; wegen Linearität darf man π_{e_i} danach auf den ganzen Tensor z_L = λa² ⊗ ν anwenden. Mit c_i = b_i + a_i b₀:

- (π_{e_i} + a_iπ₀)(a²) = (a_i + a_i a₀)a = 0, **Charakteristik 2** mit a₀ = 1;
- (π_{e_i} + a_iπ₀)(a⊗b + b⊗a) = (a_i b + b_i a) + a_i(b + b₀a) = c_i a, **Charakteristik 2** (a_i b hebt sich);
- (π_{e_i} + a_iπ₀)(b²) = (b_i + a_i b₀) b = c_i b.

T, N sind blocktreu und vertauschen mit A_i. Also v_L ∈ V∞ und Bv_L = (0, λa ⊗ ν, λb ⊗ ν) = (0, q_L, p_L). Ein Index i ∈ {1,2} mit c_i ≠ 0 existiert, weil b + b₀a nullte Koordinate null hat und wegen der Unabhängigkeit von a, b nicht verschwindet. Die Rechenprobe (Anhang, Teil „RS1") bestätigt die drei Kontraktionen über GF(4) und GF(8) in allen Proben.

**hergeleitet (Prosa)** — v_L ∈ U_L für L ∈ Λ: z_L hat nur Komponenten in den markierten Linien F P² ⊗ ν_L mit P ∈ L, A_i skaliert sie nur. U_L ∩ ker π₀ ist eindimensional: π₀ bildet Γ²(L) (Dimension drei) surjektiv auf L ab, sobald e₀|_L ≠ 0, also L nicht die Ferngerade ist (a₀ = 1); Kern ist F d² mit d ∈ L ∩ ker e₀. Da w_L ≠ 0 in demselben Schnitt liegt und v_L ≠ 0 (u_L ≠ 0), ist v_L ∈ F^× w_L. RS2 folgt dann aus R ∩ F^Λ = 0 (LR10). Die Identifikation V∞/Fk ≅ U′ ist richtig: Rang von B auf V∞ ist 8 − 1, Bild enthält die zehn u_L, die U′ aufspannen. Ebenso max(0, r − 5) ≤ dim(D⁺ ∩ W) ≤ 2 (k ∉ W bzw. dim(D⁺ + W) ≤ 8).

## 2. RS3, RS4, RS5

**hergeleitet (Prosa)** — h = dim U′ − dim U_Λ = 7 − r, wobei dim U_Λ = r nach RS2. G ist surjektiv, weil alle zehn u_L den Raum U′ spannen. p_O(R) ⊆ ker G ist klar; umgekehrt liegt für c ∈ ker G die äußere Summe in U_Λ und wird durch eindeutige Λ-Koeffizienten kompensiert; Injektivität von p_O ist LR10. dim C = (t + e) − h = (10 − r) − (7 − r) = 3. RS4 ist C ∩ F^I = ker(G|_{F^I}). Defekt-Einheitsrelation für H ⟺ C ∩ F^{H} ≠ 0 ⟺ g_H = 0. RS5: d ≥ h − e, da e weitere Spalten den Quotienten ergänzen, also dim C_Δ = t − d ≤ t − (h − e) = 3 und t − d ≥ t − h = 3 − e. Präziser gilt t − min(h, t) ≤ dim C_Δ ≤ t − max(0, h − e); das ändert nichts an der Vorlage.

**hergeleitet (Prosa)** — Die weiteren Aussagen in §1.2 (Auswahl von h + 1 bzw. d + 1 Geraden trägt eine Relation; t = h + 3 − e ≥ h + 1 wegen e ≤ 2; H aktiv in irgendeiner Relation ⟺ g_H im Spann der übrigen Spalten; minimaler Träger = minimal abhängiger Spaltensatz mit eindimensionalem Kern ohne Nullkoordinate, Größe ≤ h + 1) sind elementare Matroid-Aussagen und korrekt. Die Unterscheidung „Träger in I" gegen „Träger genau I" ist sachgerecht; über GF(2) etwa kann ein Kern positiver Dimension ohne Vektor voller Trägerung sein.

## 3. RS6

**hergeleitet (Prosa)** — Rang drei der vier ν_L: Der Relationsraum der ν_L ist Fμ. Für jedes Funktional φ auf F⁶ liegt (c_Lφ(x_L))_L in Fμ, x_L = λ_L(a_L, b_L). Da c_L ≠ 0 und x_L ≠ 0, ist μ_L ≠ 0 für alle L; also c_L x_L/μ_L ist ein gemeinsamer Vektor y, und die Rahmenpaare sind proportional, Widerspruch. Die Minimalität wird nur für c_L ≠ 0 benutzt. Richtig.

**hergeleitet (Prosa)** — Rang zwei: Die 3×3-Minoren der ν-Matrix sind die Quadrate der Minoren der n-Matrix (**Charakteristik 2:** det(A^[2]) = det(A)², Frobenius ist Ringhomomorphismus, Vorzeichen entfallen); also haben die n_L Rang zwei und die vier Geraden gehen durch einen Punkt Q (auch Fernpunkt). Mit n_L = s_L n′ + t_L n″ in Q^⊥ ist L/FQ ⊂ F³/FQ die Richtung (t_L, s_L) (**Charakteristik 2:** statt (t_L, −s_L)), und mindestens eines von ā_L, b̄_L ist nichtnull, weil a_L, b_L die Ebene L ⊋ FQ spannen. ν_L = s_L² n′^[2] + t_L² n″^[2]; n′^[2], n″^[2] sind unabhängig (2×2-Minoren quadrieren sich). Projizierte Paarzeile = (α_L m_L, β_L m_L) mit m_L = (t_L s_L², t_L³, s_L³, s_L t_L²), (α_L, β_L) ≠ 0. Vier verschiedene Punkte (t_L : s_L) haben unabhängige Auswertungsvektoren binärer Kubiken. Also c_Lα_L = c_Lβ_L = 0, c_L = 0. Das Argument braucht weder FE noch [a_L] ≠ Q noch Q als Y-Punkt. Es braucht auch keine Minimalität: Je höchstens vier konkurrente Paarzeilen sind unabhängig.

**hergeleitet (Prosa)** — Daraus: Jede Relation hat mindestens fünf aktive Ω-Geraden, j ≥ 5 − r, und j ≥ 1 wegen LR10. RS6 korrekt.

**hergeleitet (Prosa)** — Rechenblock (Anhang). Über GF(4) (4000 Proben) und GF(8) (6000 Proben) je vier zufällige verschiedene Geraden durch einen zufälligen Punkt Q, davon etwa 30 % mit Q im Unendlichen und etwa die Hälfte der affinen Fälle mit a_L = Q für alle vier Geraden, λ_L zufällig ≠ 0. Ergebnis: Paarzeilenrang stets 4. Gegenproben: (i) in den Fällen a_L = Q haben die bloßen q-Zeilen stets Rang 2. Das bestätigt, dass die Paarzeile und nicht die q-Zeile nötig ist. (ii) Eine eingepflanzte Abhängigkeit wird stets erkannt (Rang 3). (iii) Für 150 Proben über GF(4) bestätigt die vollständige Aufzählung aller 255 Koeffizientenvektoren den Eliminationsrang. (iv) Vier allgemeine Geraden (Rang drei oder zwei der ν) liefern ebenfalls stets Rang 4. Das ist eine Stichprobe, kein Ersatz für die Prosa.

## 4. Fallliste §1.4

**hergeleitet (Prosa)** — Die zwanzig Tripel (r ≤ 6, r + t + e = 10, e ≤ 2, e = 2 ⇒ r ≤ 5) zerfallen in 3 + 4 + 3 + 4 + 2 + 4, wie in der Tabelle. Die Spalte „Träger höchstens" ist h + 1 = 8 − r, also t − 2, t − 1, t für e = 0, 1, 2. Die Spalte „dim C_Δ mindestens" ist 3 − e, bei e = 0 exakt 3. „Bei r ≤ 3 ausgeschlossen" folgt aus RS6 (eine Einheitsrelation hätte höchstens 1 + r ≤ 4 aktive Geraden); für r ≤ 2 genügte schon der Hilfssatz aus ZA §1.4, für r = 3 wird die neue Viererstufe wirklich gebraucht. Dies gilt auch für Ausnahme-Einheitsrelationen. Für r = 4, 5, 6 ist „bedingt, nicht erzwungen" die richtige Lesart; RS6 verlangt dort mindestens vier aktive Λ-Geraden.

**hergeleitet (Prosa)** — Das abstrakte Gegenbeispiel (h Basisspalten, drei weitere gleich der ersten) hat Kern der Dimension drei ohne Koordinatenachse; richtig, und richtig als Kontrolle der Schlussform, nicht als Gegenmodell gekennzeichnet.

## 5. RS7, RE8-Übertragung und fehlender Satz

**hergeleitet (Prosa)** — Unter einer Defekt-Einheit für H (c_E = 0, c_{H′} = 0 für H′ ≠ H) ist b_P(c) = c_H s_H F_{H,P}(x)/n_H(P) wie bei t = 1; der Beweis von RE8 (`chatgpt-a9-rho3-ersatz.md` §3) verwendet nur diesen einen Term. Die Übertragung „höchstens ein P ∈ K ohne aktive Λ-Markierung" ist korrekt. Die Zahl fünf bzw. sieben stammt aus BW und ist hier nicht kontrolliert.

**hergeleitet (Prosa)** — Die Nichtübertragbarkeit von RE8 auf mehrere Defektterme lässt sich verschärfen: b_P(c) − b_Q(c) hängt linear nur von den Defektkoeffizienten ab und liegt in F[x]_{≤1}, einem zweidimensionalen Raum. Ist dim C_Δ ≥ 3 (also stets bei e = 0, nach RS5), gibt es daher zu **jedem** Paar P ≠ Q in K ein c ∈ C_Δ ∖ 0 mit b_P(c) = b_Q(c). Das ist keine Deckungslücke im Sinne von RE9, denn a_P(c) und a_Q(c) müssen nicht verschwinden, schließt aber jede Fassung „P ↦ b_P(c) injektiv für alle c ∈ C_Δ" aus. Rechenprobe: Für je 300 zufällige Paare affiner Defektgeraden über GF(4) und GF(8) gibt es im Einzelterm keine Kollision (bestätigt RE8), aber für jede der 600 Konfigurationen ein Punktpaar, an dem eine Kombination beider Terme mit beiden Koeffizienten ≠ 0 kollidiert. RS7 selbst (Plus statt Minus, **Charakteristik 2**) stimmt mit RE6 überein.

**hergeleitet (Prosa)** — Fehlender Satz für (6,3,1): h = 1, die vier Quotientenspalten sind Skalare g_{H₁}, g_{H₂}, g_{H₃}, g_E, nicht alle null. Die Fassung der Vorlage („mindestens ein v_H ∈ Fk + W, andernfalls den Teilfall ausschließen") ist inhaltlich richtig, aber als Disjunktion tautologisch. Schärfer: **Zu zeigen ist, dass im Tripel (6,3,1) unter SC/FE, DQ, LR10 und RE der Fall g_{H₁}g_{H₂}g_{H₃} ≠ 0 unmöglich ist.** Dann ist C_Δ die Ebene {Σ g_H c_H = 0} in F³ ohne Achsenvektor. Der Unterfall g_E = 0 (Ausnahme-Einheitsrelation mit mindestens vier aktiven Λ-Geraden nach RS6) sollte dabei getrennt genannt werden, weil er eine zusätzliche Relation liefert, die ZA §1.4 nicht brauchte. Die Übersetzung über die Bijektion V∞ → X_E (ZA1 mit d_E = 8) ist korrekt: g_H = 0 ⟺ die Projektion von v_H auf X_E liegt im siebendimensionalen Spann der Projektionen von k und den w_L.

**offen** — Ob der Fall g_{H₁}g_{H₂}g_{H₃} ≠ 0 geometrisch ausgeschlossen werden kann. Ich habe dafür keinen Satz aus der gelesenen Positivliste.

## Anhang: Code und Rohausgabe

Aufruf `python3 -I rs6.py 1`, Laufzeit etwa 17 s.

```python
# Random checks over GF(2^k) for RS1 contraction identity, RS6 (four pair rows), RE8 transfer.
import random, itertools, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
MOD={2:0b111,3:0b1011}
class GF:
    def __init__(s,k):
        s.k=k; s.q=1<<k; s.m=MOD[k]
        s.mul_t=[[s._mul(a,b) for b in range(s.q)] for a in range(s.q)]
        s.inv_t=[0]+[next(b for b in range(1,s.q) if s.mul_t[a][b]==1) for a in range(1,s.q)]
    def _mul(s,a,b):
        r=0
        while b:
            if b&1: r^=a
            b>>=1; a<<=1
            if a&s.q: a^=s.m
        return r
    def mul(s,a,b): return s.mul_t[a][b]
    def inv(s,a): return s.inv_t[a]
def rank(F,rows):
    M=[r[:] for r in rows]; rk=0; ncol=len(M[0])
    for c in range(ncol):
        p=next((i for i in range(rk,len(M)) if M[i][c]),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; iv=F.inv(M[rk][c])
        M[rk]=[F.mul(iv,x) for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]:
                f=M[i][c]; M[i]=[x^F.mul(f,y) for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
def brute_dep(F,rows):  # Gegenprobe: enumerate all nonzero coefficient vectors
    n=len(rows); L=len(rows[0])
    for c in itertools.product(range(F.q),repeat=n):
        if any(c):
            s=[0]*L
            for ci,r in zip(c,rows):
                if ci: s=[x^F.mul(ci,y) for x,y in zip(s,r)]
            if not any(s): return True
    return False
def dot(F,u,v):
    s=0
    for a,b in zip(u,v): s^=F.mul(a,b)
    return s
def sc(F,a,v): return [F.mul(a,x) for x in v]
def add(u,v): return [x^y for x,y in zip(u,v)]
def cross(F,u,v): return [F.mul(u[1],v[2])^F.mul(u[2],v[1]),F.mul(u[2],v[0])^F.mul(u[0],v[2]),F.mul(u[0],v[1])^F.mul(u[1],v[0])]
def rnz(F): return random.randrange(1,F.q)
def rvec(F): 
    while True:
        v=[random.randrange(F.q) for _ in range(3)]
        if any(v): return v
def proj_eq(F,u,v): return not any(cross(F,u,v))
def frob(F,n): return [F.mul(x,x) for x in n]
def tens(F,x,y): return [F.mul(a,b) for a in x for b in y]
def line_frame(F,n,Q=None,force_aQ=False):
    # points of line ker n: a with a0=1, b independent; optionally a=Q
    pts=[]
    while True:
        if force_aQ:
            a=Q
        else:
            a=rvec(F)
            if dot(F,n,a) or a[0]==0: continue
            a=sc(F,F.inv(a[0]),a)
        b=rvec(F)
        if dot(F,n,b) or proj_eq(F,a,b): continue
        return a,b
def pair_row(F,n,a,b,lam):
    nu=frob(F,n)
    return sc(F,lam,tens(F,a,nu)+tens(F,b,nu))
def q_row(F,n,a,lam): return sc(F,lam,tens(F,a,frob(F,n)))
stats={}
def bump(k,v=1): stats[k]=stats.get(k,0)+v
for k in (2,3):
    F=GF(k)
    for trial in range(4000 if k==2 else 6000):
        # --- concurrent case: Q affine or at infinity
        inf = random.random()<0.3
        while True:
            Q=rvec(F)
            if inf: Q[0]=0
            if any(Q): break
        if Q[0]: Q=sc(F,F.inv(Q[0]),Q)
        # basis of Q-perp
        normals=[]
        tries=0
        while len(normals)<4 and tries<500:
            tries+=1
            n=rvec(F)
            if dot(F,n,Q): continue
            if proj_eq(F,n,[1,0,0]): continue    # line at infinity has no affine a
            if any(proj_eq(F,n,m) for m in normals): continue
            normals.append(n)
        if len(normals)<4: bump(f'k{k}_conc_skip'); continue
        aQ = (Q[0]!=0) and random.random()<0.5
        rows=[];qrows=[]
        for n in normals:
            a,b=line_frame(F,n,Q,force_aQ=aQ)
            lam=rnz(F)
            rows.append(pair_row(F,n,a,b,lam)); qrows.append(q_row(F,n,a,lam))
        assert rank(F,[frob(F,n) for n in normals])==2
        r=rank(F,rows)
        bump(f'k{k}_conc_total'); bump(f'k{k}_conc_rank{r}')
        if aQ: bump(f'k{k}_conc_aQ'); bump(f'k{k}_conc_aQ_qrank{rank(F,qrows)}')
        if inf: bump(f'k{k}_conc_Qinf')
        if k==2 and trial<150:
            d=brute_dep(F,rows); bump(f'k2_brute_dep_{d}')
            assert d==(r<4)
        # --- generic case (any four distinct lines)
        normals=[]
        while len(normals)<4:
            n=rvec(F)
            if proj_eq(F,n,[1,0,0]) or any(proj_eq(F,n,m) for m in normals): continue
            normals.append(n)
        rows=[]
        for n in normals:
            a,b=line_frame(F,n); rows.append(pair_row(F,n,a,b,rnz(F)))
        rn=rank(F,[frob(F,n) for n in normals])
        r=rank(F,rows); bump(f'k{k}_gen_nurank{rn}_rank{r}')
        # --- negative control: plant a dependency
        c=[rnz(F) for _ in range(3)]
        planted=add(add(sc(F,c[0],rows[0]),sc(F,c[1],rows[1])),sc(F,c[2],rows[2]))
        bump(f'k{k}_planted_rank{rank(F,rows[:3]+[planted])}')
    # --- RS1 contraction identity on tensors: (pi_{e_i}+a_i pi_0) applied to a^2, ab+ba, b^2
    for trial in range(2000):
        n=rvec(F)
        if proj_eq(F,n,[1,0,0]): continue
        a,b=line_frame(F,n)
        cc=[b[i]^F.mul(a[i],b[0]) for i in range(3)]
        i=next(j for j in (1,2) if cc[j])
        def contr(e,x,y):  # contraction of symmetric x(.)y with vector e: e(x) y
            return sc(F,dot(F,e,x),y)
        ei=[0,0,0]; ei[i]=1; e0=[1,0,0]
        op=lambda x,y: add(contr(ei,x,y),sc(F,a[i],contr(e0,x,y)))
        sym=lambda x,y: add(op(x,y),op(y,x)) if x!=y else op(x,y)
        ok = (not any(op(a,a))) and sym(a,b)==sc(F,cc[i],a) and op(b,b)==sc(F,cc[i],b)
        bump(f'k{k}_RS1_{ok}')
    # --- RE8 transfer: two defect terms, look for P!=Q with dependent difference vectors
    for trial in range(300):
        Hs=[]
        while len(Hs)<2:
            n=rvec(F)
            if proj_eq(F,n,[1,0,0]) or any(proj_eq(F,n,m[0]) for m in Hs): continue
            a,b=line_frame(F,n)
            cc=[b[j]^F.mul(a[j],b[0]) for j in range(3)]
            i=next(j for j in (1,2) if cc[j])
            Hs.append((n,a,b,i,cc[i]))
        pts=[[1,x,y] for x in range(F.q) for y in range(F.q)]
        pts=[P for P in pts if all(dot(F,H[0],P) for H in Hs)]
        def f(H,P):
            n,a,b,i,ci=H; den=F.inv(F.mul(ci,dot(F,n,P))); t=P[i]^a[i]
            return (F.mul(den,ci^F.mul(b[0],t)), F.mul(den,t))  # (const, x-coeff)
        single_coll=0; two_coll=0
        for P,Qp in itertools.combinations(pts,2):
            d=[tuple(x^y for x,y in zip(f(H,P),f(H,Qp))) for H in Hs]
            if not any(d[0]) or not any(d[1]): single_coll+=1; continue
            if F.mul(d[0][0],d[1][1])==F.mul(d[0][1],d[1][0]): two_coll+=1
        bump(f'k{k}_RE8_single_collisions',single_coll); bump(f'k{k}_RE8_configs_with_twoterm_collision',int(two_coll>0)); bump(f'k{k}_RE8_configs')
for kk in sorted(stats): print(kk,stats[kk])
```

Rohausgabe:

```
k2_RE8_configs 300
k2_RE8_configs_with_twoterm_collision 300
k2_RE8_single_collisions 0
k2_RS1_True 1922
k2_brute_dep_False 150
k2_conc_Qinf 1233
k2_conc_aQ 1062
k2_conc_aQ_qrank2 1062
k2_conc_rank4 4000
k2_conc_total 4000
k2_gen_nurank2_rank4 72
k2_gen_nurank3_rank4 3928
k2_planted_rank3 4000
k3_RE8_configs 300
k3_RE8_configs_with_twoterm_collision 300
k3_RE8_single_collisions 0
k3_RS1_True 1974
k3_conc_Qinf 1809
k3_conc_aQ 1799
k3_conc_aQ_qrank2 1799
k3_conc_rank4 6000
k3_conc_total 6000
k3_gen_nurank2_rank4 45
k3_gen_nurank3_rank4 5955
k3_planted_rank3 6000
```
