Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Charakteristik 2 für ⟨3,2,9⟩, Fall A: Folgeauftrag zu (V1), (V2) und (D) aus `gemini-14-char2-m9-kopplung-fragmente.md`, Schritte 1 bis 4; von Justus übermittelt, unverändert eingefügt. Die erwähnten GF(64)- und GF(16)-Läufe liegen nicht als Skript vor. Lesung des Chats: `pruefung-char2-m9-v1-v2.md`.

# Charakteristik 2, ⟨3,2,9⟩, Fall A — Klärung von (V1), (V2) und (D) (Schritte 1–4)

## Rahmen und Begriffe

**Gegebener Rahmen (Fall A für `⟨3,2,9⟩`, `r = 44`):**
- `char K = 2`, `m = 9`, `r = 44`, `k = 17`, `n = 3`, `g = d = 0`, `U = K′ ∩ K^Ω = 0`, `|Y| = 34`, `|Ω| = 10`.
- `H = ⟨h₀, h₁₁, h₂₂⟩` mit der einzigen quadratischen Relation `h₀ + a₁²h₁₁ + a₂²h₂₂ = 0`; `K₁(H) = 0`, `H·P₁ = J` (`dim = 9`), `H·P₂ = K′ = S` (`dim = 17`).
- Auf `Ω`: `h₁₁ = λc₂²`, `h₂₂ = λc₁²`, `h₀ = λΔ²`, `Δ = a₁c₂ + a₂c₁`, `λ ≠ 0` überall; `Z = K^Ω`, also `K″ = K′ ⊕ K^Ω`.
- `v(h) := π(h) + b₀h ∈ V_Y = K′ ∩ K^Y`, ebenso `a₁²v(h), a₂²v(h) ∈ V_Y`; ferner:
  - `(a)` `a₁v(h) + c₁h ∈ K′`,
  - `(b)` `a₂v(h) + c₂h ∈ K′`,
  - `(e)` `a₁a₂v(h) + Δh ∈ K′`.

**Begriffe:**
- `W := K′|_Y`, `dim W = 17` (wegen `U = 0`). Auf `Y` gilt `c₁ = c₂ = 0`; `A₁, A₂` sind dort diagonal und faserkonstant, und `A_i W ⊆ W`. Also `W = ⊕_p W_p` über die `a`-Fasern `p` von `Y`, wobei `A` auf `W_p` als Skalar `p` wirkt.
- `M : W → K^Ω` mit `K′ = {x : x_Ω = M(x_Y)}`; für `f ∈ P₂` gilt `M(f(A)h_Y) = f(a^Ω)·h_Ω`.
- `T : W → W`, `T(f(A)h_Y) := f(A)·v(h)_Y` für `f ∈ P₂, h ∈ H`.
- `L := M ∘ T`, mit `L(f(A)h_Y) = (D_c f)(a^Ω)·h_Ω` und `D_c = c₁∂_X + c₂∂_Y`.
- `m_ω, l_ω`: Zeilen von `M` bzw. `L` zur Stelle `ω ∈ Ω`.
- `ℓ_ω := c₂(ω)X + c₁(ω)Y + Δ(ω)`, zugehörige Gerade `L_ω`; es gilt `ℓ_ω(a^ω) = 0`.

**Untersuchte Behauptungen:**
- **(V1)** `m_ω` ist auf den Fasern über `L_ω` getragen: `m_ω(W_p) = 0` für `p ∉ L_ω`.
- **(V2)** `T` ist blockdiagonal: `T(W_p) ⊆ W_p`.
- **(D)** Aus `(V1)` und `(V2)`: Auf jeder Geraden `L_ω` liegen mindestens drei verschiedene Punkte von `Y`.

---

## Schritt 1 – Rahmenprüfung

**Ergebnis:** Alle drei Punkte (`1a`, `1b`, `1c`) sind **Hergeleitet**.

### 1a. Wohldefiniertheit von `T` auf `W` — **Hergeleitet**

- **Bild liegt in `W` (Hergeleitet):** Für jedes `h ∈ H` gilt `v(h) ∈ V_Y = K′ ∩ K^Y ⊆ K′`, also `v(h)_Y ∈ K′|_Y = W`. Da `A₁W ⊆ W` und `A₂W ⊆ W` gelten, liegt `f(A)·v(h)_Y` für jedes `f ∈ P₂` in `W`.
- **Kern der Abbildung `H ⊗ P₂ → W` (Hergeleitet):** Wegen `U = K′ ∩ K^Ω = 0` ist die Einschränkung `res_Y : K′ → W`, `x ↦ x_Y`, ein Isomorphismus (`dim W = dim K′ = 17`). Da `H·P₂ = K′` gilt, ist die Auswertung `ev₂_Y : H ⊗ P₂ → W`, `Σ_j h_j ⊗ f_j ↦ Σ_j f_j(A)h_{j,Y}`, surjektiv mit demselben Kern wie `ev₂ : H ⊗ P₂ → K′`. Aus `dim(H ⊗ P₂) = 3·6 = 18` und `dim W = 17` folgt `dim(ker ev₂_Y) = 1`. Der Kern wird daher eindeutig aufgespannt von
  `R := h₀ ⊗ 1 + h₁₁ ⊗ X² + h₂₂ ⊗ Y²`
  (entsprechend `h₀ + a₁²h₁₁ + a₂²h₂₂ = 0`). Insbesondere treten durch das Einschränken auf `Y` keine zusätzlichen quadratischen Relationen auf.
