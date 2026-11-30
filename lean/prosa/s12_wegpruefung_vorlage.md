# Beweisgang zu ⟨3,2,8⟩: Glied 5

Dieser Text enthält Glied 5 eines Beweisgangs (Abschnitt 4) mit allen Schritten und Beweisen. Davor stehen die Definitionen (Abschnitt 1), die vorausgesetzten Grundtatsachen (Abschnitt 2) und die Wortlaute der vorausgesetzten Aussagen aus den Gliedern 1 und 2 (Abschnitt 3). Glied 5 benutzt nur, was in den Abschnitten 1 bis 3 steht. Die Aussagen der Abschnitte 2 und 3 sind vorausgesetzt; sie werden hier nicht bewiesen.

---

## 1. Zahlen und Bezeichnungen

### 1.1 Zahlen

m = 8, r = 39. Dann ist dim K′ = r − 3m = 15 (siehe (T3)) und 2·dim K′ = 30.

### 1.2 Verfahren und Bedingungen

K ist ein Körper. Ein **Verfahren der Länge r für ⟨3,2,m⟩ über K** besteht aus Linearformen α_t auf K^{3×2}, Linearformen β_t auf K^{2×m} und Matrizen C_t ∈ K^{3×m} (t = 1, …, r) mit AB = Σ_t α_t(A)·β_t(B)·C_t für alle A ∈ K^{3×2}, B ∈ K^{2×m}. Zeilen von A heißen i ∈ {0, 1, 2}, Spalten von A j ∈ {0, 1}, Spalten von B k ∈ {0, …, m − 1}; e_{ij} sind Matrixeinheiten. rk α_t ist der Rang der Koeffizientenmatrix M_t := (α_t(e_{ij}))_{ij} ∈ K^{3×2}.

- **(SC)** α_t(e_{00}) = 1 für alle t.
- **(SN1)** α_t(e_{00}) ≠ 0 für alle t.
- **(SN2)** Für jedes x ∈ K^{2×m}, x ≠ 0, sind f_0(x), f_1(x), f_2(x) linear unabhängig; dabei ist f_i(x) ∈ K^r, f_i(x)(t) := α_t(e_{i0})·β_t(x).
- **(FE)** Sind t ≠ t′ und ξ(t) = ξ(t′) (siehe 1.3), dann ist α_t = α_{t′}, oder rk α_t = rk α_{t′} = 1.
- **(FB)** Für alle t, t′ ∈ Ω mit ξ(t) ≠ ξ(t′) ist b_0(t) ≠ b_0(t′). (Wortgleich auch in 4.1.)

### 1.3 Bezeichnungen

Vektoren in K^r werden punktweise multipliziert: (x·y)(t) = x(t)·y(t). Für einen Unterraum X ⊆ K^r und x ∈ K^r ist x·X := {x·v : v ∈ X} und x^{-1}X := {v ∈ K^r : x·v ∈ X}. Die Dimension eines Unterraums X heißt dim X, die Anzahl einer endlichen Menge Z heißt |Z|.

