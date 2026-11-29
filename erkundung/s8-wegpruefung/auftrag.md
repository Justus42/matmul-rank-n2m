Unten steht ein mathematischer Text in drei Teilen. Teil A enthält Bezeichnungen und früher formulierte Glieder (K-…) mit ihren Beweisen; sie sind für das Format <3,2,7> und Länge 34 geschrieben und werden in Teil B und C mit 7 → 12 und 34 → 58 (allgemein m = 5k + 2, r = 24k + 10) benutzt. Teil B und Teil C sind zwei Niederschriften derselben Schlusskette. Sie beginnt bei der Annahme dim K″ ≤ 36 (in Teil C „(A36)“ genannt; in Teil B steht dafür Abschnitt 4.3) und endet bei einem Widerspruch. Die Annahme selbst ist nicht Gegenstand. Markierungen wie [A], [H], [R], „trägt“ oder „ungeprüft“ stammen von den Verfassern und sind ohne Bedeutung für die Aufgabe.

Aufgabe: Lies die Schlusskette in Teil B (Abschnitte 4.5 bis 4.9) und Teil C Schritt für Schritt nach. An welcher Stelle folgt ein Schritt nicht? Nenne jede solche Stelle genau (Teil, Abschnitt, Satz), mit dem Grund, und wenn möglich mit einem Gegenbeispiel oder der fehlenden Voraussetzung. Unterscheide dabei „folgt nicht“ von „folgt, ist aber knapp begründet“. Wenn du keine solche Stelle findest, sage das ausdrücklich und nenne die Schritte, die du nicht nachvollziehen konntest, weil eine Definition oder ein Glied in Teil A fehlt. Antworte auf Deutsch.

# Teil A: Bezeichnungen und Glieder

lean/prosa/s5_327_kette.md, Zeilen 32–106

## 1. Begriffe

### 1.1 Verfahren, Rang, Brent-Gleichungen

Sei F ein Körper, m ≥ 1, r ≥ 0. Ein **Verfahren der Länge r für ⟨3,2,m⟩ über F** besteht aus Linearformen α_t : F^{3×2} → F, Linearformen β_t : F^{2×m} → F und Matrizen C_t ∈ F^{3×m} (t = 1, …, r), so dass

  AB = Σ_{t=1}^{r} α_t(A)·β_t(B)·C_t  für alle A ∈ F^{3×2}, B ∈ F^{2×m}.            (Z)

**R_F(⟨3,2,m⟩)** ist die kleinste Länge eines Verfahrens über F (der Tensorrang).

Die Identität (Z) ist bilinear in (A, B). Sie gilt deshalb genau dann, wenn sie für alle Paare von Basismatrizen gilt:

  Σ_t α_t(e_{ij})·β_t(e_{kl})·C_t = e_{ij}·e_{kl}  für alle i ∈ {0,1,2}, j, k ∈ {0,1}, l ∈ {1, …, m}.   (**Brent-Gleichungen**)

Rechts steht e_{il} ∈ F^{3×m}, falls j = k, und 0 sonst.

**Koeffizientenmatrix.** Jede Linearform α auf F^{3×2} schreibt sich eindeutig als α(X) = Σ_{i,j} α_{ij} X_{ij}. Die Matrix (α_{ij}) ∈ F^{3×2} heißt wieder α. Der **Rang von α_t** ist der Rang dieser Matrix. Für einen Spaltenvektor x ∈ F^3 und einen Zeilenvektor p ∈ F^{1×2} ist xp ∈ F^{3×2} und α(xp) = xᵀ·α·pᵀ.

### 1.2 Yangs Bezeichnungen (für ein Verfahren der Länge r)

- D(A) ∈ F^{r×r} ist die Diagonalmatrix mit den Einträgen α_1(A), …, α_r(A). D ist linear in A. Für einen Vektor v ist D(A)·v = (α_t(A)·v_t)_t.
- ℬ(B) := (β_1(B), …, β_r(B)) ∈ F^r. ℬ ist linear.
- W : F^r → F^{3×m}, W(v) := Σ_t v_t·C_t. W ist linear. **K′ := ker W.**
- (Z) ist gleichwertig zu **W(D(A)·ℬ(B)) = AB** für alle A, B (Z′).
- f_i : F^{2×m} → F^r, **f_i(x) := D(e_{i0}^{(3×2)})·ℬ(x)** für i = 0, 1, 2.
- g : F^{2×m} → F^r, g(x) := D(e_{01}^{(3×2)})·ℬ(x) − D(e_{00}^{(3×2)})·ℬ(e_{01}^{(2×2)}·x). Dabei ist e_{01}^{(2×2)}·x die Matrix, deren Zeile 0 die Zeile 1 von x ist und deren Zeile 1 null ist.
- **U** := {x ∈ F^{2×m} : Zeile 0 von x ist null}. dim U = m.
- **J := f_0(U).**
- **Q := K′/J** (sobald J ⊆ K′ gezeigt ist, Glied K-14). Für y ∈ K′ ist [y] seine Klasse in Q.
- F_i : U → Q, F_i(x) := [f_i(x)] für i = 1, 2.
- ℓ : U × U → K′, ℓ(u_1, u_2) := f_1(u_1) + f_2(u_2). L : U × U → Q, L(u_1, u_2) := [ℓ(u_1, u_2)] = F_1(u_1) + F_2(u_2). **rk L := dim im L.**
- H : U → Q × Q, H(x) := (F_2(x), −F_1(x)). **rk H := dim im H.** **N := ker H = ker F_1 ∩ ker F_2.** Also dim N = m − rk H.
- Φ : U × U × U → im L × Q × Q, Φ(u_1, u_2, x) := ([ℓ(u_1, u_2)], [−g(u_1) + f_2(x)], [−g(u_2) − f_1(x)]).
- **Δ := 2·rk H − rk L.**
- **Ŝ** := {x ∈ N : f_1(x) ∈ f_0(N) und f_2(x) ∈ f_0(N)}. (In den Quellen heißt dieser Raum S. Der Buchstabe S bezeichnet hier nur die Basiswechselmatrix.)
- ρ := max{rk(γ_1F_1 + γ_2F_2) : (γ_1, γ_2) ∈ F²} (nur in Glied K-20).

**Starke Normalisierung.**

- **(SN1)** D(e_{00}) ist invertierbar, das heißt α_t(e_{00}) ≠ 0 für alle t.
- **(SN2)** Für jedes x ∈ F^{2×m} mit x ≠ 0 sind f_0(x), f_1(x), f_2(x) linear unabhängig.

### 1.3 Basiswechsel und Normalform

Sei V = (α_t, β_t, C_t)_{t=1..r} ein Verfahren über einem Körper K. Für S ∈ GL_3(K), T ∈ GL_2(K) ist **V^{(S,T)}** das Verfahren

  α′_t(A) := α_t(S·A·T),  β′_t(B) := β_t(T^{−1}·B),  C′_t := S^{−1}·C_t.

(Dass das ein Verfahren ist, ist Glied K-10.) Die Spalten von S heißen s_0, s_1, s_2, die Zeilen von T heißen p (erste Zeile) und p′ (zweite Zeile).

Ab Abschnitt 3 ist **F ein beliebiger Körper und K ein algebraischer Abschluss von F.** Ein Verfahren über F ist auch eines über K (Glied K-8). Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über K.

- 𝒢 := GL_3(K) × GL_2(K), als Teilmenge von K^{9+4} mit der Zariski-Topologie (offen sind die Mengen {x ∈ 𝒢 : nicht alle f ∈ M verschwinden in x} für Mengen M von Polynomen).
- **𝒢*** := {(S, T) ∈ 𝒢 : V^{(S,T)} erfüllt (SN1) und (SN2)}.
- Für (S, T) ∈ 𝒢* ist die **Normalform zu (S, T)** das Verfahren V̂, das aus V^{(S,T)} = (α′_t, β′_t, C′_t) durch **Skalierung** entsteht: α̂_t := α′_t / α′_t(e_{00}), β̂_t := β′_t, Ĉ_t := α′_t(e_{00})·C′_t.
- **Eine Normalform von V** ist die Normalform zu irgendeinem (S, T) ∈ 𝒢*. Alle Aussagen „in jeder Normalform“ meinen: für jedes (S, T) ∈ 𝒢*.

### 1.4 Koordinaten in einer Normalform (m = 7, r = 34)

Sei V̂ eine Normalform eines Verfahrens der Länge 34 für ⟨3,2,7⟩ über K. Alle Begriffe aus 1.2 werden für V̂ gebildet (also D, ℬ, W, K′, f_i, J, Q, L, H, N, Ŝ von V̂).

- a_i := (α̂_t(e_{i0}))_t ∈ K^34 und b_i := (α̂_t(e_{i1}))_t ∈ K^34 für i = 0, 1, 2. Nach der Skalierung ist **a_0 = 1** (der Vektor aus lauter Einsen). Die Koeffizientenmatrix von α̂_t hat die Spalten a(t) := (1, a_1(t), a_2(t))ᵀ und b(t) := (b_0(t), b_1(t), b_2(t))ᵀ.
- Der **a-Punkt** von t ist ξ(t) := (a_1(t), a_2(t)) ∈ K². Π ist die Menge der verschiedenen a-Punkte. Die **Faser** über ξ ∈ Π ist T_ξ := {t : ξ(t) = ξ}.
- p_k := (β̂_t(e_{0k}))_t und q_k := (β̂_t(e_{1k}))_t für k = 1, …, 7.
- **c_i := b_i − a_i·b_0** für i = 1, 2. **ω_{ik} := a_i·b_k − a_k·b_i** für 0 ≤ i, k ≤ 2. Es ist ω_{0k} = c_k für k = 1, 2.
- **P_d** ist der Raum der formalen Polynome vom Grad ≤ d in zwei Variablen (dim P_d = (d+1)(d+2)/2). 𝒜 := K[a_1, a_2] ist der Polynomring. Ein Polynom f ∈ 𝒜 wirkt auf K^34 durch f·v := (f(ξ(t))·v_t)_t. Für v ∈ K^34 ist **v·P_d := {f·v : f ∈ P_d}** (ein Unterraum von K^34, das Bild von P_d) und 𝒜·v := {f·v : f ∈ 𝒜}. Ein Unterraum M ⊆ K^34 heißt **𝒜-Modul**, wenn a_1·M ⊆ M und a_2·M ⊆ M.
- **K″ := K′ + a_1·K′ + a_2·K′.**
- **J³_0** := {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1·j_1 + a_2·j_2 = 0}, und für j = (j_0, j_1, j_2) ∈ J³_0 ist **Θ(j) := b_0·j_0 + b_1·j_1 + b_2·j_2**.
- π und κ: siehe K-22. w und e: siehe K-23. u (bei e = 3) und u_1, u_2 (bei e = 2): siehe K-28 und K-30. 𝒢_gen und 𝒢_3: siehe K-34. Y, Ω, Π_1: siehe K-35. τ, ν: siehe K-36.
- **Σ := {t : w_t ≠ 0}**, der Träger von w.
- **Y := {t : α̂_t hat Rang 1}**, **Ω := {t : α̂_t hat Rang 2}**. (In den Quellen zu e = 3 heißt Ω „Z“.)
- χ_ξ ∈ 𝒜 für ξ ∈ Π: siehe K-2. M_ξ := χ_ξ·K″, d_ξ := dim M_ξ.

**Unterschiedliche Bedeutungen gleicher Buchstaben, die hier vermieden sind:** K ist der Körper, K′ und K″ sind Unterräume von K^34. Die Bedingungen (A) bis (D) sind die Brent-Gruppen (K-22). (T1) bis (T5) sind Grundtatsachen über Verfahren (K-7), in den Quellen G1 bis G4. (G0) bis (G5) sind die Eigenschaften aus Satz G (K-35). In den Quellen heißen die Operatoren τ, ν aus K-36 „B_p“, „N_p“ und die Abbildung η aus K-37 „φ_z“; die Buchstaben B, N, φ sind hier anders belegt.


lean/prosa/s5_327_kette.md, Zeilen 126–133

### K-2 (Interpolation)

**Wortlaut.** Sei K ein Körper und Π ⊆ K² endlich. Zu jedem ξ ∈ Π gibt es χ_ξ ∈ 𝒜 = K[a_1, a_2] mit χ_ξ(ξ) = 1 und χ_ξ(ξ′) = 0 für alle ξ′ ∈ Π ∖ {ξ}. Folglich ist jede Funktion Π → K die Einschränkung eines Polynoms.

**Voraussetzungen.** Keine.

**Beweis.** Für ξ′ ≠ ξ unterscheiden sich ξ und ξ′ in einer Koordinate, etwa der i-ten. Setze λ_{ξ′} := a_i − ξ′_i. Dann λ_{ξ′}(ξ′) = 0 und λ_{ξ′}(ξ) ≠ 0. Setze χ_ξ := Π_{ξ′ ≠ ξ} λ_{ξ′} / Π_{ξ′ ≠ ξ} λ_{ξ′}(ξ). Eine Funktion φ : Π → K ist die Einschränkung von Σ_ξ φ(ξ)·χ_ξ. ∎


lean/prosa/s5_327_kette.md, Zeilen 165–180

### K-6 (Zerlegung eines 𝒜-Moduls nach Fasern)

**Wortlaut.** Sei K ein Körper, r ≥ 1, und seien Punkte ξ(t) ∈ K² für t = 1, …, r gegeben. 𝒜 = K[a_1, a_2] wirke auf K^r durch f·v := (f(ξ(t))·v_t)_t. Seien Π, T_ξ, χ_ξ wie in 1.4 und K-2. Sei M ⊆ K^r ein 𝒜-Modul. Dann gilt:
 (i) χ_ξ·v ist der Vektor, der auf T_ξ gleich v und sonst 0 ist. Jedes f ∈ 𝒜 wirkt auf K^{T_ξ} als der Skalar f(ξ).
 (ii) M = ⊕_{ξ∈Π} M_ξ mit M_ξ := χ_ξ·M = M ∩ K^{T_ξ}.
 (iii) Ist X eine Vereinigung von Fasern, dann M ∩ K^X = ⊕_{T_ξ ⊆ X} M_ξ, und die Einschränkung M → M|_X bildet ⊕_{T_ξ⊆X} M_ξ bijektiv auf M|_X ab; dim M|_X = Σ_{T_ξ ⊆ X} dim M_ξ.
 (iv) Für v ∈ K^r ist χ_ξ·(𝒜·v) = K·(χ_ξ·v).

**Voraussetzungen.** K-2.

**Beweis.** (i) χ_ξ(ξ(t)) ist 1 für t ∈ T_ξ und 0 sonst. Auf T_ξ ist ξ(t) = ξ, also f(ξ(t)) = f(ξ).
(ii) Weil M ein 𝒜-Modul ist, gilt χ_ξ·M ⊆ M, und χ_ξ·M ⊆ K^{T_ξ}. Umgekehrt ist v = χ_ξ·v für v ∈ M ∩ K^{T_ξ}. Für v ∈ M ist v = Σ_ξ χ_ξ·v, weil die Fasern die Indexmenge zerlegen. Die Summe ist direkt, weil die Träger disjunkt sind.
(iii) Folgt aus (ii): Ein v ∈ M ist genau dann in K^X, wenn χ_ξ·v = 0 für T_ξ ⊄ X. Die Einschränkung auf X ist auf ⊕_{T_ξ⊆X} M_ξ injektiv, und für v ∈ M ist v|_X = (Σ_{T_ξ⊆X} χ_ξ·v)|_X.
(iv) Nach (i) ist χ_ξ·(f·v) = f(ξ)·χ_ξ·v. ∎

---

lean/prosa/s5_327_kette.md, Zeilen 239–489

### K-12 (Skalierung; Eigenschaften einer Normalform)

**Wortlaut.** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über K und (S, T) ∈ 𝒢*. Die Normalform V̂ zu (S, T) (1.3) ist ein Verfahren der Länge r über K, das (SN1) und (SN2) erfüllt, mit α̂_t(e_{00}) = 1 für alle t. Die Koeffizientenmatrix von α̂_t ist ein von 0 verschiedenes Vielfaches von Sᵀα_tTᵀ, hat also denselben Rang wie α_t. In V̂ ist D(e_{00}) die Einheitsmatrix, f_0 = ℬ, und f_i(x) = a_i·f_0(x) für i = 0, 1, 2 (mit a_i aus 1.4).

**Voraussetzungen.** K-10.

**Beweis.** Sei c_t := α′_t(e_{00}) ≠ 0 (SN1 für V^{(S,T)}). Σ_t (α′_t/c_t)(A)·β′_t(B)·(c_tC′_t) = AB. α̂_t(e_{00}) = 1, also (SN1). Für V̂ ist D̂(A) = D′(e_{00})^{−1}D′(A) und ℬ̂ = ℬ′, also f̂_i = D′(e_{00})^{−1}f′_i. Lineare Unabhängigkeit bleibt unter der invertierbaren Matrix D′(e_{00})^{−1} erhalten: (SN2). Die Aussage über die Koeffizientenmatrix folgt aus K-10. Schließlich D̂(e_{00}) = I und D̂(e_{i0}) = Diagonalmatrix mit Diagonale a_i, also f̂_i(x) = a_i·ℬ̂(x). ∎

