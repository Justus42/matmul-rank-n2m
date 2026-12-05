Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r₀ = 7`: die fehlende Aussage (F2)

## 0. Ergebnis vorab, Rahmen, Lesestand, Marken — hergeleitet (Prosa), Rahmen übernommen (Auftrag)

**Nach ernsthaftem Versuch gelingt weder ein Ausschluss von (F2) noch ein Gegenbeispiel. Es fehlt genau eine Aussage, nämlich (F2) selbst in der Form (F2′) aus §6: Es gibt kein `v ∈ U₀ \ K w*`, für das die Daten `E(v)` und `g′ = g′(T²v)` die Paritätsbedingung (Par) erfüllen und zugleich `Tv = Σ_i f_i(A) h_i` gilt.** Dabei sind die `f_i` die Linearformen, die aus `E(v)` und `g′` rekonstruiert werden (§2.4). Nach dem Einzelvektor-Hilfssatz (§3.4) kann (F2′) nicht aus den Daten des einen Vektors `v` allein folgen. Ein Weg muss mindestens eine der folgenden Zutaten benutzen:

- den zweiten Vektor von `U₀` mit denselben Faseroperatoren von `T`;
- die tatsächliche Größe `|S| ≥ 11` der Menge `S`, also das überbestimmte System auf `S`;
- die `Ω`-Seite.

Gegenstand ist (F2) aus `claudecode-char2-r0-sieben-zweige.md` §2.6 und §4.1, im Zweig D bei `N₂ = 2` und im Proportionalitätszweig bei `N₂ = 1`. Bezeichnungen:

- Z: `claudecode-char2-r0-sieben-zweige.md` und sein Skript;
- A1, A2, A3: `antigravity-char2-r0-sieben.md`, `-2.md`, `-3.md`;
- C38: `chatgpt-38-char2-hebel-lesung.md`;
- Plan: `claudecode-char2-r0-sieben-n2-zwei-bauplan.md`.

Alle Dateien liegen in `erkundung/steigung-150-31/quadratisch/`.

**Lesestand am 5.12.2026, Zweig `main`, Commit `ea277d0f24b2a01efd7cadb1ef5e811a2905028d`:**

- Z: §§0–2.6, §4.1, §6, §7; das Skript zu Z vollständig;
- A2 vollständig, besonders §3 (Hilfssätze 8a, 8b, Satz 8) und §5 (Satz 10);
- A1: Überblick, §§1.1–1.2 (Hilfssätze 0a–0c), §§2–4 (Satz 5, Korollar 5b);
- A3: Überblick, §0 (besonders §0.2), §§1.1–1.2;
- aus A3 §§3–5 nur die per Textsuche gefundenen Zeilen zu `|S|`;
- C38: §§1–2, besonders §§2.1–2.3;
- Plan: §1 (nur die Zeile zu `|S| = 13 − k`), §§1.3–1.4, §4.

Nicht geöffnet: `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `stand.md`, A8.

**Marken:**

- „hergeleitet (Prosa)“: Ich habe den Schritt hier selbst aufgeschrieben.
- „übernommen (Quelle)“: Der Schritt stammt aus der genannten Quelle.
- „offen“: Der Schritt fehlt.

**Ergebnis im Einzelnen.**

1. **Präzise Fassung (§1).**
   - (F2) ist eine Aussage über Geraden in `U₀ / K w*`, nicht über `H₇`.
   - Sie hängt nicht von der Basis `ℓ_k` ab.
   - In Matrixdaten heißt sie: Für kein solches `v` gibt es `α, β ∈ K³`, mit denen `Γ + Σ_k g′_k (E_kP)ᵀ + αPᵀ + β(E*P)ᵀ` alternierend ist (§2.3).
2. **Struktur (§2).**
   - `rep` ist ein Isomorphismus `H_Y·P₁ ≅ (I*^{[2]})₅`. Hinter Φ* stehen Hilbert–Burch für `I*` und die Flachheit des Frobenius.
   - (Par) ist gleichwertig mit `F(v) ∈ (I*^{[2]})₅` und mit `Σ_k det(P, g′_k, E_kP) ∈ I₂*`.
   - Der Lösungsraum von (Par) in `g′` hat für jede Wahl der `E_k` Dimension `≥ 6`.
   - Korrektur zu Z §2.6 Punkt 1: `(I*²)₅ ∩ E = (I*^{[2]})₅` gilt nur in diag. In beiden Jordanformen ist der Schnitt 10-dimensional.
3. **Versuche (§3).**
   - Die Paritätsmethode von A2 (8a, 8b) überträgt sich nicht. Sie arbeitet mit Repräsentanten vom Grad `≤ 2`. Die Vertreter von `A_i v` für `v ∈ W_even` haben Grad 3 und sind nur bis auf `K₃ = ker(H⊗P₃ → W)` (Dimension 13) bestimmt.
   - Die Injektivität von `T` auf `H_Y·P₁` liefert nur `Tv ≠ 0 ⇒ T²v ≠ 0`.
   - `r_λ = 3` wird nicht erreicht, weil (Z6) keine Inklusion `L(A)²H_Y ⊆ H₇` erzeugt.
   - **Einzelvektor-Hilfssatz:** Zu jedem Datentripel `(E₀, E₁, E₂)` eines Vektors `v` gibt es über `K̄` Daten `g, g′` mit `Q(v) ≡ 0`. Die Kette `v → Tv → T²v` ist dann auf `S`, in `q` und in `p*` stimmig. In `p*` kostet das genau eine zusätzliche Gleichung.
4. **Zweige (§4).**
   - Bei `N₂ = 2` gibt die Leitteilkontrolle in `q` keine Zusatzbedingung: Die Kette in `q` folgt aus `Q(v) ≡ 0`.
   - Bei skalarem `T′` gilt `Q ≡ 0` auf ganz `U₀`, zusammen mit `Ψ^T ≡ Ψ^{T²} ≡ 0`. Das ist das stärkste Bedingungssystem.
   - Bei `N₂ = 1` fehlt `q` ganz.
   - Unterfall `v = v^{(2)}`: Die Konstantenfreiheit `g₀ = g′₀ = 0` schließt nicht aus. Mit der stets geltenden Normierung `E_k p̂* = 0` hat das lineare System einen eindimensionalen Kern mit `g′ ≠ 0` (Skript Teil D).
