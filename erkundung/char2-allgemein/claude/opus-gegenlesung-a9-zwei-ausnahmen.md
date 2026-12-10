Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: A₉, ρ = 3, zwei Ausnahmegeraden (`chatgpt-a9-zwei-ausnahmen.md`)

| Kontrollpunkt | Urteil | Korrektur |
|---|---|---|
| DA1: W_{E₁}∩W_{E₂}=Q²⊗(Q^[2])⊥, tatsächlicher affiner Zweierblock | trägt | keine; Begründung des Schnitts über (A⊗A)∩(B⊗B)=(A∩B)⊗(A∩B) ergänzt (§1) |
| DA1: genau drei Dimensionen außerhalb | trägt | keine |
| DA1: Projektion C (Nullstelle auf W_{E₁}+W_{E₂}, surjektiv, Kern, bijektiv außen) | trägt | keine; Zusatz: p₁p₂≠0 ist genau P∉E₁∪E₂ |
| DA1: jede Λ markiert auf beiden E | trägt | keine |
| DA2: Wahl von ℓ (dim G_P=2 bzw. k_P=0) | trägt | Präzisierung: In beiden Fällen ist der zu annullierende Raum höchstens zweidimensional (§2) |
| DA2: C(z_L)≠0, [a_L] außerhalb beider E | trägt | keine |
| DA2: Alternative, Kubik n(Q)n(P)l(n), Körpererweiterung | trägt | Präzisierung: Ein H durch P (möglich bei k_P=0) fällt unter n(P)=0 (§2) |
| DA2: r≤3 | trägt | stützt sich auf den Eingang „Markierungsrichtung P²⊗ν_L“ (DQ §2/SE1); Zusatz: RS (r≤5) wird für den Ausschluss gar nicht gebraucht (§6) |
| DA3: X_{E₁}∩X_{E₂}∩V∞=0 | trägt | keine |
| DA3: gemeinsame γ₁≠γ₂ für alle H | trägt | Präzisierung: γ_{H,1}≠γ_{H,2} folgt schon daraus, dass H den Zweierblock Q meidet; das V∞-Argument braucht man für die H-übergreifende Zuordnung (§3) |
| DA3: EI-Argument gegen Λ durch Q mit zwei Außenmarkierungen | trägt | keine |
| DA4: Koordinaten x_i mit m_i^[2]=g_i | trägt | keine |
| DA4: L_i ohne x_i-Term | trägt | keine |
| DA4: Koeffizientenvergleich f₁=f₂=f₃≠0 | trägt | keine |
| DA4: Λ-Normalen sind Achsen | trägt | keine |
| DA5: Quadrik Q*, acht Normalen auf einer Quadrik | trägt | keine |
| DA6: Teilerfremdheit F₁, F₂ | trägt | keine |
| DA6: Schnittmultiplizität ≥2 an jeder Achse, auch bei r<3 | trägt | Präzisierung des Längenarguments (§5); gerechnet: genau 2 in allen Stichproben |
| DA6: Bézout und t≥5 | trägt | Präzisierung: Es bleiben höchstens drei weitere Schnittpunkte überhaupt; schon t≥4 reicht |

**hergeleitet (Prosa)** — Gesamtbild: Ich finde in DA1–DA6 keinen Fehler und keine Lücke, die eine Korrektur verlangt. Alle Schritte lassen sich mit den genannten Eingängen nachvollziehen. Die Präzisierungen in der Tabelle betreffen Formulierungen, nicht die Schlüsse. Der Ausschluss aller sechs Tripel mit e=2 bleibt konditional auf die übernommenen Eingänge (Liste in §6). Die Rechnung in Anhang A bestätigt auf Zufallsdaten über GF(2⁸) und GF(2¹⁶) die linear-algebraischen Aussagen von DA1/DA3 sowie das Schnittbild aus DA4–DA6: drei doppelte Achsenpunkte, ein kubischer Rest. Für einen Beweis hält die Rechnung nicht her.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit `3d428b18dd7615acb8d574124bdfc1d3539d6d12`. Zuerst `CLAUDE.md` (Blob `1152cc52`), dann der Auftrag `auftrag-opus-gegenlesung-a9-zwei-ausnahmen.md` (`7201b009`). Leseliste, Pfade unter `erkundung/char2-allgemein/claude/`:

| Kürzel | Datei | gelesen | Blob |
|---|---|---|---|
| ZW | `chatgpt-a9-zwei-ausnahmen.md` | ganz | `24967096` |
| SE | `chatgpt-a9-sechs-drei-eins.md` | ganz ausgegeben; benutzt: §0-Notation, §1.1 (ZA1, Einerblockgrad), §1.5 (ZA2) | `1e95031b` |
| RS | `chatgpt-a9-r-hoechstens-sechs.md` | ganz | `c569d3fe` |
| KK | `chatgpt-a9-kopplung-k.md` | Kopf, §0, §1.1, §1.2 | `34939bd4` |
| VN | `chatgpt-a9-sechs-vier-null.md` | Kopf, §0, §1.1 (VN1, VN2), VN5 | `d0e67050` |

**hergeleitet (Prosa)** — Offenlegung: SE wurde ganz ausgegeben, nicht nur die verlangten Abschnitte. Bei VN zeigte eine Zeilensuche nach „VN1|VN5“ auch einzelne Zeilen aus VN6 und §2 an. Bei KK zeigte eine erste, abgeschnittene Ausgabe nur Kopf und §0. Nichts davon geht über die genannten Teile hinaus als Eingang ein. `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefung-*.md`, die Übergaben und `erkundung/lage-n2m.md` habe ich nicht geöffnet. Eine Verzeichnisliste zeigte die Namen anderer Auftrags- und Gegenlesedateien, geöffnet habe ich keine davon. Eingeblendet war nur `CLAUDE.md` samt Orchestrator-Abschnitt. Keine Fremdmodelle, keine Subagenten. Ein Rechenblock von etwa elf Sekunden.

**übernommen (Quelle)** — Notation wie ZW §0. Charakteristik 2, V=⊕_P X_P=ker tr⊆Γ²F³⊗F³, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, tr(S⊗g)=Σ_i S_ii g_i, π₀ kontrahiert den ersten Faktor mit e₀. W_D=(Γ²(ker n_D)⊗F³)∩V. Für die Ausnahmen gilt X_{E_i}=W_{E_i} mit dim 8, pr_{E_i}:V∞→X_{E_i} ist bijektiv (ZA1, SE §1.1).

## 1. DA1