- **Verträglichkeit auf `R` (Hergeleitet):** Definiere `T_tilde : H ⊗ P₂ → W` linear durch `T_tilde(h ⊗ f) := f(A)·v(h)_Y`. Auf dem Kernerzeuger `R` gilt mit `v(h) = π(h) + b₀h`:
  `v(h₀) + a₁²v(h₁₁) + a₂²v(h₂₂) = (π(h₀) + a₁²π(h₁₁) + a₂²π(h₂₂)) + b₀·(h₀ + a₁²h₁₁ + a₂²h₂₂)`.
  Der erste Summand verschwindet nach Voraussetzung `π(h₀) + a₁²π(h₁₁) + a₂²π(h₂₂) = 0`, der zweite wegen `h₀ + a₁²h₁₁ + a₂²h₂₂ = 0`. Einschränkung auf `Y` ergibt:
  `T_tilde(R) = v(h₀)_Y + A₁²v(h₁₁)_Y + A₂²v(h₂₂)_Y = 0`.
  Folglich faktorisiert `T_tilde` eindeutig über `(H ⊗ P₂)/⟨R⟩ ≅ W` zu einer wohldefinierten linearen Abbildung `T : W → W`.

### 1b. Formel für `L = M ∘ T` — **Hergeleitet**

Nach Definition von `M` gilt für jedes `x ∈ K′` exakt `M(x_Y) = x_Ω`. Wegen `c₁|_Y = c₂|_Y = 0` verschwindet auch `Δ = a₁c₂ + a₂c₁` auf `Y`; wegen `v(h) ∈ V_Y = K′ ∩ K^Y` gilt `v(h)_Ω = 0`. Auswertung von `L(f(A)h_Y) = M(f(A)·v(h)_Y)` auf den sechs Monomen von `P₂` in `char K = 2` (mit `D_c = c₁∂_X + c₂∂_Y`):

- **`f = 1`:** `x = v(h) ∈ V_Y ⊆ K′` hat `x_Y = v(h)_Y` und `x_Ω = 0` ⇒ `L(h_Y) = 0 = (D_c 1)(a^Ω)·h_Ω`.
- **`f = X`:** Nach `(a)` liegt `x = a₁v(h) + c₁h` in `K′` mit `x_Y = A₁v(h)_Y` und `x_Ω = c₁^Ω·h_Ω` ⇒ `L(A₁h_Y) = c₁^Ω·h_Ω = (D_c X)(a^Ω)·h_Ω`.
- **`f = Y`:** Nach `(b)` liegt `x = a₂v(h) + c₂h` in `K′` mit `x_Y = A₂v(h)_Y` und `x_Ω = c₂^Ω·h_Ω` ⇒ `L(A₂h_Y) = c₂^Ω·h_Ω = (D_c Y)(a^Ω)·h_Ω`.
- **`f = X²`:** `x = a₁²v(h) ∈ V_Y ⊆ K′` hat `x_Y = A₁²v(h)_Y` und `x_Ω = 0` ⇒ `L(A₁²h_Y) = 0 = (2c₁X)(a^Ω)·h_Ω = (D_c X²)(a^Ω)·h_Ω` (`char K = 2`).
- **`f = XY`:** Nach `(e)` liegt `x = a₁a₂v(h) + Δh` in `K′` mit `x_Y = A₁A₂v(h)_Y` und `x_Ω = Δ^Ω·h_Ω = (a₁^Ω c₂^Ω + a₂^Ω c₁^Ω)·h_Ω` ⇒ `L(A₁A₂h_Y) = (c₂X + c₁Y)(a^Ω)·h_Ω = (D_c(XY))(a^Ω)·h_Ω`.
- **`f = Y²`:** `x = a₂²v(h) ∈ V_Y ⊆ K′` hat `x_Y = A₂²v(h)_Y` und `x_Ω = 0` ⇒ `L(A₂²h_Y) = 0 = (2c₂Y)(a^Ω)·h_Ω = (D_c Y²)(a^Ω)·h_Ω` (`char K = 2`).

Durch Linearität in `f ∈ P₂` und `h ∈ H` folgt für alle `f ∈ P₂` und `h ∈ H`:
`L(f(A)h_Y) = (D_c f)(a^Ω)·h_Ω`.

### 1c. Verschwinden von `m_ω` und `l_ω` auf `ℓ_ω(A)·(H_Y·P₁)` — **Hergeleitet**

Sei `ω ∈ Ω` fest und `ℓ_ω(X, Y) := c₂(ω)X + c₁(ω)Y + Δ(ω) ∈ P₁`. In `char K = 2` gelten:
- `ℓ_ω(a^ω) = c₂(ω)a₁(ω) + c₁(ω)a₂(ω) + Δ(ω) = 2Δ(ω) = 0`,
- mit der Derivation `D_{c,ω} = c₁(ω)∂_X + c₂(ω)∂_Y` auf `K(z)[X, Y]`:
  `D_{c,ω}ℓ_ω = c₁(ω)c₂(ω) + c₂(ω)c₁(ω) = 2c₁(ω)c₂(ω) = 0`.