| Zeichen | Bedeutung |
|---|---|
| a_i, b_i (i = 0, 1, 2) | a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}); unter (SC) ist a_0 = 1 (Vektor aus Einsen) |
| p_k, q_k | p_k(t) = β_t(e_{0k}), q_k(t) = β_t(e_{1k}) |
| c_i | b_i − a_i·b_0; unter (SC) ist c_0 = 0 |
| ω_12 | a_1·b_2 − a_2·b_1 |
| W, K′ | W : K^r → K^{3×m}, W(v) = Σ_t v(t)·C_t; K′ := ker W |
| J | span{q_0, …, q_{m−1}} |
| j_y, π, κ | für y ∈ K^m: j_y := Σ_k y_k·q_k; π : J → K^r linear mit π(j_y) := Σ_k y_k·p_k (wohldefiniert nach (T3)); κ(j) := π(j) − b_0·j für j ∈ J |
| K″ | K′ + a_1·K′ + a_2·K′ |
| D_N | J ∩ a_1^{-1}J ∩ a_2^{-1}J |
| V_0 | D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N |
| J³_0 | {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1·j_1 + a_2·j_2 = 0} |
| Θ | Θ : (K^r)³ → K^r, (j_0, j_1, j_2) ↦ b_0·j_0 + b_1·j_1 + b_2·j_2 |
| Y, Ω | {t : rk α_t = 1}, {t : rk α_t = 2} |
| ξ(t), Faser, χ_T | ξ(t) = (a_1(t), a_2(t)) ∈ K²; eine Faser ist eine nichtleere Menge T = {t : ξ(t) = ξ} für ein ξ ∈ K²; χ_T ∈ K^r ist der Vektor, der auf T gleich 1 und sonst 0 ist |
| K^X | {v ∈ K^r : v(t) = 0 für t ∉ X}, für X ⊆ {1, …, r}; dim K^X = \|X\| |
| 𝒜-Modul | Unterraum X ⊆ K^r mit a_1·X ⊆ X und a_2·X ⊆ X |
| δ | δ : (K^r)³ → (K^r)³, (h_0, h_1, h_2) ↦ (a_1·h_0 + a_2·h_1, −h_0 + a_2·h_2, −h_1 − a_1·h_2) |
| D_N³ | Tripel mit allen drei Komponenten in D_N |
| λ, ℓ, c | λ = (λ_1, λ_2) ∈ K²; ℓ = ℓ_λ := λ_1·a_1 + λ_2·a_2; c = c_λ := λ_1·c_1 + λ_2·c_2. Es ist ℓ·b_0 + c = λ_1·b_1 + λ_2·b_2 |
| G | G : K^r × K^r → K^r, G(u, s) := b_0·u − s |
| D | {(u, s) ∈ K′ × K′ : G(u, s) verschwindet auf Y} |
| F_λ | für h ∈ D_N: F_λ(h) := (π(ℓ·h) − ℓ·π(h) + c·h, b_0·π(ℓ·h) − (ℓ·b_0 + c)·π(h)); erklärt, weil h ∈ J und ℓ·h ∈ J |
| U | K′ ∩ K^Ω |
| Z | Θ(J³_0) |
| e_1, e_2 | (1, 0) und (0, 1) in K²; e_z ∈ K^r ist der Einheitsvektor an der Stelle z |

Für j ∈ J³_0 heißt die Gleichung j_0 + a_1·j_1 + a_2·j_2 = 0 **Syzygie**. Für eine Faser T in Ω schreibe ich a_i(T), b_0(T), c_i(T), ω_12(T) für die dort konstanten Werte (Schritt 5.1).

---

## 2. Vorausgesetzte Grundtatsachen

Wo nichts anderes steht, ist das Verfahren eines der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SC), und m, r sind beliebig.

- **(T1)** a_0 = 1, c_0 = 0, und (SN1) gilt. Jedes rk α_t ist 1 oder 2; rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0. Also zerlegen Y und Ω die Indizes.
- **(T3)** Für jedes Verfahren: Die q_k sind linear unabhängig, dim J = m; dim K′ = r − 3m.
- **(T4)** J ⊆ K′ und a_i·J ⊆ K′ für i = 0, 1, 2.
- **(T5)** Für j ∈ J: b_i·π(j) ∈ K′ (i = 0, 1, 2), κ(j) ∈ K′, und für i = 1, 2: c_i·j − a_i·κ(j) ∈ K′.
- **(T7)** Für jedes Verfahren: Sind j_0, j_1, j_2 ∈ J und Θ(j_0, j_1, j_2) ∈ K′, dann ist j_0 = j_1 = j_2 = 0.
- **(T8)** K^r = K″ + b_0·K′.
- **(T10)** Für jeden 𝒜-Modul X und jede Faser T gilt χ_T·X = X ∩ K^T ⊆ X; ferner dim X = Σ_T dim(X ∩ K^T), Summe über die verschiedenen Fasern.
- **(T15)** Unter (SC) und (SN2): Für v ∈ J, v ≠ 0, sind v, a_1·v, a_2·v linear unabhängig. Allgemeiner: Für einen Unterraum X ⊆ J, X ≠ 0, ist dim X + 2 ≤ dim(X + a_1·X + a_2·X).
- **(T16)** Für h ∈ (K^r)³: δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0; Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2); δ(h) = 0 genau dann, wenn h_0 = a_2·h_2 und h_1 = −a_1·h_2; δ(D_N³) ⊆ J³.
- **(T17)** Θ(j) = c_1·j_1 + c_2·j_2 für j ∈ J³_0.