**hergeleitet (Prosa)** — *Schnitt.* Für Unterräume A,B⊆F³ gilt (A⊗A)∩(B⊗B)=(A∩B)⊗(A∩B): Man ergänze eine Basis von A∩B zu Basen von A, B und F³ und vergleiche Koeffizienten. Mit A=ker n_{E₁}, B=ker n_{E₂}, A∩B=FQ folgt Γ²(A)∩Γ²(B)=FQ⊗Q, also (Γ²A⊗F³)∩(Γ²B⊗F³)=Q²⊗F³. Wegen tr(Q²⊗g)=⟨Q^[2],g⟩ und Q^[2]≠0 schneidet ker tr daraus Q²⊗(Q^[2])⊥ der Dimension zwei aus. **Charakteristik 2:** Die Diagonale von Q⊗Q ist Q^[2]. Die Aussage von ZW stimmt.

**hergeleitet (Prosa)** — *Tatsächlicher Block.* In der inneren direkten Summe gilt (⊕_{P∈E₁}X_P)∩(⊕_{P∈E₂}X_P)=⊕_{P∈E₁∩E₂}X_P. Mit X_{E_i}=W_{E_i} hat dieser Schnitt Dimension zwei. Also ist der einzige gemeinsame Punkt Q ein Blockpunkt mit dim X_Q=2. Wegen X_Q⊆Q²⊗(Q^[2])⊥ gilt Gleichheit. Blockpunkte sind affin, also Q₀=1. Insbesondere sind E₁ und E₂ nicht parallel: Ein Fernschnittpunkt könnte kein Blockpunkt sein, der Schnitt wäre null. Das stimmt.

**hergeleitet (Prosa)** — *Drei Dimensionen.* dim(X_{E₁}+X_{E₂})=8+8−2=14, also 17−14=3 außerhalb. Wegen dim X_P≤2 kommen nur 1+1+1 oder 2+1 in Frage. Das stimmt.

**hergeleitet (Prosa)** — *Projektion C.* Es genügt U_i∈ker n_{E_i}∖FQ. Die Fernrichtung ist eine zulässige Wahl, weil Q₀=1. Dann ist (Q,U₁,U₂) eine Basis, denn ker n_{E₁}+ker n_{E₂}=F³. Γ²F³ hat in dieser Basis die Basis Q², U₁², U₂², QU₁+U₁Q, QU₂+U₂Q, U₁U₂+U₂U₁. C=c₁₂⊗id, mit c₁₂ dem Koeffizienten des letzten Basisvektors. Für P=qQ+p₁U₁+p₂U₂ hat P⊗P dort den Koeffizienten p₁p₂, also C(P²⊗g)=p₁p₂g. Die Eigenschaften:
- Γ²(ker n_{E₁}) wird von Q², U₁², QU₁+U₁Q aufgespannt, also C|_{W_{E₁}}=0, ebenso für E₂.
- (U₁U₂+U₂U₁)⊗g hat Diagonale 2(U₁)_i(U₂)_i=0, liegt also in V, und C bildet es auf g ab. **Charakteristik 2.** C ist surjektiv.
- dim ker C=14=dim(W_{E₁}+W_{E₂}), und die Summe liegt im Kern. Gleichheit.
- V=(X_{E₁}+X_{E₂})⊕⊕_{P außen}X_P, und ker C trifft den zweiten Summanden trivial. Bei Dimension drei ist C dort bijektiv.

Zusatz: P∈E₁ ⟺ p₂=0 und P∈E₂ ⟺ p₁=0. Also ist p₁p₂≠0 genau die Bedingung „P außen“. Das passt zur Bijektivität. F³=⊕_{P außen}G_P stimmt. Alles stimmt.

**gerechnet (Programm)** — Fünf Zufallsfälle je Körper GF(2⁸), GF(2¹⁶) (Anhang A, `check_DA1`): dim V=17, dim W_{E_i}=8, dim(W_{E₁}∩W_{E₂})=2 und gleich Q²⊗(Q^[2])⊥, Rang von C auf V gleich 3, dim ker C=14 mit ker C=W_{E₁}+W_{E₂}, Formel C(P²⊗g)=p₁p₂g, (U₁U₂+U₂U₁)⊗g∈V, dim V∞=8. In allen zehn Fällen.

**hergeleitet (Prosa)** — *Jede Λ markiert auf beiden E.* w_L∈V∞∖0 und pr_{E_i} ist injektiv auf V∞. Also hat w_L eine nichtnullige Komponente an einem Blockpunkt von E_i. Weil w_L genau an den Markierungen getragen ist, liegt dort eine Markierung, und zwar bei L∩E_i. Geht L durch Q, so ist L∩E₁=L∩E₂=Q, und die beiden anderen Markierungen liegen außerhalb von E₁∪E₂. Sonst gibt es zwei verschiedene E-Markierungen und eine dritte außen. Das stimmt.

## 2. DA2

**hergeleitet (Prosa)** — *Wahl von ℓ.* Sei P außen mit dim G_P=2 oder k_P=0. Zu annullieren ist U_P:=⊕_{P′≠P außen}G_{P′}+F·C(k_P). Bei dim G_P=2 ist dim ⊕_{P′≠P}G_{P′}=1 und C(k_P)∈G_P, also dim U_P≤2. Bei dim G_P=1 und k_P=0 ist dim U_P=2. In beiden Fällen gibt es ℓ≠0 mit ℓ|_{U_P}=0. Das stimmt.

**hergeleitet (Prosa)** — *[a_L] außerhalb beider E, C(z_L)≠0.* Für H: Läge [a_H] auf E_i, dann z_H∈Γ²(ker n_{E_i})⊗F³∩V=X_{E_i}. Aus A_{n_H}z_H=s_Hk und Blocktreue folgte k∈X_{E_i} und D⁺⊆X_{E_i}∩V∞. Dieser Raum ist U_i²⊗(U_i^[2])⊥, also höchstens zweidimensional: π₀=0 erzwingt in Γ²(ker n_{E_i}) die Koeffizienten von Q² und QU_i+U_iQ gleich null. Widerspruch zu dim D⁺=3. Das ist KK3, erster Teil. Für Λ: L∩E_i ist eine Markierung, also ein Blockpunkt, und [a_L] ist nach FE kein Blockpunkt. Also [a_L]∉E_i. In der Basis (Q,U₁,U₂) heißt das a_{L,1}a_{L,2}≠0, also C(z_L)=λ_L a_{L,1}a_{L,2}ν_L≠0. Das stimmt.