Für beliebige `g ∈ P₁` und `h ∈ H` liegt das Produkt `f := ℓ_ω·g` in `P₂`, sodass die Formeln für `M` und `L` auf `f(A)h_Y = ℓ_ω(A)(g(A)h_Y)` anwendbar sind:
- **`m_ω` (Hergeleitet):** `m_ω(ℓ_ω(A)g(A)h_Y) = M((ℓ_ω·g)(A)h_Y)_ω = ℓ_ω(a^ω)·g(a^ω)·h_ω = 0`.
- **`l_ω` (Hergeleitet):** Nach `1b` und der Produktregel für `D_{c,ω}`:
  `l_ω(ℓ_ω(A)g(A)h_Y) = (D_{c,ω}(ℓ_ω·g))(a^ω)·h_ω = ((D_{c,ω}ℓ_ω)·g(a^ω) + ℓ_ω(a^ω)·(D_{c,ω}g)(a^ω))·h_ω = 0`.

Durch Linearität verschwinden `m_ω` und `l_ω` auf dem gesamten Unterraum `ℓ_ω(A)·(H_Y·P₁)`.

---

## Schritt 2 – Prüfung von `(V1)`

**Ergebnis:** `(V1)` folgt aus den Brent-Gleichungen nicht bedingungslos, sondern unter einer exakt benennbaren Dimensionsbedingung (**Hergeleitet**):
- **Hergeleitet aus dem Rahmen:** Gilt `dim J₀ = 1` (mit `J₀ := {u ∈ H_Y·P₁ : M(u) = 0}`, also `dim(J|_Ω) = 8`), so gilt **(V1) zwingend**.
- **Hergeleitet mit vierter Brent-Gleichung `b_i π(j) ∈ K′`:** Mit `H_{K′} := {x ∈ K′ : a₁x ∈ K′, a₂x ∈ K′} ⊇ J` gilt stets `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≤ 17`. Sobald **`dim H_{K′} + dim(J|_Ω + π(J)|_Ω) = 17`** gilt (insbesondere immer bei `dim(J|_Ω + π(J)|_Ω) = 8`), folgt **(V1) zwingend**.
- **Offen:** Ein Scheitern von `(V1)` ist nur möglich, wenn `dim(J|_Ω + π(J)|_Ω) ≤ 7` und `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≤ 16` gelten.

### 2.1 Exakte Umformulierung von `(V1)` über `K′_good` und `ρ` — **Hergeleitet**

Definiere
`K′_good := { x ∈ K′ : m_ω(ℓ_ω(A)·x_Y) = 0 für alle ω ∈ Ω }`.
Weil `ℓ_ω(A)·W = ⊕_{p ∉ L_ω} W_p` gilt und `x ↦ x_Y` ein Isomorphismus `K′ → W` ist (`U = 0`), ist `(V1)` exakt gleichbedeutend mit `K′_good = K′`, also `dim K′_good = 17`.

Für jedes `x ∈ K′` zerlege `a₁x, a₂x ∈ K″ = K′ ⊕ K^Ω` eindeutig als
`a₁x = x₁ + z₁(x)`, `a₂x = x₂ + z₂(x)` mit `x₁, x₂ ∈ K′` und `z₁(x), z₂(x) ∈ K^Ω`.
Dann hat `ℓ_ω·x = (c₂(ω)a₁ + c₁(ω)a₂ + Δ(ω))·x` die `K^Ω`-Komponente `z(ℓ_ω·x) = c₂(ω)z₁(x) + c₁(ω)z₂(x)`. Wegen `(ℓ_ω·x)_ω = 0` gilt `m_ω(ℓ_ω(A)·x_Y) = z(ℓ_ω·x)_ω = c₂(ω)z₁(x)_ω + c₁(ω)z₂(x)_ω`. Da `(c₁(ω), c₂(ω)) ≠ (0, 0)` für alle `ω ∈ Ω`, verschwindet dies (in `char K = 2`) genau dann für alle `ω ∈ Ω`, wenn ein eindeutiges `ρ(x) ∈ K^Ω` existiert mit `z₁(x) = c₁·ρ(x)` und `z₂(x) = c₂·ρ(x)`:
`x ∈ K′_good ⇔ ∃ ρ(x) ∈ K^Ω mit a₁x + c₁·ρ(x) ∈ K′ und a₂x + c₂·ρ(x) ∈ K′`.

Dies liefert eine lineare Abbildung `ρ : K′_good → K^Ω` mit Kern
`H_{K′} := ker(ρ) = { x ∈ K′ : a₁x ∈ K′, a₂x ∈ K′ }`.
Wegen `J·P₁ = S = K′` liegt `J ⊆ H_{K′}`, also `dim H_{K′} ≥ dim J = 9`.

### 2.2 Folgerungen aus dem Rahmen (`H_Y·P₁ + V_H·P₁` und `J₀`) — **Hergeleitet**