---

## 3. Vorausgesetzte Aussagen aus den Gliedern 1 und 2

- **(V1)** Sei K ein Körper und V ein Verfahren der Länge 39 für ⟨3,2,8⟩ über K mit (SC) und (SN2). Dann ist dim K′ = 15 und dim K″ = dim K′ + dim J³_0, und es gilt einer der beiden Fälle
 Fall 1: dim D_N = 4, dim V_0 = 2, dim J³_0 = 10;
 Fall 2: dim D_N = 3, dim V_0 ≤ 1, dim J³_0 = 9.
- **(V2)** Für jedes Verfahren mit (SC), alle m, r: Θ(J³_0) ⊆ K″, Θ ist auf J³_0 injektiv, und Θ(J³_0) ∩ K′ = 0. Ist dim K″ = dim K′ + dim J³_0, dann ist K″ ein 𝒜-Modul.
- **(V3)** Für jedes Verfahren mit (SC) und (FE), dessen K″ ein 𝒜-Modul ist, alle m, r: 2r ≤ 2·dim K″ + |Y|.
- **(R)** Sei K ein unendlicher Körper, m, r beliebig, und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist. Für S ∈ GL_3(K) und T ∈ GL_2(K) sei V_{S,T} das Verfahren mit den Formen α′_t(A) := α_t(S·A·T) (die β_t und C_t passend umgerechnet). Ist g eine Polynomfunktion in den 13 Einträgen von (S, T), die nicht überall verschwindet, dann gibt es S, T mit det S ≠ 0, det T ≠ 0 und g(S, T) ≠ 0, für die gilt: α′_t(e_{00}) ≠ 0 für alle t, und das auf (SC) skalierte Verfahren (Formen α′_t/α′_t(e_{00}), Ausgaben α′_t(e_{00})·C′_t) hat (SC), (SN2) und (FE). Die Ränge der Formen sind dabei die von V.
- **(D1)** bis **(D4)**, für jedes Verfahren mit (SC) und alle m, r (Bezeichnungen ℓ, c, G, D, F_λ aus Abschnitt 1):
 (D1) dim D = 2·dim K′ − |Y|.
 (D2) Für h ∈ D_N und λ ∈ K² liegt F_λ(h) in D, und G(F_λ(h)) = c·(π(h) + b_0·h).
 (D3) Für λ ∈ K² und h ∈ D_N mit ℓ·h ∈ D_N (insbesondere für h ∈ V_0) ist c²·h = c·u + ℓ·G(F_λ(h)) − G(F_λ(ℓ·h)), wobei (u, s) = F_λ(h).
 (D4) Ist λ ≠ 0, h ∈ D_N und c·h = 0 oder c²·h = 0, dann ist h = 0.

---

## 4. Glied 5: Hauptfall |Y| = 28

### 4.1 Wortlaut von Glied 5

**(FB)** Ein Verfahren hat die Eigenschaft (FB), wenn für alle t, t′ ∈ Ω mit ξ(t) ≠ ξ(t′) gilt: b_0(t) ≠ b_0(t′).

**(5R) Rahmen mit getrennten Werten von b_0.** Sei K ein unendlicher Körper, m, r beliebig, und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist. Dann gibt es ein Verfahren derselben Länge für ⟨3,2,m⟩ über K mit (SC), (SN2), (FE) und (FB).

**(5H) Hauptfall.** Sei K ein Körper und V ein Verfahren der Länge 39 für ⟨3,2,8⟩ über K mit (SC), (SN2), (FE) und (FB). Dann ist |Y| ≠ 28.

### 4.2 Beweis von (5R)