**hergeleitet (Prosa)** — *Alternative.* ℓ(C(z_L))=Σ_{P′ außen}ℓ(C(z_{L,P′})). Die Summanden P′≠P verschwinden wegen G_{P′}⊆U_P. Meidet L den Punkt P, so gilt z_{L,P}=0 für Λ (Träger nur an Markierungen auf L) und z_{H,P}=s_Hk_P/n_H(P) für H. Beide werden von ℓ∘C annulliert. Also ℓ(ν_L)=0. Präzisierung: Bei k_P=0 liegt P nicht in K, und ein H darf durch P gehen. Dann gilt n_H(P)=0, und das fällt unter den ersten Fall der Alternative. ZW behandelt das mit „Somit erfüllt jede Nicht-E-Normale entweder …“ implizit richtig.

**hergeleitet (Prosa)** — *Kubik.* Über F(√ℓ₀,√ℓ₁,√ℓ₂) gilt ℓ(n^[2])=Σℓ_j n_j²=(Σ√ℓ_j n_j)²=l(n)², mit l≠0. **Charakteristik 2.** n(Q)n(P)l(n) ist als Produkt dreier nichtnulliger Linearformen nicht null. Sie verschwindet an n_{E₁}, n_{E₂} (Q∈E_i) und an den acht übrigen Normalen nach der Alternative. Kubische Unisolvenz heißt, dass die 10×10-Auswertungsmatrix über F invertierbar ist. Das bleibt über jeder Erweiterung so. Widerspruch. Das stimmt.

**hergeleitet (Prosa)** — *r≤3.* Damit ist jeder Außenblock ein Einerblock F·k_P, k_P≠0, also P∈K. Kein H trifft P₁,P₂,P₃. Jede Λ hat mindestens eine Außenmarkierung: Sie trifft E₁ und E₂ je einmal und hat drei Markierungen. Dass an einem Einerblock höchstens eine Λ markiert, beruht auf der Markierungsrichtung P²⊗ν_L. Das ist ein Eingang (DQ §2, SE §1.1 „Einerblöcke haben Grad höchstens eins“), zusammen mit Frobeniusinjektivität. Also r≤3. Das stimmt, konditional auf diesen Eingang.

## 3. DA3

**hergeleitet (Prosa)** — *X_{E₁}∩X_{E₂}∩V∞=0.* Der Schnitt ist X_Q∩V∞ (§1). π₀(Q²⊗g)=Q₀·Q⊗g=Q⊗g ist auf X_Q injektiv. Das stimmt.

**gerechnet (Programm)** — In allen zehn Zufallsfällen: dim(X_{E₁}∩V∞)=2, dim(X_Q∩V∞)=0, dim(X_{E₁}∩X_{E₂}∩V∞)=0.

**hergeleitet (Prosa)** — *γ_{H,i}.* H∩E_i≠[a_H] nach §2, also gibt es genau einen endlichen γ_{H,i} mit [γa_H+b_H]=H∩E_i. Dann liegt h_H(γ)∈V (M blocktreu) in Γ²(ker n_{E_i})⊗F³, also in X_{E_i}. Mit A_{n_H}h_H=s_HK₂ folgt K₂(γ)∈X_{E_i}. K₂(γ)∈D⁺⊆V∞ und K₂(γ)≠0 wegen dim D⁺=3. Präzisierung: γ_{H,1}≠γ_{H,2} folgt schon daraus, dass H den Zweierblock Q meidet und daher H∩E₁≠H∩E₂ gilt. Das V∞-Argument von ZW gibt dasselbe. Gebraucht wird es für die Zuordnung über verschiedene H: γ_{H,1}=γ_{H′,2}=γ ergäbe 0≠K₂(γ)∈X_{E₁}∩X_{E₂}∩V∞=0.

**hergeleitet (Prosa)** — *Gemeinsame γ₁≠γ₂.* K₂(γ_{H,i})∈X_{E_i} verschwindet an allen Außenblöcken, also M_{P_j}(γ_{H,i})k_{P_j}=0 mit k_{P_j}≠0. M_{P_j}(x)=x²+t_jx+n_j ist skalar und monisch und hat die zwei verschiedenen Wurzeln γ_{H,1},γ_{H,2}, also M_{P_j}=(x+γ_{H,1})(x+γ_{H,2}). Die Wurzelmenge hängt weder von H noch von j ab. Mit der Zuordnung oben ergeben sich gemeinsame γ₁ (zu E₁) und γ₂ (zu E₂). Gebraucht wird t≥1, und nach DA2 gilt t=8−r≥5. Das stimmt.

**hergeleitet (Prosa)** — *EI.* Eine Λ durch Q hätte Markierungen Q, P_i, P_j (i≠j) mit endlichen, paarweise verschiedenen Parametern τ_Q,τ_i,τ_j. Endlich sind sie, weil [a_L] kein Blockpunkt ist. Nach EI ist M_{P_i} das Produkt (x+τ_Q)(x+τ_j) und M_{P_j}=(x+τ_Q)(x+τ_i). Beide sind gleich (x+γ₁)(x+γ₂). Also {τ_Q,τ_j}={τ_Q,τ_i}, d.h. τ_i=τ_j, Widerspruch. Am Einerblock ist das EI-Polynom M_P selbst. Das stimmt. Folge: Jede Λ hat genau eine Außenmarkierung und zwei verschiedene E-Markierungen ≠Q.

## 4. DA4

**hergeleitet (Prosa)** — *Koordinaten.* g_i=C(k_{P_i})∈G_{P_i}∖0, und F³=⊕Fg_i (§1). Die koordinatenweisen Wurzeln m_i (über einer Erweiterung, eindeutig in Charakteristik 2) haben det(m)²=det(m^[2])≠0, weil Frobenius ein Ringhomomorphismus ist. Mit n=Σx_im_i gilt n^[2]=Σx_i²g_i. Das stimmt.

**hergeleitet (Prosa)** — *L_i ohne x_i-Term.* L_i(x)=n(P_i)=Σ_jx_j⟨m_j,P_i⟩, und ⟨m_i,P_i⟩²=⟨g_i,P_i^[2]⟩=0. L_i≠0, weil P_i≠0 und (m_j) eine Basis ist. Verschiedene projektive P_i geben nichtproportionale L_i. Das stimmt.

**hergeleitet (Prosa)** — *Koeffizientenvergleich.* C(z_H)=λ_Ha_{H,1}a_{H,2}Σx_i²g_i (a_{H,i} Koordinaten in U_i). Gleichzeitig ist C(z_H)=Σ_i(s_H/L_i(x))g_i, denn C tötet die E-Blöcke und an P_i∈K gilt n_H(P_i)≠0. Vergleich in der Basis (g_i) ergibt λ_Ha_{H,1}a_{H,2}·x_i²L_i(x)=s_H≠0 für i=1,2,3. Also f₁=f₂=f₃≠0 und alle x_i≠0. Skaliert man n_H, so skaliert jedes f_i mit demselben Faktor, die Bedingung ist also projektiv. F₁,F₂ hängen nur von P_i und g_i ab, nicht von H. Das stimmt.