5. **Konfiguration und Konstruktion (§5).**
   - Ein Gegenbeispiel müsste `S` in spezieller Lage haben. Bei allgemein gewählten Punkten lässt schon ein einzelner Vektor höchstens `|S| = 7` (mit `q`) bzw. `9` (ohne `q`) zu, gegen tatsächlich `|S| ≥ 11`.
   - Mit diesen kleineren `S` baut das Skript (Teil C) Einzelvektormodelle mit `Q(v) ≡ 0` und stimmiger Kette.
   - Ein treues Modell zu bauen ist die Existenzfrage für `Y` selbst. Das habe ich nicht versucht.

Das Skript `claudecode-char2-r0-sieben-f2.py` ist kein Argument:

- Teil A rechnet exakt in festen Normalformen.
- Die Teile B, C und D sind Kontrollen an Zufallsdaten über GF(2⁸) mit festen Startwerten.

## 1. Präzise Fassung von (F2) — hergeleitet (Prosa), Eingänge übernommen

### 1.1 Eingänge — übernommen (A1 §1.1, Satz 5, Korollar 5b; A2 §2.2, §3, Satz 7, Satz 8; A3 §0.2, Satz 11; C38 §§1.2, 2.1–2.2; Plan §1; Z §2.1)

- `W` mit Fasern `W_P` über `P_Y = P₁ ∪ P₂`. Dabei ist `P₂ = {p*, q}` bei `N₂ = 2` und `P₂ = {p*}` bei `N₂ = 1`, und es gilt `P₁ = S ∪ (P₁ ∩ Z(E*))`.
- Fasergrößen: Auf `S` ist die Faser eindimensional, in `p*` und `q` zweidimensional.
- `|S| = 13 − k` mit `k = |P₁ ∩ Z(E*)|`. Also gilt `|S| ∈ {11, 12, 13}` bei `N₂ = 2` und `|S| ≥ 12` bei `N₂ = 1` (Plan §1, A3 §§4–5).
- Die Operatoren `A_i` wirken auf `W_P` als Koordinaten von `P`. Die Operatoren `T` und `S₀` sind fasertreu und kommutieren mit den `A_i`.
- `ker T = K w*` mit `w* ∈ W_{p*} ∩ W_even` (A1 Satz 5, A2 §2.2). `T_{p*}` hat Rang 1.
- `V_inv = {v ∈ W_even : A₁v, A₂v ∈ W_even}`. Es gilt `U₀ = T⁻¹(J₀) = ⟨w*, v^{(1)}, v^{(2)}⟩ ⊆ V_inv` mit `v^{(2)}|_{p*} = 0`, und `H₇ = U₀·P₁` hat Dimension 7 (A1 Korollar 5b, A2 §3).
- `J₀ = T(U₀) = ⟨j^{(1)}, j*⟩ ⊆ H_Y·P₁` mit `j*|_{p*} = 0`, und `T(J₀) ⊆ H_Y·P₁` (A1 §1.1 Punkt 6, A2 Satz 10).
- `[j*]₀ = [Tj*]₀ = 0` (A3 Satz 11, C38 §1.2; Tabelle in Z §2.1).
- `r_λ = 3` (A2 Satz 8). Es gilt `W_q = ⟨v^{(1)}|_q, v^{(2)}|_q⟩` (C38 (38.11)), und `v^{(1)}|_{p*}`, `w*|_{p*}` bilden eine Basis von `W_{p*}`.
- `C_w = (E_w P)·Q*` für `w ∈ W_even` (A2 Satz 7). `h_G` ist die Zuordnung `G ↦ h_G` mit `h_{√c G} = c h_G` (A3 §0.2).
- Die Leitteilabbildung `ι_q` hat einen zweidimensionalen Bildraum, erzeugt von `f, g`, wobei `f², fg, g²` linear unabhängig sind (C38 (38.8), §2.3).

### 1.2 Normalform und Karte — hergeleitet (Prosa)

`P = (Z, X, Y)`. `E*` ist eine der drei Normalformen `diag(0, 1, μ)` mit `μ ∉ {0, 1}`, `jordan₂₊₁` oder `jordan₃`. Setze `Q* := P × E*P` und `I* := (Q*₀, Q*₁, Q*₂)`. Der Punkt `p*` ist kein Eigenpunkt. Die Karte ist `H = 1` mit `H(p̂*) = 1`. Die Basis der Linearformen ist `ℓ₀ = H` und `ℓ₁, ℓ₂` mit `ℓ₁(p̂*) = ℓ₂(p̂*) = 0`.

### 1.3 Daten eines Vektors — hergeleitet (Prosa)

- **`v`:** Für `v ∈ U₀` liegt `ℓ_k(A)v` in `W_even`. Es gehört zu einer Matrix `E_k ∈ M₃(K)`, die modulo `span{1, E*}` bestimmt ist. Es gilt `C_k(v) = (E_kP)·Q*`. Ich schreibe `E(v) = (E₀, E₁, E₂)`.
  - Wegen `ℓ_k(p*) = 0` für `k = 1, 2` ist `C_k(v)(p*) = 0`. Ohne Einschränkung gilt also `E_k p̂* = 0` für `k = 1, 2`: Man addiert Vielfache von `1` und `E*`, und `C_k` ändert sich dabei nicht.
- **`Tv`:** Es gilt `Tv = Σ_k ℓ_k(A) h_{G_k}` mit `G_k = g_k·Q*` und `g_k ∈ K³`. Ich schreibe `g = (g₀, g₁, g₂)`.
- **`T²v`:** Ebenso mit `G′_k = g′_k·Q*` und `g′ = (g′₀, g′₁, g′₂)`.

Mit `h_i := h_{Q*_i}` gilt `Tv = Σ_i (Σ_k g_{k,i}² ℓ_k)(A) h_i`. Daraus folgt