---

## 4. Yangs Maschine für n = 3 und der Restfall

In K-13 bis K-17 ist V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem beliebigen Körper K, m ≥ 1, mit den Bezeichnungen aus 1.2. Die Voraussetzungen (SN1), (SN2) stehen jeweils dabei.

### K-13 (Lemma B: Dimensionszuwachs)

**Wortlaut.** V erfülle (SN1) und (SN2). Dann gilt für jeden Unterraum X ⊆ K^{2×m} mit X ≠ 0:
  dim(f_0(X) + f_1(X) + f_2(X)) ≥ dim X + 2.

**Voraussetzungen.** (SN1), (SN2), K-7 (T4).

**Beweis.** Sei P_i := D(e_{i0})·D(e_{00})^{−1} (diagonal). Dann f_i = P_i∘f_0. Sei E_j ⊆ K^r (j = 0, …, r) der Raum der Vektoren, deren Einträge mit Index > j null sind. 0 = E_0 ⊂ E_1 ⊂ … ⊂ E_r = K^r, dim E_j = j, und jede Diagonalmatrix bildet jedes E_j in sich ab. Weil f_0 injektiv ist (T4) und X ≠ 0, ist f_0(X) ≠ 0. Sei j minimal mit 𝒳 := f_0(X) ∩ E_j ≠ 0 (j ≥ 1). Dann ist dim 𝒳 = 1: 𝒳 ∩ E_{j−1} = 0, und E_j/E_{j−1} hat Dimension 1. Also 𝒳 = span{f_0(v)} mit v ∈ X, v ≠ 0. Sei 𝒯 := span{f_0(v), f_1(v), f_2(v)}. Nach (SN2) ist dim 𝒯 = 3. Weil f_i(v) = P_if_0(v) ∈ E_j, ist 𝒯 ⊆ E_j. Also f_0(X) ∩ 𝒯 ⊆ f_0(X) ∩ E_j = 𝒳 ⊆ 𝒯, das heißt f_0(X) ∩ 𝒯 = 𝒳. Damit dim(f_0(X) + 𝒯) = dim X + 3 − 1. Weil f_0(X) + 𝒯 ⊆ f_0(X) + f_1(X) + f_2(X), folgt die Behauptung. ∎

### K-14 (Lemma C, D, E: Inklusionen und Vertauschungen)

**Wortlaut.** V erfülle (SN1).
 (i) Für x ∈ U sind f_0(x), f_1(x), f_2(x), g(x) in K′. Insbesondere J = f_0(U) ⊆ K′, dim J = m, Q = K′/J ist erklärt, und dim Q = r − 4m.
 (ii) (Lemma D) Für jedes x ∈ K^{2×m} ist D(e_{10})·f_2(x) − D(e_{20})·f_1(x) = 0.
 (iii) (Lemma E) Für alle i und y ist D(e_{i0})·f_0(y) = D(e_{00})·f_i(y).
 (iv) Für y ∈ U und i ∈ {0, 1, 2} ist e_{i0}^{(3×2)}·y = 0, und e_{i0}^{(3×2)}·e_{01}^{(2×2)} = e_{i1}^{(3×2)}.

**Voraussetzungen.** (SN1), K-7.

**Beweis.** (i) Nach (T5) ist W(f_i(x)) die Matrix mit der Zeile 0 von x in Zeile i, für x ∈ U also 0. W(g(x)) = e_{01}x − e_{00}(e_{01}^{(2×2)}x) = e_{01}x − e_{01}x = 0 nach (D2), weil e_{00}^{(3×2)}e_{01}^{(2×2)} = e_{01}^{(3×2)}. dim J = m nach (T4), dim K′ = r − 3m nach (T3). (ii) Beide Terme sind D(e_{10})D(e_{20})ℬ(x) nach (D1). (iii) (D1). (iv) Matrixrechnung. ∎

### K-15 (Lemma 10, Kern von Φ, und die Grundungleichung (G))

**Wortlaut.** V erfülle (SN1). Dann ist Φ (1.2) wohldefiniert und linear, ker Φ = {(0, 0, x) : x ∈ N}, und

  **2m + rk H ≤ rk L + 2·dim Q.**                                                  (G)

**Voraussetzungen.** (SN1), K-7, K-14.

**Name.** In den Quellen heißt die erste Aussage „Lemma F (= Paper Lemma 10)“. Der Name Lemma F bezeichnet in dieser Datei nur das spätere Glied über Paare von Formen (Abschnitt 7).

**Beweis.** Wohldefiniert nach K-14 (i). „⊇“: Φ(0, 0, x) = (0, F_2(x), −F_1(x)) = 0 für x ∈ N. „⊆“: Sei Φ(u_1, u_2, x) = 0. Dann gibt es y_0, y_1, y_2 ∈ U mit

 ℓ(u_1, u_2) = f_0(y_0),  −g(u_1) + f_2(x) = f_0(y_1),  −g(u_2) − f_1(x) = f_0(y_2).

Bilde D(e_{01})·(erste) + D(e_{10})·(zweite) + D(e_{20})·(dritte). Links fallen die x-Terme nach K-14 (ii) weg. Es bleibt

 D(e_{01})[D(e_{10})ℬ(u_1) + D(e_{20})ℬ(u_2)] − D(e_{10})[D(e_{01})ℬ(u_1) − D(e_{00})ℬ(e_{01}u_1)] − D(e_{20})[D(e_{01})ℬ(u_2) − D(e_{00})ℬ(e_{01}u_2)],

und nach (D1) heben sich die Terme mit D(e_{01})D(e_{i0}) weg: Links steht D(e_{00})[D(e_{10})ℬ(e_{01}u_1) + D(e_{20})ℬ(e_{01}u_2)]. Rechts steht nach (D1) D(e_{00})[D(e_{01})ℬ(y_0) + D(e_{10})ℬ(y_1) + D(e_{20})ℬ(y_2)]. Kürze die invertierbare Matrix D(e_{00}) (SN1) und wende W an, mit (D2):

 e_{10}e_{01}u_1 + e_{20}e_{01}u_2 = e_{01}y_0 + e_{10}y_1 + e_{20}y_2.

Nach K-14 (iv) ist das e_{11}u_1 + e_{21}u_2 = e_{01}y_0. Links steht eine 3×m-Matrix mit Zeile 0 gleich null, Zeile 1 gleich Zeile 1 von u_1, Zeile 2 gleich Zeile 1 von u_2. Rechts ist nur Zeile 0 von null verschieden. Also sind die Zeilen 1 von u_1 und u_2 null, und weil u_1, u_2 ∈ U, ist u_1 = u_2 = 0. Dann Φ(0, 0, x) = (0, F_2(x), −F_1(x)) = 0, also x ∈ N.

(G): Rangsatz für Φ: dim im Φ = 3m − dim N, und dim im Φ ≤ rk L + 2·dim Q. Mit dim N = m − rk H folgt (G). ∎

### K-16 (Lemma H)

**Wortlaut.** V erfülle (SN1). Dann gilt dim Ŝ ≥ dim N − Δ.

**Voraussetzungen.** (SN1), K-7 (T4), K-14 (ii), (iii).

**Beweis.** Sei x ∈ N. Dann F_1(x) = F_2(x) = 0, also f_1(x), f_2(x) ∈ J = f_0(U). Weil f_0 injektiv ist, gibt es eindeutige σ_1(x), σ_2(x) ∈ U mit f_0(σ_1(x)) = f_2(x) und f_0(σ_2(x)) = −f_1(x). σ := (σ_1, σ_2) : N → U × U ist linear.
*Schritt 1: σ(N) ⊆ ker L.* Nach K-14 (ii), (iii): 0 = D(e_{10})f_2(x) − D(e_{20})f_1(x) = D(e_{10})f_0(σ_1x) + D(e_{20})f_0(σ_2x) = D(e_{00})[f_1(σ_1x) + f_2(σ_2x)]. Kürzen von D(e_{00}) gibt ℓ(σ(x)) = 0, also L(σ(x)) = 0.
*Schritt 2: N × N ⊆ ker L.* L(a, b) = F_1(a) + F_2(b) = 0 für a, b ∈ N.
*Schritt 3: Ŝ = σ^{−1}(N × N).* Für x ∈ N liegt f_2(x) = f_0(σ_1x) genau dann in f_0(N), wenn σ_1(x) ∈ N (f_0 injektiv); ebenso f_1(x) = f_0(−σ_2x).
*Schritt 4.* Die von σ induzierte Abbildung N/Ŝ → ker L/(N × N) ist injektiv. Also dim N − dim Ŝ ≤ dim ker L − 2·dim N = (2m − rk L) − 2(m − rk H) = Δ. ∎

### K-17 (Lemma I)

**Wortlaut.** V erfülle (SN1) und (SN2). Dann gilt Δ ≥ min(2, dim N).

**Voraussetzungen.** (SN1), (SN2), K-13, K-16.

**Beweis.** Ist Ŝ = 0, dann gibt K-16 Δ ≥ dim N. Ist Ŝ ≠ 0: f_0(Ŝ) ⊆ f_0(N) (weil Ŝ ⊆ N), und f_1(Ŝ), f_2(Ŝ) ⊆ f_0(N) nach Definition von Ŝ. Mit K-13 für X = Ŝ: dim Ŝ + 2 ≤ dim f_0(N) = dim N. Mit K-16: Δ ≥ dim N − dim Ŝ ≥ 2. ∎

### K-18 (untere Schranke 34 und ihre Folgen)

**Wortlaut.**
 (a) Jedes Verfahren der Länge r für ⟨3,2,7⟩ über einem Körper, das (SN1) und (SN2) erfüllt, hat r ≥ 34.
 (b) R_F(⟨3,2,7⟩) ≥ 34 für jeden Körper F.
 (c) Ist V ein Verfahren der Länge 34 für ⟨3,2,7⟩ über F, dann ist kein α_t die Nullform, und für V über K = F̄ ist 𝒢* ≠ ∅.

**Voraussetzungen.** K-8, K-9, K-10, K-11, K-14 (i), K-15, K-17.

**Beweis.** (a) Hier m = 7 und dim Q = r − 28 ≥ 0 (K-14 (i)). Angenommen r ≤ 33, also dim Q ≤ 5. Wegen rk L ≤ dim Q gibt (G): 14 + rk H ≤ 3·dim Q ≤ 15, also rk H ≤ 1 und dim N = 7 − rk H ≥ 6. K-17 gibt Δ ≥ 2, also rk L ≤ 2·rk H − 2 ≤ 0. Dann rk L = 0, und (G) gibt 14 ≤ 14 + rk H ≤ 2·dim Q ≤ 10. Widerspruch.
(b) Sei V ein Verfahren der Länge r über F. Nach K-8 ist es eines über K = F̄. Nach K-9 gibt es eines der Länge r′ ≤ r über K ohne Nullformen, mit r′ ≥ 1 (für r′ = 0 wäre AB = 0 für alle A, B). K ist unendlich. Nach K-11 gibt es (S, T) mit (SN1), (SN2) für das gestrichene Verfahren, und nach K-10 hat V^{(S,T)} dieselbe Länge r′. Nach (a) ist r ≥ r′ ≥ 34.
(c) Wäre α_t = 0, gäbe K-9 ein Verfahren der Länge 33 über F, im Widerspruch zu (b). Nach K-8 ist auch über K kein α_t die Nullform, und K-11 gibt 𝒢* ≠ ∅. ∎

**Fundstelle in der Literatur (nicht benutzt).** (b) ist Satz 1 von J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393v3 (12.10.2026), für m = 7: ⌈(24·7+2)/5⌉ = 34. Es folgt auch aus Satz 1 von A. Tsyganov, U. Parkina, S. Samsonov, M. Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054v1 (18.09.2026): R > 24m/5 = 33,6. Die Kette benutzt diese Zitate nicht, sondern (a) bis (c).

### K-19 (der Restfall)

**Wortlaut.** Sei V̂ ein Verfahren der Länge 34 für ⟨3,2,7⟩ über einem Körper, das (SN1) und (SN2) erfüllt. Insbesondere gilt das für jede Normalform eines Verfahrens der Länge 34 (K-12). Dann gilt:

  dim Q = 6,  rk L = 6,  rk H = 4,  dim N = 3,  Δ = 2,  dim Ŝ = 1.

**Voraussetzungen.** (SN1), (SN2), K-12 (nur für den Zusatz über Normalformen), K-13, K-14 (i), K-15, K-16, K-17.

**Beweis.** dim Q = 34 − 28 = 6 (K-14 (i)). (G) lautet 14 + rk H ≤ rk L + 12, also

 rk H ≤ rk L − 2.                                                                   (1)

Wegen rk L ≤ dim Q = 6 folgt rk H ≤ 4, also dim N = 7 − rk H ≥ 3. K-17 gibt Δ ≥ 2, also

 rk L + 2 ≤ 2·rk H.                                                                 (2)

Aus (1) und (2): rk L + 2 ≤ 2·rk H ≤ 2·rk L − 4, also rk L ≥ 6. Mit rk L ≤ 6 ist rk L = 6. Dann rk H ≤ 4 nach (1) und rk H ≥ 4 nach (2). Also rk H = 4, dim N = 3, Δ = 8 − 6 = 2. K-16 gibt dim Ŝ ≥ 3 − 2 = 1. Also Ŝ ≠ 0, und K-13 für X = Ŝ gibt dim Ŝ + 2 ≤ dim(f_0(Ŝ) + f_1(Ŝ) + f_2(Ŝ)) ≤ dim f_0(N) = 3 (wie im Beweis von K-17). Also dim Ŝ = 1. ∎

**Rechnung zur Kontrolle (kein Teil des Beweises).** Das Programm `erkundung/s3-04-restfaelle-327.py` (Python 3, nur ganze Zahlen, ohne Abhängigkeiten, SHA-256 `83de52bca9f8a2c996dc1140388c0869d2673a6c7ad246e2df8253bd3de4a711`) zählt für ⟨3,2,7⟩ bei Länge 34 alle ganzzahligen Quadrupel (ρ, rk L, rk H, s) in den Bereichen 0 ≤ ρ ≤ 7, 0 ≤ rk L ≤ 6, 0 ≤ rk H ≤ 7, 0 ≤ s ≤ 7 − ρ vollständig ab und behält die, die alle seine Bedingungen erfüllen. Seine Bedingungen sind mehr als die oben benutzten: (G), rk L ≤ dim Q, Lemma I (K-17), dazu rk H ≥ ρ, rk L ≤ 2ρ, „rk L = 2ρ ⇒ ρ = 7“ (K-20), Lemma 8′ (rk L ≥ 2), Lemma 14 (ρ ≥ 2), Lemma 11 (2 rk H ≥ rk L), rk H = ρ + s und triviale Schranken. Aufruf `python3 erkundung/s3-04-restfaelle-327.py`, am 26.11.2026 um 14:53:28 UTC in diesem Auftrag laufen gelassen, Laufzeit unter 1 Sekunde. Die Ausgabe für diese Rolle lautet wörtlich:

```
== Main: <3,2,7>, r = 34, role n=3 (A is 3x2, U has dim 7) ==
<3,2,7> r=34 q=6 d=2: 1 residual (rho,rkL,rkH) cases
  rho=4 rkL=6 rkH=4 s in [0]  dimN=3 Delta=2 dimS in [1]
   same role without the n=3 conditions of Yang Section 4.1:
  rho=3 rkL=5 rkH=3 s in [0]
  rho=4 rkL=6 rkH=4 s in [0]
```

Gefolgert wird daraus nur: Die Rechnung stimmt mit dem Ergebnis von K-19 (rk L = 6, rk H = 4, dim N = 3, Δ = 2, dim Ŝ = 1) und von K-20 (ρ = 4) überein. Der Beweis von K-19 oben braucht das Programm nicht. Die zweite Liste zeigt, dass ohne Lemma I (K-17) ein weiterer Fall (3, 5, 3) bliebe.

### K-20 (die Größe ρ im Restfall; für den Endsatz nicht gebraucht)

**Wortlaut.** Sei K algebraisch abgeschlossen und V̂ wie in K-19 über K. Dann ist ρ = 4. Genauer gilt allgemein für jedes Verfahren über einem Körper mit (SN1), (SN2) und d = 2:
 (a) rk H ≥ ρ und rk L ≤ 2ρ;
 (b) (Lemma 15(b) für d = 2) ist K algebraisch abgeschlossen und rk L = 2ρ, dann ρ = m.

**Voraussetzungen.** (SN1), (SN2), K-7 (T4), K-14 (i), K-19. Für (b) zusätzlich: K algebraisch abgeschlossen.