(5R.1) *Hilfssatz.* Seien M, M′ ∈ K^{3×2} vom Rang 2, und es gebe kein μ ∈ K mit M′ = μ·M. Dann gibt es s ∈ K³, für das die Zeilen s^⊤M und s^⊤M′ ∈ K^{1×2} linear unabhängig sind.
Beweis. Setze φ(s) := s^⊤M und ψ(s) := s^⊤M′. Beide Abbildungen K³ → K^{1×2} sind linear und haben Rang 2, also ist ker φ eine Gerade K·k_0. Angenommen, φ(s) und ψ(s) sind für jedes s linear abhängig. Für s ∉ ker φ gibt es dann genau ein λ(s) ∈ K mit ψ(s) = λ(s)·φ(s). Wähle s_1, s_2 mit φ(s_1), φ(s_2) linear unabhängig. Dann ist φ(s_1 + s_2) ≠ 0, und λ(s_1 + s_2)·(φ(s_1) + φ(s_2)) = ψ(s_1 + s_2) = λ(s_1)·φ(s_1) + λ(s_2)·φ(s_2); Koeffizientenvergleich gibt λ(s_1) = λ(s_2) =: λ. Dasselbe für das Paar (s_1 + k_0, s_2), dessen φ-Bilder φ(s_1), φ(s_2) sind, gibt λ(s_1 + k_0) = λ(s_2) = λ, also ψ(s_1 + k_0) = λ·φ(s_1) = ψ(s_1) und damit ψ(k_0) = 0 = λ·φ(k_0). Also ψ = λ·φ auf s_1, s_2, k_0. Diese drei Vektoren spannen K³ auf (φ ist auf span{s_1, s_2} injektiv, also k_0 ∉ span{s_1, s_2}). Damit ψ = λ·φ, also M′ = λ·M, entgegen der Annahme.

(5R.2) *b_0 nach einem Basiswechsel.* Für S ∈ GL_3(K), T ∈ GL_2(K) sei V_{S,T} das Verfahren mit den Formen A ↦ α_t(S·A·T) (mit β_t und C_t wie in (R) geändert). Sei M_t die Koeffizientenmatrix von α_t, s die erste Spalte von S und τ_0, τ_1 ∈ K² die beiden Zeilen von T. Dann ist der Wert der neuen Form an e_{0j} gleich s^⊤·M_t·τ_j^⊤. Nach dem Skalieren auf (SC) ist der neue Wert b_0(t) gleich (s^⊤M_tτ_1^⊤)/(s^⊤M_tτ_0^⊤); der Nenner ist der Wert an e_{00} und nach (R) ungleich null.

(5R.3) *Das Polynom.* Für zwei Indizes t, t′, deren Formen α_t, α_{t′} beide Rang 2 haben und nicht proportional sind, sei
 g_{t,t′}(S, T) := (s^⊤M_tτ_1^⊤)·(s^⊤M_{t′}τ_0^⊤) − (s^⊤M_{t′}τ_1^⊤)·(s^⊤M_tτ_0^⊤).
Mit μ := s^⊤M_t und μ′ := s^⊤M_{t′} ist g_{t,t′} = −det(μ; μ′)·det T, wobei (μ; μ′) die 2×2-Matrix mit den Zeilen μ, μ′ ist. det T ist als Polynom in den Einträgen von T nicht null; det(μ; μ′) ist als Polynom in s nicht null, weil es nach (5R.1) ein s mit det(μ; μ′) ≠ 0 gibt. Also ist g_{t,t′} eine Polynomfunktion in den Einträgen von (S, T), die nicht überall verschwindet (K ist unendlich).

(5R.4) *Wahl von (S, T).* Sei g das Produkt aller g_{t,t′} über die Paare aus (5R.3); auch g verschwindet nicht überall. Nach (R) gibt es (S, T) mit g(S, T) ≠ 0, für das das skalierte Verfahren zu V_{S,T} (SC), (SN2) und (FE) hat; die Ränge der Formen bleiben dabei gleich. Seien t, t′ ∈ Ω (im neuen Verfahren) mit ξ(t) ≠ ξ(t′). Dann haben α_t und α_{t′} Rang 2. Wären sie proportional, α_{t′} = μ·α_t, dann wären die skalierten neuen Formen an t und t′ gleich, also auch ξ(t) = ξ(t′). Also ist (t, t′) ein Paar aus (5R.3), g_{t,t′}(S, T) ≠ 0, und nach (5R.2) ist b_0(t) − b_0(t′) = g_{t,t′}(S, T) geteilt durch das Produkt der beiden Nenner, also ungleich null. Das ist (FB).

### 4.3 Beweis von (5H)