```text
(1.1)  Q(v) = rep(Tv) + F(v),   rep(Tv) = Σ_k ℓ_k G_k² = Q*ᵀ Γ Q*,   F(v) = Σ_k G′_k C_k = Q*ᵀ N Q*,
       Γ = diag(γ₀, γ₁, γ₂),  γ_i := Σ_k g_{k,i}² ℓ_k,      N := Σ_k g′_k (E_kP)ᵀ   (3×3, Linearformen).
```

### 1.4 Die Aussage und ihre Varianten — hergeleitet (Prosa)

**Definitionsbereich.** Ich fasse (F2) auf `U₀` und nicht auf `H₇`. Für `v ∈ H₇ \ U₀` ist `Tv = Σ A_i T(u_i)` im Allgemeinen nicht in `H_Y·P₁`, also ist `[Tv]_k` nicht definiert.

**Modulo `w*`.**

- Es gilt `Q(v + c w*) = Q(v)`, denn `Tw* = 0`, `C_k(w*) = 0` und `Ψ^{T²}(v, w*) = 0` (Z §2.1).
- Es gilt `Q(cv) = c Q(v)`.
- (F2) handelt also von Punkten der projektiven Geraden `ℙ(U₀ / K w*)`.

**Rahmen.** Nach Z §2.1 ist `Q(v)` unabhängig von der Basis `ℓ_k`. Ein Wechsel `P ↦ AP` der Koordinaten ändert `Q*` um `(det A) A^{-T}` (A1 §4). Damit ändern sich `E_k`, `g`, `g′` linear, und die Aussage bleibt gleich.

```text
(F2)   Es gibt kein v ∈ U₀ \ K w* mit Q(v) ≡ 0 in K[Z, X, Y]₅.
(F2_D) N₂ = 2, Zweig D (Z §2.4):
         nichtskalares T′: kein v, dessen Wurzelwert x̂ in q Eigenvektor von T′ ist, mit Q(v) ≡ 0;
         skalares T′: nicht Q ≡ 0 auf ganz U₀ (dort zusätzlich Ψ^T ≡ Ψ^{T²} ≡ 0).
(F2_1) N₂ = 1, Proportionalitätszweig (Z §4.1): kein v = v^{(1)} + c v^{(2)}, c Wurzel aus (Z5), mit Q(v) ≡ 0.
```

Wie in Z §2.5 ist das `v` in D die Wurzel einer quadratischen Gleichung in `√c`, über `K̄`. Alle Aussagen dieser Datei gelten über `K̄`.

## 2. Struktur — hergeleitet (Prosa), Kernaussage exakt gerechnet (Skript Teil A)

### 2.1 Φ* und rep — hergeleitet (Prosa), Eingänge übernommen (A2 §3, A3 §0.2)

`I*` wird von den `2 × 2`-Minoren der `3 × 2`-Matrix `[P | E*P]` erzeugt und hat Kodimension 2. Nach Hilbert–Burch werden die Syzygien von `(Q*_i)` von `P` und `E*P` erzeugt. Der Frobenius ist flach (Kunz). Daher werden die Syzygien von `(Q*_i²)` von `P^{[2]}` und `(E*P)^{[2]}` erzeugt, beide vom Grad 2.

**Folgerungen.**

1. Die Abbildung `H⊗P₂ → S₆`, `Σ f_i h_i ↦ Σ f_i Q*_i²`, hat den Kern `span{R, w*}` mit `R = Σ X_i² h_i` und `w* = Σ (E*P)_i² h_i`. Sie liefert
   ```text
   Φ* : W / K w*  ≅  (I*^{[2]})₆,     Σ f_i h_i ↦ Σ f_i Q*_i²,
   ```
   und für `w ∈ W_even` gilt `Φ*(w) = C_w²`.
2. In Grad 1 gibt es keine Syzygie: `Σ d_i Q*_i² = 0` mit Linearformen `d_i` erzwingt `d_i = 0`. Also ist `rep : H_Y·P₁ → (I*^{[2]})₅` ein Isomorphismus; beide Räume haben Dimension 9. Es gilt `rep(Σ f_i(A) h_i) = Σ f_i Q*_i²`.

Exakt kontrolliert in allen drei Normalformen (Skript Teil A):

- `dim (I*²)₅ = 12` und `dim (I*^{[2]})₅ = 9`;
- `H⊗P₂ → S₆` hat Rang 16, und `R` und `w*` liegen im Kern.

### 2.2 Gerader Anteil; Korrektur zu Z §2.6 Punkt 1 — hergeleitet (Prosa), Zahlen exakt gerechnet (Skript Teil A)

`E` sei der gemeinsame Kern von `∂_X∂_Y`, `∂_Y∂_Z` und `∂_Z∂_X` auf `K[Z, X, Y]₅`. Es gilt `dim E = 18` (Z §2.6 Punkt 1, Skript Teil A). Natürlich gilt `(I*^{[2]})₅ ⊆ (I*²)₅ ∩ E`.

**Korrektur.** Gleichheit gilt nur in diag. In `jordan₂₊₁` und `jordan₃` ist `(I*²)₅ ∩ E` 10-dimensional (Skript Teil A). In Z §2.6 Punkt 1 habe ich die Bedingung `∂_i∂_j F(v) = 0` als die Paritätsbedingung von (Z6) gelesen. In den Jordanformen ist sie aber um eine Dimension schwächer als die richtige Bedingung `F(v) ∈ (I*^{[2]})₅`. Diese folgt aus (Z6), weil `rep(Tv) ∈ (I*^{[2]})₅`. Die ältere Datei bleibt unverändert, die Korrektur steht nur hier.

### 2.3 Kriterium für `Q(v) ≡ 0` — hergeleitet (Prosa), Kern der alternierenden Abbildung exakt gerechnet (Skript Teil A)

Setze `𝒜 := {αPᵀ + β(E*P)ᵀ : α, β ∈ K³}`. Ich nenne eine Matrix alternierend, wenn sie symmetrisch ist und die Diagonale null hat.

```text
(K)  Q*ᵀ M Q* = 0   ⇔   M ∈ Alt + 𝒜        (M eine 3×3-Matrix von Linearformen).
```

**Herleitung.**