**Beweis.** (a) Für jedes γ ist N = ker F_1 ∩ ker F_2 ⊆ ker(γ_1F_1 + γ_2F_2), also rk(γ_1F_1 + γ_2F_2) ≤ m − dim N = rk H. im L = im F_1 + im F_2 und rk F_i ≤ ρ, also rk L ≤ 2ρ.
(b) Gleichheit rk L = 2ρ erzwingt rk F_1 = rk F_2 = ρ und im F_1 ∩ im F_2 = 0. Für σ := F_1 + F_2 ist dann ker σ = N, also m − dim N = rk σ ≤ ρ, also dim N ≥ m − ρ = dim ker F_i. Wegen N ⊆ ker F_i folgt N = ker F_1 = ker F_2. Sei v ∈ N und i ∈ {1, 2}. Wegen F_i(v) = 0 ist f_i(v) = f_0(u_i) mit u_i ∈ U, also ℬ(u_i) = D(e_{00})^{−1}D(e_{i0})ℬ(v). Für {i, j} = {1, 2} folgt mit (D1) f_j(u_i) = D(e_{j0})D(e_{00})^{−1}D(e_{i0})ℬ(v) = f_i(u_j), also F_j(u_i) = F_i(u_j) ∈ im F_j ∩ im F_i = 0, also u_i ∈ ker F_j = N. Damit f_i(N) ⊆ f_0(N) für i = 1, 2. Angenommen N ≠ 0. Die Diagonalmatrix P_1 := D(e_{10})D(e_{00})^{−1} bildet 𝒱 := f_0(N) in sich ab (P_1f_0(N) = f_1(N)). Über dem algebraisch abgeschlossenen K hat P_1|_𝒱 einen Eigenvektor f_0(s) mit s ∈ N, s ≠ 0, P_1f_0(s) = λf_0(s). Dann f_1(s) − λf_0(s) = 0, im Widerspruch zu (SN2). Also N = 0 und ρ = m.
Restfall: rk L = 6, rk H = 4 (K-19), also 3 ≤ ρ ≤ 4 nach (a). Wäre ρ = 3, dann rk L = 2ρ, und (b) gäbe ρ = 7. Also ρ = 4. ∎

---
## 5. Koordinaten in einer Normalform

In K-21 bis K-27 ist F ein Körper, K ein algebraischer Abschluss von F, V ein Verfahren der Länge 34 für ⟨3,2,7⟩ über K, (S, T) ∈ 𝒢* und V̂ die Normalform zu (S, T). Alle Bezeichnungen aus 1.2 und 1.4 sind für V̂ gebildet. Nach K-12 erfüllt V̂ (SN1) und (SN2), a_0 = 1, f_0 = ℬ und f_i = a_i·f_0. Nach K-19 gilt in V̂: dim Q = 6, rk L = 6, dim N = 3, dim Ŝ = 1.

### K-21 (die Räume J, K′, f_0(N), f_0(Ŝ))

**Wortlaut.** In V̂ gilt:
 (a) Für x ∈ U mit Zeile 1 gleich y = (y_1, …, y_7) ist f_0(x) = Σ_k y_k·q_k. Also J = span(q_1, …, q_7), und q_1, …, q_7 sind linear unabhängig (dim J = 7).
 (b) dim K′ = 13 und **K′ = J + a_1·J + a_2·J**.
 (c) f_0(N) = {j ∈ J : a_1·j ∈ J und a_2·j ∈ J}, und dim f_0(N) = 3.
 (d) f_0(Ŝ) = {j ∈ f_0(N) : a_1·j ∈ f_0(N) und a_2·j ∈ f_0(N)}, und dim f_0(Ŝ) = 1.

**Voraussetzungen.** K-7 (T3), (T4), K-12, K-14 (i), K-19.

**Beweis.** (a) f_0(x)_t = ℬ̂(x)_t = β̂_t(x) = Σ_k y_k·β̂_t(e_{1k}) = Σ_k y_k·q_k(t), weil Zeile 0 von x null ist. Also J = f_0(U) = span(q_k). Nach K-14 (i) ist dim J = 7, also sind die sieben Erzeuger unabhängig.
(b) dim K′ = 34 − 21 = 13 nach (T3). rk L = 6 = dim Q heißt, dass L : U × U → Q surjektiv ist. Also K′ = J + f_1(U) + f_2(U) = J + a_1·J + a_2·J, weil f_i(x) = a_i·f_0(x) und f_0(U) = J.
(c) x ∈ U liegt genau dann in N = ker F_1 ∩ ker F_2, wenn f_1(x) = a_1·f_0(x) ∈ J und f_2(x) = a_2·f_0(x) ∈ J. Wende f_0 an. dim f_0(N) = dim N = 3, weil f_0 injektiv ist (T4).
(d) x ∈ N liegt genau dann in Ŝ, wenn f_1(x) = a_1·f_0(x) ∈ f_0(N) und f_2(x) = a_2·f_0(x) ∈ f_0(N). dim f_0(Ŝ) = dim Ŝ = 1. ∎

### K-22 (die Brent-Gruppen (A) bis (D) und die Bedingung (C′))

**Wortlaut.** In V̂ sei W(v) = Σ_t v_t·Ĉ_t und K′ = ker W. Für alle i ∈ {0, 1, 2} und k ∈ {1, …, 7} gilt:
 **(A)** a_i·q_k ∈ K′.
 **(B)** b_i·p_k ∈ K′.
 **(C)** a_i·p_k − b_i·q_k ∈ K′.
 **(D)** Die 21 Vektoren b_i·q_k sind modulo K′ linear unabhängig, und K^34 = K′ ⊕ span{b_i·q_k : i, k}.
Sei π : J → K^34 die lineare Abbildung mit π(q_k) = p_k (wohldefiniert nach K-21 (a)) und **κ(j) := π(j) − b_0·j**. Dann gilt für alle j ∈ J und i ∈ {0, 1, 2}: a_i·j ∈ K′, b_i·π(j) ∈ K′, a_i·π(j) − b_i·j ∈ K′, **κ(j) ∈ K′**, und

 **(C′) c_i·j − a_i·κ(j) ∈ K′ für i = 1, 2.**

**Voraussetzungen.** K-7 (T3), K-12 (V̂ ist ein Verfahren), K-21 (a), Brent-Gleichungen (1.1).

**Beweis.** Die Brent-Gleichungen für V̂ lauten Σ_t α̂_t(e_{ij})·β̂_t(e_{kl})·Ĉ_t = e_{ij}·e_{kl}. Mit den Bezeichnungen aus 1.4 ist α̂_t(e_{i0}) = a_i(t), α̂_t(e_{i1}) = b_i(t), β̂_t(e_{0k}) = p_k(t), β̂_t(e_{1k}) = q_k(t). Die linke Seite ist also W(Vektor · Vektor):
- e_{i0}·e_{1k} = 0 gibt W(a_i·q_k) = 0, das ist (A).
- e_{i1}·e_{0k} = 0 gibt W(b_i·p_k) = 0, das ist (B).
- e_{i0}·e_{0k} = e_{ik}^{(3×7)} gibt W(a_i·p_k) = e_{ik}.
- e_{i1}·e_{1k} = e_{ik}^{(3×7)} gibt W(b_i·q_k) = e_{ik}.
Aus den letzten beiden folgt W(a_i·p_k − b_i·q_k) = 0, das ist (C). Die 21 Matrizen e_{ik} bilden eine Basis von K^{3×7}. Ist Σ λ_{ik}·b_i·q_k ∈ K′, dann 0 = Σ λ_{ik}·e_{ik}, also λ = 0. Das ist die Unabhängigkeit modulo K′. Wegen dim K′ = 34 − 21 (K-7 (T3)) ist K′ ⊕ span{b_i·q_k} = K^34.
Die Aussagen für j ∈ J folgen aus (A), (B), (C) durch lineare Fortsetzung (j = Σ y_k q_k, π(j) = Σ y_k p_k). Mit i = 0 und a_0 = 1 sagt (C): π(j) − b_0·j ∈ K′, also κ(j) ∈ K′. Für i = 1, 2 ist b_i = c_i + a_i·b_0, also
 a_i·π(j) − b_i·j = a_i·b_0·j + a_i·κ(j) − c_i·j − a_i·b_0·j = a_i·κ(j) − c_i·j ∈ K′.
Das ist (C′). ∎

### K-23 (der Vektor w und die Zahl e)

**Wortlaut.** In V̂ sei v ∈ Ŝ mit v ≠ 0 und **w := f_0(v)**. Dann gilt:
 (a) w ∈ J, w ≠ 0, und w ist bis auf einen Faktor ≠ 0 eindeutig.
 (b) **f_0(N) = w·P_1**, und dim w·P_1 = 3.
 (c) **w·P_2 ⊆ J** und **w·P_3 ⊆ K′**.
 (d) w·P_2 = f_0(N) + f_1(N) + f_2(N).
 (e) **e := dim(w·P_2) − 3** liegt in {2, 3}.

**Voraussetzungen.** (SN2), K-12, K-13, K-19, K-21.

**Beweis.** (a) w ∈ f_0(Ŝ) ⊆ f_0(N) ⊆ J. dim Ŝ = 1, also ist v bis auf einen Faktor eindeutig, und w ≠ 0, weil f_0 injektiv ist.
(b) a_i·w = f_i(v) ∈ f_0(N) für i = 1, 2 (K-21 (d)). Also w·P_1 = span(w, a_1·w, a_2·w) ⊆ f_0(N). Nach (SN2) sind f_0(v), f_1(v), f_2(v), also w, a_1·w, a_2·w, linear unabhängig. Wegen dim f_0(N) = 3 ist f_0(N) = w·P_1.
(c) Nach K-21 (c) ist a_i·j ∈ J für j ∈ f_0(N) = w·P_1. Also w·P_2 = w·P_1 + a_1·(w·P_1) + a_2·(w·P_1) ⊆ J. Dann w·P_3 = w·P_2 + a_1·(w·P_2) + a_2·(w·P_2) ⊆ J + a_1·J + a_2·J = K′ (K-21 (b)).
(d) f_i(N) = a_i·f_0(N) = a_i·(w·P_1) (K-12), und P_1 + a_1P_1 + a_2P_1 = P_2.
(e) Nach K-13 für X = N (N ≠ 0, dim N = 3) ist dim(f_0(N) + f_1(N) + f_2(N)) ≥ 5, also e ≥ 2 nach (d). w·P_2 ist das Bild von P_2, dim P_2 = 6, also e ≤ 3. ∎

### K-24 (Zerlegungssatz)

**Wortlaut.** In V̂ gilt **K^34 = K″ + b_0·K′**, und dim K″ ≥ 21.

**Voraussetzungen.** K-21 (b), K-22.

**Beweis.** Nach (D) ist K^34 = K′ + Σ_{i=0}^{2} b_i·J. Es ist b_0·J ⊆ b_0·K′. Für i = 1, 2 und j ∈ J ist b_i·j = c_i·j + b_0·(a_i·j). Nach (C′) ist c_i·j ∈ a_i·κ(j) + K′ ⊆ a_i·K′ + K′ ⊆ K″, und a_i·j ∈ K′ nach K-22, also b_0·(a_i·j) ∈ b_0·K′. Mit K′ ⊆ K″ folgt K^34 = K″ + b_0·K′. Wegen dim b_0·K′ ≤ dim K′ = 13 ist dim K″ ≥ 34 − 13 = 21. ∎

### K-25 (die Bedingung (D′))

**Wortlaut.** In V̂ gilt:
 (a) dim J³_0 = 8.
 (b) Die Abbildung J³ → K^34/K′, (j_0, j_1, j_2) ↦ [b_0·j_0 + b_1·j_1 + b_2·j_2], ist injektiv.
 (c) Für j ∈ J³_0 ist Θ(j) = c_1·j_1 + c_2·j_2.
 (d) Θ : J³_0 → K^34 ist injektiv, **Θ(J³_0) ∩ K′ = 0** und dim Θ(J³_0) = 8.

**Voraussetzungen.** K-21 (a), (b), K-22 (D).

**Beweis.** (a) Die Abbildung J³ → K′, (j_i) ↦ j_0 + a_1·j_1 + a_2·j_2, ist nach K-21 (b) surjektiv. Ihr Kern ist J³_0, also dim J³_0 = 21 − 13 = 8.
(b) Schreibe j_i = Σ_k y_{ik}·q_k. Dann Σ_i b_i·j_i = Σ_{i,k} y_{ik}·b_i·q_k. Liegt das in K′, dann ist y = 0 nach (D).
(c) Σ_i b_i·j_i = b_0·j_0 + Σ_{i=1,2} (c_i + a_i·b_0)·j_i = b_0·(j_0 + a_1·j_1 + a_2·j_2) + c_1·j_1 + c_2·j_2, und der erste Summand ist 0.
(d) Folgt aus (a) und (b), weil Θ die Einschränkung der Abbildung aus (b) (vor dem Übergang zur Klasse) auf J³_0 ist. ∎

### K-26 (ω_{ik}·J ⊆ K″)

**Wortlaut.** In V̂ gilt ω_{ik}·j ∈ K″ für alle j ∈ J und 0 ≤ i, k ≤ 2.

**Voraussetzungen.** K-22 (C) in der Form a_i·π(j) − b_i·j ∈ K′.

**Beweis.** Ausmultiplizieren gibt
 a_k·(a_i·π(j) − b_i·j) − a_i·(a_k·π(j) − b_k·j) = a_i·b_k·j − a_k·b_i·j = ω_{ik}·j,
denn die Terme a_i·a_k·π(j) heben sich weg. Die linke Seite liegt in a_k·K′ + a_i·K′ ⊆ K″ (mit a_0·K′ = K′ ⊆ K″). ∎

### K-27 (Abschlusslemma)

**Wortlaut.** In V̂ gelte dim K″ = 21 und

 **(KS)** Zu jedem (j_0, j_1, j_2) ∈ J³_0 gibt es ψ_{ik} ∈ P_1 (0 ≤ i, k ≤ 2) mit ψ_{ii} = 0, ψ_{ki} = −ψ_{ik} und j_i = w·(Σ_k ψ_{ik}·a_k) für i = 0, 1, 2 (mit a_0 = 1).

Dann gilt:
 (a) Θ(j) = −Σ_{i<k} ψ_{ik}·ω_{ik}·w für j ∈ J³_0.
 (b) Θ(J³_0) ⊆ K″ und **K″ = K′ ⊕ Θ(J³_0)**.
 (c) **K″ ist ein 𝒜-Modul**: a_1·K″ ⊆ K″ und a_2·K″ ⊆ K″.
 (d) **J³_0 ⊆ (w·P_2)³.**

**Voraussetzungen.** dim K″ = 21, (KS), K-23 (b), (c), K-25 (d), K-26.

**Beweis.** (a) Θ(j) = Σ_i b_i·w·Σ_k ψ_{ik}a_k = w·Σ_{i,k} ψ_{ik}·b_i·a_k = w·Σ_{i<k} ψ_{ik}·(b_i·a_k − b_k·a_i) = −Σ_{i<k} ψ_{ik}·ω_{ik}·w, wegen ψ_{ki} = −ψ_{ik}, ψ_{ii} = 0 und b_ia_k − b_ka_i = −ω_{ik}.
(b) ψ_{ik}·w ∈ w·P_1 ⊆ J (K-23), also ω_{ik}·(ψ_{ik}·w) ∈ K″ (K-26), und Θ(j) ∈ K″ nach (a). Nach K-25 (d) ist Θ(J³_0) ∩ K′ = 0 und dim Θ(J³_0) = 8. Wegen K′ ⊆ K″ und 13 + 8 = 21 = dim K″ ist K″ = K′ ⊕ Θ(J³_0).
(c) Sei l ∈ {1, 2}. a_l·K′ ⊆ K″ nach Definition von K″. Für j ∈ J³_0 ist a_l·Θ(j) = −Σ_{i<k} ω_{ik}·(a_l·ψ_{ik}·w), und a_l·ψ_{ik}·w ∈ w·P_2 ⊆ J (K-23 (c)), also liegt jeder Summand nach K-26 in K″. Mit (b): a_l·K″ = a_l·K′ + a_l·Θ(J³_0) ⊆ K″.
(d) Σ_k ψ_{ik}·a_k ∈ P_2. ∎


lean/prosa/s5_327_kette.md, Zeilen 571–590

### K-33 (a-Punkte unter Basiswechsel)

**Wortlaut.** Sei (S, T) ∈ 𝒢* mit den Spalten s_0, s_1, s_2 von S und den Zeilen p, p′ von T, und V̂ die Normalform. Für einen Spaltenvektor a(t) := (1, a_1(t), a_2(t))ᵀ und b(t) := (b_0(t), b_1(t), b_2(t))ᵀ gilt
 a(t) = Sᵀα_tpᵀ / (s_0ᵀα_tpᵀ),  b(t) = Sᵀα_tp′ᵀ / (s_0ᵀα_tpᵀ),  mit s_0ᵀα_tpᵀ ≠ 0.
Weiter gilt:
 (i) **(c_1(t), c_2(t)) = (0, 0) genau dann, wenn α_t Rang 1 hat.**
 (ii) Hat α_t Rang 1, α_t = x·yᵀ, dann ist a(t) = Sᵀx / (s_0ᵀx). **Der a-Punkt von t hängt nur von S ab, nicht von T.**
 (iii) Hat α_t Rang 2, dann ist ℒ_t := {ξ ∈ K² : (1, ξ)ᵀ ∈ Sᵀ·α_t·K²} eine affine Gerade (die Nullstellenmenge eines λ_t ∈ P_1 vom Grad genau 1), und ξ(t) ∈ ℒ_t. Sind (S, T) und (S, T̃) in 𝒢* mit ersten Zeilen p und p̃, dann hat t in beiden Normalformen genau dann denselben a-Punkt, wenn p̃ ∈ K·p.
 (iv) Ist α_{t′} = λ·α_t mit λ ≠ 0, dann a(t′) = a(t) und b(t′) = b(t), also stimmen b_0, c_1, c_2 an t und t′ überein.
 (v) ξ(t) = ξ(t′) gilt genau dann, wenn p ∈ V(α_t, α_{t′}) (K-32).