**hergeleitet (Prosa)** — *Λ-Normalen.* Bei genau einer Außenmarkierung P_i ist 0≠C(z_L)=C(z_{L,P_i})∈Fg_i, also ν_L∈Fg_i und n_L∈Fm_i, d.h. x=e_i. An e_i gilt f_i=L_i(e_i)=0 (kein x_i-Term) und f_j=0 für j≠i (x_j=0). Das stimmt, unabhängig davon, ob e_i tatsächlich Λ-Normale ist.

**gerechnet (Programm)** — Zufallsfälle (Anhang A, `check_DA46`): ⟨m_i,P_i⟩=0, Rang (L_i)=3 bei nichtkollinearen Punkten, alle f_i verschwinden an den drei Achsen. In allen Fällen.

## 5. DA5, DA6

**hergeleitet (Prosa)** — *DA5.* Bei kollinearen P_i ist Rang(L_i)=2, und Σd_iL_i=0 hat wegen paarweiser Unabhängigkeit alle d_i≠0. Mit L_i=c/x_i² (c≠0) folgt Σd_i/x_i²=0. Nach Multiplikation mit x₁²x₂²x₃² erhält man Σd_i∏_{j≠i}x_j²=Q*(x)²=0. **Charakteristik 2.** Q* ist nicht null und verschwindet an e₁,e₂,e₃ (jedes Monom enthält zwei verschiedene Variablen). Also liegen t+r=8 verschiedene Normalen auf Q*. Q*·ℓ für drei unabhängige Linearformen ℓ sind drei unabhängige Kubiken (Polynomring nullteilerfrei). Der Kern der Auswertung an acht von zehn unisolventen Punkten ist aber zweidimensional. Widerspruch. Das stimmt.

**gerechnet (Programm)** — Fünf kollineare Zufallsfälle über GF(2⁸), alle Punkte von F₁=F₂=0 durch volle Aufzählung: alle d_i≠0, Q* verschwindet an den Achsen und an jedem Punkt mit x₁x₂x₃≠0 und f≠0. In jedem Fall gibt es außerdem einen Schnittpunkt mit x₁x₂x₃≠0 und f₁=f₂=f₃=0. Das ist der gemeinsame Nullpunkt der abhängigen L_i, die Normale der Geraden durch P₁,P₂,P₃. Er ist kein H-Kandidat, weil DA4 f≠0 verlangt. DA5 schließt ihn mit c≠0 richtig aus.

**hergeleitet (Prosa)** — *Teilerfremdheit (DA6).* ∂(x_i²L_i)=x_i²∇L_i (**Charakteristik 2**). Aus α∇F₁+β∇F₂=(α+β)x₁²∇L₁+αx₂²∇L₂+βx₃²∇L₃=0 folgt bei unabhängigen ∇L_i und x₁x₂x₃≠0, dass α=β=0. Ein gemeinsamer irreduzibler Faktor G ergäbe ∇F_k=A_k∇G auf V(G), also abhängige Gradienten. Damit müsste V(G) in x₁x₂x₃=0 liegen, also G=x_i. Dann müssten auf x_i=0 auch die beiden anderen f verschwinden, also L_j,L_k beide Vielfache von x_i sein, im Widerspruch zu ihrer Unabhängigkeit. Grad drei und nicht null: Die Monome von x₁²L₁ (x₁²x₂, x₁²x₃) und x₂²L₂ (x₂²x₁, x₂²x₃) sind disjunkt. Das stimmt.

**hergeleitet (Prosa)** — *Multiplizität ≥2 an jeder Achse.* Die volle Jacobimatrix (∇F₁,∇F₂) ist an e₁ gleich (∇L₁,∇L₁), an e₂ gleich (∇L₂,0) und an e₃ gleich (0,∇L₃), hat also Rang ≤1. Präzisierung des Längenarguments: In der affinen Karte um e_i sei 𝔪 das maximale Ideal von 𝒪=𝒪_{e_i}. Die Linearanteile von F₁,F₂ spannen in 𝔪/𝔪² höchstens eine Gerade auf, also gilt (F₁,F₂)+𝔪²⊊𝔪. Daraus folgt dim 𝒪/(F₁,F₂)≥dim 𝒪/((F₁,F₂)+𝔪²)=1+dim 𝔪/((F₁,F₂)+𝔪²)≥2. Endlich ist die Länge wegen der Teilerfremdheit. Das gilt für jede Achse, gleich ob sie Λ-Normale ist. Das stimmt.

**hergeleitet (Prosa)** — *Bézout.* Die Summe der Multiplizitäten ist 9, davon sind mindestens 6 an den Achsen gebunden. Also gibt es höchstens drei weitere Schnittpunkte. Jede H-Normale ist einer davon, und verschiedene H haben verschiedene Normalen. Also t≤3 gegen t=8−r≥5. Präzisierung: t≥4 reicht schon. Das stimmt.

**gerechnet (Programm)** — Fünf nichtkollineare Zufallsfälle je Körper GF(2⁸), GF(2¹⁶). Kodimension von (F₁,F₂) in den Graden 4, 6, 8 jeweils 9, also teilerfremd. Resultante nach zufälliger Koordinatenwechsel-Projektion vom Grad 9. Wurzelvielfachheit genau 2 an jeder der drei Achsprojektionen, kubischer Rest. Über GF(2⁸) zählt die volle Punktaufzählung 3 + (Zahl der Restwurzeln im Körper) Punkte, nämlich 6, 3, 3, 4, 6. An jedem Punkt mit x₁x₂x₃≠0 gilt f₁=f₂=f₃≠0. Gegenprobe der Werkzeuge: zwei allgemeine Kubiken durch e₁,e₂,e₃ geben Vielfachheit 1 an jeder Achse. Ein Paar mit gemeinsamem Linearfaktor gibt wachsende Kodimension 9, 11, 13.

## 6. Eingänge und Reichweite

**hergeleitet (Prosa)** — Der Schluss ist konditional auf:
- SC/FE: Blockrealisierung, Affinität, [a_L] kein Blockpunkt, Form z_L=λa_L²⊗ν_L.
- DQ §2/SE §1.1: Markierungsrichtung P²⊗ν_L, Einerblöcke mit höchstens einer Λ.
- FL/EI: EI-Polynom an jeder Markierung.
- ZA1: X_{E_i}=W_{E_i}, pr_{E_i} auf V∞ bijektiv.
- KK3 erster Teil (in §2 nachvollzogen).
- dim D⁺=3, A_{n_H}z_H=s_Hk, s_H≠0, H meidet K und alle Zweierblöcke.
- Kubische Unisolvenz der zehn Normalen.