- `⇐`: Es gilt `Q*ᵀ α Pᵀ Q* = (α·Q*)(P·Q*) = 0`, ebenso für `E*P`. Für alternierendes `M` heben sich in Charakteristik 2 alle Terme paarweise weg.
- `⇒`: Es gilt `Q*ᵀMQ* = Σ_i M_ii Q*_i² + Σ_{i<j} (M_ij + M_ji) Q*_i Q*_j`. Der zweite Summand liegt also in `(I*^{[2]})₅`.
  - **Kernaussage (exakt gerechnet, Skript Teil A).** Die Familien `(A_ij)_{i<j}` von Linearformen mit `Σ_{i<j} A_ij Q*_i Q*_j ∈ (I*^{[2]})₅` bilden einen 6-dimensionalen Raum. Er besteht genau aus den Nebendiagonalen von `αPᵀ + Pαᵀ + β(E*P)ᵀ + (E*P)βᵀ`, also aus den Vektoren `α × P + β × E*P`.
  - Für diag ist das mit `μ = x ∈ GF(2⁸)` gerechnet. Ein anderes `μ` multipliziert die `Q*_i` nur mit Konstanten ungleich null, also bleibt die Dimension 6.
  - `(α, β) ↦ α × P + β × E*P` ist für `μ ∉ {0, 1}` injektiv. Koeffizientenvergleich gibt `α₂ = β₂ = 0`, `α₁ = β₁ = 0` und `(1 + μ)β₀ = 0`.
  - Also gibt es `α, β`, mit denen `M′ := M + αPᵀ + β(E*P)ᵀ` symmetrisch ist. Für symmetrisches `M′` gilt `0 = Q*ᵀM′Q* = Σ_i M′_ii Q*_i²`. Nach §2.1 Punkt 2 folgt `M′_ii = 0`, also ist `M′` alternierend.

Mit (1.1) und `M = Γ + N` heißt das: **`Q(v) ≡ 0` genau dann, wenn es `α, β` gibt, mit denen `Γ + N + αPᵀ + β(E*P)ᵀ` alternierend ist.**

### 2.4 Parität (Par) und Rekonstruktion — hergeleitet (Prosa), Kontrolle Skript Teil B

`Γ` ist diagonal. Die Bedingung aus §2.3 zerfällt daher in einen symmetrischen und einen diagonalen Teil:

```text
(Par)  Σ_k g′_k × E_kP = α × P + β × E*P                       (Symmetrie),
(Rek)  γ_i = f_i := N_ii + α_i P_i + β_i (E*P)_i   (i = 0, 1, 2)    (Diagonale).
```

**Gleichwertige Formen von (Par):**

- (Par) gilt für ein Paar `(α, β)`.
- `F(v) ∈ (I*^{[2]})₅`. Das folgt aus der Kernaussage in §2.3, angewandt auf `N`.
- `Σ_k det(P, g′_k, E_kP) ∈ I₂*`. Aus (Par) folgt durch Skalarprodukt mit `P` der Wert `det(P, β, E*P) = ±β·Q*`. Umgekehrt: Ist `P·V = β·Q* = P·(β × E*P)` mit `V := Σ_k g′_k × E_kP`, so ist `V − β × E*P` eine lineare Syzygie von `P`. Nach Koszul hat sie die Form `α × P`.

**Folgerungen.**

1. Die Bedingung `Σ_k det(P, g′_k, E_kP) ∈ I₂*` besteht aus drei linearen Gleichungen für `g′ ∈ K⁹`, nämlich `S₂ / I₂*` mit `6 − 3 = 3`. **Für jedes Tripel `(E₀, E₁, E₂)` ist der (Par)-Raum also mindestens 6-dimensional.** An Zufallsdaten ist er genau 6-dimensional, in allen 75 Instanzen (Skript Teil B).
2. Nach §2.3 sind `α, β` durch `g′` eindeutig bestimmt. Also sind es auch die `f_i`.
3. (Rek) bestimmt `g` eindeutig: `g_{k,i} = √(Koeffizient von ℓ_k in f_i)`.
4. In Kurzform: **`Q(v) ≡ 0` genau dann, wenn (Par) gilt und `Tv = Σ_i f_i(A) h_i`.** Die zweite Gleichung folgt aus (Rek) und `rep(Σ f_i(A) h_i) = Σ f_i Q*_i²` (§2.1).
5. Insbesondere gilt in `p*`: `g_{0,i}² = f_i(p̂*)`, weil `ℓ₁, ℓ₂` dort verschwinden und `ℓ₀(p̂*) = 1`.

Skript Teil B kontrolliert an Zufallsdaten in allen drei Normalformen:

- (Par) ⇔ `F ∈ (I*^{[2]})₅` ⇔ `Σ det ∈ I₂*`;
- `F ∈ E` folgt daraus und ist nur in diag gleichwertig;
- die Rekonstruktion `F = Σ f_i Q*_i²`.

### 2.5 Der Rest `u` und die Hilfsaussage (N0) — hergeleitet (Prosa), (N0) offen

Gilt (Par), so ist `F(v) = rep(u_F)` mit `u_F := Σ_i f_i(A) h_i ∈ H_Y·P₁`. Damit ist `Q(v) = rep(u)` mit `u := Tv + u_F ∈ H_Y·P₁`.

Nach Z §2.2 verschwindet `Q(v)` auf `S`, und dort gilt `h|_P = κ_P rep(h)(P)`. Also verschwindet `u` auf allen Fasern über `S`:

```text
u ∈ 𝔈 := {h ∈ H_Y·P₁ : h|_P = 0 für alle P ∈ S}.
(N0)  𝔈 = 0.
```

Gilt (N0), so ist `Q(v) ≡ 0` gleichwertig mit (Par) allein. **(N0) ist offen.** Es ist eine Aussage vom Typ A1 Hilfssatz 0a, A2 Hilfssatz 8a über `H_Y·P₁` auf `|S| ≥ 11` eindimensionalen Fasern. Ich habe sie weder hergeleitet noch gerechnet. Für (F2) wird sie nicht gebraucht, denn (F2′) in §6 enthält beide Teile.

## 3. Versuche zum Ausschluss — hergeleitet (Prosa)

### 3.1 Paritätsmethode aus A2 (Hilfssätze 8a, 8b) — hergeleitet (Prosa), Methode übernommen (A2 §3.1)

**Was A2 benutzt.**