**Voraussetzungen.** K-10, K-12, (SN1) für V^{(S,T)}; für (v) die Bezeichnung V(α, α′) aus K-32.

**Beweis.** Nach K-10 ist α′_t(e_{i0}) = s_iᵀα_tpᵀ und α′_t(e_{i1}) = s_iᵀα_tp′ᵀ, also (α′_t(e_{i0}))_i = Sᵀα_tpᵀ und (α′_t(e_{i1}))_i = Sᵀα_tp′ᵀ. (SN1) für V^{(S,T)} ist s_0ᵀα_tpᵀ ≠ 0. Die Skalierung teilt durch α′_t(e_{00}) = s_0ᵀα_tpᵀ.
(i) Die Koeffizientenmatrix von α̂_t hat die Spalten a(t) und b(t) und denselben Rang wie α_t (K-12). Es ist b(t) − b_0(t)·a(t) = (0, c_1(t), c_2(t))ᵀ. Ist c(t) = 0, dann b(t) = b_0(t)a(t), Rang 1. Ist der Rang 1, dann b(t) = μ·a(t) (a(t) ≠ 0), Vergleich der ersten Koordinate gibt μ = b_0(t), also c(t) = 0.
(ii) α_tpᵀ = (y·p)·x, also a(t) = (y·p)Sᵀx / ((y·p)·s_0ᵀx), und y·p ≠ 0, s_0ᵀx ≠ 0 wegen s_0ᵀα_tpᵀ ≠ 0.
(iii) E := Sᵀ·α_t·K² ist ein Unterraum der Dimension 2 (Rang 2, S invertierbar), also E = {X ∈ K³ : n·X = 0} mit n ≠ 0. a(t) ∈ E hat erste Koordinate 1. ℒ_t = {ξ : n_0 + n_1ξ_1 + n_2ξ_2 = 0}. Wäre (n_1, n_2) = (0, 0), dann n_0 ≠ 0 und ℒ_t = ∅, aber ξ(t) ∈ ℒ_t. Also hat λ_t := n_0 + n_1a_1 + n_2a_2 Grad 1. Zum Zweiten: Die a-Punkte sind gleich genau dann, wenn Sᵀα_tpᵀ und Sᵀα_tp̃ᵀ proportional sind (beide haben erste Koordinate ≠ 0). Weil p ↦ Sᵀα_tpᵀ injektiv und linear ist, heißt das p̃ ∈ K·p.
(iv) Zähler und Nenner werden beide mit λ multipliziert.
(v) ξ(t) = ξ(t′) heißt a(t) = a(t′), also sind Sᵀα_tpᵀ und Sᵀα_{t′}pᵀ proportional (beide haben erste Koordinate ≠ 0), also linear abhängig. Umgekehrt sind zwei abhängige Vektoren mit erster Koordinate ≠ 0 proportional, und nach Teilen durch die erste Koordinate gleich. Weil Sᵀ invertierbar ist, ist das gleichwertig zur Abhängigkeit von α_tpᵀ und α_{t′}pᵀ. ∎


lean/prosa/s5_327_kette.md, Zeilen 605–699

### K-35 (Satz G in allgemeiner Normalform)

**Wortlaut.** Sei (S, T) ∈ 𝒢* ∩ 𝒢_gen und V̂ die Normalform. Sei **Y** := {t : α_t hat Rang 1}, **Ω** := {t : α_t hat Rang 2} (nach K-12 dieselben Mengen für α̂_t), Σ := {t : w_t ≠ 0}. Dann gilt:
 **(G0)** Jede Faser T_ξ liegt ganz in Y oder ganz in Ω. Auf einer Faser in Ω sind a, b, also b_0, c_1, c_2 konstant.
 **(G1)** c_1 = c_2 = 0 auf Y, und (c_1(z), c_2(z)) ≠ (0, 0) für jedes z ∈ Ω.
 **(G2)** Für jede Faser T_ξ ⊆ Y ist |T_ξ| = 2·d_ξ (mit d_ξ = dim χ_ξ·K″), Σ_{T_ξ ⊆ Y} d_ξ = 13, |Y| = 26, |Ω| = 8.
 **(G3)** K′ ∩ K^Ω = 0, **K″ = K′ ⊕ K^Ω**, Θ(J³_0) = K^Ω.
 **(G4)** Für jedes z ∈ Ω ist T_{ξ(z)} = {z} und w(z) ≠ 0. Insbesondere Ω ⊆ Σ.
 **(G5)** Die Menge Π_1 := {ξ(t) : t ∈ Y ∩ Σ} hat mindestens 7 Elemente.
 **(GM)** dim K″ = 21, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (w·P_2)³, und K^34 = K″ + b_0·K′.

**Voraussetzungen.** K-2, K-6, K-12, K-23, K-24, K-25 (d), K-27, K-28, K-29, K-30, K-31, K-32, K-33.

**Beweis.** *Schritt 0 (was aus Abschnitt 6 gebraucht wird).* Nach K-23 (e) ist e ∈ {2, 3}. In beiden Fällen gilt nach K-28 und K-29 bzw. K-30 und K-31: dim K″ = 21, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (w·P_2)³ (K-27), und dim w·P_3 ≥ 7 (10 bzw. 7). Außerdem K^34 = K″ + b_0·K′ (K-24) und dim Θ(J³_0) = 8 (K-25). Das ist (GM).
*Schritt 1 (G0).* Seien t ≠ t′ in derselben Faser. Nach K-33 (v) ist p ∈ V(α_t, α_{t′}). Weil (S, T) ∈ 𝒢_gen, ist m_{tt′}(p) ≠ 0 für jedes Paar, das weder (I) noch (II) erfüllt, also p ∉ V(α_t, α_{t′}) für diese Paare (K-32 (2)). Also erfüllt das Paar (I) oder (II). Bei (I) haben α_t, α_{t′} denselben Rang, bei (II) beide Rang 1. Eine Faser mit einem Index aus Y und einem aus Ω ist also unmöglich. In einer Faser in Ω gilt für jedes Paar (I) (weil (II) Rang 1 verlangt), und nach K-33 (iv) sind a, b dort konstant.
*Schritt 2 (G1).* K-33 (i).
*Schritt 3 (Zählung).* K″ ist ein 𝒜-Modul. Nach K-6 (ii) ist K″ = ⊕_ξ M_ξ, M_ξ = χ_ξ·K″ ⊆ K^{T_ξ}, Σ_ξ d_ξ = 21. Multipliziere K^34 = K″ + b_0·K′ mit χ_ξ: K^{T_ξ} = M_ξ + b_0·χ_ξ·K′ ⊆ M_ξ + b_0·M_ξ (χ_ξK′ ⊆ χ_ξK″ = M_ξ). Also |T_ξ| ≤ 2·d_ξ. Für T_ξ ⊆ Ω ist b_0 auf T_ξ konstant (G0), also b_0·M_ξ ⊆ M_ξ und |T_ξ| ≤ d_ξ ≤ |T_ξ|, also d_ξ = |T_ξ| und M_ξ = K^{T_ξ}. Summiere: 13 = 34 − 21 = Σ_ξ (|T_ξ| − d_ξ) = Σ_{T_ξ ⊆ Y} (|T_ξ| − d_ξ) ≤ Σ_{T_ξ ⊆ Y} |T_ξ|/2 = |Y|/2. Also |Y| ≥ 26 und |Ω| = 34 − |Y| ≤ 8.
*Schritt 4 (Θ lebt auf Ω).* Für j ∈ J³_0 ist Θ(j) = c_1·j_1 + c_2·j_2 (K-25 (c)), und c_1, c_2 verschwinden auf Y. Also Θ(J³_0) ⊆ K″ ∩ K^Ω = ⊕_{T_ξ ⊆ Ω} M_ξ (K-6 (iii), Ω ist nach (G0) eine Vereinigung von Fasern) = ⊕_{T_ξ ⊆ Ω} K^{T_ξ} = K^Ω. Also 8 = dim Θ(J³_0) ≤ |Ω|. Mit Schritt 3: |Ω| = 8, |Y| = 26, Θ(J³_0) = K^Ω, und in Schritt 3 gilt überall Gleichheit. Weil jeder Summand |T_ξ| − d_ξ ≤ |T_ξ|/2 ist und die Summe gleich Σ |T_ξ|/2, ist |T_ξ| = 2d_ξ für jede Faser in Y, und Σ_{T_ξ ⊆ Y} d_ξ = 26/2 = 13. Mit K″ = K′ ⊕ Θ(J³_0): K″ = K′ ⊕ K^Ω, also K′ ∩ K^Ω = 0. Das sind (G2) und (G3).
*Schritt 5 (G4).* c_1, c_2 sind auf jeder Faser konstant (auf Fasern in Y gleich 0, auf Fasern in Ω nach (G0)). Nach K-2 gibt es C_1, C_2 ∈ 𝒜 mit c_i = C_i·1 (1 der Vektor aus Einsen), also c_i·v = C_i·v für alle v. Für j ∈ J³_0 ist j_i = w·φ_i mit φ_i ∈ P_2 (K-27 (d)), also Θ(j) = (C_1φ_1 + C_2φ_2)·w ∈ 𝒜·w. Also K^Ω = Θ(J³_0) ⊆ 𝒜·w. Für eine Faser T_ξ ⊆ Ω folgt K^{T_ξ} = χ_ξ·K^Ω ⊆ χ_ξ·(𝒜·w) = K·(χ_ξ·w) (K-6 (iv)). Also |T_ξ| = 1 und w ≠ 0 auf T_ξ.
*Schritt 6 (G5).* Die Einschränkung w·P_3 → K^Y, v ↦ v|_Y, hat den Kern w·P_3 ∩ K^Ω ⊆ K′ ∩ K^Ω = 0 (w·P_3 ⊆ K′, K-23 (c)). Ihr Bild hat also Dimension dim w·P_3 ≥ 7. Für t ∈ Y ist (w·f)_t = w_t·f(ξ(t)); das ist 0, wenn t ∉ Σ, und hängt sonst nur von f(ξ(t)) mit ξ(t) ∈ Π_1 ab. Die Einschränkung von w·f auf Y hängt also nur von (f(ξ))_{ξ∈Π_1} ab, und das Bild hat Dimension ≤ |Π_1|. Also |Π_1| ≥ 7. ∎

---

## 8. Kein Verfahren hat eine Normalform mit e = 3

In K-36 und K-37 ist V wie in Abschnitt 7, (S, T) ∈ 𝒢* ∩ 𝒢_gen, V̂ die Normalform, und Y, Ω wie in K-35. Für x ∈ K^34 ist x|_Y ∈ K^Y die Einschränkung. Ein Polynom g ∈ 𝒜 wirkt auf K^Y durch g·y := (g(ξ(t))·y_t)_{t∈Y}.

### K-36 (die Operatoren τ und ν auf Y)

**Wortlaut.**
 (a) Y ist eine Vereinigung von Fasern, **K″|_Y = ⊕_{T_ξ ⊆ Y} M_ξ** (als Unterraum von K^Y, mit M_ξ = χ_ξ·K″ ⊆ K^{T_ξ}), dim K″|_Y = 13, und jedes g ∈ 𝒜 wirkt auf M_ξ als der Skalar g(ξ). Insbesondere ist K″|_Y unter 𝒜 abgeschlossen.
 (b) Für jede Faser T_ξ ⊆ Y gilt **K^{T_ξ} = M_ξ ⊕ b_0·M_ξ**, und die Multiplikation mit b_0 ist auf M_ξ injektiv. Es gibt also eindeutige lineare Abbildungen τ_ξ, ν_ξ : M_ξ → M_ξ mit

 b_0²·m = b_0·τ_ξ(m) − ν_ξ(m) für alle m ∈ M_ξ.

(c) Seien τ, ν : K″|_Y → K″|_Y die Abbildungen, die auf M_ξ als τ_ξ bzw. ν_ξ wirken. Dann gilt für jedes j ∈ J:
 (i) **κ(j)|_Y = −τ(j|_Y)**,
 (ii) **(b_0·π(j))|_Y = −ν(j|_Y)**.
τ und ν vertauschen mit der Wirkung jedes g ∈ 𝒜.

**Voraussetzungen.** K-6, K-22 (B) in der Form b_0·π(j) ∈ K′, κ(j) ∈ K′, π(j) = b_0·j + κ(j); K-35 (G0), (G2), (GM).

**Beweis.** (a) Nach (G0) ist Y eine Vereinigung von Fasern. K″ ist ein 𝒜-Modul (GM), also gibt K-6 (iii) K″|_Y = ⊕_{T_ξ ⊆ Y} M_ξ und dim K″|_Y = Σ_{T_ξ ⊆ Y} d_ξ = 13 (G2). Die Wirkung als Skalar ist K-6 (i).
(b) Multipliziere K^34 = K″ + b_0·K′ (K-24) mit χ_ξ: K^34 = K″ + b_0·K′ (GM) mit χ_ξ: K^{T_ξ} = M_ξ + b_0·χ_ξ·K′ ⊆ M_ξ + b_0·M_ξ, weil χ_ξ·K′ ⊆ χ_ξ·K″ = M_ξ. Also |T_ξ| ≤ dim(M_ξ + b_0·M_ξ) ≤ 2·d_ξ = |T_ξ| (G2). Gleichheit überall: Die Summe ist direkt, dim b_0·M_ξ = d_ξ, also ist m ↦ b_0·m auf M_ξ injektiv. Für m ∈ M_ξ liegt b_0²·m in K^{T_ξ} und hat eine eindeutige Zerlegung b_0·m′ + m″ mit m′, m″ ∈ M_ξ (m′ eindeutig wegen der Injektivität). Setze τ_ξ(m) := m′, ν_ξ(m) := −m″. Beide sind linear.
Sei j ∈ J und T_ξ ⊆ Y. Es ist j ∈ K′ ⊆ K″ und κ(j) ∈ K′ ⊆ K″, also j_ξ := χ_ξ·j ∈ M_ξ und κ_ξ := χ_ξ·κ(j) ∈ M_ξ. Weiter b_0·π(j) ∈ K′ ⊆ K″, also χ_ξ·(b_0·π(j)) ∈ M_ξ. Mit π(j) = b_0·j + κ(j):
 χ_ξ·(b_0·π(j)) = b_0²·j_ξ + b_0·κ_ξ = b_0·(τ_ξ(j_ξ) + κ_ξ) − ν_ξ(j_ξ).
Die linke Seite und ν_ξ(j_ξ) liegen in M_ξ, also liegt b_0·(τ_ξ(j_ξ) + κ_ξ) in M_ξ ∩ b_0·M_ξ = 0. Wegen der Injektivität ist κ_ξ = −τ_ξ(j_ξ), und dann χ_ξ·(b_0·π(j)) = −ν_ξ(j_ξ). Weil (x|_Y) die Summe der χ_ξ·x über die Fasern in Y ist, folgen (i) und (ii).
(c) Ein g ∈ 𝒜 wirkt auf M_ξ als Skalar g(ξ), und τ_ξ, ν_ξ sind linear. ∎

### K-37 (lokaler Widerspruch; berichtigter Wortlaut von S4-27-C)

**Wortlaut.** Es gelten die folgenden Voraussetzungen über die Normalform V̂ (die alle aus den genannten Gliedern folgen):
 (N) V̂ ist eine Normalform mit a_0 = 1 (K-12);
 (B), (C′) und die Zerlegung π(j) = b_0·j + κ(j) mit κ(j) ∈ K′ (K-22);
 w·P_2 ⊆ J und w·P_3 ⊆ K′ (K-23 (c));
 K″ ist ein 𝒜-Modul, und K^34 = K″ + b_0·K′ (K-35 (GM));
 (G0) bis (G3) aus K-35;
 die Operatoren τ, ν aus K-36.
Dann gilt für jedes z ∈ Ω: **w(z) = 0.**

**Voraussetzungen.** K-12, K-22, K-23 (c), K-35 (G0) bis (G3), (GM), K-36.

**Beweis.** *Fortsetzungsabbildung.* Die Einschränkung K′ → K″|_Y, x ↦ x|_Y, ist injektiv (ihr Kern ist K′ ∩ K^Ω = 0 nach (G3)), und beide Räume haben Dimension 13 (K-36 (a)). Sie ist also bijektiv. Sei E : K″|_Y → K′ ihre Umkehrung, z ∈ Ω fest, und η : K″|_Y → K, η(y) := E(y)(z). η ist linear, und **für jedes x ∈ K′ ist x(z) = η(x|_Y).**
Schreibe z_i := a_i(z), β_z := b_0(z), c_i(z) für die Werte an z, und für j ∈ J: j_Y := j|_Y ∈ K″|_Y. Nach K-36 (c) (i) ist κ(j)|_Y = −τ(j_Y), also j(z) = η(j_Y) und κ(j)(z) = −η(τ(j_Y)), weil j und κ(j) in K′ liegen. Damit
 π(j)(z) = β_z·j(z) + κ(j)(z) = η((β_z − τ)(j_Y)).