- **Basis `Sym³(c₁, c₂, Δ)` von `K^Ω` (Hergeleitet):** In `J³₀` (`dim = 3m − dim S = 10`) liegen für jedes `h ∈ {h₀, h₁₁, h₂₂}` die drei Koszul-Tripel `(a₁h, h, 0)`, `(a₂h, 0, h)`, `(0, a₂h, a₁h)` sowie das quadratische Tripel `(h₀, a₁h₁₁, a₂h₂₂)`. Unter `Θ(j₀, j₁, j₂) = c₁j₁ + c₂j₂` liefern diese zehn Tripel exakt `λ · Sym³(c₁, c₂, Δ)`. Da `Θ` injektiv ist und `Z = Θ(J³₀) = K^Ω` Dimension `10` hat, bilden diese zehn Vektoren eine Basis von `K^Ω` (`rk Sym³ = 10`).
- **Zweiter 9-dimensionaler Unterraum `V_H·P₁ ⊆ (K′_good)_Y` (Hergeleitet):** Setze `V_H := ⟨v(h₀)_Y, v(h₁₁)_Y, v(h₂₂)_Y⟩ ⊆ V_Y`, sodass `V_H·P₁ = T(H_Y·P₁)`.
  1. *Zugehörigkeit zu `(K′_good)_Y`:* Für `g ∈ P₁, h ∈ H` liegt `f := ℓ_ω·g` in `P₂`, und nach `1b`/`1c` gilt `m_ω(ℓ_ω(A)·g(A)v(h)_Y) = (D_{c,ω}(ℓ_ω·g))(a^ω)·h_ω = 0`. Also `V_H·P₁ ⊆ (K′_good)_Y` (in `K′`: `v(J) ⊆ K′_good` mit `ρ(v(j)) = j_Ω`).
  2. *Dimension 9:* Aus `T(u) = 0` für `u = Σ_h (α_h + β_h A₁ + γ_h A₂)h_Y ∈ H_Y·P₁` folgt `0 = M(T(u)) = Σ_h (β_h c₁^Ω + γ_h c₂^Ω)h_Ω`, also `β_h = γ_h = 0` wegen `rk Sym³ = 10`; aus `v(Σ α_h h)_Y = 0` folgt `0 = M(A₁v(Σ α_h h)_Y) = c₁^Ω Σ α_h h_Ω`, also `α_h = 0`. Damit ist `T|_{H_Y·P₁}` injektiv und `dim(V_H·P₁) = 9`.
- **Schnittabschätzung über `J₀` (Hergeleitet):** Definiere `J₀ := { u ∈ H_Y·P₁ : M(u) = 0 } = (J ∩ V_Y)_Y`, also `dim J₀ = 9 − dim(J|_Ω)`. Ist `w ∈ (H_Y·P₁) ∩ (V_H·P₁)` mit `w = T(u)` (`u ∈ H_Y·P₁`), so gilt einerseits `M(A_i w) = a_i^Ω M(w)` (wegen `w ∈ H_Y·P₁`) und andererseits `M(A_i w) = L(A_i u) = c_i^Ω M(u) + a_i^Ω M(w)` (nach `1b` und Produktregel). Vergleich liefert `c₁^Ω M(u) = c₂^Ω M(u) = 0`, also `M(u) = 0` und `u ∈ J₀`. Folglich gilt `dim((H_Y·P₁) ∩ (V_H·P₁)) ≤ dim J₀`, und daher
  `17 ≥ dim K′_good ≥ dim(H_Y·P₁ + V_H·P₁) = 18 − dim((H_Y·P₁) ∩ (V_H·P₁)) ≥ 18 − dim J₀`.
  Daraus folgen zwingend **`dim J₀ ≥ 1`** (`dim(J|_Ω) ≤ 8`) und: bei **`dim J₀ = 1`** gilt `K′_good = K′`, also **(V1)**.

### 2.3 Verschärfung durch die vierte Brent-Gleichung `b_i π(j) ∈ K′` — **Hergeleitet**

Für jedes `j ∈ J` liegt `w₀(j) := b₀π(j)` in `K′`. Mit `b_i = a_i b₀ + c_i` gilt in `char K = 2`:
`a₁ w₀(j) + c₁ π(j) = b₁ π(j) ∈ K′` und `a₂ w₀(j) + c₂ π(j) = b₂ π(j) ∈ K′`.
Nach 2.1 liegt daher **`b₀π(J) ⊆ K′_good`** mit **`ρ(b₀π(j)) = π(j)_Ω`**. Die Dimensionsformel für `ρ : K′_good → K^Ω` ergibt:
`17 ≥ dim K′_good = dim H_{K′} + dim(im ρ) ≥ dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≥ 9 + dim(J|_Ω + π(J)|_Ω)`.
Insbesondere gilt stets **`dim(J|_Ω + π(J)|_Ω) ≤ 8`**, und bei `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) = 17` folgt **(V1)**.

### 2.4 Genaue fehlende Bedingung und Zahlenprüfung über `GF(64)`

- **Genaue fehlende Bedingung (Hergeleitet):** `(V1)` kann nur scheitern, wenn `dim(J|_Ω + π(J)|_Ω) ≤ 7`, `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≤ 16` und kein weiteres Element in `K′ \ (H_{K′} + v(J) + b₀π(J))` in `K′_good` liegt.
- **Zahlenprüfung über `GF(64)` (`GF(2)[t]/(t⁶ + t + 1)`, Standardbibliothek, Ansatz `a = (1, x, y)`, `b = (x, y, 1)`):**
  ```text
  trial=6, #hits=11
  rk(Sym^3) = 10, dim(J|_Omega) = 7, dim(J|_Omega + pi(J)|_Omega) = 7, dim(K'|_Omega) = 10
  10 Punkte (a1, a2) in GF(64): [(1, 23), (5, 60), (7, 25), (8, 6), (9, 7), (14, 6), (34, 45), (38, 63), (42, 45), (50, 37)]
  ```
  - *Was dieses Zahlenbeispiel zeigt:* Die lokalen `Ω`-Bedingungen (`rk Sym³ = 10`, `dim(K′|_Ω) = 10`, konsistente Formeln für `J|_Ω` und `π(J)|_Ω`, sogar im bewegten Rahmen) schließen `dim(J|_Ω + π(J)|_Ω) ≤ 7` nicht aus (**Hergeleitet**).
  - *Was es NICHT zeigt:* Es konstruiert kein zugehöriges `Y` (`dim W = 17`) und widerlegt `(V1)` nicht global in Fall A.