- Hilfssatz 8a arbeitet mit Vertretern in `H⊗P₂` modulo `R`. Ein Element liegt genau dann in `W_even`, wenn in den Koeffizienten die Monome `X`, `Y`, `XY` fehlen.
- Für `u ∈ H_Y·P₁` ist `A_i u` durch `X_i·u` in `H⊗P₂` exakt vertreten. Das ist der Kern von 8a.
- Hilfssatz 8b zieht aus Minoren in `span{1, X², Y²}` mit Laplace-Identitäten vom Grad 3 den Rang 1.

**Was bei (F2) anders ist.**

1. **Der Grad.** `v ∈ U₀ ⊆ W_even` hat Vertreter vom Grad 2. Der naive Vertreter `X_i·v` von `A_i v` hat Grad 3 und liegt in `H⊗P₃`. Die Abbildung `H⊗P₃ → W` ist surjektiv, weil schon `H⊗P₂ → W` es ist. Ihr Kern `K₃` hat Dimension `30 − 17 = 13`. Die geraden Vertreter von `A_i v` unterscheiden sich vom naiven um Elemente von `K₃`. Auf Grad 3 gibt es keine Paritätszerlegung, die nur `R` kennt. Ein Analogon zu 8a für `v` statt `u` müsste `K₃` ausrechnen. Das habe ich nicht getan.
2. **Die Kopplung.** In (F2) ist `T` das Bindeglied zwischen `v`, `Tv` und `T²v`. `T` ist fasertreu, wirkt aber nicht als Polynomoperation auf Vertretern. Die einzige polynomiale Form der Kopplung ist (1.1).
3. **Das Analogon von 8b ist schon da.** Es ist die Zerlegung von §2.3 in Symmetrie und Diagonale. Bei 8b erzwingt die Laplace-Identität Rang 1, weil die Unbekannten nur affin-linear sind. Bei (Par) sind die Unbekannten `g′` Konstanten und `E_kP` Linearformen. Die Bedingung ist linear in `g′` mit einem mindestens 6-dimensionalen Lösungsraum (§2.4). Es entsteht kein Widerspruch.

### 3.2 Injektivität von `T` auf `H_Y·P₁` — hergeleitet (Prosa), Eingänge übernommen (A1 Hilfssatz 0a, Satz 5)

Es gilt `ker T = K w*` und `w* ∈ W_{p*}`, außerdem `W_{p*} ∩ H_Y·P₁ = 0` (A1 Hilfssatz 0a). Also ist `T` auf `H_Y·P₁` injektiv. Für (F2) gibt das nur `Tv ≠ 0 ⇒ T²v ≠ 0`. Unter `Q(v) ≡ 0` ist das ohnehin klar:

- Aus `g′ = 0` folgt mit (Par) `α × P + β × E*P = 0`, also `α = β = 0`.
- Dann ist `f = 0`, also `g = 0` und `Tv = 0`, also `v ∈ K w*`.

`T` bildet `H_Y·P₁` nicht in sich ab; nur `J₀` und `T(J₀)` liegen darin. Daher gibt es kein geschlossenes lineares System „`T` auf `H_Y·P₁`“, in dem (Z6) einen Eigenwertwiderspruch erzeugen könnte.

### 3.3 `r_λ = 3` — hergeleitet (Prosa), Methode übernommen (A2 Satz 8)

**Was Satz 8 benutzt.**

- Er braucht ein `0 ≠ L ∈ P₁` mit `L(A)² H_Y ⊆ H₇`.
- Daraus baut er einen Laplace-Vektor `Z ∈ H_Y·P₂` mit `L(A)² Z ∈ K w*`.
- Hilfssatz 8b führt dann zum Widerspruch.

**Was (Z6) liefert.** Nach §2.4 ist (Z6) gleichwertig mit (Par) und `Tv = u_F`. Das ist eine Gleichung in `H_Y·P₁` zwischen `Tv` und einem aus `v` und `T²v` gebildeten Element. Kein Element der Form `L(A)² h` mit `h ∈ H_Y` wird dabei als Element von `H₇ = U₀·P₁` erkannt.

**Übersetzung über `L·R ↦ L(A)² h_R` (A3 §0.2).**

- Sie bildet `rep`-Ausdrücke `ℓ G²` auf `H_Y·P₁` ab.
- Der Anteil `F(v) ∈ I₂*·I₃*` hat dort nur unter (Par) ein Urbild, und dieses ist wieder `u_F ∈ H_Y·P₁`.
- Die Bedingung `r_λ = 3` betrifft das Funktional `λ` auf `W_even` mit Kern `H₇`. Ich sehe keinen Weg, `u_F` oder `Tv` mit `H₇` zu vergleichen, ohne `T` auf `H₇` zu kennen. Das führt auf §3.1 Punkt 1 zurück.

**`r_λ = 3` wird von (Z6) aus nicht erreicht.**

### 3.4 Einzelvektor-Hilfssatz — hergeleitet (Prosa), Kontrolle Skript Teil C

**Hilfssatz.** Sei `(E₀, E₁, E₂)` ein Tripel mit den Bedingungen eines Vektors aus `U₀`:

- auf `S` die Relationen `C_k(P)² = ℓ_k(P) C₀(P)²`;
- in `p*` die Bedingung `C_k(p*) = 0` für `k = 1, 2`;
- bei `N₂ = 2` in `q` die Leitteilbedingungen `E_k q̂ ≡ s_k x̂ (mod Kq̂)` (C38 (38.10)), mit `x̂ ≠ 0`.

Dann gibt es über `K̄` ein `g′ ≠ 0` im (Par)-Raum, für das mit `g` aus (Rek) gilt:

- (a) `Q(v) ≡ 0`;
- (b) in `p*`: `det(g₀, g′₀, p̂*) = 0`;
- (c) die Kette `v → Tv → T²v` mit `Tv := Σ ℓ_k(A) h_{G_k}` und `T²v := Σ ℓ_k(A) h_{G′_k}` ist auf allen Fasern über `S`, in `q` und in `p*` mit einem fasertreuen `T` verträglich, das `T_{p*}` vom Rang 1 hat.

