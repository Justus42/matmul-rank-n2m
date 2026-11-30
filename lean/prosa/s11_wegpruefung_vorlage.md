# Beweisgang zu ⟨3,2,5k+3⟩: Glieder 3 bis 7

Dieser Text enthält die Glieder 3 bis 7 eines Beweisgangs (Abschnitt 4), dazu die Definitionen (Abschnitt 1), die vorausgesetzten Aussagen (T1) bis (T14) (Abschnitt 2) und die Wortlaute der vorausgesetzten Glieder 1 und 2 (Abschnitt 3). Die Glieder 3 bis 7 benutzen nur, was in den Abschnitten 1 bis 3 steht.

---

## 1. Lage, Zahlen und Bezeichnungen

### 1.1 Zahlen

k ist eine natürliche Zahl, m := 5k + 3, r := 24k + 15. Dann ist 24m + 2 = 120k + 74 und 5r = 120k + 75. Für k = 0, 1, 2, 3 ist (m, r) = (3, 15), (8, 39), (13, 63), (18, 87).

### 1.2 Verfahren und Bedingungen

K ist ein Körper. Ein **Verfahren der Länge r für ⟨3,2,m⟩ über K** besteht aus Linearformen α_t auf K^{3×2}, Linearformen β_t auf K^{2×m} und Matrizen C_t ∈ K^{3×m} (t = 1, …, r) mit AB = Σ_t α_t(A)·β_t(B)·C_t für alle A ∈ K^{3×2}, B ∈ K^{2×m}. Zeilen von A heißen i ∈ {0, 1, 2}, Spalten von A j ∈ {0, 1}, Spalten von B k ∈ {0, …, m − 1}; e_{ij} sind Matrixeinheiten, E_{ik} ∈ K^{3×m} ebenso. rk α_t ist der Rang der Koeffizientenmatrix (α_t(e_{ij}))_{ij} ∈ K^{3×2}. R_K(⟨3,2,m⟩) ist die kleinste Länge eines Verfahrens für ⟨3,2,m⟩ über K.

- **(SC)** α_t(e_{00}) = 1 für alle t.
- **(SN1)** α_t(e_{00}) ≠ 0 für alle t.
- **(SN2)** Für jedes x ∈ K^{2×m}, x ≠ 0, sind f_0(x), f_1(x), f_2(x) linear unabhängig; dabei ist f_i(x) ∈ K^r, f_i(x)(t) := α_t(e_{i0})·β_t(x).
- **(FE)** Sind t ≠ t′ und ξ(t) = ξ(t′) (siehe 1.3), dann ist α_t = α_{t′}, oder rk α_t = rk α_{t′} = 1.

### 1.3 Bezeichnungen

Vektoren in K^r werden punktweise multipliziert: (x·y)(t) = x(t)·y(t). Für einen Unterraum X ⊆ K^r und x ∈ K^r ist x·X := {x·v : v ∈ X} und x^{-1}X := {v ∈ K^r : x·v ∈ X}. Die Dimension eines Unterraums X heißt dim X, die Anzahl einer endlichen Menge Z heißt |Z|.