*Drei Gleichungsgruppen.* Für alle j ∈ J und i = 1, 2:

**(P_i) c_i(z)·η(j_Y) = η((a_i − z_i)·τ(j_Y)).** Nach (C′) ist x := c_i·j − a_i·κ(j) ∈ K′. Auf Y ist c_i = 0 (G1), also x|_Y = −a_i·κ(j)|_Y = a_i·τ(j_Y). An z ist x(z) = c_i(z)·η(j_Y) + z_i·η(τ(j_Y)). Aus x(z) = η(x|_Y) folgt (P_i).

**(Q_0) β_z²·η(j_Y) − β_z·η(τ(j_Y)) + η(ν(j_Y)) = 0.** Nach (B) ist x := b_0·π(j) ∈ K′, nach K-36 (c) (ii) x|_Y = −ν(j_Y). An z ist x(z) = β_z·π(j)(z) = β_z·η((β_z − τ)(j_Y)). Aus x(z) = η(x|_Y) folgt (Q_0).

**(Q_i) c_i(z)·η((β_z − τ)(j_Y)) + η((a_i − z_i)·ν(j_Y)) = 0.** Nach (B) ist x := b_i·π(j) ∈ K′. Mit b_i = c_i + a_i·b_0 ist x = c_i·π(j) + a_i·(b_0·π(j)). Auf Y ist c_i = 0, also x|_Y = a_i·(b_0π(j))|_Y = −a_i·ν(j_Y). An z ist x(z) = (c_i(z) + z_i·β_z)·η((β_z − τ)(j_Y)). Aus x(z) = η(x|_Y) folgt c_i(z)·η((β_z − τ)j_Y) + z_i·β_z·η((β_z − τ)j_Y) + η(a_i·ν(j_Y)) = 0. Nach (Q_0) ist β_z·η((β_z − τ)j_Y) = −η(ν(j_Y)). Einsetzen gibt (Q_i).

*Eine Richtung.* Nach (G1) ist (c_1(z), c_2(z)) ≠ (0, 0). Wähle (ε_1, ε_2) ∈ K² mit ε_1c_1(z) + ε_2c_2(z) = 1 und setze
 ℓ* := ε_1·(a_1 − z_1) + ε_2·(a_2 − z_2) ∈ P_1, also ℓ*(z) = 0, wobei ℓ*(z) den Wert an der Stelle ξ(z) = (z_1, z_2) meint.
ε_1·(P_1) + ε_2·(P_2) und ε_1·(Q_1) + ε_2·(Q_2) geben für alle j ∈ J:
 (P) η(j_Y) = η(ℓ*·τ(j_Y)),
 (Q) η((β_z − τ)(j_Y)) + η(ℓ*·ν(j_Y)) = 0.

*Einsetzen von j = w·G.* Sei ω := w|_Y ∈ K″|_Y. Für g ∈ 𝒜 setze 𝔪(g) := η(g·ω), 𝔱(g) := η(τ(g·ω)), 𝔫(g) := η(ν(g·ω)). Für g ∈ P_3 ist w·g ∈ K′ (w·P_3 ⊆ K′) und (w·g)|_Y = g·ω, also **𝔪(g) = (w·g)(z) = w(z)·g(z)**. Für G ∈ P_2 ist w·G ∈ J (w·P_2 ⊆ J) mit (w·G)_Y = G·ω. Weil τ und ν mit 𝒜 vertauschen, werden (P), (Q), (Q_0) zu
 (P′) 𝔱(ℓ*·G) = w(z)·G(z),
 (Q′) β_z·w(z)·G(z) − 𝔱(G) + 𝔫(ℓ*·G) = 0,
 (Q_0′) β_z²·w(z)·G(z) − β_z·𝔱(G) + 𝔫(G) = 0,
jeweils für alle G ∈ P_2.

*Vier Werte.*
1. (P′) mit G = ℓ*: 𝔱(ℓ*²) = w(z)·ℓ*(z) = 0.
2. (Q_0′) mit G = ℓ*²: β_z²·w(z)·ℓ*(z)² − β_z·𝔱(ℓ*²) + 𝔫(ℓ*²) = 0, mit 1 also **𝔫(ℓ*²) = 0**.
3. (Q′) mit G = ℓ*: β_z·w(z)·ℓ*(z) − 𝔱(ℓ*) + 𝔫(ℓ*²) = 0, also **𝔱(ℓ*) = 0**.
4. (P′) mit G = 1: **𝔱(ℓ*) = w(z)**.
Aus 3 und 4 folgt w(z) = 0. ∎

**Hinweis zum Wortlaut.** Der Beweis benutzt e = 3 nicht. Er benutzt aber, über K-35, K″ als 𝒜-Modul und dim K″ = 21. Diese stehen in K-35 (GM) und kommen dort aus K-29 (e = 3) oder K-31 (e = 2). Die Kette wendet K-37 nur in K-38 an, also bei e = 3.


lean/prosa/s6_327_bauplan.md, Zeilen 63–144

### 1.2 Berichtigte Wortlaute

Berücksichtigt sind alle Einträge der Sammelliste in `pruefvermerke/B-033.md`, die ein Glied des kurzen Wegs betreffen. Einträge zu Gliedern außerhalb des kurzen Wegs (K-4, K-5, K-20, K-34, K-38 bis K-40, Kontrollabschnitt von K-19) und reine Beweisformulierungen ohne Folge für den Wortlaut sind am Ende jedes Glieds unter „Sammelliste“ nur genannt. Der Wortlaut des Kerns (K-19, K-21 bis K-31, K-33 (i), K-35 bis K-37) ist in der Fassung des Kerns geschrieben: An die Stelle von „V̂ ist die Normalform zu (S, T) ∈ 𝒢* (∩ 𝒢_gen) eines Verfahrens über K = F̄“ tritt die Lage (L) unten. Das ist die Gliederung aus dem Protokoll, kein neuer Inhalt; die Rahmenglieder liefern (L).

**Lage (L) des Kerns.** K ist ein beliebiger Körper. V̂ = (α̂_t, β̂_t, Ĉ_t)_{t=1..34} ist ein Verfahren der Länge 34 für ⟨3,2,7⟩ über K mit

- (SC) α̂_t(e_00) = 1 für alle t (skaliert; daraus folgt (SN1)),
- (SN2) für jedes x ∈ K^{2×7}, x ≠ 0, sind f_0(x), f_1(x), f_2(x) linear unabhängig,
- (FE) Fasereigenschaft: Sind t ≠ t′ und ξ(t) = ξ(t′), dann ist α̂_t = α̂_{t′}, oder α̂_t und α̂_{t′} haben beide Rang 1.

Alle Bezeichnungen aus den Abschnitten 1.2 und 1.4 der Kette werden für V̂ gebildet. Y := {t : α̂_t hat Rang 1}, Ω := {t : α̂_t hat Rang 2}. Für ein Verfahren mit (SC) ist α̂_t ≠ 0, also hat α̂_t Rang 1 oder 2, und Y, Ω zerlegen {1, …, 34}.

Die Wortlaute folgen. „Vor.“ ist die Zeile „Voraussetzungen“, berichtigt nach der Sammelliste.

**K-1 (Polynome über unendlichen Körpern).** Sei K ein unendlicher Körper und n ≥ 0. (a) Ein Polynom P ∈ K[x_1, …, x_n] mit P ≠ 0 hat eine Stelle x ∈ K^n mit P(x) ≠ 0 (für n = 0 ist P eine Konstante ≠ 0). (b) Das Produkt endlich vieler von 0 verschiedener Polynome ist ≠ 0. — Vor.: keine. Teil (c) (Zariski-offene Mengen) wird im kurzen Weg nicht gebraucht und entfällt. — Sammelliste: Fall n = 0 (S5-04) eingearbeitet; „Zariski-offen“ in (c) (S5-04, S5-09) entfällt mit (c).

**K-2 (Interpolation).** Sei K ein Körper und Π ⊆ K² endlich. Zu jedem ξ ∈ Π gibt es χ_ξ ∈ 𝒜 = K[a_1, a_2] mit χ_ξ(ξ) = 1 und χ_ξ(ξ′) = 0 für ξ′ ∈ Π ∖ {ξ}. Jede Funktion Π → K ist die Einschränkung eines Polynoms. χ_ξ ist nicht eindeutig; jede Wahl ist zulässig, und alle Aussagen über χ_ξ·v hängen nur von den Werten auf Π ab. — Vor.: keine. — Sammelliste: Π als Menge und Produktzeichen (S5-09): im Beweis Produkt mit ∏ schreiben; Nichteindeutigkeit (S5-09) eingearbeitet.

**K-3 (Koszul im Grad 2).** Wortlaut wie Kette Zeile 136, in jeder Charakteristik. Für Lean gleichwertig in entformter (dehomogenisierter) Fassung: Sind φ_0, φ_1, φ_2 ∈ P_2 mit φ_0 + a_1φ_1 + a_2φ_2 = 0 (als Polynom), dann gibt es ψ_{ik} ∈ P_1 mit ψ_{ii} = 0, ψ_{ki} = −ψ_{ik} und φ_i = Σ_k ψ_{ik}·a_k (a_0 = 1). Gleichwertig, weil die Homogenisierung P_d → 𝒮_d bijektiv ist und X_0Φ_0 + X_1Φ_1 + X_2Φ_2 der Homogenisierung von φ_0 + a_1φ_1 + a_2φ_2 entspricht; genau so benutzen K-29 und K-31 das Glied. — Vor.: keine.

**K-6 (Zerlegung eines 𝒜-Moduls nach Fasern).** Sei K ein Körper, r ≥ 1, ξ(t) ∈ K² für t = 1, …, r, Π := {ξ(t)}, T_ξ := {t : ξ(t) = ξ}, χ_ξ wie in K-2 für dieses Π. 𝒜 wirke auf K^r durch f·v := (f(ξ(t))·v_t)_t; diese Wirkung ist mit Summe und Produkt in 𝒜 verträglich. Ein Unterraum M ⊆ K^r heißt 𝒜-Modul, wenn a_1·M ⊆ M und a_2·M ⊆ M; dann ist f·M ⊆ M für jedes f ∈ 𝒜. Für einen 𝒜-Modul M sei M_ξ := χ_ξ·M (diese Bezeichnung gilt nur in K-6; in K-35, K-36 ist M_ξ := χ_ξ·K″). (i) bis (iv) wie Kette Zeilen 168 bis 171, (iv) mit „=“ (beide Inklusionen). — Vor.: K-2. — Sammelliste: Bemerkung zur Verträglichkeit (S5-04, S5-09), allgemeines r statt „wie in 1.4“ (S5-04, S5-09), Doppelbelegung von M_ξ (S5-04), (iv) beide Richtungen (S5-04) eingearbeitet.

**K-7 (Grundtatsachen über Verfahren).** Sei K ein Körper und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, Bezeichnungen aus 1.2 für V über K. (D1), (D2), (T1) bis (T5) wie Kette Zeilen 187 bis 193. — Vor.: nur (Z). — Sammelliste: 1.2 für F, K-7 für K (S5-04): hier für einen beliebigen Körper K geschrieben.

**K-8 (Körpererweiterung).** Wie Kette Zeile 201. Im kurzen Weg gebraucht wird nur der erste Satz (V ist über K ein Verfahren derselben Länge) und „α_t = 0 über K genau dann, wenn α_t = 0 über F“. Die Aussagen über Rang und Proportionalität werden nicht gebraucht und nicht formalisiert. — Sammelliste: „Proportionalität“ undefiniert und unbewiesen (S5-04, S5-09): entfällt im kurzen Weg.

**K-9 (Nullformen streichen).** Ist V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K und α_t = 0 für ein t, dann ist V ohne den Index t ein Verfahren der Länge r − 1 für ⟨3,2,m⟩ über K. — Vor.: keine. — Sammelliste: Rahmen im Wortlaut (S5-04, S5-09) eingearbeitet.

**K-10 (Basiswechsel).** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K, S ∈ GL_3(K), T ∈ GL_2(K). Dann ist V^{(S,T)} (1.3) ein Verfahren derselben Länge. Die Koeffizientenmatrix von α′_t ist Sᵀ·α_t·Tᵀ. Insbesondere hat α′_t denselben Rang wie α_t, und α′_t = 0 genau dann, wenn α_t = 0. Es gilt α′_t(e_{i0}) = s_iᵀ·α_t·pᵀ und α′_t(e_{i1}) = s_iᵀ·α_t·p′ᵀ. — Vor.: keine. — Sammelliste: V im Wortlaut (S5-04); „Proportionalität“ und „gleiche Spaltenräume“ (S5-04, S5-09) entfallen, gebraucht wird nur der Rang.

**K-11 (starke Normalisierung mit Polynom).** Sei K ein unendlicher Körper (nicht notwendig algebraisch abgeschlossen) und V ein Verfahren der Länge r ≥ 1 für ⟨3,2,m⟩ über K ohne Nullform. Dann gibt es ein Polynom Λ(s_0, p) ≠ 0 wie in Kette Zeile 225. Für den kurzen Weg in der Fassung „mit Zusatzfaktor“: Zu jedem Polynom h ≠ 0 in den 13 Einträgen von (S, T) gibt es (S, T) ∈ GL_3(K) × GL_2(K) mit h(S, T) ≠ 0, so dass V^{(S,T)} (SN1) und (SN2) erfüllt. — Vor.: K-1 (a), (b), K-7 (D2), K-10. — Sammelliste: „Sei K unendlich“ gegen Zeile 75, 78 (S5-04): 𝒢 und 𝒢* hier für einen beliebigen unendlichen Körper K erklärt; „ein 3×3-Minor“ knapp (S5-09): Beweisformulierung.

**K-12 (Skalierung).** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SN1) (also α_t(e_00) ≠ 0 für alle t). Das Verfahren V̂ mit α̂_t := α_t/α_t(e_00), β̂_t := β_t, Ĉ_t := α_t(e_00)·C_t ist ein Verfahren der Länge r für ⟨3,2,m⟩ mit (SC); erfüllt V (SN2), dann auch V̂. α̂_t hat denselben Rang wie α_t. Für jedes Verfahren mit (SC) gilt: D(e_00) ist die Einheitsmatrix, f_0 = ℬ und f_i(x) = a_i·f_0(x) mit a_i := (α̂_t(e_{i0}))_t. Die Normalform zu (S, T) ∈ 𝒢* ist V̂ für V^{(S,T)}. — Vor.: keine (für „Normalform“: K-10). — Sammelliste: „für ⟨3,2,m⟩“ (S5-18, S5-19), a_i bei allgemeinem r, m (S5-04, S5-09) eingearbeitet. Abweichung: Der Satz ist in Konstruktion (Rahmen) und Eigenschaften eines skalierten Verfahrens (Kern) geteilt, siehe Abschnitt 4.

**K-13 bis K-17 (Lemma B, C/D/E, Lemma 10 mit (G), H, I).** Wortlaute wie Kette Zeilen 255 bis 314, für ein Verfahren V der Länge r für ⟨3,2,m⟩ über einem **beliebigen Körper K** (in K-13 bis K-17 nicht der algebraische Abschluss; die Doppelbelegung entfällt). K-14 (iii): für alle i ∈ {0, 1, 2} und y ∈ K^{2×m}. — Vor.: K-13: (SN1), (SN2), K-7 (T4). K-14: (SN1), K-7. K-15: (SN1), K-7, K-14 (i) bis (iv). K-16: (SN1), K-7 (T4), K-14 (i) bis (iii). K-17: (SN1), (SN2), K-13, K-16; in K-17 genügt „dim(f_0(Ŝ)+f_1(Ŝ)+f_2(Ŝ)) ≤ dim f_0(N) ≤ dim N“, ohne (T4). — Sammelliste: Doppelbelegung von K (S5-05, S5-10), Bereich in K-14 (iii) (S5-10), K-14 (i) in K-16 (S5-05, S5-10), „≤ genügt“ in K-17 (S5-05, S5-10) eingearbeitet; Zeile 296 und Größenangaben an e_{01} in K-15 (S5-05, S5-10) sind Beweisformulierungen.

**K-18 (untere Schranke 34, keine Nullform).** (a) wie Kette Zeile 323, über einem beliebigen Körper. (b) R_F(⟨3,2,7⟩) ≥ 34 für jeden Körper F. (c) Ist V ein Verfahren der Länge 34 für ⟨3,2,7⟩ über einem Körper F, dann ist kein α_t die Nullform; dasselbe gilt für V über jedem Erweiterungskörper L von F. — Vor.: K-8, K-9, K-10, K-11, K-14 (i), K-15, K-17; dazu: Jeder Körper hat einen unendlichen Erweiterungskörper (etwa F(X)). — Sammelliste: „algebraisch abgeschlossen ⇒ unendlich“ nicht genannt (S5-05, S5-10): ersetzt durch „es gibt einen unendlichen Erweiterungskörper“; so macht es auch der Lean-Bestand (`RatFunc`). Der Teil „für V über K = F̄ ist 𝒢* ≠ ∅“ von (c) geht in die Existenz des Punktes (K-41′) ein.