Sei V wie in (5H) und |Y| = 28. Wir leiten einen Widerspruch her.

(5.0) *Zahlen.* Nach (V1) ist dim K′ = 15 und dim K″ = dim K′ + dim J³_0, und es gilt Fall 1 oder Fall 2. Nach (V2) ist K″ ein 𝒜-Modul, nach (V3) also 78 ≤ 2·dim K″ + 28. Im Fall 2 ist dim K″ = 15 + 9 = 24 und 78 ≤ 76 falsch. Also gilt Fall 1: dim D_N = 4, dim V_0 = 2, dim J³_0 = 10, dim K″ = 25, und in (V3) gilt Gleichheit: 2r = 78 = 2·dim K″ + |Y|. Nach (T1) ist |Ω| = 39 − 28 = 11. Setze Z := Θ(J³_0). Nach (V2) ist dim Z = 10, Z ⊆ K″ und Z ∩ K′ = 0; wegen 15 + 10 = 25 ist K″ = K′ ⊕ Z.

(5.1) *Fasern.* Seien t ≠ t′ in derselben Faser und t ∈ Ω. Nach (FE) ist α_{t′} = α_t oder rk α_t = rk α_{t′} = 1; das Zweite ist wegen rk α_t = 2 ausgeschlossen. Also ist α_{t′} = α_t und t′ ∈ Ω. Jede Faser liegt daher ganz in Ω oder ganz in Y (T1), und auf einer Faser in Ω sind α_t und damit a_i, b_i, c_i und ω_12 konstant. Y ist die Vereinigung der Fasern in Y, Ω die Vereinigung der Fasern in Ω. Für eine Faser T in Ω schreiben wir a_i(T), b_0(T), c_i(T), ω_12(T) für die konstanten Werte; nach (T1) ist (c_1(T), c_2(T)) ≠ (0, 0).

(5.2) *Gleichheit auf den Fasern in Y.* Für eine Faser T sei M_T := K″ ∩ K^T und d_T := dim M_T.
(a) Nach (T10) ist χ_T·K″ = M_T ⊆ K″, dim K″ = Σ_T d_T (Summe über die Fasern), und Σ_T |T| = r.
(b) K^T = M_T + b_0·M_T. Denn für v ∈ K^T ist nach (T8) v = x + b_0·y mit x ∈ K″, y ∈ K′ ⊆ K″, also v = χ_T·v = χ_T·x + b_0·(χ_T·y) mit χ_T·x, χ_T·y ∈ M_T. Insbesondere |T| ≤ 2·d_T.
(c) Liegt T in Ω, dann ist b_0 = b_0(T) auf T, also b_0·M_T = b_0(T)·M_T ⊆ M_T und K^T = M_T nach (b), d. h. |T| = d_T.
(d) Aus (a) und (c): r − dim K″ = Σ_T (|T| − d_T) = Σ_{T ⊆ Y} (|T| − d_T), und |Y| = Σ_{T ⊆ Y} |T| nach (5.1). Also
 |Y| − 2·(r − dim K″) = Σ_{T ⊆ Y} (2·d_T − |T|).
Die linke Seite ist 28 − 2·14 = 0 nach (5.0), jeder Summand rechts ist ≥ 0 nach (b). Also ist |T| = 2·d_T für jede Faser T in Y.
(e) Sei T eine Faser in Y. Nach (b) und (d) hat M_T + b_0·M_T die Dimension 2·d_T. Wegen dim(b_0·M_T) ≤ d_T folgt dim(b_0·M_T) = d_T und M_T ∩ b_0·M_T = 0. Also: Sind x, y ∈ M_T mit b_0·x = y, dann ist b_0·x ∈ M_T ∩ b_0·M_T = 0, und weil die Multiplikation mit b_0 auf M_T injektiv ist (dim b_0·M_T = d_T), ist x = 0 und y = 0.