| Zeichen | Bedeutung |
|---|---|
| a_i, b_i (i = 0, 1, 2) | a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}); unter (SC) ist a_0 = 1 (Vektor aus Einsen) |
| p_k, q_k | p_k(t) = β_t(e_{0k}), q_k(t) = β_t(e_{1k}) |
| c_i | b_i − a_i·b_0; unter (SC) ist c_0 = 0 |
| W, K′ | W : K^r → K^{3×m}, W(v) = Σ_t v(t)·C_t; K′ := ker W |
| J | span{q_0, …, q_{m−1}} |
| j_y, π, κ | für y ∈ K^m: j_y := Σ_k y_k·q_k; π : J → K^r linear mit π(j_y) := Σ_k y_k·p_k (wohldefiniert nach (T3)); κ(j) := π(j) − b_0·j für j ∈ J |
| K″ | K′ + a_1·K′ + a_2·K′ |
| JP_1 | J + a_1·J + a_2·J |
| D_N | J ∩ a_1^{-1}J ∩ a_2^{-1}J |
| V_0 | D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N |
| J³_0 | {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1·j_1 + a_2·j_2 = 0} |
| Θ | Θ : (K^r)³ → K^r, (j_0, j_1, j_2) ↦ b_0·j_0 + b_1·j_1 + b_2·j_2 |
| Y, Ω | {t : rk α_t = 1}, {t : rk α_t = 2} |
| ξ(t), T_ξ, χ_ξ | ξ(t) = (a_1(t), a_2(t)) ∈ K²; Faser T_ξ = {t : ξ(t) = ξ}; χ_ξ ∈ K^r ist der Vektor, der auf T_ξ gleich 1 und sonst 0 ist |
| K^X | {v ∈ K^r : v(t) = 0 für t ∉ X}, für X ⊆ {1, …, r}; dim K^X = |X| |
| 𝒜-Modul | Unterraum X ⊆ K^r mit a_1·X ⊆ X und a_2·X ⊆ X |
| L, H, N, Ŝ, Q | unter (SC): L : K^m × K^m → K^r/J, L(y, y′) := Klasse von a_1·j_y + a_2·j_{y′}; H : K^m → (K^r/J)², H(y) := (Klasse von a_2·j_y, −Klasse von a_1·j_y); N := ker H; j(N) := {j_y : y ∈ N}; Ŝ := {y ∈ N : a_1·j_y ∈ j(N), a_2·j_y ∈ j(N)}; Q := Bild von K′ in K^r/J; rk L, rk H sind die Ränge |

Für j ∈ J³_0 heißt die Gleichung j_0 + a_1·j_1 + a_2·j_2 = 0 **Syzygie**.

---

## 2. Vorausgesetzte Aussagen (T1) bis (T14)

Wo nichts anderes steht, ist das Verfahren eines der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SC), und m, r sind beliebig.

- **(T1)** a_0 = 1, c_0 = 0, und (SN1) gilt. Jedes rk α_t ist 1 oder 2; rk α_t = 1 genau dann, wenn c_1(t) = c_2(t) = 0. Also zerlegen Y und Ω die Indizes.
- **(T2)** Für jedes Verfahren (auch ohne (SC)): W(a_i·q_k) = 0, W(b_i·p_k) = 0, W(a_i·p_k) = W(b_i·q_k) = E_{ik} für alle i, k.
- **(T3)** Für jedes Verfahren: Die q_k sind linear unabhängig, dim J = m; W ist surjektiv, dim K′ = r − 3m.
- **(T4)** J ⊆ K′ und a_i·J ⊆ K′ für i = 0, 1, 2.
- **(T5)** Für j ∈ J und i = 0, 1, 2: b_i·π(j) ∈ K′ und a_i·π(j) − b_i·j ∈ K′; κ(j) ∈ K′; für i = 1, 2: c_i·j − a_i·κ(j) ∈ K′.
- **(T6)** Für jedes Verfahren: K′ + span{b_i·q_k : i, k} = K^r.
- **(T7)** Für jedes Verfahren: Sind j_0, j_1, j_2 ∈ J und b_0·j_0 + b_1·j_1 + b_2·j_2 ∈ K′, dann ist j_0 = j_1 = j_2 = 0.
- **(T8)** K^r = K″ + b_0·K′.
- **(T9)** Für i, l ∈ {0, 1, 2} und j ∈ J ist (a_l·b_i − a_i·b_l)·j ∈ K″.
- **(T10)** Für beliebige a_1, a_2 ∈ K^r und jeden 𝒜-Modul X gilt für jedes ξ: χ_ξ·X = X ∩ K^{T_ξ} ⊆ X; ferner X = ⊕_ξ (X ∩ K^{T_ξ}) und dim X = Σ_ξ dim(X ∩ K^{T_ξ}), Summe über die verschiedenen Punkte ξ(t).
- **(T11)** (★) dim K″ + 3m ≤ 3·dim K′ + dim D_N.
- **(T12)** j : K^m → J, y ↦ j_y, ist ein Isomorphismus; er bildet N auf D_N und Ŝ auf V_0 ab. Also dim N = dim D_N und dim Ŝ = dim V_0.
- **(T13)** Für jeden unendlichen Körper L, jedes m ≥ 2 und jedes Verfahren der Länge r für ⟨3,2,m⟩ über L ist 24m + 2 ≤ 5r.
- **(T14)** Ist für jeden unendlichen Körper L jedes Verfahren für ⟨3,2,m⟩ über L mindestens c lang, dann ist c ≤ R_K(⟨3,2,m⟩) für jeden Körper K.