**hergeleitet (Prosa)** — Zusatzbeobachtung: Die Schranke r≤5 aus RS wird für den Ausschluss nicht gebraucht. DA2 gibt für jede Lage mit e=2 schon r≤3, unabhängig von RS. DA5 und DA6 brauchen nur r+t=8 bzw. t≥4. RS bestimmt nur, welche sechs Tripel überhaupt zur Gruppe gehören. Auch RE1, ES2, DB6 und eine Einheitsrelation gehen nicht ein, wie ZW §2 sagt.

**offen** — Die Eingänge selbst habe ich nicht nachvollzogen, insbesondere nicht ZA1, FE, EI und die Markierungsrichtung. Ob die Voraussetzungen überhaupt gleichzeitig erfüllbar sind, ist nicht Gegenstand dieser Gegenlesung.

## Anhang A: Code

**gerechnet (Programm)** — Skript `da_check.py`, Python 3.13, nur Standardbibliothek. Es braucht keine weiteren Dateien. Aufruf `python3 -I da_check.py [seed]`, Standardseed 20261210, Laufzeit etwa 11 Sekunden. Körper GF(2⁸) mit Modulus x⁸+x⁴+x³+x+1 (0x11B) und GF(2¹⁶) mit x¹⁶+x⁵+x³+x+1 (0x1002B). Die Irreduzibilität prüft das Skript selbst (Rabin-Test). Tensoren liegen in F³⊗F³⊗F³ (27 Koordinaten), Γ² als symmetrischer Teil.