(5.3) *D = U × U* mit U := K′ ∩ K^Ω. „⊇“: Für u, s ∈ U verschwindet b_0·u − s auf Y. „⊆“: Sei (u, s) ∈ D und T eine Faser in Y. Wegen u, s ∈ K′ ⊆ K″ liegen χ_T·u und χ_T·s in M_T (5.2 (a)), und b_0·(χ_T·u) − χ_T·s = χ_T·(b_0·u − s) = 0, weil b_0·u − s auf Y ⊇ T verschwindet. Nach (5.2 (e)) ist χ_T·u = χ_T·s = 0. Weil Y die Vereinigung der Fasern in Y ist, verschwinden u und s auf Y, liegen also in K^Ω und damit in U.

(5.4) *dim U = 1.* Nach (D1) ist dim D = 2·15 − 28 = 2, nach (5.3) ist dim D = 2·dim U. Also dim U = 1. Wir wählen x ∈ U mit U = K·x; es ist x ≠ 0 und x ∈ K^Ω.

(5.5) *Z ⊆ K^Ω.* Für j ∈ J³_0 ist wegen a_0 = 1 und der Syzygie Θ(j) = Θ(j) − b_0·(j_0 + a_1·j_1 + a_2·j_2) = c_1·j_1 + c_2·j_2, und c_1 = c_2 = 0 auf Y (T1).

(5.6) *K^Ω ⊆ K″.* Für eine Faser T in Ω ist K^T = M_T ⊆ K″ (5.2 (c)). Ω ist die Vereinigung dieser Fasern (5.1), also K^Ω = Σ_T K^T ⊆ K″.

(5.7) *K^Ω ⊆ U + Z.* Sei w ∈ K^Ω. Nach (5.6) und (5.0) ist w = k + ζ mit k ∈ K′, ζ ∈ Z. Nach (5.5) ist ζ ∈ K^Ω, also k = w − ζ ∈ K′ ∩ K^Ω = U.

(5.8) *J³_0 = δ(D_N³).* Sei δ : (K^r)³ → (K^r)³, δ(h_0, h_1, h_2) := (a_1·h_0 + a_2·h_1, −h_0 + a_2·h_2, −h_1 − a_1·h_2). Ausmultiplizieren gibt
 δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0 und Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2).
Für h ∈ D_N³ liegen die drei Komponenten von δ(h) in J, weil D_N ⊆ J und a_i·D_N ⊆ J; also δ(D_N³) ⊆ J³_0. Ist δ(h) = 0, dann h_0 = a_2·h_2 und h_1 = −a_1·h_2; für h ∈ D_N³ liegen dann h_2, a_1·h_2, a_2·h_2 in D_N, also h_2 ∈ V_0. Die Abbildung h ↦ h_2 bildet also den Kern von δ auf D_N³ injektiv nach V_0 ab, und dim δ(D_N³) ≥ 3·dim D_N − dim V_0 = 12 − 2 = 10 = dim J³_0. Also J³_0 = δ(D_N³).

(5.9) *D_N = V_0 + a_1·V_0 + a_2·V_0.* „⊇“ gilt nach Definition von V_0. Für „⊆“: Wähle unter allen v ∈ V_0, v ≠ 0, eines, dessen größter Index t* mit v(t*) ≠ 0 möglichst klein ist (die Indizes sind 1, …, r). Der Raum W der w ∈ V_0, die außerhalb {1, …, t*} verschwinden, ist K·v: Wären v, w ∈ W linear unabhängig, so gäbe eine Linearkombination, deren Wert an t* verschwindet, ein Element von V_0 ungleich null mit kleinerem größten Index. Nach (T15) sind v, a_1·v, a_2·v linear unabhängig; sie liegen in D_N (Definition von V_0) und verschwinden außerhalb {1, …, t*}. Also P := span{v, a_1·v, a_2·v} hat Dimension 3, und P ∩ V_0 ⊆ W = K·v, also dim(P ∩ V_0) = 1. Damit dim(V_0 + P) = 2 + 3 − 1 = 4 = dim D_N, also D_N = V_0 + P ⊆ V_0 + a_1·V_0 + a_2·V_0.

(5.10) *Für jede Faser T in Ω ist χ_T·Z ⊆ χ_T·V_0.* Erstens ist χ_T·D_N ⊆ χ_T·V_0: Nach (5.9) ist jedes Element von D_N gleich v_0 + a_1·v_1 + a_2·v_2 mit v_i ∈ V_0, und χ_T·(a_i·v_i) = a_i(T)·χ_T·v_i. Zweitens ist nach (5.8) jedes ζ ∈ Z gleich Θ(δ(h)) mit h ∈ D_N³, also χ_T·ζ = −(c_1(T)·χ_T·h_0 + c_2(T)·χ_T·h_1 + ω_12(T)·χ_T·h_2) ∈ χ_T·D_N.