Die Nichtentartung (`t_P ≠ 0` auf `S`, `Tv|_{p*} ≠ 0`) folgt nicht aus der Herleitung. Sie ist nur am Modell gesehen.

**Herleitung.**

1. **(a).** Nach §2.4 Folgerung 1 ist der (Par)-Raum mindestens 6-dimensional. Zu jedem `g′` darin gibt (Rek) ein eindeutiges `g` mit `Q(v) ≡ 0`.
2. **(b).** Es gilt `g_{0,i}² = f_i(p̂*)`, und `f` hängt linear von `g′` ab. Quadriert ist (b) die Gleichung `det(f(p̂*), g′₀^{[2]}, p̂*^{[2]}) = 0`. Sie ist homogen in `g′`, und zwar vom Grad 1 in `f` und vom Grad 2 in `g′₀`. Eine homogene Gleichung auf einem mindestens 6-dimensionalen Raum hat über `K̄` Lösungen `g′ ≠ 0`.
3. **Auf `S`.** Nach Z §2.2 gilt `κ_P² Q(v)(P)² = (Tv|_P)² + v|_P·(T²v|_P)`.
   - Aus `Q(v) ≡ 0` folgt `(Tv|_P)² = v|_P·T²v|_P`.
   - Mit `t_P := Tv|_P / v|_P` (die Faser ist eindimensional, `v|_P ≠ 0`) folgt `T²v|_P = t_P² v|_P`.
   - Die Skalare `t_P` sind also verträglich.
4. **In `q`.** Für `(Tv)|_q` und `(T²v)|_q` ist `y := Σ s_k g_k` bzw. `y′ := Σ s_k g′_k` modulo `q̂` zu setzen (C38 (38.10)). Der Teil vom Gewicht `2b(q)` von `Q(v)` ist `ι(y)² + ι(x̂) ι(y′)` (Z §2.3).
   - Mit `ι(z) = z₁ f + z₂ g` und der linearen Unabhängigkeit von `f², fg, g²` (C38 §2.3) folgt aus `Q(v) ≡ 0`:
     ```text
     x̂₁ y′₂ + x̂₂ y′₁ = 0,     y₁² = x̂₁ y′₁,     y₂² = x̂₂ y′₂.
     ```
   - Also gilt `y′ = θ′ x̂` und `y = √θ′ x̂`. Mit `θ := √θ′` ist `T′x̂ := θ x̂` und `T′² x̂ = θ² x̂ = y′`, verträglich.
   - Insbesondere ist `x̂` Eigenvektor jeder verträglichen Fortsetzung `T′`. Die Leitteilkontrolle in `q` gibt also keine Zusatzbedingung, sie folgt aus `Q(v) ≡ 0`.
5. **In `p*`.** Nach A2 und Z §2.2 gilt `T_{p*} x = φ*(x) e` mit festem `e ∈ W_{p*}`.
   - Verträglichkeit heißt: `Tv|_{p*} = φ*(v) e` und `T²v|_{p*} = φ*(Tv) e`.
   - Für `h = Σ ℓ_k(A) h_{G_k}` gilt `h|_{p*} = h_{G₀}|_{p*} = f_{p*}(g₀)` mit `f_{p*} : K³/Kp̂* → W_{p*}`, `x ↦ Σ x_i² h_i|_{p*}`. Die Abbildung ist wohldefiniert wegen `R = Σ X_i² h_i = 0`, Frobenius-semilinear und bijektiv, weil `W_{p*}` von den `h_i|_{p*}` erzeugt wird (A2 §3.1). Sie ist wie `f_q` in C38 (38.9) gebaut. Also verlangt die erste Gleichung, dass `Tv|_{p*}` und `T²v|_{p*}` parallel sind, d. h. `g₀ ∥ g′₀` modulo `p̂*`. Das ist (b).
   - Mit (b) setze `e := Tv|_{p*} / φ*(v)`, wobei `φ*(v) = C₀(p*)² ≠ 0` für `v` vom Typ `v^{(1)}`.
   - Dann verlangt die zweite Gleichung `φ*(Tv)² = φ*(T²v) φ*(v)`. Das ist der Konstantterm von `Q(v)` in `p*` (Z §2.2), also durch (a) erfüllt.
6. **Andere Fasern.** An den eindimensionalen Eigenfasern in `P₁` erwarte ich dasselbe über die Leitteile vom Gewicht `2b(e)`. Ausgeschrieben habe ich das nicht, und das Skript modelliert diese Fasern nicht: **offen**.

**Folgerung.** (F2) kann nicht aus den Daten des einen Vektors `v` folgen, also aus `E(v)`, den Bedingungen auf `S`, in `q` und in `p*` und aus `T` entlang `v`. Gibt es überhaupt ein Tripel `E(v)` mit diesen Bedingungen, so lassen sich `Tv` und `T²v` so wählen, dass (Z6) gilt. Ob es ein solches Tripel gibt, wenn `|S|` seine tatsächliche Größe hat, ist die Existenzfrage für `Y` selbst (§5).

Eine Widerlegung von (F2) muss also mindestens eines der folgenden Dinge benutzen:

1. den zweiten Vektor von `U₀`, mit denselben Skalaren `t_P` auf `S` und denselben Operatoren `T_q`, `T_{p*}`;
2. die tatsächliche Zahl `|S| ≥ 11`;
3. die `Ω`-Seite (A2 Satz 10, A3 §1.1), etwa `T(W_even) = ker M`.

Skript Teil C baut solche Einzelvektormodelle in diag: mit `q` (`|S| = 7`) und ohne `q` (`|S| = 9`), je 10 Modelle. Jedes hat `Q(v) ≡ 0` als Polynomidentität und eine stimmige Kette auf allen modellierten Fasern.

## 4. Die Zweige — hergeleitet (Prosa), Eingänge übernommen (Z §§2.4–2.5, §4.1; C38 (38.14))

### 4.1 `N₂ = 2`, nichtskalares `T′` — hergeleitet (Prosa)

Im Zweig D gilt (Z6) genau für die `v`, deren Wurzelwert `x̂` in `q` Eigenvektor von `T′` ist (Z §2.5).