```python
#!/usr/bin/env python3
"""Random-data checks for DA1, DA3 (X_Q cap V_inf), DA4, DA5, DA6 over GF(2^k).

Pure Python 3, standard library only.
"""
import random
import sys
from itertools import product

# ---------------------------------------------------------------- GF(2^k)

def poly_mod(a, m):
    dm = m.bit_length() - 1
    while a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a

def poly_mulmod(a, b, m):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a.bit_length() == m.bit_length():
            a ^= m
    return r

def poly_gcd(a, b):
    while b:
        while a and a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length() - b.bit_length())
        a, b = b, a
    return a

def is_irreducible(m):
    """Rabin test for binary polynomial m of degree k."""
    k = m.bit_length() - 1
    def frob_pow(e):  # x^(2^e) mod m
        x = 2
        for _ in range(e):
            x = poly_mulmod(x, x, m)
        return x
    if frob_pow(k) != poly_mod(2, m):
        return False
    primes = [p for p in range(2, k + 1) if k % p == 0 and all(p % q for q in range(2, p))]
    for p in primes:
        h = frob_pow(k // p) ^ 2
        if poly_gcd(m, h) != 1:
            return False
    return True

class GF:
    def __init__(self, k, modulus):
        assert is_irreducible(modulus), "modulus not irreducible"
        self.k, self.m, self.q = k, modulus, 1 << k
    def mul(self, a, b):
        return poly_mulmod(a, b, self.m)
    def pow(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r
    def inv(self, a):
        assert a
        return self.pow(a, self.q - 2)
    def sqrt(self, a):
        return self.pow(a, self.q >> 1)
    def rnd(self, nonzero=False):
        while True:
            a = random.randrange(self.q)
            if a or not nonzero:
                return a

# ---------------------------------------------------------------- linear algebra

def rref(F, rows, ncols):
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv

def rank(F, rows, ncols):
    if not rows:
        return 0
    return len(rref(F, rows, ncols)[0])

def nullspace(F, rows, ncols):
    """Basis of {v : A v = 0}, A given by rows."""
    R, piv = rref(F, rows, ncols) if rows else ([], [])
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = R[i][f]  # char 2: minus = plus
        basis.append(v)
    return basis

def lincomb(F, coeffs, vecs):
    n = len(vecs[0])
    out = [0] * n
    for c, v in zip(coeffs, vecs):
        if c:
            out = [o ^ F.mul(c, x) for o, x in zip(out, v)]
    return out

def matvec(F, A, v):
    return [lincomb_row(F, row, v) for row in A]

def lincomb_row(F, row, v):
    s = 0
    for a, b in zip(row, v):
        if a and b:
            s ^= F.mul(a, b)
    return s

def span_dim(F, vecs):
    return rank(F, vecs, len(vecs[0])) if vecs else 0

def intersect(F, A, B):
    """Basis of span(A) cap span(B)."""
    n = len(A[0])
    # solve sum a_i A_i = sum b_j B_j
    cols = A + B
    rows = [[cols[j][i] for j in range(len(cols))] for i in range(n)]
    ns = nullspace(F, rows, len(cols))
    out = [lincomb(F, v[:len(A)], A) for v in ns]
    return [w for w in rref(F, out, n)[0]] if out else []

# ---------------------------------------------------------------- tensors in F^3 (x) F^3 (x) F^3

def idx(i, j, l):
    return 9 * i + 3 * j + l

def tens(u, v, g, F):
    t = [0] * 27
    for i, j, l in product(range(3), repeat=3):
        t[idx(i, j, l)] = F.mul(F.mul(u[i], v[j]), g[l])
    return t

def add(a, b):
    return [x ^ y for x, y in zip(a, b)]

def sym2(u, v, g, F):
    """(u(x)v + v(x)u)(x)g ; for u==v use tens(u,u,g) instead."""
    return add(tens(u, v, g, F), tens(v, u, g, F))

E3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

def tr_row():
    # tr(S (x) g) = sum_i S_ii g_i
    r = [0] * 27
    for i in range(3):
        r[idx(i, i, i)] = 1
    return r

def pi0_rows():
    # pi_0 : contract first factor with e_0 : (S (x) g) -> sum_j S_0j e_j (x) g
    rows = []
    for j, l in product(range(3), repeat=2):
        r = [0] * 27
        r[idx(0, j, l)] = 1
        rows.append(r)
    return rows

def sym_rows():
    rows = []
    for i in range(3):
        for j in range(i + 1, 3):
            for l in range(3):
                r = [0] * 27
                r[idx(i, j, l)] = 1
                r[idx(j, i, l)] = 1
                rows.append(r)
    return rows

def Gamma2_tensor_F3(F, basisA):
    """Spanning set of Gamma^2(A) (x) F^3 for A spanned by basisA."""
    out = []
    for g in E3:
        for a, u in enumerate(basisA):
            out.append(tens(u, u, g, F))
            for v in basisA[a + 1:]:
                out.append(sym2(u, v, g, F))
    return out

def restrict_ker(F, vecs, rows):
    """Subspace of span(vecs) killed by all rows."""
    M = [[lincomb_row(F, r, v) for v in vecs] for r in rows]
    ns = nullspace(F, M, len(vecs))
    out = [lincomb(F, c, vecs) for c in ns]
    return rref(F, out, 27)[0] if out else []

def dot(F, a, b):
    return lincomb_row(F, a, b)

def kernel_of_form(F, n):
    return nullspace(F, [n], 3)

def frob(F, v):
    return [F.mul(x, x) for x in v]

# ---------------------------------------------------------------- DA1 / DA3

def check_DA1(F, trials):
    res = []
    for _ in range(trials):
        Q = [1, F.rnd(), F.rnd()]
        def line_through(P):
            while True:
                n = [0, F.rnd(), F.rnd()]
                if n[1] or n[2]:
                    n[0] = F.mul(n[1], P[1]) ^ F.mul(n[2], P[2])
                    return n
        n1 = line_through(Q)
        n2 = line_through(Q)
        if rank(F, [n1, n2], 3) < 2:
            continue
        trr = tr_row()
        V = restrict_ker(F, [e for e in (
            [[1 if t == s else 0 for t in range(27)] for s in range(27)])], sym_rows() + [trr])
        W1 = restrict_ker(F, Gamma2_tensor_F3(F, kernel_of_form(F, n1)), [trr])
        W2 = restrict_ker(F, Gamma2_tensor_F3(F, kernel_of_form(F, n2)), [trr])
        I12 = intersect(F, W1, W2)
        # Q^2 (x) (Q^[2])^perp
        Gq = nullspace(F, [frob(F, Q)], 3)
        XQ = [tens(Q, Q, g, F) for g in Gq]
        same = (len(I12) == len(XQ) == span_dim(F, I12 + XQ))
        # C: coefficient of U1U2+U2U1 in basis (Q,U1,U2)
        U1 = [0, n1[2], n1[1]]
        U2 = [0, n2[2], n2[1]]
        Mb = [[Q[i], U1[i], U2[i]] for i in range(3)]  # columns Q,U1,U2
        # inverse of Mb
        aug = [Mb[i] + E3[i] for i in range(3)]
        R, piv = rref(F, aug, 6)
        Minv = [row[3:] for row in R]
        # S' = Minv S Minv^T ; coefficient S'_{12}
        Crows = []
        for l in range(3):
            r = [0] * 27
            for i, j in product(range(3), repeat=2):
                r[idx(i, j, l)] = F.mul(Minv[1][i], Minv[2][j])
            Crows.append(r)
        CV = [[lincomb_row(F, c, v) for c in Crows] for v in V]
        rankC = rank(F, CV, 3)
        kerC = restrict_ker(F, V, Crows)
        W12 = rref(F, W1 + W2, 27)[0]
        kerC_eq = (len(kerC) == len(W12) == span_dim(F, kerC + W12))
        # C(P^2 (x) g) = p1 p2 g for random P
        P = [1, F.rnd(), F.rnd()]
        g = [F.rnd(), F.rnd(), F.rnd()]
        cp = [lincomb_row(F, c, tens(P, P, g, F)) for c in Crows]
        pc = [lincomb_row(F, row, P) for row in Minv]  # coords (q,p1,p2)
        p1p2 = F.mul(pc[1], pc[2])
        formula = cp == [F.mul(p1p2, x) for x in g]
        # mixed tensor in V
        mixed_in_V = all(lincomb_row(F, trr, sym2(U1, U2, gg, F)) == 0 for gg in E3)
        # V_inf intersections
        p0 = pi0_rows()
        X1inf = restrict_ker(F, W1, p0)
        XQinf = restrict_ker(F, XQ, p0)
        I12inf = restrict_ker(F, I12, p0)
        Vinf = restrict_ker(F, V, p0)
        res.append(dict(dimV=len(V), dimW1=len(W1), dimW2=len(W2), dimW1capW2=len(I12),
                        cap_is_Q2xQperp=same, rankC_on_V=rankC, dim_kerC=len(kerC),
                        kerC_eq_W1plusW2=kerC_eq, C_formula=formula, mixed_in_V=mixed_in_V,
                        dimVinf=len(Vinf), dim_XE1_cap_Vinf=len(X1inf),
                        dim_XQ_cap_Vinf=len(XQinf), dim_XE1capXE2capVinf=len(I12inf)))
    return res

# ---------------------------------------------------------------- polynomials in x1,x2,x3

def padd(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) ^ c
        if not out[m]:
            del out[m]
    return out

def pmul(F, a, b):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            out[m] = out.get(m, 0) ^ F.mul(c1, c2)
            if not out[m]:
                del out[m]
    return out

def peval(F, p, x):
    s = 0
    for m, c in p.items():
        t = c
        for xi, e in zip(x, m):
            if e:
                t = F.mul(t, F.pow(xi, e))
        s ^= t
    return s

def lin(coeffs):
    return {tuple(1 if j == i else 0 for j in range(3)): c for i, c in enumerate(coeffs) if c}

def sq(i):
    return {tuple(2 if j == i else 0 for j in range(3)): 1}

def monomials(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

def hilbert_codim(F, gens, d):
    """dim F[x]_d / (gens)_d."""
    mons = monomials(d)
    pos = {m: i for i, m in enumerate(mons)}
    rows = []
    for g in gens:
        dg = sum(next(iter(g)))
        if dg > d:
            continue
        for m in monomials(d - dg):
            p = pmul(F, g, {m: 1})
            r = [0] * len(mons)
            for mm, c in p.items():
                r[pos[mm]] = c
            rows.append(r)
    return len(mons) - rank(F, rows, len(mons))

def substitute(F, p, A):
    """p(A y): x_i = sum_j A[i][j] y_j."""
    xs = [lin(A[i]) for i in range(3)]
    out = {}
    for m, c in p.items():
        t = {(0, 0, 0): c}
        for i, e in enumerate(m):
            for _ in range(e):
                t = pmul(F, t, xs[i])
        out = padd(out, t)
    return out

def det(F, M):
    n = len(M)
    M = [list(r) for r in M]
    d = 1
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c]), None)
        if p is None:
            return 0
        M[c], M[p] = M[p], M[c]
        d = F.mul(d, M[c][c])
        iv = F.inv(M[c][c])
        for i in range(c + 1, n):
            if M[i][c]:
                f = F.mul(M[i][c], iv)
                M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[c])]
    return d

def coeffs_in_y3(F, p, y1, y2):
    """Return [c0..c3] with p(y1,y2,y3) = sum c_e y3^e (p homogeneous cubic)."""
    c = [0] * 4
    for m, a in p.items():
        t = F.mul(a, F.mul(F.pow(y1, m[0]), F.pow(y2, m[1])))
        c[m[2]] ^= t
    return c

def sylvester_det(F, a, b):
    # a, b: coefficient lists of degree 3 (low->high)
    A = list(reversed(a))
    B = list(reversed(b))
    rows = []
    for s in range(3):
        rows.append([0] * s + A + [0] * (2 - s))
    for s in range(3):
        rows.append([0] * s + B + [0] * (2 - s))
    return det(F, rows)

def interpolate(F, xs, ys):
    """Newton/Lagrange interpolation, returns coeff list low->high."""
    n = len(xs)
    coeffs = [0] * n
    for i in range(n):
        # basis poly
        num = [1]
        den = 1
        for j in range(n):
            if j == i:
                continue
            num = [ (num[k-1] if k > 0 else 0) ^ (F.mul(xs[j], num[k]) if k < len(num) else 0)
                    for k in range(len(num) + 1)]
            den = F.mul(den, xs[i] ^ xs[j])
        f = F.mul(ys[i], F.inv(den))
        for k in range(n):
            coeffs[k] ^= F.mul(f, num[k])
    return coeffs

def uni_divmod(F, a, b):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    b = list(b)
    while b and b[-1] == 0:
        b.pop()
    q = [0] * max(1, len(a) - len(b) + 1)
    ib = F.inv(b[-1])
    while len(a) >= len(b) and any(a):
        s = len(a) - len(b)
        f = F.mul(a[-1], ib)
        q[s] = f
        for i, c in enumerate(b):
            a[s + i] ^= F.mul(f, c)
        while a and a[-1] == 0:
            a.pop()
    return q, a

def root_mult(F, p, r):
    m = 0
    lin_ = [r, 1]
    while True:
        q, rem = uni_divmod(F, p, lin_)
        if any(rem):
            return m
        m += 1
        p = q
        if len(p) <= 1:
            return m

def intersection_profile(F, F1, F2):
    """Generic projection: resultant in y3 after random change of coordinates.
    Returns (degree of resultant, multiplicities at the three axis points, residual degree)."""
    for _ in range(50):
        A = [[F.rnd() for _ in range(3)] for _ in range(3)]
        if det(F, A) == 0:
            continue
        G1 = substitute(F, F1, A)
        G2 = substitute(F, F2, A)
        # leading coefficient in y3 must be nonzero constant (projection centre off curves)
        if coeffs_in_y3(F, G1, 0, 0)[3] == 0 or coeffs_in_y3(F, G2, 0, 0)[3] == 0:
            continue
        # resultant in affine chart y2 = 1 as polynomial in y1 of degree <= 9
        xs = list(range(1, 15))
        ys = [sylvester_det(F, coeffs_in_y3(F, G1, t, 1), coeffs_in_y3(F, G2, t, 1)) for t in xs]
        R = interpolate(F, xs, ys)
        while R and R[-1] == 0:
            R.pop()
        # axis points e_i in y-coordinates: y = A^{-1} e_i
        aug = [A[i] + E3[i] for i in range(3)]
        Rr, piv = rref(F, aug, 6)
        Ainv = [row[3:] for row in Rr]
        axes_y = [[Ainv[r][i] for r in range(3)] for i in range(3)]
        if any(y[1] == 0 for y in axes_y):
            continue
        proj = [F.mul(y[0], F.inv(y[1])) for y in axes_y]
        if len(set(proj)) < 3:
            continue
        mults = [root_mult(F, R, t) for t in proj]
        resid = R
        for t, m in zip(proj, mults):
            for _ in range(m):
                resid, _r = uni_divmod(F, resid, [t, 1])
        while resid and resid[-1] == 0:
            resid.pop()
        return len(R) - 1, mults, len(resid) - 1, resid, A
    raise RuntimeError("no generic projection found")

def make_cubics(F, collinear=False):
    while True:
        P = [[1, F.rnd(), F.rnd()] for _ in range(3)]
        if collinear:
            # P3 on line P1P2: P3 = s P1 + (1-s) P2, affine
            s = F.rnd()
            P[2] = [1] + [F.mul(s, P[0][i]) ^ F.mul(1 ^ s, P[1][i]) for i in (1, 2)]
        rk = rank(F, P, 3)
        if collinear and (rk != 2 or len({tuple(p) for p in P}) < 3):
            continue
        if not collinear and rk != 3:
            continue
        g = []
        for Pi in P:
            Gi = nullspace(F, [frob(F, Pi)], 3)
            gi = lincomb(F, [F.rnd(), F.rnd()], Gi)
            if not any(gi):
                break
            g.append(gi)
        if len(g) < 3 or rank(F, g, 3) < 3:
            continue
        m = [[F.sqrt(x) for x in gi] for gi in g]
        if rank(F, m, 3) < 3:
            continue
        # n = sum_j x_j m_j ; L_i(x) = n(P_i) = sum_j x_j <m_j, P_i>
        Lc = [[dot(F, m[j], P[i]) for j in range(3)] for i in range(3)]
        L = [lin(Lc[i]) for i in range(3)]
        f = [pmul(F, sq(i), L[i]) for i in range(3)]
        F1 = padd(f[0], f[1])
        F2 = padd(f[0], f[2])
        return P, g, m, Lc, f, F1, F2

def projective_points(F):
    q = F.q
    yield (1, 0, 0)
    for a in range(q):
        yield (a, 1, 0)
    for a in range(q):
        for b in range(q):
            yield (a, b, 1)

def check_DA46(F, trials, brute=False, collinear=False):
    out = []
    for _ in range(trials):
        P, g, m, Lc, f, F1, F2 = make_cubics(F, collinear)
        rec = {}
        rec['Lii_zero'] = all(Lc[i][i] == 0 for i in range(3))
        rec['L_rank'] = rank(F, Lc, 3)
        rec['axes_zero'] = all(peval(F, fi, e) == 0 for fi in f for e in E3)
        rec['codim_d'] = [hilbert_codim(F, [F1, F2], d) for d in (4, 6, 8)]
        if not collinear:
            deg, mults, rdeg, resid, A = intersection_profile(F, F1, F2)
            rec['res_deg'] = deg
            rec['axis_mults'] = mults
            rec['residual_deg'] = rdeg
            nroots = sum(1 for t in range(F.q) if lincomb_row(F, resid, [F.pow(t, e) for e in range(len(resid))]) == 0) if brute else None
            rec['residual_roots_in_field'] = nroots
        if brute:
            pts = [x for x in projective_points(F)
                   if peval(F, F1, x) == 0 and peval(F, F2, x) == 0]
            inner = [x for x in pts if x[0] and x[1] and x[2]]
            rec['brute_points'] = len(pts)
            rec['brute_inner'] = len(inner)
            rec['inner_f_equal_nonzero'] = all(
                len({peval(F, fi, x) for fi in f}) == 1 and peval(F, f[0], x) != 0 for x in inner)
            if collinear:
                # relation sum d_i L_i = 0
                ns = nullspace(F, [[Lc[i][j] for i in range(3)] for j in range(3)], 3)
                d = ns[0]
                sd = [F.sqrt(x) for x in d]
                def Qstar(x):
                    return (F.mul(sd[0], F.mul(x[1], x[2])) ^ F.mul(sd[1], F.mul(x[0], x[2]))
                            ^ F.mul(sd[2], F.mul(x[0], x[1])))
                Hlike = [x for x in inner if peval(F, f[0], x) != 0]
                rec['collinear_d_all_nonzero'] = all(d)
                rec['collinear_Hlike'] = len(Hlike)
                rec['Qstar_on_Hlike'] = all(Qstar(x) == 0 for x in Hlike)
                rec['Qstar_on_axes'] = all(Qstar(e) == 0 for e in E3)
        out.append(rec)
    return out

def control_tests(F):
    """Gegenprobe of the tools: transversal intersection gives multiplicity 1,
    a common factor makes the Hilbert codimension grow."""
    # two cubics through e1,e2,e3 with generic tangents: x1x2x3 + random terms vanishing at axes
    def rand_cubic_through_axes():
        p = {}
        for m in monomials(3):
            if 3 in m:
                continue
            c = F.rnd()
            if c:
                p[m] = c
        return p
    G1, G2 = rand_cubic_through_axes(), rand_cubic_through_axes()
    deg, mults, rdeg, resid, A = intersection_profile(F, G1, G2)
    common = lin([F.rnd(nonzero=True), F.rnd(), F.rnd()])
    H1 = pmul(F, common, {(2, 0, 0): 1, (0, 1, 1): F.rnd(nonzero=True)})
    H2 = pmul(F, common, {(0, 2, 0): 1, (1, 0, 1): F.rnd(nonzero=True)})
    return dict(generic_axis_mults=mults, generic_res_deg=deg,
                common_factor_codims=[hilbert_codim(F, [H1, H2], d) for d in (4, 6, 8)])

def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261210
    random.seed(seed)
    print("seed", seed)
    F8 = GF(8, 0x11B)
    F16 = GF(16, 0x1002B)
    for F in (F8, F16):
        print(f"== GF(2^{F.k}) DA1/DA3 ==")
        for r in check_DA1(F, 5):
            print(r)
    for F in (F8, F16):
        print(f"== GF(2^{F.k}) DA4/DA6 noncollinear ==")
        for r in check_DA46(F, 5, brute=(F.k == 8)):
            print(r)
    print("== GF(2^8) DA5 collinear ==")
    for r in check_DA46(F8, 5, brute=True, collinear=True):
        print(r)
    print("== control ==")
    for F in (F8, F16):
        print(F.k, control_tests(F))

if __name__ == "__main__":
    main()
```