**K-19 (Restfall).** Sei V̂ ein Verfahren der Länge 34 für ⟨3,2,7⟩ über einem beliebigen Körper mit (SN1) und (SN2). Dann gilt dim Q = 6, rk L = 6, rk H = 4, dim N = 3, Δ = 2, dim Ŝ = 1. — Vor.: (SN1), (SN2), K-7 (T4), K-13, K-14 (i), K-15, K-16, K-17. — Sammelliste: „jede Normalform“ elliptisch (S5-05): Zusatz über Normalformen gestrichen, er folgt aus K-12; (T4) für „= 3“ (S5-05) in die Liste aufgenommen. Der Kontrollabschnitt (Zeilen 353 bis 364) ist kein Teil des Glieds.

**K-21 (die Räume J, K′, f_0(N), f_0(Ŝ)).** In Lage (L) (nur (SC), (SN2) werden gebraucht) gelten (a) bis (d) wie Kette Zeilen 386 bis 389. Dabei ist ℬ̂ = ℬ von V̂. — Vor.: K-7 (T3), (T4), K-12, K-14 (i), K-19. — Sammelliste: ℬ̂ (S5-11) erklärt; Injektivität in (d) (S5-11): Beweis nennt (T4) erneut.

**K-22 (Brent-Gruppen (A) bis (D), (C′)).** In Lage (L) gelten (A) bis (D), die Aussagen für j ∈ J und (C′) wie Kette Zeilen 401 bis 407. Zusätzlich im Wortlaut: J ⊆ K′. — Vor.: K-7 (T3), K-12, K-14 (i), K-21 (a), Brent-Gleichungen. — Sammelliste: „J ⊆ K′ nicht ausdrücklich im Wortlaut“ (S5-13) eingearbeitet.

**K-23 (der Vektor w und die Zahl e).** In Lage (L) sei v ∈ Ŝ, v ≠ 0, und w := f_0(v). (a) bis (e) wie Kette Zeilen 424 bis 428. e hängt nicht von der Wahl von v ab. — Vor.: (SN2), K-7 (T4), K-12, K-13, K-19, K-21. — Sammelliste: (T4) für „w ≠ 0“ (S5-06 U1, S5-11) aufgenommen; Unabhängigkeit von der Wahl (S5-11) in den Wortlaut aufgenommen (folgt aus (a)).

**K-24 (Zerlegungssatz).** In Lage (L): K^34 = K″ + b_0·K′ und dim K″ ≥ 21. — Vor.: K-21 (b), K-22.

**K-25 (Bedingung (D′)).** In Lage (L): (a) bis (d) wie Kette Zeilen 449 bis 452. — Vor.: K-21 (a), (b), K-22 (D).

**K-26 (ω_{ik}·J ⊆ K″).** In Lage (L): ω_{ik}·j ∈ K″ für alle j ∈ J und 0 ≤ i, k ≤ 2. — Vor.: K-12 (a_0 = 1), K-22 (C). — Sammelliste: a_0 = 1 (S5-06 U2, S5-11) aufgenommen.

**K-27 (Abschlusslemma).** In Lage (L) mit w wie in K-23 gelte dim K″ = 21 und (KS) (Kette Zeile 475). Dann gelten (a) bis (d) wie Kette Zeilen 478 bis 481. — Vor.: dim K″ = 21, (KS), K-12 (a_0 = 1), K-21 (b) (dim K′ = 13), K-23 (b), (c), K-25 (d), K-26. — Sammelliste: dim K′ = 13 und a_0 = 1 (S5-06 U3, S5-11) aufgenommen.

**K-28 (Gestalt bei e = 3).** In Lage (L) mit w wie in K-23 gelte e = 3. Wortlaut wie Kette Zeilen 498 bis 502. — Vor.: K-21 (a), (b), K-23 (c), K-24.

**K-29 (Satz R bei e = 3).** In Lage (L) mit w wie in K-23 gelte e = 3. Dann gilt (KS) und dim K″ = 21, also (a) bis (d) von K-27. — Vor.: K-3, K-27, K-28.

**K-30 (Gestalt bei e = 2), Teile (a), (c), (d).** In Lage (L) mit w wie in K-23 gelte e = 2. (a), (c), (d) wie Kette Zeilen 526, 528, 529; in (c) heißt die Menge {u_1G_1 + u_2G_2 : G_1, G_2 ∈ P_d} hier **(u_1, u_2)·P_d**, um die Überladung von u·P_d zu vermeiden; (d) mit dim b_0·K′ = 13. Teil (b) (Irreduzibilität) gehört nicht zum kurzen Weg. — Vor.: (SN2), K-12, K-21, K-23, K-24. — Sammelliste: Schreibweise u·P_d (S5-06 U4), dim b_0K′ = 13 (S5-11) eingearbeitet.

**K-31 (Satz R bei e = 2).** In Lage (L) mit w wie in K-23 gelte e = 2. Dann gilt (KS) und dim K″ = 21, also (a) bis (d) von K-27. — Vor.: K-3, K-27, K-30 (a), (c), (d).

**K-32 (Lemma F, berichtigt).** Sei K ein unendlicher Körper und seien α, α′ ∈ K^{3×2} von 0 verschiedene Matrizen, V(α, α′) := {p ∈ K^{1×2} : α·pᵀ und α′·pᵀ sind linear abhängig}. Dann gilt genau eine der beiden Aussagen: (1) (I) α′ = λ·α mit λ ≠ 0, oder (II) α, α′ haben beide Rang 1 und denselben Spaltenraum; (2) einer der drei 2×2-Minoren von (α·pᵀ | α′·pᵀ) ist als Polynom in p nicht das Nullpolynom, er ist homogen vom Grad 2, und V(α, α′) liegt in seiner Nullstellenmenge. „Genau eine“: Unter (I) oder (II) ist V(α, α′) = K^{1×2}, also verschwinden alle drei Minoren als Funktionen und, weil K unendlich ist, als Polynome (K-1 (a)); dann gilt (2) nicht. — Vor.: K unendlich, K-1 (a), (b). — Sammelliste: Ausschluss von (1) und (2) (S5-07, S5-12) eingearbeitet. Für Lean genügt die Richtung „nicht (I) und nicht (II) ⇒ (2)“.

**K-33 (a-Punkte unter Basiswechsel), Teile (i), (iv), (v).** Sei V ein Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K ohne Nullform, (S, T) ∈ 𝒢* mit Spalten s_i von S und erster Zeile p von T, V̂ die Normalform. Für jedes t gilt: Die Koeffizientenmatrix von α̂_t hat die Spalten a(t) = Sᵀα_tpᵀ/(s_0ᵀα_tpᵀ) und b(t) = Sᵀα_tp′ᵀ/(s_0ᵀα_tpᵀ), und s_0ᵀα_tpᵀ ≠ 0. (i) (c_1(t), c_2(t)) = (0, 0) genau dann, wenn α_t Rang 1 hat; das gilt für jedes Verfahren mit (SC) mit α̂_t an Stelle von α_t (Kernfassung). (iv) Ist α_{t′} = λ·α_t mit λ ≠ 0, dann α̂_{t′} = α̂_t, insbesondere a(t′) = a(t) und b(t′) = b(t). (v) ξ(t) = ξ(t′) genau dann, wenn p ∈ V(α_t, α_{t′}). — Vor.: K-10, K-12, (SN1) für V^{(S,T)}; für (v) die Bezeichnung aus K-32; α_t ≠ 0 für alle t. — Sammelliste: schiefe Einleitung (S5-07, S5-12) umformuliert; λ_t aus (iii) entfällt mit (iii) (S5-07); α_t ≠ 0 für K-32 (S5-12) ausdrücklich. (iv) in der Fassung α̂_{t′} = α̂_t, weil (FE) so lautet.

**K-35 (Satz G), Teile (G0) bis (G4), (GM).** In Lage (L) mit w wie in K-23, Σ := {t : w_t ≠ 0}:
 (G0) Jede Faser T_ξ liegt ganz in Y oder ganz in Ω. Auf einer Faser in Ω sind α̂_t, also a, b und b_0, c_1, c_2 konstant.
 (G1) c_1 = c_2 = 0 auf Y, und (c_1(z), c_2(z)) ≠ (0, 0) für z ∈ Ω.
 (G2) Für jede Faser T_ξ ⊆ Y ist |T_ξ| = 2·d_ξ (d_ξ := dim χ_ξ·K″), Σ_{T_ξ ⊆ Y} d_ξ = 13, |Y| = 26, |Ω| = 8.
 (G3) K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.
 (G4) Für jedes z ∈ Ω ist T_{ξ(z)} = {z} und w(z) ≠ 0.
 (GM) dim K″ = 21, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (w·P_2)³, K^34 = K″ + b_0·K′.
 — Vor.: (FE), K-2, K-6, K-12, K-23, K-24, K-25 (c), (d), K-27, K-28, K-29, K-30 (a), (c), (d), K-31, K-33 (i). In Lage (L) ersetzt (FE) die Glieder K-32 und K-33 (iv), (v) im Beweis von (G0). — Sammelliste: K-25 (c) (S5-07, S5-12) aufgenommen; m_{tt′} nur für t < t′ (S5-07) entfällt in Lage (L) (Paare ungeordnet in (FE)). (G5) gehört nicht zum kurzen Weg.

**K-36 (Operatoren τ, ν auf Y).** In Lage (L) mit w wie in K-23: (a) bis (c) wie Kette Zeilen 635 bis 643. In (a) ist K″|_Y mit ⊕_{T_ξ ⊆ Y} M_ξ über die Bijektion aus K-6 (iii) gleichgesetzt. — Vor.: K-6, K-21 (b) und K-22 (J ⊆ K′), K-22 (B) in der Form b_0·π(j) ∈ K′, κ(j) ∈ K′, π(j) = b_0·j + κ(j); K-35 (G0), (G2), (GM). K-24 ist nicht nötig, (GM) genügt. — Sammelliste: Satzverdopplung Zeile 648 und Marke „(b)“ statt „(c)“ (S5-07, S5-13) sind Beweisformulierungen; K-24 und j ∈ K′ (S5-07, S5-13), Identifikation in (a) (S5-13) eingearbeitet.

**K-37 (lokaler Widerspruch).** In Lage (L) mit w wie in K-23 gilt für jedes z ∈ Ω: w(z) = 0. Benutzt werden: a_0 = 1 (K-12); (B), (C′), π(j) = b_0·j + κ(j), κ(j) ∈ K′, J ⊆ K′ (K-22); dim K′ = 13 (K-21 (b)); w·P_2 ⊆ J (K-23 (c)); K″ als 𝒜-Modul und K^34 = K″ + b_0·K′ ((GM)); (G0) bis (G3); τ, ν aus K-36. Die Voraussetzung w·P_3 ⊆ K′ wird nicht gebraucht: 𝔪 wird nur auf G ∈ P_2 angewandt. — Vor.: K-12, K-21 (b), K-22, K-23 (c), K-35 (G0) bis (G3), (GM), K-36. — Sammelliste: Rahmen im Wortlaut (S5-13: Lage (L)), dim K′ = 13 (S5-07, S5-13), w·P_3 ⊆ K′ nicht gebraucht (S5-13), „(w·G)|_Y“ (S5-13) eingearbeitet.

**K-41′ (Endsatz, kurze Fassung).** Für jeden Körper F ist R_F(⟨3,2,7⟩) ≥ 35. Beweis in der kurzen Fassung: Nach K-18 (b) hat jedes Verfahren mindestens Länge 34. Angenommen, V hat Länge 34. Sei L ein unendlicher Erweiterungskörper von F; V ist über L ein Verfahren (K-8) ohne Nullform (K-18 (c)). Das Produkt h aus det S, det T und allen Minoren m_{tt′}(p) (K-32 (2), für alle ungeordneten Paare t ≠ t′, die weder (I) noch (II) erfüllen) ist ein Polynom ≠ 0 (K-1 (b)). K-11 mit Zusatzfaktor h gibt (S, T) mit (SN1), (SN2) für V^{(S,T)} und h(S, T) ≠ 0. Die Normalform V̂ (K-12) erfüllt (SC), (SN2) und, nach K-33 (v), K-32 und K-33 (iv), (FE); dabei ist der Rang von α̂_t der von α_t (K-10, K-12). Das ist Lage (L) über L. Nach K-35 (G2) gibt es z ∈ Ω, nach (G4) ist w(z) ≠ 0, nach K-37 ist w(z) = 0. Widerspruch. — Vor.: K-1, K-8, K-10, K-11, K-12, K-18 (b), (c), K-23, K-32, K-33 (iv), (v), K-35, K-37. Gegenüber K-41 der Kette entfallen K-38 und K-40. — Sammelliste: Existenz des Minimums R_F (S5-07): In Lean ist das `tensorRank_attained` bzw. `Nat.sInf_mem` (vorhanden).

---

erkundung/s7-02-restfall-m12.md, Zeilen 24–47

## 1. Rahmen und Bezeichnungen

Alle Bezeichnungen wie in der Kette, Abschnitte 1.2 und 1.4, mit 7 → m und 34 → r **[abgelesen]**. Insbesondere: U = {x ∈ K^{2×m} : Zeile 0 von x ist 0}, dim U = m; K′ = ker W, dim K′ = r − 3m (T3); J = f_0(U), dim J = m; Q = K′/J, dim Q = r − 4m; L, H, N, Δ = 2 rk H − rk L, Ŝ wie in Kette 1.2. Lage (L) wie im Bauplan 1.2, mit ⟨3,2,m⟩ und Länge r statt ⟨3,2,7⟩ und 34: (SC), (SN2), (FE).

Yangs Schranke für m = 12: ⌈(24·12 + 2)/5⌉ = ⌈290/5⌉ = 58. Die Schranke geht ohne Rest auf; r = 58 ist der Gleichheitsfall. Allgemein für m ≡ 2 mod 5: r = (24m + 2)/5 **[gerechnet]**.

Allgemein gelten für den Gleichheitsfall die Formeln (für m = 7 und m = 12 nachgerechnet, allgemein **[hergeleitet]**):

| Größe | allgemein | m = 7, r = 34 | m = 12, r = 58 |
|---|---|---|---|
| dim K′ = r − 3m | (9m + 2)/5 | 13 | 22 |
| dim Q = r − 4m | (4m + 2)/5 | 6 | 10 |
| rk L | = dim Q | 6 | 10 |
| rk H = m − dim N | (2m + 6)/5 | 4 | 6 |
| dim N | 3(m − 2)/5 | 3 | 6 |
| Δ | 2 | 2 | 2 |
| dim Ŝ | (3m − 16)/5 | 1 | 4 |
| dim J³_0 = 6m − r | (6m − 2)/5 | 8 | 14 |
| dim K″ | 3m | 21 | 36 |
| \|Y\| = 2·dim K′ | (18m + 4)/5 | 26 | 44 |
| \|Ω\| = 6m − r | (6m − 2)/5 | 8 | 14 |

Die letzten drei Zeilen gelten erst nach dem Ersatz in Abschnitt 4.


# Teil B

erkundung/s7-02-restfall-m12.md, Zeilen 130–207

## 4. Der sichtbare Ersatz [hergeleitet, ungeprüft]

In 4.1 bis 4.9 gilt Lage (L) für ⟨3,2,12⟩ und Länge 58 über einem beliebigen Körper K. Alle Schritte benutzen nur Glieder aus Abschnitt 3, die „trägt“ haben, und lineare Algebra.

### 4.1 Ersatz für K-23: der Raum 𝒲

Setze **𝒲 := f_0(Ŝ)**, dim 𝒲 = 4, und 𝒲·P_d := Σ_{w ∈ 𝒲} w·P_d. Dann:

- (b′) **f_0(N) = 𝒲·P_1 = 𝒲 + a_1·𝒲 + a_2·𝒲.** Denn „⊆“ ist die Definition von Ŝ (G-03 (d)), und K-13 für X = Ŝ gibt dim 𝒲·P_1 ≥ 4 + 2 = 6 = dim f_0(N).
- (c′) 𝒲·P_2 = f_0(N)·P_1 ⊆ J und 𝒲·P_3 ⊆ K′. Für jedes einzelne w ∈ 𝒲 ist w·P_2 ⊆ J.
- (e′) dim 𝒲·P_2 liegt in {8, …, 12} (K-13 für X = N gibt ≥ 8, J hat Dimension 12). Mehr ist ohne weitere Mittel nicht zu sagen.

Für m = 7 ist 𝒲 = K·w, und (b′) ist K-23 (b).

### 4.2 Ersatz für (KS): Koszul-Elemente aus f_0(N)

Für h = (h_01, h_02, h_12) ∈ J³ sei

  κ(h) := (a_1·h_01 + a_2·h_02, −h_01 + a_2·h_12, −h_02 − a_1·h_12).

Es ist j_0 + a_1·j_1 + a_2·j_2 = 0 für (j_0, j_1, j_2) = κ(h) (Ausmultiplizieren).

- Für h ∈ f_0(N)³ liegt κ(h) in J³ (weil a_i·f_0(N) ⊆ J), also in J³_0.
- Kern von κ auf f_0(N)³: κ(h) = 0 heißt h_01 = a_2·h_12, h_02 = −a_1·h_12, und dann ist die erste Komponente von selbst 0. Also ist der Kern {(a_2·g, −a_1·g, g) : g ∈ f_0(N), a_1·g, a_2·g ∈ f_0(N)} ≅ f_0(Ŝ) = 𝒲, Dimension 4.
- dim κ(f_0(N)³) = 3·6 − 4 = 14 = dim J³_0.