---

## 3. Vorausgesetzt: Glied 1 und Glied 2

### Glied 1 (Rahmen)

Sei k eine natürliche Zahl, m = 5k + 3, r = 24k + 15, und K ein unendlicher Körper.
(1a) Ist V ein Verfahren der Länge r für ⟨3,2,m⟩ über K, in dem keine Form α_t null ist, dann gibt es ein Verfahren derselben Länge für ⟨3,2,m⟩ über K mit (SC), (SN2) und (FE).
(1b) In jedem Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ über K ist keine Form α_t null.

### Glied 2 (Restfälle)

Sei K ein Körper, k ≥ 1, m = 5k + 3, r = 24k + 15 und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SN1) und (SN2). Dann ist dim Q = 4k + 3, und es gilt genau einer der drei Fälle

| Fall | rk L | rk H | dim N | dim Ŝ |
|---|---|---|---|---|
| 1 | 4k + 2 | 2k + 2 | 3k + 1 | 3k − 1 |
| 2a | 4k + 3 | 2k + 3 | 3k | 3k − 3 |
| 2b | 4k + 3 | 2k + 3 | 3k | 3k − 2 |

Unter (SC) ist zudem dim K′ = 9k + 6, dim D_N = dim N und dim V_0 = dim Ŝ.

---

## 4. Glieder 3 bis 7 und Satz (K)

### 4.1 Glied 3 (dim K″ in jedem Restfall)

**Wortlaut.** Sei K ein Körper, k ≥ 1, m = 5k + 3, r = 24k + 15 und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC) und (SN2). Dann ist dim K″ = dim K′ + dim J³_0. Genauer: Im Fall 1 von Glied 2 ist dim J³_0 = 6k + 4 und dim K″ = 15k + 10, in den Fällen 2a und 2b ist dim J³_0 = 6k + 3 und dim K″ = 15k + 9.

**Beweis.**
(3.1) *dim J³_0 = 2m − rk L, für jedes Verfahren mit (SC).* Die lineare Abbildung σ : J³ → K^r, (j_0, j_1, j_2) ↦ j_0 + a_1·j_1 + a_2·j_2, hat den Kern J³_0 und das Bild JP_1. Nach (T3) ist dim J³ = 3m, also dim J³_0 = 3m − dim JP_1. Nach Definition ist L(y, y′) die Klasse von a_1·j_y + a_2·j_{y′} in K^r/J; weil j : K^m → J surjektiv ist und J in K^r/J verschwindet, ist das Bild von L gleich JP_1/J. Also dim JP_1 = dim J + rk L = m + rk L und dim J³_0 = 2m − rk L.
(3.2) *Untere Schranke.* Nach Glied 4 (ii) ist dim K′ + dim J³_0 ≤ dim K″. (Glied 4 setzt Glied 3 nicht voraus.)
(3.3) *Obere Schranke.* Nach (★) (T11) und Glied 2 ist dim K″ ≤ 3·dim K′ + dim D_N − 3m = 3(9k + 6) + dim N − (15k + 9) = 12k + 9 + dim N.
(3.4) *Fall 1.* dim N = 3k + 1 und rk L = 4k + 2, also nach (3.3) dim K″ ≤ 15k + 10, nach (3.1) dim J³_0 = 10k + 6 − 4k − 2 = 6k + 4, nach (3.2) dim K″ ≥ 9k + 6 + 6k + 4 = 15k + 10.
(3.5) *Fälle 2a, 2b.* dim N = 3k und rk L = 4k + 3, also dim K″ ≤ 15k + 9, dim J³_0 = 10k + 6 − 4k − 3 = 6k + 3, dim K″ ≥ 9k + 6 + 6k + 3 = 15k + 9.
In jedem Fall stimmen untere und obere Schranke überein; das ist die Behauptung.

### 4.2 Glied 4, Aussage (K1)