---

## Schritt 3 – Prüfung von `(V2)`

**Ergebnis:** **`(V2)` ist Hergeleitet** (`T(W_p) ⊆ W_p` für jede `a`-Faser `p` von `Y`). In `3a` wird die Faserkonstanz von `b₀` auf `Y` widerlegt, `b₀h` fällt aber dennoch heraus; in `3b` folgt `(V2)` aus `D = 0` und `b₀π(h) ∈ K′`.

### Vorprüfung der Äquivalenzen — **Hergeleitet**

- `T` vertauscht auf `H_Y·P₁` mit `A_i` (direkt aus `X_i·P₁ ⊆ P₂`).
- `(V2) ⇔ [T, A₁] = [T, A₂] = 0` auf ganz `W`, da `W = ⊕_p W_p` die gemeinsame Eigenraumzerlegung von `(A₁, A₂)` ist.
- Da `ev₃_Y : H ⊗ P₃ → W` surjektiv ist (`dim(H ⊗ P₃) = 30`, `dim W = 17`), hat `K_{3,Y}(H) := ker(ev₃_Y)` Dimension `13`. `[T, A_i] = 0` auf `W` ist exakt äquivalent dazu, dass für jede Relation `Σ_j g_j(A)h_{j,Y} = 0` in `K_{3,Y}(H)` gilt `Σ_j g_j(A)v(h_j)_Y = 0`.

### 3a. Faserkonstanz von `b₀` auf `Y` und Herausfallen von `b₀h` — **Hergeleitet**

- **Widerlegung der Faserkonstanz von `b₀` auf `Y` (Hergeleitet):** Aus `k = 17`, `|Y| = 34` und `D1: p + |Y| = 2k` folgt `p = dim D = 0`, also `D = {(u, w) ∈ K′ × K′ : (b₀u − w)|_Y = 0} = 0`. Wäre `b₀` auf einer Faser `Y_p` mit `W_p ≠ 0` konstant (`b₀|_{Y_p} = β`), so lieferte jeder Lift `u ∈ K′` eines `0 ≠ x ∈ W_p` das Paar `(u, βu) ∈ D \ {0}`, Widerspruch.
  Vielmehr erzwingt `D = 0` sowohl `W ∩ b_{0,Y}W = 0` als auch Injektivität von `w ↦ b_{0,Y}w` auf `W`, also `K(z)^Y = W ⊕ b_{0,Y}W` und faserweise
  `K(z)^{Y_p} = W_p ⊕ b₀|_{Y_p}·W_p`, `|Y_p| = 2·dim W_p ∈ {2, 4}`.
- **Herausfallen von `b₀h` (Hergeleitet):** Koordinatenweise Multiplikationen auf `K(z)^Y` kommutieren stets. Für jede Relation `Σ_j g_j(A)h_{j,Y} = 0` in `W` gilt in `char K = 2`:
  `Σ_j g_j(A)v(h_j)_Y = Σ_j g_j(A)π(h_j)_Y + b_{0,Y}·(Σ_j g_j(A)h_{j,Y}) = Σ_j g_j(A)π(h_j)_Y`.
  Der Anteil `b₀h` fällt also bedingungslos heraus.

### 3b. Herleitung von `(V2)` aus `D = 0` und `b₀π(h) ∈ K′` — **Hergeleitet**

- **Vierte Brent-Gleichung im bewegten Rahmen (Hergeleitet):** `b_i(z)π_z(j_l(z)) = b_i^{(0)}π(j_l^{(0)}) ∈ K′` gilt für alle `i ∈ {0, 1, 2}` und `j ∈ J`, insbesondere `b₀π(h) ∈ K′` für alle `h ∈ H`.
- **Beweis der kubischen Kernbedingung (Hergeleitet):** Sei `(g₀, g₁₁, g₂₂) ∈ P₃³` mit `Σ_j g_j(A)h_{j,Y} = 0`. Setze
  `x := Σ_j g_j(A)v(h_j)_Y ∈ W`, `y := Σ_j g_j(A)(b₀π(h_j))_Y ∈ W` (da `v(h_j)_Y, (b₀π(h_j))_Y ∈ W` und `A_i W ⊆ W`).
  Nach `3a` gilt `x = Σ_j g_j(A)π(h_j)_Y`, also `b_{0,Y}·x = Σ_j g_j(A)(b_{0,Y}π(h_j)_Y) = y`. Für die Lifts `u, w ∈ K′` mit `u_Y = x, w_Y = y` folgt `(u, w) ∈ D = 0`, also `x = 0`. Damit gilt `Σ_j g_j(A)v(h_j)_Y = 0` für alle Relationen in `K_{3,Y}(H)`, und **`(V2): T(W_p) ⊆ W_p`** ist **Hergeleitet**.