Also **J³_0 = κ(f_0(N)³)**. Das ist (KS) in der Form: j_i = Σ_k a_k·h_{ik} mit h_{ik} = −h_{ki} ∈ f_0(N) = 𝒲·P_1, h_{ii} = 0. Für m = 7 ist das K-27 (KS) mit h_{ik} = w·ψ_{ik}. Allgemein im Gleichheitsfall: 3·dim N − dim Ŝ = (6m − 2)/5 = 6m − r, die Zählung geht für jedes m ≡ 2 mod 5, m ≥ 7, auf.

Weiter ist Θ(κ(h)) = −c_1·h_01 − c_2·h_02 − ω_12·h_12 (Ausmultiplizieren mit b_i = c_i + a_i·b_0; ω_12 = a_1·b_2 − a_2·b_1 = a_1·c_2 − a_2·c_1). Nach K-26 liegt jeder Summand in K″. Also **Θ(J³_0) ⊆ K″**.

### 4.3 Ersatz für K-28 bis K-31: dim K″ = 36 ohne Fallunterscheidung

Sei σ : K′³ → K^58, (x_0, x_1, x_2) ↦ x_0 + a_1·x_1 + a_2·x_2. Ihr Bild ist K″. Dieselbe Formel κ wie in 4.2, jetzt auf ganz J³:

- κ(J³) ⊆ K′³, weil J ⊆ K′ und a_i·J ⊆ K′ (G-04 (A)).
- σ ∘ κ = 0 (dieselbe Rechnung wie in 4.2).
- Kern von κ auf J³: {(a_2·g, −a_1·g, g) : g ∈ J, a_1·g, a_2·g ∈ J} ≅ f_0(N) (G-03 (c)), Dimension 6.

Also dim ker σ ≥ dim κ(J³) = 36 − 6 = 30 und

  **dim K″ ≤ 3·22 − 30 = 36.**

Mit G-06 (dim K″ ≥ 36) folgt **dim K″ = 36** und K^58 = K″ ⊕ b_0·K′ mit dim b_0·K′ = 22.

Allgemein: dim K″ ≤ 3·dim K′ − 3m + dim N für jedes skalierte Verfahren. Im Gleichheitsfall ist die rechte Seite 3r − 12m + 3(m − 2)/5 = 3m, gleich der unteren Schranke aus K-24. Für m = 7 gibt das dim K″ ≤ 39 − 21 + 3 = 21 ohne K-28 bis K-31 und ohne K-3. Diese Abkürzung des Wegs von 3×2×7 ist selbst ungeprüft.

### 4.4 Ersatz für K-27 und K-35 (GM)

Aus 4.2 und 4.3: K′ ⊕ Θ(J³_0) ⊆ K″ (direkt nach G-07), Dimension 22 + 14 = 36 = dim K″. Also **K″ = K′ ⊕ Θ(J³_0)**. 𝒜-Modul: a_l·K′ ⊆ K″ nach Definition, und a_l·Θ(κ(h)) = −Σ ω_{ik}·(a_l·h_{ik}) mit a_l·h_{ik} ∈ a_l·f_0(N) ⊆ J, also in K″ nach K-26. Weiter J³_0 ⊆ (𝒲·P_2)³ und K^58 = K″ + b_0·K′.

### 4.5 K-35 (G0) bis (G3)

Der Beweis von (G0) bis (G3) (Kette K-35, Schritte 1 bis 4) benutzt nur (FE), K-33 (i), K-6, (GM) und Θ(j) = c_1·j_1 + c_2·j_2 auf J³_0 (G-07). Mit den neuen Zahlen: Σ_ξ d_ξ = 36; 58 − 36 = 22 = Σ_{T_ξ ⊆ Y} (|T_ξ| − d_ξ) ≤ |Y|/2, also |Y| ≥ 44, |Ω| ≤ 14; Θ(J³_0) ⊆ K^Ω mit dim 14, also |Ω| ≥ 14. Ergebnis: **|Y| = 44, |Ω| = 14**, |T_ξ| = 2·d_ξ auf jeder Faser in Y, Σ_{T_ξ ⊆ Y} d_ξ = 22, K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.

Zum Vergleich mit der Beobachtung im Protokoll (Verfahren der Länge 5m mit 4m Formen vom Rang 1 und m vom Rang 2): Bei m = 12 hätte ein Verfahren der Länge 60 mit diesem Profil 48 und 12. In Lage (L) bei Länge 58 wären es zwingend 44 und 14.

### 4.6 Ersatz für K-35 (G4)

Der Beweis von (G4) in der Kette (Schritt 5) gibt hier nur: Θ(J³_0) ⊆ 𝒜·f_0(N) = 𝒜·𝒲, also K^{T_ξ} ⊆ span{χ_ξ·w : w ∈ 𝒲} für jede Faser in Ω, also |T_ξ| ≤ 4. **Dass jede Faser in Ω nur einen Index hat, folgt so nicht**, und „w(z) ≠ 0“ für ein festes w auch nicht. Das ist der Bruch von G-19.

Was der Kern braucht, folgt aber direkt: Für z ∈ Ω ist der Einheitsvektor e_z in K^Ω = Θ(J³_0), also e_z = Θ(κ(h)) mit h ∈ f_0(N)³. An der Stelle z: 1 = −c_1(z)·h_01(z) − c_2(z)·h_02(z) − ω_12(z)·h_12(z). Also hat ein Element von f_0(N) = 𝒲·P_1 an z einen Wert ≠ 0. Wegen (w·g)(z) = w(z)·g(ξ(z)) gilt:

  **(G4′) Für jedes z ∈ Ω gibt es w ∈ 𝒲 mit w(z) ≠ 0.**

### 4.7 K-36

Der Beweis (Kette K-36) benutzt K-6, K-22 und (G0), (G2), (GM), nicht w. Mit den neuen Zahlen: K″|_Y = ⊕_{T_ξ ⊆ Y} M_ξ hat Dimension 22, K^{T_ξ} = M_ξ ⊕ b_0·M_ξ wegen |T_ξ| = 2·d_ξ, τ und ν wie dort.

### 4.8 K-37 für jedes w ∈ 𝒲

Der Beweis von K-37 (Kette, Abschnitt 8) benutzt von w nur: w·G ∈ J für G ∈ P_2, also (w·G)(z) = η((w·G)|_Y) und (w·G)|_Y = G·(w|_Y). Das gilt nach 4.1 (c′) für jedes w ∈ 𝒲. Alles andere (E bijektiv wegen K′ ∩ K^Ω = 0 und dim K″|_Y = 22 = dim K′, (P_i), (Q_0), (Q_i), die Wahl von ε, die vier Werte) hängt nicht an m, r, nicht an der Eindeutigkeit von w und nicht an der Größe der Faser von z. Ich habe die vier Werte mit G ∈ {1, ℓ*, ℓ*²} ⊆ P_2 nachgerechnet. Ergebnis:

  **(G21′) Für jedes w ∈ 𝒲 und jedes z ∈ Ω ist w(z) = 0.**

### 4.9 Zusammensetzung

|Ω| = 14, also gibt es z ∈ Ω. (G4′) gibt w ∈ 𝒲 mit w(z) ≠ 0, (G21′) gibt w(z) = 0. In Lage (L) für ⟨3,2,12⟩ bei Länge 58 entsteht also nach dieser Rechnung ein Widerspruch. Der Rahmen (G-23 bis G-28) trägt nach Abschnitt 3. **[Vermutung, ungeprüft]:** Hält jeder Schritt aus Abschnitt 4, dann gibt es über keinem Körper ein Verfahren der Länge 58 für ⟨3,2,12⟩, und die Rechnung geht wörtlich für jedes m ≡ 2 mod 5 mit m ≥ 7 durch (die Zahlen in Abschnitt 1). Das ist keine Aussage dieses Auftrags, sondern eine Spur für die Einschätzung; sie braucht einen Prüfer, der Abschnitt 4 ohne diese Zusammenfassung liest, und die Gegenprobe aus Frage 3 (ein bekanntes Verfahren der Länge 58 für ⟨3,2,12⟩ würde sie widerlegen).


# Teil C

erkundung/s7-08-kern-nach-k2.md, Zeilen 27–220

## 2. Rahmen, Annahme und Bezeichnungen

Lage (L) wie im Bauplan 1.2, mit ⟨3,2,12⟩ und Länge 58: K ein beliebiger Körper, V̂ ein Verfahren der Länge 58 mit (SC), (SN2), (FE). Bezeichnungen aus Kette 1.2 und 1.4 mit 7 → 12, 34 → 58 [A].

**Zahlen des Restfalls** (G-01 für m = 12). Beide Berichte der Runde 1 und S7-01 geben (dim Q, rk L, rk H, dim N, Δ, dim Ŝ) = (10, 10, 6, 6, 2, 4), dim J = 12, dim K′ = 22 [A]. Ich habe das für allgemeines k selbst nachgerechnet [H]: dim Q = r − 4m = 4k + 2; (G) gibt rk H ≤ rk L − 2k; mit rk L ≤ 4k + 2 folgt dim N ≥ 3k ≥ 2; Lemma I gibt rk L + 2 ≤ 2 rk H ≤ 2 rk L − 4k, also rk L = 4k + 2, rk H = 2k + 2, dim N = 3k; Lemma H gibt dim Ŝ ≥ 3k − 2 ≥ 1; Lemma B für X = Ŝ gibt dim Ŝ + 2 ≤ dim f_0(N) = 3k. Also dim Ŝ = 3k − 2. Rechnung 1 bestätigt das durch Abzählen der ganzzahligen Lösungen für k = 1 bis 40 und findet bei r − 1 keinen Fall [R].

**Die Annahme.**

> **(A36)** In Lage (L) für ⟨3,2,12⟩ bei Länge 58 ist dim K″ ≤ 36.

Allgemein (A3m): dim K″ ≤ 3m. Mit G-06 (dim K″ ≥ r − dim K′ = 3m) heißt das dim K″ = 3m.

**Schreibweisen.** V_0 := f_0(Ŝ), dim V_0 = 4. Für einen Unterraum X ist X·P_d := Σ_{x ∈ X} x·P_d. Für h = (h_01, h_02, h_12) sei

  δ(h) := (a_1·h_01 + a_2·h_02, −h_01 + a_2·h_12, −h_02 − a_1·h_12)

(die Abbildung heißt in S7-02 κ, in S7-03 δ; κ ist hier schon durch K-22 belegt).

---

## 3. Vier Ersatzstücke, die im Restfall ohne (A36) gelten [H]

Jedes Stück benutzt nur Glieder, die nach S7-01, S7-02 und S7-03 mit neuen Zahlen tragen (G-02, G-03, G-04, G-07, G-08, also K-12, K-13, K-21, K-22, K-25, K-26) [A], und lineare Algebra. Ich habe jedes selbst nachgerechnet; es deckt sich mit S7-02 Abschnitte 4.1, 4.2 und S7-03 Abschnitt 3.2.

**(E1) f_0(N) = V_0·P_1, V_0·P_2 ⊆ J.** a_i·V_0 ⊆ f_0(N) nach K-21 (d), also V_0·P_1 ⊆ f_0(N). K-13 für X = Ŝ gibt dim V_0·P_1 ≥ 4 + 2 = 6 = dim f_0(N). Dann V_0·P_2 = f_0(N)·P_1 ⊆ J nach K-21 (c). Für jedes einzelne v ∈ V_0 ist v·P_2 ⊆ J.

**(E2) (KS′): J³_0 = δ(f_0(N)³).** Für h ∈ f_0(N)³ liegen die Komponenten von δ(h) in J (a_i·f_0(N) ⊆ J), und j_0 + a_1j_1 + a_2j_2 = 0 durch Ausmultiplizieren. Kern: j_1 = j_2 = 0 gibt h_01 = a_2h_12, h_02 = −a_1h_12, dann ist j_0 = 0 von selbst; die Bedingung h_01, h_02 ∈ f_0(N) heißt h_12 ∈ f_0(Ŝ). Also dim ker δ = 4 und dim δ(f_0(N)³) = 18 − 4 = 14. Weil K′ = J + a_1J + a_2J (rk L = dim Q, G-03) ist dim J³_0 = 36 − 22 = 14 (G-07). Also Gleichheit.

**(E3) Θ(J³_0) ⊆ K″.** Mit b_i = c_i + a_i·b_0 ergibt Ausmultiplizieren Θ(δ(h)) = −c_1·h_01 − c_2·h_02 − ω_12·h_12, ω_12 = a_1b_2 − a_2b_1 = a_1c_2 − a_2c_1. Wegen ω_0k = c_k ist das −Σ_{i<k} ω_ik·h_ik, und jeder Summand liegt nach K-26 in K″ (h_ik ∈ J). Mit G-07 (Θ(J³_0) ∩ K′ = 0, Θ injektiv): **K′ ⊕ Θ(J³_0) ⊆ K″, Dimension 22 + 14 = 36.**

**(E4) (R2): J³_0 ⊆ (V_0·P_2)³.** j_i = Σ_k a_k·h_ik mit h_ik ∈ f_0(N) = V_0·P_1 (E1, E2), also j_i ∈ V_0·P_2. Dazu W_2 := {v : v·P_2 ⊆ J} = V_0 (S7-01 2.1; ich habe die Umformung nachgelesen: v·P_2 ⊆ J heißt v ∈ f_0(N) und a_i·v ∈ f_0(N), das ist f_0(Ŝ)).

Die Identitäten in (E2) bis (E4) (Bild in J³_0, dim ker δ = dim Ŝ, Formel für Θ(δ(h)), W_2 = f_0(Ŝ)) prüft Rechnung 3 an Zufallsdaten über GF(1000003) [R]. Rechnung 3 ist kein Verfahren und kein Restfall, nur eine Probe allgemeiner linearer Algebra.

**Mit (A36)** wird aus (E3): **K″ = K′ ⊕ Θ(J³_0).** Dann ist K″ ein 𝒜-Modul: a_l·K′ ⊆ K″ nach Definition, und a_l·Θ(δ(h)) = −Σ ω_ik·(a_l·h_ik) mit a_l·h_ik ∈ a_l·f_0(N) ⊆ J, also in K″ nach K-26 [H]. Das ist der einzige Gebrauch von (A36).

---

## 4. G-14 bis G-32 Glied für Glied

„trägt“: Wortlaut und Beweis gehen mit den neuen Zahlen durch. „geändert“: es braucht eine andere Fassung; welche, steht in der Spalte und in 4.1 bis 4.6. Alle Einträge [H], soweit nicht anders vermerkt.

| Nr. | Glied | gebraucht? | m = 12, r = 58 |
|---|---|---|---|
| G-14 | K-3 (Koszul) | **nein** | Wurde nur in K-29, K-31 gebraucht; (KS′) kommt aus (E2) |
| G-15 | K-2 | ja | trägt (schon für jedes r [A]); gebraucht für χ_ξ in G-16 |
| G-16 | K-6 | ja | trägt (schon für jedes r [A]); gebraucht in G-18, G-20 |
| G-17 | K-35 (GM) | ja | **geändert**: aus (A36) und Abschnitt 3 statt aus G-05, G-11, G-13; 4.1 |
| G-18 | K-35 (G0)–(G3) | ja | trägt mit **\|Y\| = 44, \|Ω\| = 14**, Σ_{T_ξ ⊆ Y} d_ξ = 22; 4.2 |
| G-19 | K-35 (G4) | ja | **geändert, schwächer**: (G4′) ∃ v ∈ V_0 mit v(z) ≠ 0; \|T_ξ\| ≤ 4 statt = 1; 4.3 |
| G-20 | K-36 | ja | trägt mit dim K″\|_Y = 22; 4.4 |
| G-21 | K-37 | ja | **geändert**: für jedes v ∈ V_0; 4.5 |
| G-22 | Kern | ja | **neu zusammengesetzt**; 4.6 |
| G-23 bis G-26 | Rahmen | ja | tragen, schon für ⟨3,2,m⟩ und Länge r formuliert [A] |
| G-27 | K-18 (c) | ja | trägt: eine Nullform streichen gäbe Länge 57, und `yang_n3_infinite` (24m + 2 ≤ 5r [A]) schließt 57 aus (290 > 285) |
| G-28 | Rahmen | ja | trägt mit 58, 12 (S7-01: Gruppe B [A]) |
| G-29 | Teil von K-41′ | ja | `IsEmpty (BilinearAlgorithm K 3 2 12 58)` für unendliches K, aus G-28 und G-22 |
| G-30 | K-41′ | ja | 59 ≤ R(⟨3,2,12⟩): Yang gibt r ≥ 58, G-29 schließt 58 aus |
| G-31 | Endsatz | **entfällt** | keine obere Schranke 59; S7-04 nennt für m = 12 nur Länge 60 [A] |
| G-32 | Aussagen-Datei | **entfällt in dieser Form** | ginge nur als `59 ≤ tensorRank K 3 2 12` |