**Wortlaut (K1).** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC).
(i) Für jedes j ∈ J³_0 und l ∈ {0, 1, 2} liegt a_l·Θ(j) in K″; insbesondere (l = 0) liegt Θ(j) in K″.
(ii) Θ ist auf J³_0 injektiv und Θ(J³_0) ∩ K′ = 0. Also ist K′ ⊕ Θ(J³_0) ⊆ K″ und dim K′ + dim J³_0 ≤ dim K″.
(iii) Ist dim K″ = dim K′ + dim J³_0, dann ist K″ = K′ ⊕ Θ(J³_0), und K″ ist unter a_1 und a_2 abgeschlossen: a_1·K″ ⊆ K″, a_2·K″ ⊆ K″.

**Beweis.**
(4.1) Sei j = (j_0, j_1, j_2) ∈ J³_0 und l ∈ {0, 1, 2}. Wegen a_0 = 1 (T1) lautet die Syzygie Σ_i a_i·j_i = 0. Also
 a_l·Θ(j) = Σ_i a_l·b_i·j_i − b_l·Σ_i a_i·j_i = Σ_i (a_l·b_i − a_i·b_l)·j_i.
(4.2) Jeder Summand (a_l·b_i − a_i·b_l)·j_i liegt nach (T9) in K″, weil j_i ∈ J. Das ist (i).
(4.3) Ist j ∈ J³ und Θ(j) = b_0·j_0 + b_1·j_1 + b_2·j_2 ∈ K′, dann ist j = 0 nach (T7). Mit j ∈ J³_0 und Θ(j) = 0 folgt daraus die Injektivität von Θ auf J³_0, mit Θ(j) ∈ K′ die Gleichung Θ(J³_0) ∩ K′ = 0.
(4.4) K′ ⊆ K″ nach Definition, Θ(J³_0) ⊆ K″ nach (i) mit l = 0. Zusammen mit (4.3): K′ ⊕ Θ(J³_0) ⊆ K″, und dim(K′ ⊕ Θ(J³_0)) = dim K′ + dim J³_0. Das ist (ii).
(4.5) Gilt dim K″ = dim K′ + dim J³_0, dann ist der Unterraum K′ ⊕ Θ(J³_0) von K″ nach (ii) ganz K″. Für l = 1, 2 ist a_l·K′ ⊆ K″ nach Definition von K″ und a_l·Θ(J³_0) ⊆ K″ nach (i). Also a_l·K″ ⊆ K″. Das ist (iii).

### 4.3 Glied 5, Aussage (K2)

**Wortlaut (K2).** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC) und (FE), dessen K″ unter a_1 und a_2 abgeschlossen ist. Dann gilt 2·(r − dim K″) ≤ |Y|.

**Beweis.**
(5.1) *Fasern liegen in Y oder in Ω; auf Fasern in Ω ist α_t konstant.* Seien t ≠ t′ in derselben Faser und t ∈ Ω. Nach (FE) ist α_{t′} = α_t oder rk α_t = rk α_{t′} = 1; das Zweite ist wegen rk α_t = 2 ausgeschlossen. Also α_{t′} = α_t, damit t′ ∈ Ω und b_0(t′) = b_0(t). Enthält eine Faser also einen Index aus Ω, dann liegt sie ganz in Ω, und b_0 ist auf ihr konstant; sonst liegt sie nach (T1) ganz in Y.
(5.2) *Zerlegung.* K″ ist ein 𝒜-Modul. Für jedes ξ sei M_ξ := K″ ∩ K^{T_ξ} und d_ξ := dim M_ξ. Nach (T10) ist χ_ξ·K″ = M_ξ ⊆ K″ und dim K″ = Σ_ξ d_ξ (Summe über die verschiedenen Punkte ξ(t)). Ferner ist d_ξ ≤ |T_ξ| und Σ_ξ |T_ξ| = r.
(5.3) *|T_ξ| ≤ 2·d_ξ.* Sei v ∈ K^{T_ξ}. Nach (T8) ist v = x + b_0·y mit x ∈ K″, y ∈ K′ ⊆ K″. Weil v außerhalb T_ξ verschwindet, ist v = χ_ξ·v = χ_ξ·x + b_0·(χ_ξ·y), und χ_ξ·x, χ_ξ·y liegen in M_ξ. Also K^{T_ξ} = M_ξ + b_0·M_ξ und |T_ξ| ≤ 2·d_ξ.
(5.4) *Fasern in Ω: |T_ξ| = d_ξ.* Liegt T_ξ in Ω, dann ist b_0 auf T_ξ gleich einer Zahl β (5.1). Für x ∈ M_ξ ist dann b_0·x = β·x ∈ M_ξ, also K^{T_ξ} = M_ξ nach (5.3) und |T_ξ| = d_ξ.
(5.5) *Summe.* r − dim K″ = Σ_ξ (|T_ξ| − d_ξ). Für Fasern in Ω ist der Summand 0 (5.4), für Fasern in Y ist er höchstens |T_ξ| − |T_ξ|/2 = |T_ξ|/2 (5.3). Die Fasern in Y zerlegen Y (5.1). Also 2·(r − dim K″) ≤ Σ_{T_ξ ⊆ Y} |T_ξ| = |Y|.