- **Strukturformel `T = S₁` (Hergeleitet):** In `K(z)^Y = W ⊕ b_{0,Y}W` zerlegt sich `b_{0,Y}²·w = S₀(w) + b_{0,Y}·S₁(w)` mit blockdiagonalen Operatoren `S₀, S₁ : W → W`. Wegen `b_{0,Y}²h_Y = (b₀π(h))_Y + b_{0,Y}v(h)_Y` gilt `S₀(h_Y) = (b₀π(h))_Y`, `S₁(h_Y) = v(h)_Y` und damit `T = S₁` auf ganz `W`. Auf jeder 1-dim Faser (`|Y_p| = 2`, `b₀`-Werte `β₁ ≠ β₂`) gilt `T|_{W_p} = (β₁ + β₂)·id_{W_p} ≠ 0`.

### Zahlenprüfung in Python (Standardbibliothek, `GF(64)`)

Modell mit 8 Fasern der Dimension 2 und 1 Faser der Dimension 1 (`|Y| = 34`, `dim W = 17`):
```text
dim(W + b0*W) = 34 (erwartet 34 => D = 0)
dim(H (x) P3 -> W) Rang = 17 , dim(ker3) = 13
Fehler auf ker3: sum g_j(A) v(h_j)_Y = 0 , sum g_j(A) pi(h_j)_Y = 0
1-dim Faser: S1(e) == (beta1+beta2)*e: True , beta1+beta2 = 12
```
- *Was das Zahlenbeispiel zeigt:* Rechenfehlerfreie Konsistenz der algebraischen Identitäten aus `3a` und `3b`.
- *Was es NICHT zeigt:* Keinen Beweis (dieser steht unabhängig oben) und keine Konstruktion eines zugehörigen `Ω`.

---

## Schritt 4 – Konsequenzen, endliche Suchfrage und Gleichungssystem

### 4A. Zweig „(V1) und (V2) gelten“

#### 1. Saubere Herleitung von `(D)` — **Hergeleitet**

**Aussage (D):** Für jede Stelle `ω ∈ Ω` liegen auf `L_ω : c₂(ω)X + c₁(ω)Y + Δ(ω) = 0` mindestens drei paarweise verschiedene Punkte aus `P_Y := {p ∈ K(z)² : W_p ≠ 0}` — unabhängig davon, ob `a^ω ∈ Y` liegt.

**Herleitung (Hergeleitet):** Für festes `ω ∈ Ω` setze:
- bei `c₁(ω) ≠ 0`: `t(X, Y) := X`, `c* := c₁(ω) ≠ 0`, `h* := h₂₂`;
- bei `c₁(ω) = 0` (`⇒ c₂(ω) ≠ 0`): `t(X, Y) := Y`, `c* := c₂(ω) ≠ 0`, `h* := h₁₁`.

Dann trennt `t` Punkte auf `L_ω`, es gilt `D_{c,ω}(t) = c* ≠ 0` und `h*_ω = λ(ω)(c*)² ≠ 0`. Aus `(V1)` und `(V2)` folgt, dass `m_ω` und `l_ω` auf `⊕_{p ∉ L_ω} W_p` verschwinden. Sei `S_ω := P_Y ∩ L_ω`, `k_ω := |S_ω|`.
- **`k_ω = 0`:** `W = ⊕_{p ∉ L_ω} W_p ⇒ m_ω = 0`, Widerspruch zu `m_ω(h*_Y) = λ(ω)(c*)² ≠ 0`.
- **`k_ω = 1` (`S_ω = {p₁}`):** Für `f := t + t(p₁) ∈ P₁` liegt `f(A)h*_Y` in `⊕_{p ∉ L_ω} W_p`, aber `l_ω(f(A)h*_Y) = c*·h*_ω = λ(ω)(c*)³ ≠ 0` (gilt auch für `a^ω = p₁ ∈ Y`). Widerspruch.
- **`k_ω = 2` (`S_ω = {p₁, p₂}`, `τ₁ = t(p₁) ≠ t(p₂) = τ₂`):** Für `f := (t + τ₁)(t + τ₂) = t² + (τ₁ + τ₂)t + τ₁τ₂ ∈ P₂` liegt `f(A)h*_Y` in `⊕_{p ∉ L_ω} W_p`, aber in `char K = 2` gilt `D_{c,ω}(t²) = 0` und somit `l_ω(f(A)h*_Y) = (τ₁ + τ₂)c*·h*_ω = (τ₁ + τ₂)λ(ω)(c*)³ ≠ 0` (unabhängig von `a^ω`, also auch für `a^ω ∈ {p₁, p₂}`). Widerspruch.

**Verschärfung für 1-dim Fasern (Hergeleitet):** Für jedes `ω ∈ Ω` und jedes `h ∈ H` mit `h_ω ≠ 0` gilt `|{p ∈ P_Y ∩ L_ω : h|_{W_p} ≠ 0}| ≥ 3`. Insbesondere zählt eine 1-dim Faser `p ∈ L_ω` mit Richtung `(α_p, β_p)` und `β_p c₂(ω)² + α_p c₁(ω)² ≠ 0` nicht zu den drei benötigten Punkten (d. h. `|P_Y ∩ L_ω| ≥ 4`).

#### 2. Ergänzende Bedingung an die Blockoperatoren `T_p` — **Hergeleitet**