Die Lean-Aussagen G-18, G-20 und G-21 tragen im Bauplan die Voraussetzung `IsW alg w` [A]. Im Beweis von G-18 und G-20 dient sie nur dazu, über G-17 (GM) zu bekommen [A, Kopfkommentare von `K327SatzG.lean`, `K327Operators.lean`]. Für m = 12 träte an ihre Stelle (A36). In G-21 benutzt der Lean-Beweis aus G-05 nur w ∈ J und w·P_2 ⊆ J [A, `K327Local.lean` Zeilen 90 und 91].

### 4.1 G-17 (GM)

(GM) für m = 12: dim K″ = 36, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (V_0·P_2)³, K^58 = K″ + b_0·K′. Die ersten drei folgen aus (A36) und (E3) (Abschnitt 3), das vierte ist (E4), das fünfte G-06. Die Fallunterscheidung e ∈ {2, 3} (G-05 (e), G-10 bis G-13) wird nicht gebraucht.

### 4.2 G-18 (Satz G, (G0) bis (G3))

Der Beweis (Kette K-35, Schritte 1 bis 4) benutzt (FE), K-33 (i), K-6, (GM) und Θ(j) = c_1·j_1 + c_2·j_2 (G-07) [A]. Mit den neuen Zahlen:

- (G0), (G1): unverändert, sie hängen nur an (FE) und am Rang von α̂_t.
- Schritt 3: K″ = ⊕_ξ M_ξ (G-16), |T_ξ| ≤ 2 d_ξ, auf Fasern in Ω d_ξ = |T_ξ|. Summe: 58 − 36 = 22 = Σ_{T_ξ ⊆ Y} (|T_ξ| − d_ξ) ≤ |Y|/2, also |Y| ≥ 44, |Ω| ≤ 14.
- Schritt 4: Θ(J³_0) ⊆ K″ ∩ K^Ω = K^Ω, Dimension 14, also |Ω| ≥ 14.
- Ergebnis: **|Y| = 44, |Ω| = 14**, |T_ξ| = 2 d_ξ auf jeder Faser in Y, Σ_{T_ξ ⊆ Y} d_ξ = 22, K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.

Die Zahlen stimmen mit S7-01 4.2, S7-02 4.5 und S7-03 3.3 überein [A], und Rechnung 1 prüft |Y| + |Ω| = r, |Y| = 2(r − 3m) = 18k + 8, |Ω| = 6m − r = 6k + 2 für k ≤ 40 [R]. Σ rk α_t = 44 + 2·14 = 72 = 6·12, also der randscharfe Fall aus S7-01 4.1.

### 4.3 G-19 (G4) und der Ersatz (G4′)

Der Wortlaut von G-19 (T_{ξ(z)} = {z} und w(z) ≠ 0) folgt so nicht. Schritt 5 der Kette gibt mit (E4) nur K^Ω = Θ(J³_0) ⊆ 𝒜·V_0, also K^{T_ξ} ⊆ span{χ_ξ·v : v ∈ V_0} und |T_ξ| ≤ 4 für Fasern in Ω (wie S7-02 4.6, S7-03 3.3 [A]). Gebraucht wird aber nur:

> **(G4′)** Für jedes z ∈ Ω gibt es v ∈ V_0 mit v(z) ≠ 0.

Herleitung ohne Interpolation [H]: Der Einheitsvektor e_z liegt in K^Ω = Θ(J³_0) (G-18), also e_z = Θ(δ(h)) = −c_1·h_01 − c_2·h_02 − ω_12·h_12 mit h ∈ f_0(N)³ (E2, E3). An der Stelle z steht 1, also ist h_ik(z) ≠ 0 für ein ik. Weil h_ik ∈ f_0(N) = V_0·P_1, also h_ik = Σ_l v_l·g_l mit v_l ∈ V_0, g_l ∈ P_1 und h_ik(z) = Σ_l v_l(z)·g_l(ξ(z)), ist v_l(z) ≠ 0 für ein l.

Ob die Fasern in Ω einelementig sind, bleibt offen; der Widerspruch braucht es nicht (4.6). Auch K-36 und K-37 benutzen die Größe der Faser von z nicht (nachgelesen in Kette K-36, K-37).

### 4.4 G-20 (K-36)

Der Beweis benutzt K-6, K-22 und (G0), (G2), (GM), nicht w [A, Bauplan zu K-36]. K″|_Y = ⊕_{T_ξ ⊆ Y} M_ξ hat Dimension Σ_{T_ξ ⊆ Y} d_ξ = 22 = dim K′. K^{T_ξ} = M_ξ ⊕ b_0·M_ξ wegen |T_ξ| = 2 d_ξ; τ und ν entstehen wie bei m = 7 und vertauschen mit 𝒜. Trägt mit 13 → 22.

### 4.5 G-21 (K-37) für jedes v ∈ V_0

Der Beweis von K-37 benutzt [A, Kette K-37 und Bauplan]: a_0 = 1; (B), (C′), π(j) = b_0·j + κ(j), κ(j) ∈ K′, J ⊆ K′; K″ als 𝒜-Modul und K^r = K″ + b_0·K′; (G0) bis (G3); τ, ν; und von w nur w·P_2 ⊆ J. Keiner dieser Punkte hängt an m, r oder an der Eindeutigkeit von w. Die Fortsetzungsabbildung η braucht nur die Injektivität von K′ → K″|_Y (K′ ∩ K^Ω = 0); die Lean-Fassung verzichtet sogar auf dim K′ = dim K″|_Y [A, Kopf von `K327Local.lean`]. Für m = 12 sind beide Dimensionen 22.

Ersetzt man w durch ein beliebiges v ∈ V_0, dann gilt v·P_2 ⊆ J (E1), und die drei Gleichungsgruppen (P_i), (Q_i), (Q_0) gelten für j = v·G, G ∈ P_2. Die vier Werte mit G ∈ {1, ℓ*, ℓ*²} geben v(z) = 0. Also:

> **(G21′)** Für jedes v ∈ V_0 und jedes z ∈ Ω ist v(z) = 0.

Rechnung 2 löst das lineare Gleichungssystem (P_i), (Q_i), (Q_0) mit G über alle Monome von P_2 exakt über ℚ, mit zufälligen Werten für z, b_0(z), c(z), und unbekannten Funktionalen 𝔱, 𝔫 auf P_3 [R]:

- c(z) ≠ (0, 0): v(z) = 0 ist in allen 50 Fällen erzwungen (auch bei c_1(z) = 0 oder c_2(z) = 0 allein).
- c(z) = (0, 0): in keinem Fall erzwungen (Kontrolle; daher ist (G1) nötig).
- G nur aus P_1: in keinem Fall erzwungen.

Der dritte Punkt zeigt, dass der Ersatz genau den Raum V_0 braucht: Für ein Element h ∈ f_0(N) außerhalb V_0 ist nur h·P_1 ⊆ J bekannt, und dann folgt h(z) = 0 aus dem lokalen System nicht. Das steht nicht im Widerspruch zu (G4′), weil (G4′) ein Element von V_0 liefert.

### 4.6 G-22, neu zusammengesetzt

Gegeben Lage (L) für ⟨3,2,12⟩ bei Länge 58 und (A36). G-18 gibt |Ω| = 14, also ein z ∈ Ω. (G4′) gibt v ∈ V_0 mit v(z) ≠ 0. (G21′) für dieses v gibt v(z) = 0. Widerspruch [H].

Gegenüber m = 7 ändert sich die Logik nur in der Reihenfolge der Quantoren: Bei m = 7 wird zuerst w gewählt (G-05, ∃), dann gilt w(z) ≠ 0 (G-19, ∀ z) und w(z) = 0 (G-21). Für m = 12 wird z zuerst gewählt, dann v ∈ V_0 passend zu z (G4′, ∃ v), und G21′ gilt für alle v. G-05 in der Form „∃ w mit IsW“ wird nicht mehr gebraucht; dass V_0 ≠ 0 ist, folgt aus (G4′).

---

## 5. Steht (R2) im Restfall zur Verfügung?

**Ja, ohne Annahme über K″** [H]. (R2) aus S7-01 2.3 lautet J³_0 ⊆ (W_2·P_2)³ mit W_2 = f_0(Ŝ). Im Restfall ist das (E4). Gebraucht werden dafür nur:

1. K′ = J + a_1J + a_2J (rk L = dim Q, aus G-01), damit dim J³_0 = 3m − dim K′ = 14;
2. dim f_0(N) = dim Ŝ + 2 (Gleichheit in K-13 für X = Ŝ), damit f_0(N) = V_0·P_1;
3. die Zählung dim δ(f_0(N)³) = 3·dim N − dim Ŝ = 14.

Alle drei sind Gleichheiten, die im Restfall aus den Zahlen (10, 10, 6, 6, 2, 4) folgen. Außerhalb des Gleichheitsfalls gelten sie nicht notwendig (S7-01 2.2: dort ist rk L = dim Q nicht erzwungen) [A].

**(R1)** aus S7-01 (K″ ist ein 𝒜-Modul, Θ(J³_0) ⊆ K″, dim K″ = 3m) ist im Restfall **gleichwertig zu (A36)** [H]: Θ(J³_0) ⊆ K″ gilt ohnehin (E3), dim K″ = 36 ist (A36) zusammen mit G-06, und die 𝒜-Modul-Eigenschaft folgt daraus (Abschnitt 3). Umgekehrt enthält (R1) die Dimension.

Nebenbemerkung zur Abhängigkeit von (A36) [H]: Gilt nur dim K″ = 36 + δ mit δ > 0, dann ist K′ ⊕ Θ(J³_0) ein echter Teilraum von K″, die 𝒜-Modul-Eigenschaft folgt auf diesem Weg nicht mehr, und ohne sie fehlen die Fasersumme (G-16) und damit G-18 bis G-21. Selbst wenn K″ ein 𝒜-Modul wäre, gäbe Satz G nur 14 ≤ |Ω| ≤ 14 + 2δ (S7-01 4.2 „mit Spielraum“ [A]), und die Bijektion K′ → K″|_Y in K-37 ginge verloren. (A36) ist also keine bequeme Abkürzung, sondern die tragende Stelle.

---

## 6. Allgemeines m = 5k + 2, r = 24k + 10

Rechnung 1 [R] (Herleitung der Formeln [H] in Abschnitt 2):

| Größe | allgemein | k = 1 | k = 2 | k = 3 |
|---|---|---|---|---|
| m, r | 5k + 2, 24k + 10 | 7, 34 | 12, 58 | 17, 82 |
| (dim Q = rk L, rk H, dim N, Δ, dim Ŝ) | (4k+2, 2k+2, 3k, 2, 3k−2) | (6, 4, 3, 2, 1) | (10, 6, 6, 2, 4) | (14, 8, 9, 2, 7) |
| dim K′ = r − 3m | 9k + 4 | 13 | 22 | 31 |
| dim J³_0 = 3m − dim K′ | 6k + 2 | 8 | 14 | 20 |
| 3·dim N − dim Ŝ | 6k + 2 | 8 | 14 | 20 |
| dim Ŝ + 2 = dim N | 3k | 3 | 6 | 9 |
| dim K′ + dim J³_0 = 3m | 15k + 6 | 21 | 36 | 51 |
| \|Y\| = 2·dim K′ | 18k + 8 | 26 | 44 | 62 |
| \|Ω\| = 6m − r | 6k + 2 | 8 | 14 | 20 |
| dim K″\|_Y = dim K′ | 9k + 4 | 13 | 22 | 31 |

Jede Zahl, an der der Weg hängt, ist eine Identität in k, und die Ungleichungen, die gebraucht werden (dim N ≥ 2 für Lemma I, Ŝ ≠ 0 für K-13, |Ω| > 0), gelten für jedes k ≥ 1. Rechnung 1 prüft alle für k = 1 bis 40, und dass bei r − 1 kein Restfall bleibt [R]. Die Schritte aus Abschnitt 3 und 4 benutzen keine Zahl außer diesen. Also [H]: **Unter (A3m) geht die Rechnung für jedes k auf, nicht nur für einzelne.** Bei G-27 trägt das Streichen einer Nullform für jedes k, weil 5(r − 1) = 24m − 3 < 24m + 2.

**Für k = 1** fällt der Weg mit dem von 3×2×7 zusammen, nur ohne G-10 bis G-14: V_0 = K·w, (E2) ist (KS) mit h_ik = w·ψ_ik, und die 21 = dim K″ müsste dann aus (A3m) kommen statt aus den Gestaltsätzen. Das haben S7-02 und S7-03 schon bemerkt [A]; ich bestätige nur die Zählung 9 − 1 = 8 [H, R].

Für k ≥ 2 ist dim Ŝ = 3k − 2 ≥ 4. Die Fasern in Ω haben dann nach 4.3 höchstens 3k − 2 Elemente; die Einelementigkeit aus G-19 ist für den Widerspruch nicht nötig.

---

## 7. Wo „ein w“ durch „jedes Element des Raums“ ersetzt wird

| Stelle | m = 7 (Bauplan) | m = 5k + 2 | trägt? |
|---|---|---|---|
| G-05 | ∃ w, eindeutig bis auf Faktor, f_0(N) = w·P_1 | V_0 := f_0(Ŝ), f_0(N) = V_0·P_1 (E1); kein einzelnes w | ja, als Raum |
| G-09 / (KS) | j_i = w·Σ ψ_ik a_k | j_i = Σ a_k h_ik, h_ik ∈ f_0(N) (E2) | ja, aus Zählung |
| G-17 (GM) | J³_0 ⊆ (w·P_2)³ | J³_0 ⊆ (V_0·P_2)³ (E4) | ja |
| G-18, G-20 | Voraussetzung `IsW alg w` | Voraussetzung (A3m) | ja |
| G-19 | ∀ z ∈ Ω: w(z) ≠ 0 | ∀ z ∈ Ω ∃ v ∈ V_0: v(z) ≠ 0 (G4′) | ja, schwächer |
| G-21 | ∀ z ∈ Ω: w(z) = 0 | ∀ v ∈ V_0 ∀ z ∈ Ω: v(z) = 0 (G21′) | ja; braucht v·P_2 ⊆ J (Rechnung 2) |
| G-22 | w, dann z | z, dann v | ja |

---

## 8. Hilfsrechnungen

Alle unter `erkundung/s7-08/`, Python 3, ohne Abhängigkeiten. Aufruf aus der Wurzel des Repos. Die Ausgabedateien sind wörtlich die Ausgaben der genannten Aufrufe.

| Programm | SHA-256 | Aufruf | Ausgabe | Laufzeit |
|---|---|---|---|---|
| `zahlen.py` | `20de36ebacb141225dd3da5e2746b047df49994ce25172459a5955984ae4f2a6` | `python3 erkundung/s7-08/zahlen.py 40` | `zahlen-ausgabe.txt` | 0,1 s |
| `k37_lokal.py` | `0d8d993b3f983e4636bdf6e733c37d43d73cd9a525690060429dd92181677f95` | `python3 erkundung/s7-08/k37_lokal.py 50` | `k37_lokal-ausgabe.txt` | 1,1 s |
| `identitaeten.py` | `1fec4354d63ad87c56b8ba0a3d4b81879f9792e39345696bedf4253825bb4710` | `python3 erkundung/s7-08/identitaeten.py 10` | `identitaeten-ausgabe.txt` | 0,8 s |

- **Rechnung 1 (`zahlen.py`).** Zählt für k = 1 bis 40 alle ganzzahligen Tupel ab, die genau die Ungleichungen von K-19 erfüllen (K-14 (i), (G), Lemma I, Lemma H, Lemma B für Ŝ), bei r und bei r − 1, und prüft die Identitäten aus Abschnitt 6. Letzte Zeile der Ausgabe: `all identities hold for k = 1 .. 40 : True`.
- **Rechnung 2 (`k37_lokal.py`).** Das lokale Gleichungssystem von K-37 (Abschnitt 4.5), exakt über ℚ mit `fractions`, Saat 20261129. Ausgabe wörtlich:
  ```
  seed 20261129, 50 random data sets (z, beta, c) over Q
    G in P2, c!=0: W forced to 0 in 50 of 50
    G in P2, c=0: W forced to 0 in 0 of 50
    G in P1, c!=0: W forced to 0 in 0 of 50
  ```
  Grenze: Das System enthält genau die Gleichungen, die K-37 aus (B), (C′), (G1), τ und ν gewinnt. Ob diese Gleichungen im Restfall wirklich gelten, prüft die Rechnung nicht; das ist der Inhalt von G-18 bis G-20.
- **Rechnung 3 (`identitaeten.py`).** Zufällige a-Punkte (mit Wiederholungen), r = 58, J := V·P_2 + bis zu 4 Zufallsvektoren mit dim V = 4, über GF(1000003). Prüft (i) W_2 = f_0(Ŝ), (ii) δ(f_0(N)³) ⊆ J³_0, (iii) dim ker δ = dim f_0(Ŝ), (iv) die Formel für Θ(δ(h)) und ω_12 = a_1c_2 − a_2c_1. Alle 10 Läufe: `(True, True, True, True)`. Grenze: Das künstliche J hat Dimension 24 bis 28, nicht 12; geprüft sind nur die allgemeinen Identitäten, nicht der Restfall.

Ein Verfahren der Länge 58 für ⟨3,2,12⟩ zum Ausprobieren gibt es nicht, und eines zu bauen wäre eine Suche nach Verfahren; deshalb gibt es keine Rechnung am Restfall selbst.