## Anhang B: Rohausgabe

```
seed 20261210
== GF(2^8) DA1/DA3 ==
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
== GF(2^16) DA1/DA3 ==
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
{'dimV': 17, 'dimW1': 8, 'dimW2': 8, 'dimW1capW2': 2, 'cap_is_Q2xQperp': True, 'rankC_on_V': 3, 'dim_kerC': 14, 'kerC_eq_W1plusW2': True, 'C_formula': True, 'mixed_in_V': True, 'dimVinf': 8, 'dim_XE1_cap_Vinf': 2, 'dim_XQ_cap_Vinf': 0, 'dim_XE1capXE2capVinf': 0}
== GF(2^8) DA4/DA6 noncollinear ==
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': 3, 'brute_points': 6, 'brute_inner': 3, 'inner_f_equal_nonzero': True}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': 0, 'brute_points': 3, 'brute_inner': 0, 'inner_f_equal_nonzero': True}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': 0, 'brute_points': 3, 'brute_inner': 0, 'inner_f_equal_nonzero': True}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': 1, 'brute_points': 4, 'brute_inner': 1, 'inner_f_equal_nonzero': True}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': 3, 'brute_points': 6, 'brute_inner': 3, 'inner_f_equal_nonzero': True}
== GF(2^16) DA4/DA6 noncollinear ==
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': None}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': None}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': None}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': None}
{'Lii_zero': True, 'L_rank': 3, 'axes_zero': True, 'codim_d': [9, 9, 9], 'res_deg': 9, 'axis_mults': [2, 2, 2], 'residual_deg': 3, 'residual_roots_in_field': None}
== GF(2^8) DA5 collinear ==
{'Lii_zero': True, 'L_rank': 2, 'axes_zero': True, 'codim_d': [9, 9, 9], 'brute_points': 5, 'brute_inner': 2, 'inner_f_equal_nonzero': False, 'collinear_d_all_nonzero': True, 'collinear_Hlike': 1, 'Qstar_on_Hlike': True, 'Qstar_on_axes': True}
{'Lii_zero': True, 'L_rank': 2, 'axes_zero': True, 'codim_d': [9, 9, 9], 'brute_points': 5, 'brute_inner': 2, 'inner_f_equal_nonzero': False, 'collinear_d_all_nonzero': True, 'collinear_Hlike': 1, 'Qstar_on_Hlike': True, 'Qstar_on_axes': True}
{'Lii_zero': True, 'L_rank': 2, 'axes_zero': True, 'codim_d': [9, 9, 9], 'brute_points': 5, 'brute_inner': 2, 'inner_f_equal_nonzero': False, 'collinear_d_all_nonzero': True, 'collinear_Hlike': 1, 'Qstar_on_Hlike': True, 'Qstar_on_axes': True}
{'Lii_zero': True, 'L_rank': 2, 'axes_zero': True, 'codim_d': [9, 9, 9], 'brute_points': 5, 'brute_inner': 2, 'inner_f_equal_nonzero': False, 'collinear_d_all_nonzero': True, 'collinear_Hlike': 1, 'Qstar_on_Hlike': True, 'Qstar_on_axes': True}
{'Lii_zero': True, 'L_rank': 2, 'axes_zero': True, 'codim_d': [9, 9, 9], 'brute_points': 5, 'brute_inner': 2, 'inner_f_equal_nonzero': False, 'collinear_d_all_nonzero': True, 'collinear_Hlike': 1, 'Qstar_on_Hlike': True, 'Qstar_on_axes': True}
== control ==
8 {'generic_axis_mults': [1, 1, 1], 'generic_res_deg': 9, 'common_factor_codims': [9, 11, 13]}
16 {'generic_axis_mults': [1, 1, 1], 'generic_res_deg': 9, 'common_factor_codims': [9, 11, 13]}
```