### 4.4 Glied 6, Aussage (K3)

**Wortlaut (K3).** Sei K ein Körper, m, r beliebig und V ein Verfahren der Länge r für ⟨3,2,m⟩ über K mit (SC). Dann gilt dim V_0 + 2·|Y| ≤ 4·dim K′.

**Beweis.** Abkürzungen: a := a_1, b := b_0, c := c_1; dann ist b_1 = a·b + c. D_1 := J ∩ a^{-1}J. Für einen Vektor x ∈ K^r sei x|_Y ∈ K^Y die Einschränkung auf die Koordinaten in Y.
(6.1) *Ψ : K′ × K′ → K^Y, Ψ(u, s) := (b·u − s)|_Y, ist surjektiv.* Das Bild enthält Ψ(0, −s) = s|_Y für alle s ∈ K′. Für i ∈ {0, 1, 2} und jedes k ist a_i·q_k ∈ K′ (T4), also enthält das Bild Ψ(a_i·q_k, 0) = (b·a_i·q_k)|_Y. Auf Y ist c_1 = c_2 = 0 (T1), also b_i = a_i·b dort (für i = 0 wegen a_0 = 1), also (b·a_i·q_k)|_Y = (b_i·q_k)|_Y. Das Bild enthält damit (K′ + span{b_i·q_k})|_Y = (K^r)|_Y = K^Y nach (T6).
(6.2) *D := ker Ψ hat dim D = 2·dim K′ − |Y|.* Rangsatz mit (6.1) und dim K^Y = |Y|.
(6.3) *Die Abbildung F.* Für h ∈ D_1 sind h und a·h in J, also π(h) und π(a·h) erklärt. Setze
 u(h) := π(a·h) − a·π(h) + c·h,  s(h) := b·π(a·h) − b_1·π(h).
Beide sind linear in h. Es ist u(h) ∈ K′: Mit π(j) = κ(j) + b·j ist u(h) = κ(a·h) + b·a·h − a·κ(h) − a·b·h + c·h = κ(a·h) + (c·h − a·κ(h)); κ(a·h) ∈ K′ nach (T5), weil a·h ∈ J, und c·h − a·κ(h) ∈ K′ nach (T5) mit i = 1. Es ist s(h) ∈ K′, weil b_0·π(j) und b_1·π(j) für j ∈ J in K′ liegen (T5).
(6.4) *G(F(h)) = c·(π(h) + b·h).* Mit G(u, s) := b·u − s ist
 b·u(h) − s(h) = b·π(a·h) − a·b·π(h) + b·c·h − b·π(a·h) + b_1·π(h) = (b_1 − a·b)·π(h) + b·c·h = c·π(h) + c·b·h.
Auf Y ist c = 0 (T1), also ist F(h) := (u(h), s(h)) ein Element von D. F : D_1 → D ist linear.
(6.5) *Die Gleichung für c²·v.* Sei v ∈ V_0. Dann v ∈ D_N ⊆ J und a·v ∈ J, also v ∈ D_1; ferner a·v ∈ D_N ⊆ J und a·(a·v) ∈ J, weil a·v ∈ D_N ⊆ a^{-1}J; also a·v ∈ D_1. Es gilt
 c·u(v) = c·π(a·v) − a·c·π(v) + c²·v,
 a·G(F(v)) = a·c·π(v) + a·b·c·v,
 G(F(a·v)) = c·π(a·v) + b·c·a·v,
