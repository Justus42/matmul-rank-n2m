Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Q12 und Q13 (Operatorstarrheit II, §3) und ihrer Verwendung in `opus-a10-g1.md`

**Übernommen (Auftrag).** Leser: Claude Code (Opus) nach [auftrag-opus-gegenlesung-q12-q13.md](auftrag-opus-gegenlesung-q12-q13.md). Lesestand ist `main` bei `c5a0c96a5d106880e9881e785b8adfde66a8bce9` (Merge #1508). Gelesen habe ich `CLAUDE.md`, den Auftrag, [Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) (GO) §0 und §3 ganz, [A-Familie](chatgpt-a-familie-9-11.md) (AF) §0, §1.1–1.3, §3.1–3.4 und §6.1 (auf diese verweist GO §3), aus [Opus, G1](opus-a10-g1.md) (G1) §§0–5 und §10, aus [Opus, I₁](opus-a10-i1.md) (I1) §1 und §3.2 (dort steht Lemma Q, auf das G1 sich beruft). Für den Begriff K35a habe ich nur die Zitate im Repo gesucht, die Quelle selbst nicht gelesen. Keine Fremdmodelle, keine Subagenten. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 0. Urteil

| Punkt | Urteil | Begründung, kurz |
|---|---|---|
| 1. Q12: S_η ≅ {L̄ : R̄_form L̄ = 0} | **trägt** | Die Abbildung f ↦ L̄ ist wohldefiniert, injektiv und surjektiv. Benutzt wird nur AF (6). Charakteristik und Lage von η spielen keine Rolle, auch η = L₀ nicht (§1.1). |
| 1′. Folgerung S_{L₀} = 0 bei A₁₀, L = 17 (GO §3, erster Spiegelstrich) | **trägt mit Lücke** | Nach Q12 gilt S_{L₀} ≠ 0 genau dann, wenn F̄ ∈ F·X̄^[2] auf L₀ (hergeleitet, Kontrollrechnung §4). Das schließt AF §6.1 über D ≢ 0 und K35a aus. GO übernimmt das, und hier ist es auch nicht gegengelesen (§1.2). |
| 2. Q13: dim X_P − dim D_P ≤ #{ω : P ∈ L_ω, η(a_ω) ≠ 0} + dim S_η | **trägt** | Folgt aus der Definition von S_η allein, ohne Q12. Eingänge sind A_{n_ω} z_ω ∈ D, die Blockzerlegung und der Y-Spann. Der erste ist hier nachgerechnet (§2). |
| 3. Verwendung in G1 (Lemma Q, Satz 4) | **trägt mit Lücke** | Lemma Q folgt aus dem Beweis von Q13 (sogar schärfer, §3.1). η geht in G1 immer durch den Blockpunkt, Charakteristik 2 ist offen vorausgesetzt. Lücke: G1 §1 übernimmt „S_η = 0 auch für η = L₀“, ohne die Abhängigkeit von AF §6.1 und K35a zu nennen (§3.3). |

**Hergeleitet.** Ich habe keinen Fehler gefunden. Bei den beiden Lücken ist eine Voraussetzung nicht benannt, die Schlussweise selbst stimmt. Die Abbruchregel kam nicht zur Anwendung.

## 1. Punkt 1: Q12

### 1.1 Die Identifikation

**Übernommen (AF §1.1, §3.1).** 𝓜₂ = (H⊗𝒫₂) ⊕ (G₀⊗𝒫₁), 𝓜₃ = (H⊗𝒫₃) ⊕ (G₀⊗𝒫₂). Die Auswertung ist punktweise: (h⊗p)(t) = p(a(t))·h(t). Ihr Bild auf 𝓜₂ ist S ⊂ F^{Ω∪Y}, auf 𝓜₃ ist es C. 𝓡 = ker(𝓜₂ → S) hat die Dimension t, und R_form ist die Spaltenmatrix einer Basis von 𝓡. AF (6): ker(𝓜₃ → C) = 𝒫₁𝓡, und 𝒫₁⊗𝓡 → 𝓜₃ ist injektiv. S_η ist der Raum der f ∈ S mit f(t) = 0, wo η(a(t)) ≠ 0 ist, über alle Stellen.

**Hergeleitet.** Sei f ∈ S_η mit Vertreter Q ∈ 𝓜₂. (GO schreibt F₂ für Q. In G1 ist F₂ die gemischte Quadrik, das ist ein anderes Objekt.) ηQ ∈ 𝓜₃ wird zu (η(a(t))f(t))_t = 0 ausgewertet, liegt also nach AF (6) in 𝒫₁𝓡: ηQ = R_form L mit eindeutigem L ∈ 𝒫₁^t. Setze Φ(f) := L̄ = L mod η. Dann gilt R̄_form L̄ = 0 in 𝓜₃/η𝓜₂.

- *Wohldefiniert.* Ein anderer Vertreter ist Q + R_form c mit c ∈ F^t, denn 𝓡 = R_form F^t. Das ändert L zu L + ηc, also bleibt L̄ gleich.
- *Injektiv.* Ist L̄ = 0, so gilt L = ηc mit konstantem c, denn eine Linearform, die durch η teilbar ist, ist ein konstantes Vielfaches von η. Dann ist ηQ = ηR_form c, und weil 𝓜₃ ein freier Modul über einem Integritätsbereich ist, folgt Q = R_form c und f = 0.
- *Surjektiv.* Sei L̄ ∈ ((𝒫/η)₁)^t mit R̄_form L̄ = 0, und L ein Lift. Jede Komponente von R_form L ist durch η teilbar. Der Quotient Q hat in H-Komponenten Grad 2 und in G₀-Komponenten Grad 1, liegt also in 𝓜₂. ηQ = R_form L liegt in 𝒫₁𝓡 = ker(𝓜₃ → C). Für f := ev(Q) folgt η(a(t))f(t) = 0 an jeder Stelle, also f ∈ S_η. Wegen der Eindeutigkeit in AF (6) ist Φ(f) = L̄.

**Hergeleitet.** Benutzt werden nur AF (6), die punktweise Auswertung und die Tatsache, dass 𝒫 ein Integritätsbereich ist. AF (6) ist ausdrücklich charakteristikfrei (AF §1.1). Für η gibt es keine Bedingung: Der Beweis verwendet weder, dass η eine a-Faser trifft, noch dass die Ergänzungszeile mod η überlebt. Für η = L₀ verschwindet in R̄_form die G₀-Komponente der gemischten Spalte. Das ändert nur den Raum auf der rechten Seite, nicht die Bijektion. GOs Formulierung trifft das genau.

**Hergeleitet (Nebenbemerkung).** Ist ein Element 0 ≠ j ∈ J auf η getragen, so liegen X_i j in S_η. Q12 schließt so etwas nicht von selbst aus. Q12 ist eine Identifikation, kein Verschwindungssatz. Ob S_η verschwindet, entscheidet erst die Syzygienrechnung der konkreten R_form.

### 1.2 Der Fall η = L₀ bei A₁₀, L = 17

**Übernommen (AF §0, §6.1; GO §3).** Charakteristik 2, j = 1, t = 2. R₀ = (X^[2], 0) ist die reine Frobeniusrelation, R₁ = (F, −ℓ) die gemischte, L₀ = {ℓ = 0}.

**Hergeleitet (η ≠ ℓ).** Mod η ist ℓ̄ ≠ 0. Die G₀-Zeile gibt L̄₁ℓ̄ = 0, also L̄₁ = 0. Dann ist L̄₀X̄^[2] = 0, und X̄^[2] ≠ 0, denn sonst teilte η jedes X_i². Also S_η = 0. Das ist GOs Begründung.

**Hergeleitet (η = ℓ).** Hier fällt die G₀-Zeile weg. Wähle Koordinaten mit ℓ = X₀. In Charakteristik 2 ist X ↦ X^[2] mit Koordinatenwechseln verträglich, (CX)^[2] = C^[2]X^[2], also ist R̄₀ = (0, X₁², X₂²) bis auf eine konstante Basis von H. Sei L̄₀X̄^[2] + L̄₁F̄ = 0 mit L̄₁ ≠ 0. Dann teilt L̄₁ sowohl L̄₀X₁² als auch L̄₀X₂². Da X₁² und X₂² teilerfremd sind, teilt L̄₁ die Form L̄₀, also L̄₀ = cL̄₁ und F̄ = −cX̄^[2] mit c ∈ F (c = 0 eingeschlossen). Ist L̄₁ = 0, so folgt L̄₀ = 0. Es gilt also genau dann S_{L₀} ≠ 0, wenn F̄ ∈ F·X̄^[2] auf L₀ ist. Dann ist dim S_{L₀} = 2 (Kontrollrechnung §4). GOs Satz „Abhängigkeit würde eine rationale Proportionalität … erfordern; … also wäre die Proportionalität konstant“ ist damit bestätigt, F̄ = 0 als Sonderfall eingeschlossen.

**Übernommen (AF §6.1), offen.** Den Fall F̄ ∈ F·X̄^[2] schließt AF §6.1 so aus: D ≡ 0 in (31) ist gleichwertig mit F̄ ∝ (0, X₁², X₂²). Nach Abzug eines Vielfachen von R₀ wird die gemischte Relation zu ℓ·m₁ mit 0 ≠ ev(m₁) ∈ J. Das ist ein auf L₀ getragenes Element von J, im Widerspruch zu K35a (keine nichtnullige Linearform annulliert ein nichtnulliges Element von J). Den Schritt von D ≡ 0 zu F̄ ∝ X̄^[2] habe ich an (31) nachgelesen, er stimmt. Dass K35a im A₁₀-Rahmen gilt, habe ich nicht geprüft. GO markiert diese Anwendung selbst mit „nicht unabhängig geprüft“. Das ist die Lücke in Zeile 1′.

**Hergeleitet (Querbezug).** F̄ ∉ F·X̄^[2] ist genau die Bedingung, dass nicht jeder Punkt von L₀ ein Sonderpunkt (F₂(P) ∈ F·P^[2]) ist. Astra §7.3 („höchstens vier Sonderpunkte, Nullstellen einer nichtnulligen binären Quartik“), das G1 ebenfalls übernimmt, hängt an derselben Nichtentartung. Die beiden Eingänge sind also nicht unabhängig, sie widersprechen sich aber auch nicht.

## 2. Punkt 2: Q13

**Übernommen (AF §3.1–3.2, GO §0).** 𝒱 = V ⊂ E hat Dimension 19. Alle Zeilen z_t, l_t = Tz_t, n_t = Nz_t liegen in V. S = col Zmat, also ist ev: V* → S, φ ↦ (φ(z_t))_t, ein Isomorphismus, weil die Y-Zeilen z_t ganz V aufspannen. V = ⊕_P X_P mit X_P = span{z_t : t ∈ Y_P}, und T, N erhalten jeden Block. D = ker(π₀, π₀T, π₀N), D_P = pr_P D. A_f wirkt auf X_P als f(P)·I, und π_f = π₀A_f.

**Hergeleitet (Eingang A_{n_ω}z_ω ∈ D).** Auf X_P = P⊗W_P mit P₀ = 1 ist π₀A_f(P⊗w) = f(P)w = (f⊗id)(P⊗w). Also ist π₀A_f die Kontraktion mit f im A-Faktor. Für n = n_ω = a_ω × b_ω gilt π₀A_n z_ω = n(a_ω)q_ω = 0, π₀TA_n z_ω = π₀A_n l_ω = n(b_ω)q_ω − n(a_ω)p_ω = 0 und π₀NA_n z_ω = −n(b_ω)p_ω = 0. Dabei kommutiert A_n mit T und N, weil es blockweise skalar wirkt. Also ist A_n z_ω ∈ D. Liegt P nicht auf L_ω, so ist n(P) ≠ 0, und aus n(P)·pr_P z_ω = pr_P(A_n z_ω) ∈ D_P folgt pr_P z_ω ∈ D_P. Dieser Schritt braucht die Normierung P₀ = 1 aller Blockpunkte in derselben Karte, in der D definiert ist.

**Hergeleitet (Q13).** Sei η eine Gerade durch P und I := {ω : P ∈ L_ω, η(a_ω) ≠ 0}. Betrachte Ψ: {f_P ∈ X_P* : f_P(D_P) = 0} → F^I, f_P ↦ (f_P(pr_P z_ω))_{ω∈I}. Für f_P ∈ ker Ψ sei φ die Fortsetzung durch null auf die anderen Blöcke. Dann gilt für ev(φ):
- Y-Stellen in Y_Q mit Q ≠ P geben 0. Die Stellen in Y_P haben a = P ∈ η.
- Ω-Stellen mit P ∉ L_ω geben f_P(pr_P z_ω) = 0, denn pr_P z_ω ∈ D_P.
- Ω-Stellen mit P ∈ L_ω und η(a_ω) = 0 haben a_ω auf η.
- Ω-Stellen in I geben 0, weil f_P in ker Ψ liegt.

Also ist ev(φ) ∈ S_η, und ev ist injektiv. Damit gilt dim ker Ψ ≤ dim S_η und dim X_P − dim D_P = dim Quelle ≤ |I| + dim S_η. Das ist Q13. Charakteristik und Q0 gehen nicht ein, Q12 auch nicht: Q13 benutzt nur die Definition von S_η, Q12 braucht man erst, um dim S_η auszurechnen.

**Hergeleitet (Zählweise).** Jede Stelle in I trägt genau eine Koordinate bei, weil nur die z-Zeile ausgewertet wird. Q13 zählt also richtig Stellen. Die Bemerkung in I1 §3.2 („GO zählt in Q13 Stellen statt Dimensionen. Das ist nur richtig, wenn …“) betrifft nicht Q13 selbst. Sie betrifft das Ersetzen von Stellen durch ganze Anteile (Spann der z-, l- und n-Zeile), wie es die Spann-Fassung tut. Für Q13 ist keine Zusatzannahme nötig.

**Übernommen (GO §3), nicht weiter geprüft.** Die Folgerungen hinter Q13 (zwei verschiedene Rohgeraden je Block; bei D = 0 mindestens dim X_P + 1 inzidente Stellen; der A₁₀-Satz für Blöcke der Dimension ≥ 2) gehören nicht zum Auftrag. Die ersten beiden habe ich überflogen. Sie folgen direkt, wenn η eine der inzidenten Rohgeraden ist.

## 3. Punkt 3: Verwendung in G1

### 3.1 Lemma Q aus Q13

**Übernommen (I1 §3.2, G1 §1).** Lemma Q: Für jede Gerade η durch P gilt X_P = D_P + span{pr_P ζ_ω(v) : P ∈ L_ω, L_ω ≠ η, v ∈ ⟨L_ω⟩}. G1 übernimmt dazu „S_η = 0 für jede Gerade η, auch für η = L₀“.

**Hergeleitet.** Aus dem Beweis in §2 folgt bei S_η = 0, dass ker Ψ = 0 ist, also X_P = D_P + span{pr_P z_ω : ω ∈ I}. Für P ∈ L_ω und a_ω ≠ P (FE) gilt η(a_ω) ≠ 0 genau dann, wenn L_ω ≠ η. Denn liegen a_ω und P beide auf η und auf L_ω, so ist L_ω = η. Wegen ζ_ω(a_ω) = z_ω liegt pr_P z_ω im Spann der Anteile. Lemma Q folgt also, und sogar in der schärferen Form, in der nur die z-Zeilen der Stellen mit L_ω ≠ η vorkommen. Der Beweis in I1 §3.2 ist dieser Schluss. FE wird gebraucht und steht in G1 §1 (über I1, Astra).

### 3.2 Lage von η und Charakteristik

**Hergeleitet.** Ich habe jede Anwendung von Lemma Q in G1 §§3–5 durchgesehen.

| Stelle in G1 | η | Blockpunkt auf η? |
|---|---|---|
| §3.3 (über I1 §3.3, Lemma L₀) | M_P durch P ∈ L₀ | ja |
| §3.4 Vorspann, Nr. 1–3 | aktive Geraden durch S | ja |
| §3.4 Nr. 2 und Nr. 4 | E an S = B = E ∩ L₀ | ja |
| §3.4 Nr. 5 | aktive Geraden durch den Q-Punkt in B | ja |
| §3.4 Zusatz | L₀ an S ∈ L₀; Gerade zu h durch S | ja |
| §3.5 Regel A | L₀ an S ∈ L₀ | ja |
| §5, Rechnung D | je Punkt und je aktive Gerade, also durch den Punkt | ja |

Keine Anwendung benutzt ein η, das nicht durch den Blockpunkt geht. S_η = 0 braucht G1 nur für Geraden durch Blockpunkte, darunter L₀. Q12 und Q13 sind charakteristikfrei. Die Verschwindung S_{L₀} = 0 benutzt die Frobeniusgestalt von R₀, also Charakteristik 2 und L = 17 (§1.2). G1 setzt beides ausdrücklich voraus (Satz 4: „Charakteristik 2, L = 17, j = 1“). Für die Charakteristik wird nichts stillschweigend angenommen.

**Hergeleitet (Karte).** Q13 verlangt, dass D (also D_op = Fk) und die Normierung P₀ = 1 der Blockpunkte zur selben affinen Karte gehören (§2). GO §3 wechselt die Karte für Q0 und bemerkt, dass D sich dabei ändern kann. G1 wechselt keine Karte. L₀, E und die Sonderpunkte sind projektive Begriffe, und S_η hängt nicht von der Karte ab, weil sich S beim Wechsel nur stellenweise mit η(a_s)^{−1} skaliert (GO §3). Hier sehe ich keine stillschweigende Annahme. Mit derselben Karte muss nur der Eingang D_op = Fk gelesen werden, den G1 übernimmt.

**Hergeleitet (Dimensionszählung in Rechnung D).** Lemma Q ist eine Spannaussage. Rechnung D zählt Beiträge je Gerade: eins für Geraden ≠ L₀, eins für L₀-Stellen an Zweierblöcken, zwei an Dreierblöcken. Die „Zwei“ an Dreierblöcken habe ich nachgeprüft. Eine L₀-Stelle hat nach G1 §3.5 keinen Queranteil, ihr ρ-Bild liegt also in F·S⊗S⊗h₀, und ker ρ ∩ X_S ⊆ F f_S (Lemma S0). Ihr Anteil spannt deshalb höchstens zwei Dimensionen, und die Zählung schwächt nicht zu stark ab. Die „Eins“ für Geraden ≠ L₀ ist G1s eigene Folgerung aus Lemma X (Rang eins ohne Querstelle). Q12 und Q13 sagen dazu nichts. Ich habe sie nicht weiter geprüft.

### 3.3 Die Lücke

**Hergeleitet.** G1 §1 schreibt „Übernommen (GO §3). S_η = 0 für jede Gerade η, auch für η = L₀.“ GO leitet S_{L₀} = 0 nicht selbst her. Es übernimmt den Schluss aus AF §6.1 und damit K35a und vermerkt „nicht unabhängig geprüft“. G1 §10 führt „Q12 (S_η = 0, auch für η = L₀)“ als nicht gegengelesenen Eingang. AF §6.1 und K35a nennt G1 dort nicht. Nach dieser Gegenlesung ist die Formel Q12 gegengelesen. Offen bleibt für Lemma Q mit η = L₀ der Eingang „F̄ ∉ F·X̄^[2] auf L₀“, gleichwertig D ≢ 0 in AF (31), der über K35a hergeleitet ist. Bei allen anderen Geraden reicht die Rechnung in §1.2, dort gibt es keinen weiteren Eingang.

**Hergeleitet.** Die Verwendung geht in keinem Punkt über das hinaus, was GO §3 hergibt. Die Lücke ist eine fehlende Benennung, kein falscher Schluss.

## 4. Kontrollrechnung

**Hergeleitet (Rechnung).** Ein Rechenblock, Laufzeit wenige Sekunden, Python 3 ohne Zusatzpakete, im Notizordner der Sitzung. Über GF(16) habe ich die Dimension der linearen Syzygien (L̄₀, L̄₁) von R̄₀ = (X̄^[2], 0) und R̄₁ = (F̄, −ℓ̄) modulo η berechnet, mit ℓ = X₀. Das ist nach Q12 dim S_η.

| Fall | η = ℓ | η zufällig |
|---|---|---|
| AF §6.2, F = (X₁², X₁X₂, X₂²) | 0 | – |
| 200 zufällige F | 0 in allen Fällen | 0 in allen Fällen |
| F = c·X^[2] + ℓ·G, c = 0 | 2 | 0 |
| F = c·X^[2] + ℓ·G, c = 5 | 2 | 0 |
| F̄ knapp nicht proportional zu X̄^[2] | 0 | – |

Das passt zu §1.2: Der Rang fällt nur bei η = ℓ und F̄ ∈ F·X̄^[2] ab, und dann um zwei. Die Rechnung prüft die Syzygienaussage, nicht Q12 selbst und nicht K35a.

```python
# Control: linear syzygies mod eta of R0=(X^[2],0), R1=(F,-l), char 2, GF(16).
import random, itertools
MOD=0b10011
def mul(a,b):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a&16: a^=MOD
    return r
def inv(a): return next(x for x in range(1,16) if mul(a,x)==1)
def padd(p,q):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)^v
        if r[k]==0: del r[k]
    return r
def pmul(p,q):
    r={}
    for k1,v1 in p.items():
        for k2,v2 in q.items():
            k=tuple(a+b for a,b in zip(k1,k2)); r[k]=r.get(k,0)^mul(v1,v2)
    return {k:v for k,v in r.items() if v}
def lin(c): return {tuple(int(i==j) for j in range(3)):c[i] for i in range(3) if c[i]}
X=[lin([int(i==j) for j in range(3)]) for i in range(3)]
def restrict(p,u,w):          # X = s*u + t*w
    r={}
    for (e0,e1,e2),c in p.items():
        term={(0,0):c}
        for i,e in enumerate((e0,e1,e2)):
            for _ in range(e):
                f={}
                if u[i]: f[(1,0)]=u[i]
                if w[i]: f[(0,1)]=w[i]
                nt={}
                for k1,v1 in term.items():
                    for k2,v2 in f.items():
                        k=(k1[0]+k2[0],k1[1]+k2[1]); nt[k]=nt.get(k,0)^mul(v1,v2)
                term={k:v for k,v in nt.items() if v}
        for k,v in term.items(): r[k]=r.get(k,0)^v
    return {k:v for k,v in r.items() if v}
def kernel_dim(rows,n):
    M=[r[:] for r in rows]; rank=0
    for col in range(n):
        piv=next((i for i in range(rank,len(M)) if M[i][col]),None)
        if piv is None: continue
        M[rank],M[piv]=M[piv],M[rank]; iv=inv(M[rank][col])
        M[rank]=[mul(iv,x) for x in M[rank]]
        for i in range(len(M)):
            if i!=rank and M[i][col]:
                f=M[i][col]; M[i]=[x^mul(f,y) for x,y in zip(M[i],M[rank])]
        rank+=1
    return n-rank
def nullbasis(eta):
    c=[v for v in itertools.product(range(16),repeat=3) if any(v)
       and not (mul(eta[0],v[0])^mul(eta[1],v[1])^mul(eta[2],v[2]))]
    u=c[0]
    return u,next(w for w in c if any(mul(u[i],w[j])^mul(u[j],w[i]) for i in range(3) for j in range(3)))
def g(p,d,s): return p.get((d[0]-s[0],d[1]-s[1]),0) if d[0]>=s[0] and d[1]>=s[1] else 0
def syzdim(F,l,eta):          # unknowns L0=a0 s+a1 t, L1=b0 s+b1 t
    u,w=nullbasis(eta); rows=[]
    for i in range(3):
        r0=restrict(pmul(X[i],X[i]),u,w); f=restrict(F[i],u,w)
        for d in [(3,0),(2,1),(1,2),(0,3)]:
            rows.append([g(r0,d,(1,0)),g(r0,d,(0,1)),g(f,d,(1,0)),g(f,d,(0,1))])
    lb=restrict(l,u,w)
    for d in [(2,0),(1,1),(0,2)]:
        rows.append([0,0,g(lb,d,(1,0)),g(lb,d,(0,1))])
    return kernel_dim(rows,4)
def randquad():
    mons=[(2,0,0),(0,2,0),(0,0,2),(1,1,0),(1,0,1),(0,1,1)]
    return {m:random.randrange(16) for m in mons if random.random()<0.9}
random.seed(1); l=X[0]; ell=(1,0,0)
print("AF6.2, eta=l:",syzdim([pmul(X[1],X[1]),pmul(X[1],X[2]),pmul(X[2],X[2])],l,ell))
bad=0
for _ in range(200):
    F=[{k:v for k,v in randquad().items() if v} for i in range(3)]
    eta=tuple(random.randrange(16) for _ in range(3))
    if not any(eta): continue
    if syzdim(F,l,ell) or syzdim(F,l,eta): bad+=1
print("random F: cases with nonzero syzygy:",bad)
for c in [0,5]:
    G=[lin([random.randrange(16) for _ in range(3)]) for _ in range(3)]
    F=[padd({k:mul(c,v) for k,v in pmul(X[i],X[i]).items()},pmul(l,G[i])) for i in range(3)]
    print("F=cX^[2]+lG, c=",c,": eta=l ->",syzdim(F,l,ell),"; eta=(3,7,1) ->",syzdim(F,l,(3,7,1)))
F=[pmul(X[0],X[1]),pmul(X[1],X[1]),padd(pmul(X[2],X[2]),pmul(X[1],X[2]))]
print("Fbar not prop X^[2]: eta=l ->",syzdim(F,l,ell))
```

Ausgabe des abgedruckten Skripts:

```
AF6.2, eta=l: 0
random F: cases with nonzero syzygy: 0
F=cX^[2]+lG, c= 0 : eta=l -> 2 ; eta=(3,7,1) -> 0
F=cX^[2]+lG, c= 5 : eta=l -> 2 ; eta=(3,7,1) -> 0
Fbar not prop X^[2]: eta=l -> 0
```

## 5. Was offen bleibt

**Offen.** K35a im A₁₀-Rahmen (Charakteristik 2, L = 17) und damit D ≢ 0 in AF (31). Davon hängt S_{L₀} = 0 ab, also Lemma Q mit η = L₀ in G1 (§3.4 Zusatz, Regel A in §3.5, Rechnung D).

**Offen.** Die übrigen nicht gegengelesenen Eingänge von G1 (Regel 2, FE, Astra (11) und §7.3, ρ-Form an R und S, Kubikrang 10, D_op = Fk) gehören nicht zu diesem Auftrag.

## 6. Verbrauch

**Übernommen (Sitzung).** Ein Rechenblock (wenige Sekunden). Keine Fremdmodell-Anfrage, keine Subagenten, kein Lean. Nichts aus dem Projektgedächtnis eingeblendet, nichts dorthin geschrieben.