- **`T_p ≠ 0` auf jeder Faser `p ∈ P_Y` (Hergeleitet):** Wäre `T_p = 0`, so folgte `b₀|_{Y_p}²·W_p ⊆ W_p`. Da `x ↦ x²` in `char K = 2` injektiv ist, haben `b₀|_{Y_p}²` und `b₀|_{Y_p}` identische Eigenräume, woraus `b₀|_{Y_p}·W_p ⊆ W_p` folgte — Widerspruch zu `W_p ∩ b₀|_{Y_p}W_p = 0`.
- **Rang 1 auf 2-dim Fasern möglich (Zahlenprüfung `GF(16)`, Standardbibliothek):**
  ```text
  Rang(W_p + b0*W_p) fuer W_p = <w1, b0^2 w1>: 4
  T_p Spalte 1 (auf w1): [0, 0] Spalte 2 (auf w2): [9, 4]
  det(T_p) = 0 T_p != 0: True
  ```
  *Was das Zahlenbeispiel zeigt:* `det(T_p) = 0` ist auf 2-dim Fasern verträglich; in der Suche darf nur `T_p ≠ 0` verlangt werden (**Hergeleitet**). *Was es NICHT zeigt:* Keine globale Lösbarkeit.

#### 3. Exakte Formulierung der endlichen Suchfrage über `K = GF(2^k)` — **Hergeleitet**

**Unbekannte (Stufe 1):**
1. `P_Y = {p₁, ..., p_N} ⊆ K²` paarweise verschieden mit `d_i ∈ {1, 2}`, `Σ d_i = 17` (`9 ≤ N ≤ 17`).
2. Für jede 1-dim Faser `i` eine Richtung `(α_i, β_i) ∈ P¹(K)`. Damit sind `h₀_Y, h₁₁_Y, h₂₂_Y ∈ W ≅ K¹⁷` festgelegt (`(1, 0), (0, 1), (x_i², y_i²)` auf 2-dim Fasern; `α_i, β_i, x_i²α_i + y_i²β_i` auf 1-dim Fasern).
3. Zehn Tupel `(a₁(ω), a₂(ω), c₁(ω), c₂(ω), λ(ω)) ∈ K⁵` (`ω = 1, ..., 10`) mit `(c₁(ω), c₂(ω)) ≠ (0, 0)`, `λ(ω) ≠ 0`, `Δ(ω) := a₁(ω)c₂(ω) + a₂(ω)c₁(ω)`, `L_ω : c₂(ω)X + c₁(ω)Y + Δ(ω) = 0`, `h₁₁(ω) = λ(ω)c₂(ω)²`, `h₂₂(ω) = λ(ω)c₁(ω)²`, `h₀(ω) = λ(ω)Δ(ω)²`.

**Bedingungen (Stufe 1):**
- **(S1)** Die `17 × 18`-Matrix `E_Y` von `ev₂_Y : H ⊗ P₂ → W` hat Rang `17`.
- **(S2)** `K35` (Grad 2): `dim(h_Y·P₂) = 6` für alle `0 ≠ h ∈ H`.
- **(S3)** `rk(Sym³(c₂, c₁, Δ)) = 10` auf `Ω`.
- **(S4)** Inzidenz `(D)`: `|P_Y ∩ L_ω| ≥ 3` für alle `ω`, und `|{p ∈ P_Y ∩ L_ω : h|_{W_p} ≠ 0}| ≥ 3` für alle `h ∈ H` mit `h_ω ≠ 0`.
- **(S5)** Eindeutige Lösung `M, L ∈ K^{10 × 17}` aus `M·E_Y = E_M` und `L·E_Y = E_L` (mit Kontrollen `rk L = 9`, `rk M ∈ {9, 10}`, `dim(J|_Ω) ≤ 8`).
- **(S6)** Trägerbedingung `(V1)`: `m_ω|_{W_{p_i}} = 0` für alle `ω` und `p_i ∉ L_ω`.
- **(S7)** Blockdiagonalität `(V2)`: Für jede Faser `i` existiert `T_i ∈ K^{d_i × d_i} \ {0}` mit `L|_{W_{p_i}} = M|_{W_{p_i}}·T_i`.
- **(S8)** Konsistenz: `dim T(H_Y·P₁) = 9` für `T = diag(T₁, ..., T_N)`.

**Bedingungen (Stufe 2 — Hebung von `b₀`):**
- **(S9)** Auf jeder Faser `i` existieren `b₀|_{Y_{p_i}} ∈ K^{2d_i}` und `W_{p_i} ↪ K^{2d_i}` mit `K^{2d_i} = W_{p_i} ⊕ b₀|_{Y_{p_i}}W_{p_i}` und `b₀|_{Y_{p_i}}² w = S_{0,i}(w) + b₀|_{Y_{p_i}} T_i(w)`.
- **(S10)** Es existiert `b₀^Ω ∈ K¹⁰` mit `b_i π(j) ∈ K′` für alle `i ∈ {0, 1, 2}, j ∈ J` (insbesondere `M(S₀(h_Y)) = (b₀^Ω)² h_Ω` und `dim(J|_Ω + π(J)|_Ω) ≤ 8`).

*(Skizze zur Suchreihenfolge: Zuerst Inzidenzgeometrie `(P_Y, {L_ω})` aus `(S3)+(S4)` suchen, dann `a^ω ∈ L_ω` und `λ(ω)` parametrisieren und `(S6)+(S7)` linear testen.)*

---

### 4B. Zweig „(V1) scheitert“ — Bedingungslos geltende Gleichungen zwischen `W, M, T, L` — **Hergeleitet**