also c²·v = c·u(v) + a·G(F(v)) − G(F(a·v)).
(6.6) *Ist h ∈ D_1 und c·h = 0, dann h = 0.* Es ist b_0·(a·h) + b_1·(−h) + b_2·0 = (a·b − b_1)·h = −c·h = 0 ∈ K′ mit a·h, −h, 0 ∈ J. Nach (T7) ist −h = 0.
(6.7) *Φ : V_0 → D × D, v ↦ (F(v), F(a·v)), ist linear und injektiv.* Ist Φ(v) = 0, dann ist u(v) = 0, G(F(v)) = 0 und G(F(a·v)) = 0, also c²·v = 0 nach (6.5). Punktweise heißt das c(t)²·v(t) = 0, in einem Körper also c(t)·v(t) = 0 für alle t, also c·v = 0, also v = 0 nach (6.6), weil v ∈ D_1.
(6.8) Aus (6.7) und (6.2): dim V_0 ≤ 2·dim D = 4·dim K′ − 2·|Y|.

### 4.5 Satz (K)

**Wortlaut (K).** Für jeden Körper K, alle m, r und jedes Verfahren der Länge r für ⟨3,2,m⟩ mit (SC) und (FE) gilt: Ist dim K″ = dim K′ + dim J³_0, so ist dim V_0 + 12m ≤ 4·dim K″.

**Beweis.**
(K.1) Nach (K1) (iii) ist K″ unter a_1 und a_2 abgeschlossen.
(K.2) Nach (K2) ist 2r − 2·dim K″ ≤ |Y|, also 4r ≤ 4·dim K″ + 2·|Y|.
(K.3) Nach (K3) ist dim V_0 + 2·|Y| ≤ 4·dim K′.
(K.4) Nach (T3) ist dim K′ = r − 3m. Aus (K.2) und (K.3): dim V_0 ≤ 4·dim K′ − 2·|Y| ≤ 4(r − 3m) − 4r + 4·dim K″ = 4·dim K″ − 12m.

### 4.6 Glied 7 (Kern und Endsatz)

**Wortlaut.**
(7a) Sei k ≥ 2. Über keinem Körper K gibt es ein Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ mit (SC), (SN2) und (FE).
(7b) Sei k ≥ 2 und K ein unendlicher Körper. Dann gibt es kein Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ über K.
(7c) Für jeden Körper K und jedes k ≥ 2 ist 24k + 16 ≤ R_K(⟨3,2,5k+3⟩).

**Beweis.**
(7.1) Sei ein Verfahren wie in (7a) gegeben, m = 5k + 3. Nach (T1) gilt (SN1). Glied 2 gibt einen der Fälle 1, 2a, 2b mit dim V_0 = dim Ŝ. Glied 3 gibt dim K″ = dim K′ + dim J³_0, also die Voraussetzung von (K). (K) gibt dim V_0 + 12m ≤ 4·dim K″, mit 12m = 60k + 36.
(7.2) Fall 1: dim K″ = 15k + 10, dim V_0 = 3k − 1. Dann 3k − 1 + 60k + 36 ≤ 60k + 40, also 3k ≤ 5, also k ≤ 1.
(7.3) Fall 2a: dim K″ = 15k + 9, dim V_0 = 3k − 3. Dann 3k − 3 + 60k + 36 ≤ 60k + 36, also 3k ≤ 3, also k ≤ 1.
(7.4) Fall 2b: dim K″ = 15k + 9, dim V_0 = 3k − 2. Dann 3k − 2 ≤ 0, also k = 0, im Widerspruch zu k ≥ 1.
(7.5) Jeder Fall widerspricht k ≥ 2. Das ist (7a).
(7.6) (7b): Gäbe es ein solches Verfahren über dem unendlichen Körper K, dann wäre nach Glied 1 (1b) keine Form α_t null, nach Glied 1 (1a) gäbe es eines derselben Länge mit (SC), (SN2) und (FE), im Widerspruch zu (7a).
(7.7) (7c): Nach (T14) genügt: Für jeden unendlichen Körper L ist jedes Verfahren der Länge r′ für ⟨3,2,5k+3⟩ über L mindestens 24k + 16 lang. Nach (T13) ist 120k + 74 ≤ 5r′, also r′ ≥ 24k + 15, weil 5·(24k + 14) = 120k + 70 < 120k + 74. Den Fall r′ = 24k + 15 schließt (7b) aus. Also r′ ≥ 24k + 16.