- **Zwei verschiedene Eigenwerte:** Es gibt zwei isotrope Geraden `v_a, v_b` mit `U₀ = ⟨w*, v_a, v_b⟩` und `Q(v_a) ≡ Q(v_b) ≡ 0`. Dann ist `Q(v_a + c v_b) = √c Ψ^{T²}(v_a, v_b)`. In D ist dieser Wert ein Vielfaches von `Ψ₁`.
- **Ein Jordanblock:** Es gibt nur eine isotrope Gerade.

Die Leitteilkontrolle in `q` gibt nach §3.4 Herleitung Punkt 4 keine Bedingung über die Eigenvektoreigenschaft hinaus.

**Der aussichtsreichste Unterfall** ist der mit zwei Eigenwerten. Dort müssen zwei unabhängige Vektoren beide (Z6) erfüllen, mit gemeinsamem `T`. Das ist eine Zweivektoraussage. Sie fällt nicht unter §3.4. Ich habe sie nicht ausgewertet.

### 4.2 `N₂ = 2`, skalares `T′` — hergeleitet (Prosa)

Hier ist `B₀ = 0` (C38 (38.14)). In D gilt `𝒫₀ = 0`, also gelten auf ganz `U₀`

- `Q ≡ 0`,
- `Ψ^T ≡ 0`,
- `Ψ^{T²} ≡ 0`.

Das ist das stärkste Bedingungssystem: zweimal (Z6) und zwei bilineare Identitäten, alle mit demselben `T`. Es enthält den Unterfall `v = v^{(2)}` (§4.4). Auch hier wirkt §3.4 nur einzeln. Die Kopplung der beiden Vektoren habe ich nicht ausgewertet.

### 4.3 `N₂ = 1` — hergeleitet (Prosa)

Hier gibt es kein `q`, also keine Leitteilkontrolle. D heißt `dim 𝒫₀ ≤ 1`, und `v` ist eine Wurzel aus (Z5) über `K̄`. Die Bedingungen an `v` sind eine echte Teilmenge derer bei `N₂ = 2`, nämlich `S` und `p*`. §3.4 gilt wörtlich (Skript Teil C, „without q“). Ohne `q` ist auch `Ψ₁ ≢ 0` nicht gesichert. Ist `𝒫₀ = 0`, so gilt wie in §4.2 `Q ≡ 0` auf ganz `U₀`.

### 4.4 Unterfall `v = v^{(2)}` — hergeleitet (Prosa), Kontrolle Skript Teil D

**Eingänge.**

- `Tv^{(2)}|_{p*} = T_{p*}(v^{(2)}|_{p*}) = 0`.
- `J₀|_{p*}` ist eindimensional (A2 Satz 8(2)). Also gilt `Tv^{(2)} ∈ K j*`.
- Mit `[j*]₀ = [Tj*]₀ = 0` (übernommen, §1.1) folgt `g₀ = 0` und `g′₀ = 0`.
- Außerdem gilt `C₀(v^{(2)})(p*) = 0`, ohne Einschränkung also auch `E₀ p̂* = 0`.

**Das System.** Die Unbekannten sind `(g′₁, g′₂, α, β) ∈ K¹²`. Die Gleichungen sind:

- 9 Symmetriegleichungen aus (Par);
- 3 Gleichungen `f_i(p̂*) = 0`, das ist `g₀ = 0` nach §2.4 Folgerung 5.

`E₀` geht wegen `g′₀ = 0` nicht ein.

**Befund (Skript Teil D, je bis zu 30 Instanzen pro Normalform):**

- Mit allgemeinen `E₁, E₂` ist der Kern null.
- Mit der stets geltenden Normierung `E_k p̂* = 0` (§1.3) ist der Kern in allen Instanzen und allen drei Normalformen eindimensional.
- Er enthält ein `g′ ≠ 0`, und `Q(v) ≡ 0` ist für die rekonstruierten `g₁, g₂` als Polynomidentität kontrolliert.

**Die Konstantenfreiheit schließt `Q(v^{(2)}) ≡ 0` auf der Ebene des einen Vektors also nicht aus.** Eine Erklärung für den Rangabfall: Bei `E_k p̂* = 0` ist `N(p̂*) = 0`. Die drei Gleichungen in `p̂*` betreffen dann nur noch `α, β`. Ausgeschrieben habe ich das nicht.

## 5. Konfiguration und Konstruktionsversuch — hergeleitet (Prosa), Kontrolle Skript Teil C; Existenzfrage offen

**Wo ein `v` mit (Z6) liegen müsste.**

- Die Daten `E(v)` erfüllen die `S`-Relationen auf `|S| = 13 − k ≥ 11` Punkten (bei `N₂ = 1` auf `≥ 12`).
- Dazu kommen `C_k(p*) = 0` und bei `N₂ = 2` die Leitteilbedingungen in `q`.
- `g′` liegt im (Par)-Raum mit (b), `g` folgt aus (Rek).
- Bei skalarem `T′` gilt das für beide Basisvektoren, bei zwei Eigenwerten für `v_a` und `v_b`, jeweils mit gemeinsamem `T`.

**Zählung für einen Vektor.**

- `E(v)` hat 27 Einträge, davon sind 6 trivial (`span{1, E*}` je `k`). Es bleiben 21 wirksame Unbekannte, so viele wie `3·dim I₃* = 21` in A3 §4.
- Jeder Punkt von `S` gibt 2 lineare Bedingungen, `p*` gibt 2.
- `q` gibt 4: drei Gradientenbedingungen je `k = 1, 2`. Wegen der Euler-Relation und `C_k(q) = 0` (jede Kubik aus `I₃*` verschwindet im Eigenpunkt `q`) ist je eine davon abhängig.
- Bei allgemein gewählten Punkten gibt es eine Lösung ungleich null höchstens für `2|S| + 6 ≤ 20` (mit `q`), also `|S| ≤ 7`, bzw. für `2|S| + 2 ≤ 20` (ohne `q`), also `|S| ≤ 9`.
- Das Skript (Teil C) trifft genau diese Grenzen: Der wirksame Kern ist eindimensional.