1. **Zerlegung von `W`:** `W = ⊕_{p ∈ P_Y} W_p`, `d_p ∈ {1, 2}`, `Σ d_p = 17`, `A_i|_{W_p} = p_i·id`; `ev₂_Y : H ⊗ P₂ → W` surjektiv mit 1-dim Kern `⟨h₀ ⊗ 1 + h₁₁ ⊗ X² + h₂₂ ⊗ Y²⟩`; `K₁(H) = 0`, `dim(H_Y·P₁) = 9`, `dim(h_Y·P₂) = 6` für `0 ≠ h ∈ H`.
2. **`Ω`-Daten und Ränge:** `h₁₁|_Ω = λc₂²`, `h₂₂|_Ω = λc₁²`, `h₀|_Ω = λΔ²` (`λ ≠ 0`), `rk Sym³(c₂, c₁, Δ) = 10`, `rk L = 9`, `rk M ∈ {9, 10}`, `dim(ker M) ∈ {7, 8}`, `dim(J|_Ω) ≤ 8` (`dim J₀ ≥ 1`), `dim(J|_Ω + π(J)|_Ω) ≤ 8`.
3. **Explizite Gleichungen:** `M(f(A)h_Y) = f(a^Ω)h_Ω`, `T(f(A)h_Y) = f(A)v(h)_Y`, `L = M ∘ T` mit `L(f(A)h_Y) = (D_c f)(a^Ω)h_Ω`, `M(T(h_Y)) = M(A₁²T(h_Y)) = M(A₂²T(h_Y)) = 0`, `T|_{H_Y·P₁}` injektiv.
4. **Blockdiagonalität `(V2)` und Faser-Kopplung:** `[T, A₁] = [T, A₂] = 0` auf `W` (`T(W_p) ⊆ W_p`); Annihilation des 13-dim kubischen Kerns `K_{3,Y}(H)` durch `v(h)_Y` und `π(h)_Y`; faserweise **`L|_{W_p} = M|_{W_p} ∘ T_p`** mit **`T_p ≠ 0`** (`im(L|_{W_p}) ⊆ im(M|_{W_p})`); Hebung `K^{2d_p} = W_p ⊕ b₀|_{Y_p}W_p` mit `b₀|_{Y_p}² w = S_{0,p}(w) + b₀|_{Y_p} T_p(w)`.
5. **Partielle `(V1)`-Gleichungen und vierte Brent-Gleichung:** `m_ω(ℓ_ω(A)·u) = l_ω(ℓ_ω(A)·u) = 0` auf `H_Y·P₁`; `m_ω(ℓ_ω(A)·u) = 0` auf `T(H_Y·P₁)` und `(b₀π(J))_Y`; `dim K′_good ≥ dim H_{K′} + dim(J|_Ω + π(J)|_Ω)` (und für das Scheitern von `(V1)`: `dim(J|_Ω + π(J)|_Ω) ≤ 7`, `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≤ 16`); Existenz von `b₀^Ω` mit `M(S₀(h_Y)) = (b₀^Ω)² h_Ω` und `b_i π(j) ∈ K′`.

---

## Zusammenfassung (Hergeleitet / Skizze / Offen)

**Hergeleitet** wurden im gesamten Folgeauftrag die Wohldefiniertheit von `T`, die Formel `L(f(A)h_Y) = (D_c f)(a^Ω)h_Ω` sowie das Verschwinden von `m_ω` und `l_ω` auf `ℓ_ω(A)(H_Y·P₁)` (Schritt 1); die Charakterisierung von `(V1)` über `K′_good` und `ρ : K′_good → K^Ω`, die Schranken `dim J₀ ≥ 1` und `dim(J|_Ω + π(J)|_Ω) ≤ 8`, die bedingte Gültigkeit von `(V1)` bei `dim H_{K′} + dim(J|_Ω + π(J)|_Ω) = 17` sowie die `GF(64)`-Realisierbarkeit von `dim(J|_Ω + π(J)|_Ω) = 7` auf `Ω` allein (Schritt 2); die Widerlegung der Faserkonstanz von `b₀` auf `Y`, das bedingungslose Herausfallen von `b₀h`, die vollständige Gültigkeit von `(V2)` (`T(W_p) ⊆ W_p` mit `T_p ≠ 0`, `det(T_p) = 0` auf 2-dim Fasern über `GF(16)` als möglich verifiziert) aus `D = 0` und `b₀π(h) ∈ K′` (Schritt 3); sowie die vollständige Herleitung von `(D)` aus `(V1)+(V2)` für `0, 1, 2` Punkte und `a^ω ∈ Y` einschließlich der 1-dim-Faser-Verschärfung, die exakte Formulierung der endlichen Suchfrage `(S1)–(S10)` und die Liste aller ohne `(V1)` verbleibenden Gleichungen zwischen `W, M, T, L` (Schritt 4). Als **Skizze** stehen lediglich die Suchreihenfolge über die Inzidenzgeometrie `(P_Y, {L_ω})` im Zweig 4A sowie der Hinweis auf die direkte Nutzbarkeit von `(S7)` als Filter im Zweig 4B. **Offen** bleiben erstens, ob `(V1)` auch im Restfall `dim(J|_Ω + π(J)|_Ω) ≤ 7` und `dim K′_good ≤ 16` durch die globale `Y↔Ω`-Kopplung erzwungen wird oder dort tatsächlich scheitern kann, und zweitens, ob das endliche Gleichungssystem `(S1)–(S10)` (bzw. das allgemeinere System aus 4B) über einem Körper der Charakteristik 2 eine Lösung besitzt oder ausgeschlossen wird — damit bleibt auch der endgültige Ausschluss von Fall A für `⟨3,2,9⟩` in Charakteristik 2 weiterhin offen.