(5.11) *Für jede Faser T in Ω ist χ_T·V_0 ⊆ χ_T·U.* Ist T leer, ist nichts zu zeigen. Sonst wähle λ ∈ {(1, 0), (0, 1)} mit c(T) := λ_1c_1(T) + λ_2c_2(T) ≠ 0 (5.1). Sei v ∈ V_0; dann liegen v und ℓ·v in D_N. Seien (u, s) := F_λ(v) und (u′, s′) := F_λ(ℓ·v). Nach (D2) und (5.3) liegen u, s, u′, s′ in U. Mit g = b_0·u − s und g′ = b_0·u′ − s′ gibt (D3)
 c²·v = c·u + ℓ·g − g′.
Multiplikation mit χ_T, auf T sind c, ℓ und b_0 konstant:
 c(T)²·χ_T·v = c(T)·χ_T·u + ℓ(T)·(b_0(T)·χ_T·u − χ_T·s) − (b_0(T)·χ_T·u′ − χ_T·s′) ∈ χ_T·U.
Wegen c(T) ≠ 0 folgt χ_T·v ∈ χ_T·U.

(5.12) *Jede Faser in Ω hat genau ein Element, und x(z) ≠ 0 für jedes z ∈ Ω.* Sei z ∈ Ω und T die Faser von z; T liegt in Ω (5.1). Sei w ∈ K^T. Nach (5.7) ist w = u + ζ mit u ∈ U, ζ ∈ Z, also w = χ_T·w = χ_T·u + χ_T·ζ, und χ_T·ζ ∈ χ_T·V_0 ⊆ χ_T·U nach (5.10) und (5.11). Also K^T ⊆ χ_T·U = K·(χ_T·x). Damit |T| = dim K^T ≤ 1, also T = {z}, und e_z ∈ K·(χ_T·x) erzwingt x(z) ≠ 0.

(5.13) *b_0 ist auf Ω injektiv.* Seien z ≠ z′ in Ω. Nach (5.12) liegen sie in verschiedenen Fasern, also ξ(z) ≠ ξ(z′), und (FB) gibt b_0(z) ≠ b_0(z′). Insbesondere nimmt b_0 auf Ω elf verschiedene Werte an.

(5.14) *F_λ ist linear in λ.* Für h ∈ D_N und λ ∈ K² ist F_λ(h) = λ_1·F_{(1,0)}(h) + λ_2·F_{(0,1)}(h), weil ℓ, c und h ↦ π(ℓ·h) linear in λ sind und beide Komponenten von F_λ(h) in (ℓ, c, π(ℓ·h)) linear sind.

(5.15) *Das Büschel.* Für i = 1, 2 sei e_1 = (1, 0), e_2 = (0, 1). Nach (D2), (5.3) und (5.4) liegt F_{e_i}(h) für jedes h ∈ D_N in K·x × K·x; es gibt also eindeutige Zahlen R_i(h), S_i(h) mit F_{e_i}(h) = (R_i(h)·x, S_i(h)·x), und R_i, S_i : D_N → K sind linear (F_{e_i} ist linear, x ≠ 0). Setze R := (R_1, R_2), S := (S_1, S_2) : D_N → K². Nach (D2) ist
 (b_0·R_i(h) − S_i(h))·x = b_0·u − s = c_i·(π(h) + b_0·h)  für (u, s) = F_{e_i}(h).
Werten wir an z ∈ Ω aus und teilen durch x(z) ≠ 0 (5.12), so folgt mit w_h := π(h) + b_0·h
 b_0(z)·R(h) − S(h) = (w_h(z)/x(z))·(c_1(z), c_2(z))  für alle h ∈ D_N.
Für X := b_0(z) liegen also alle Vektoren (X·R − S)(h) auf einer Geraden durch 0, d. h. det((X·R − S)(h), (X·R − S)(h′)) = 0 für alle h, h′ ∈ D_N. Nach (5.13) gilt das für elf verschiedene Werte X.