Bei den tatsächlichen `|S| ≥ 11` ist das System für einen Vektor überbestimmt, `≥ 28` bzw. `≥ 26` Bedingungen gegen 21. Ein Vektor `v` mit `S`-Relationen existiert dann nur, wenn `S` speziell liegt. Für `v^{(1)}, v^{(2)}` zusammen ist das genau die offene Aussage von A3 §4 (`2|S| ≥ 22 > 21`).

**Konstruktion.**

- Gebaut habe ich Einzelvektormodelle mit verkleinertem `S` (Teil C).
- Nicht modelliert sind:
  - der zweite Vektor;
  - die tatsächliche Zahl `|S|`;
  - die Eigenfasern in `P₁`;
  - `J₀` mit `j*`;
  - `ker T = K w*` global;
  - `r_λ`;
  - `Ω`.
- Ein treues Modell müsste `S` auf speziellen Kurven wählen, auf denen das `S`-System im Rang abfällt. Das ist die Existenzfrage für `Y`. Ich habe sie nicht angegangen.
- Ein Gegenbeispiel zu (F2) im Sinn des Auftrags liegt daher nicht vor.

## 6. Die fehlende Aussage — offen

```text
(F2′)  Es gibt kein v ∈ U₀ \ K w* (über K̄), dessen Daten E(v) und g′ = g′(T²v) die Bedingung (Par)
       erfüllen und für das Tv = Σ_i f_i(A) h_i gilt, mit f_i aus (Rek).
```

(F2′) ist nach §2.4 gleichwertig mit (F2). Sie schließt den Zweig D bei `N₂ = 2` aus, im skalaren wie im nichtskalaren Fall, und den Proportionalitätszweig bei `N₂ = 1` (Z §§2.6, 4.1).

**Was jeder Weg zu (F2′) braucht (§3.4).** Mindestens eine der folgenden Zutaten:

- den zweiten Vektor mit gemeinsamem `T`, am ehesten in §4.1 (zwei Eigenwerte) oder §4.2 (skalar);
- die Überbestimmtheit auf `|S| ≥ 11`;
- `Ω`.

**Nebenaussage (N0)** aus §2.5: `𝔈 = 0`, offen. Sie würde (F2′) auf (Par) allein verkürzen.

## 7. Prüfliste aus Plan §4, angewandt — hergeleitet (Prosa), Liste übernommen (Plan §4)

1. **Semilineare Skalare.**
   - `g_{k,i} = √(…)` in (Rek), `C_k(cv) = √c C_k(v)` und `Q(cv) = cQ(v)` sind ausgeschrieben.
   - Die Wurzeln in §3.4 Punkte 2 und 4 (`θ = √θ′`) sind nachgerechnet.
   - Erfüllt.
2. **Teilerliste.** Wird hier nicht gebraucht, denn es gibt keine Bézout-Zählung.
3. **Teilerfremdheit vor Bézout.** Hier gibt es keine Bézout-Zählung. In §5 sind die Zählungen lineare Dimensionen.
4. **Reduzible binäre Zweige.** Bei `B₀` als Quadrat und bei einem Jordanblock von `T′` (eine isotrope Gerade, §4.1) senkt das nichts.
5. **Buchung (7.1).** Nicht berührt.
6. **Restquotienten komponentenweise.** Nicht berührt.
7. **Ordnungen je Polynom.** Nicht berührt. Die Leitteile in `q` sind in §3.4 Punkt 4 je Gleichung ausgeschrieben.
8. **Übertragung zwischen Lagen und Normalformen.**
   - §2 ist in jeder Normalform einzeln exakt gerechnet. Für diag ist die `μ`-Unabhängigkeit begründet.
   - Teil C ist nur in diag gerechnet. Das ist ausdrücklich eine Kontrolle und keine Übertragung.
9. **Größter GCD-Grad.** Nicht berührt.
10. **Skript und Prosa am selben Stand.** Die Zahlen in §§0, 2, 3.4, 4.4 und 5 sind die Ausgabe des Laufs in §8. Erfüllt.

## 8. Skript — hergeleitet (Prosa)

Datei: `claudecode-char2-r0-sieben-f2.py`, nur Standardbibliothek, ohne Abhängigkeit von anderen Skripten. Befehl im Verzeichnis der Datei:

    python3 -I -B claudecode-char2-r0-sieben-f2.py

Python 3.13.18, Exitcode `0`, Laufzeit 0.6 s (Ausgabe des Skripts), letzte Zeile vor der Laufzeit `violations: 0`. SHA-256: `5ef78c81458e072209f0eee5d29277b0b00e610d6d3b92b52caa7d23b4d34d18`.

| Teil | Inhalt | Ergebnis |
|---|---|---|
| A | Exakt in diag (`μ = x`), `jordan₂₊₁`, `jordan₃`: `dim (I*²)₅`, `dim (I*^{[2]})₅`, Rang von `H⊗P₂ → S₆`, `R, w*` im Kern, `dim E`, `dim (I*²)₅ ∩ E`, Kern der alternierenden Abbildung | 12, 9, 16, ja, 18; Schnitt 9 (diag) bzw. 10 (Jordan); Kern 6-dimensional und gleich `{α × P + β × E*P}` |
| B | Zufallsdaten über GF(2⁸), je 25 Instanzen pro Normalform: (Par) ⇔ `F ∈ (I*^{[2]})₅` ⇔ `Σ det ∈ I₂*`, `F ∈ E` umfasst sie, Dimension, Rekonstruktion | in allen 75 Instanzen; Dimension 6; `F = Σ f_i Q*_i²` |
| C | Einzelvektormodelle in diag, mit `q` (`|S| = 7`) und ohne `q` (`|S| = 9`) | je 10 Modelle (11 bzw. 10 Versuche), jedes mit `Q(v) ≡ 0` und stimmiger Kette |
| D | Unterfall `v = v^{(2)}`: 12 × 12-System | allgemeine `E₁, E₂`: Kern 0 (30, 30, 29 Instanzen); `E_k p̂* = 0`: Kern 1 mit `g′ ≠ 0`, `Q(v) ≡ 0` kontrolliert (30, 30, 29) |

Die Zufallszahlen haben feste Startwerte. Die Teile B bis D legen nur die hergeleiteten Bedingungen auf. Dass die Modelle die Formeln erfüllen, zeigt nur deren innere Stimmigkeit. Ein Argument ist es nicht.