(5.16) *Büschel-Lemma.* Sei E ein K-Vektorraum, R, S : E → K² linear, und es gebe drei verschiedene X_1, X_2, X_3 ∈ K mit det((X_i·R − S)(h), (X_i·R − S)(h′)) = 0 für alle i und alle h, h′ ∈ E. Dann gilt (A1) oder (A2):
 (A1) Es gibt λ ∈ K², λ ≠ 0, mit λ_1·R_1 + λ_2·R_2 = 0 und λ_1·S_1 + λ_2·S_2 = 0 auf E.
 (A2) Es gibt eine Linearform f ≠ 0 auf E mit R(h) = S(h) = 0 für alle h ∈ ker f.
Beweis. Für feste h, h′ ist p(X) := det((X·R − S)(h), (X·R − S)(h′)) = X²·det(R(h), R(h′)) − X·(det(R(h), S(h′)) + det(S(h), R(h′))) + det(S(h), S(h′)) ein Polynom vom Grad ≤ 2 mit drei Nullstellen, also null. Daher gilt für alle h, h′ ∈ E: (i) det(R(h), R(h′)) = 0, (ii) det(S(h), S(h′)) = 0, (iii) det(R(h), S(h′)) + det(S(h), R(h′)) = 0. Nach (i) hat R Rang ≤ 1, nach (ii) auch S. Ist R = 0 oder S = 0, liegt das Bild der anderen Abbildung in einer Geraden L ⊆ K², und jedes λ ≠ 0 mit λ_1y_1 + λ_2y_2 = 0 für y ∈ L gibt (A1). Seien R ≠ 0 und S ≠ 0, also R(h) = f(h)·p, S(h) = g(h)·q mit p, q ∈ K² ∖ {0} und Linearformen f, g ≠ 0. Sind p, q linear abhängig, liegen beide Bilder auf K·p, und wie eben folgt (A1). Sind f, g linear abhängig, ist ker g = ker f, und es folgt (A2). Andernfalls sind p, q linear unabhängig und f, g linear unabhängig; dann gibt es h, h′ ∈ E mit f(h) = 1, g(h) = 0, f(h′) = 0, g(h′) = 1, und (iii) gibt det(p, q) + det(0, 0) = 0, also det(p, q) = 0, ein Widerspruch.

(5.17) *Schlüssel.* Sei λ ≠ 0, h ∈ D_N mit ℓ·h ∈ D_N, und F_λ(h) = 0, F_λ(ℓ·h) = 0. Dann ist h = 0. Denn mit (u, s) = F_λ(h) = 0 ist u = 0 und g = b_0·u − s = 0, ebenso g′ = 0, und (D3) gibt c²·h = 0; nach (D4) ist h = 0.

(5.18) *Schluss.* Wende (5.16) mit E = D_N auf R, S aus (5.15) an; drei der elf Werte aus (5.15) genügen.
Im Fall (A1) ist nach (5.14) F_λ(h) = ((λ_1R_1(h) + λ_2R_2(h))·x, (λ_1S_1(h) + λ_2S_2(h))·x) = 0 für alle h ∈ D_N. Für v ∈ V_0 liegen v und ℓ·v in D_N, also F_λ(v) = F_λ(ℓ·v) = 0 und v = 0 nach (5.17). Dann ist V_0 = 0, im Widerspruch zu dim V_0 = 2.
Im Fall (A2) ist dim(V_0 ∩ ker f) ≥ dim V_0 − 1 = 1, weil ker f in D_N die Kodimension 1 hat. Wähle v ∈ V_0 ∩ ker f, v ≠ 0. Die Abbildung λ ↦ λ_1·f(a_1·v) + λ_2·f(a_2·v) ist eine Linearform auf K², hat also ein λ ≠ 0 im Kern; für dieses ist f(ℓ·v) = 0. Wegen v, ℓ·v ∈ ker f ist R(v) = S(v) = R(ℓ·v) = S(ℓ·v) = 0, nach (5.14) also F_λ(v) = F_λ(ℓ·v) = 0, und (5.17) gibt v = 0, ein Widerspruch.
In beiden Fällen ist die Annahme |Y| = 28 unhaltbar. Das ist (5H).
