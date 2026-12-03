Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Nebenspur Charakteristik 2 für ⟨3,2,14⟩ (Auftrag `gemini-char2-m14.md` vom Chat), Schritte 1–5, unverändert eingefügt.

# Nebenspur Charakteristik 2 für ⟨3,2,14⟩ — Vollständige Ausarbeitung (Schritte 1–5)

**Ziel:** Nachweis, dass auch bei `char K = 2` kein bilineares Verfahren der Länge `68` für `⟨3,2,14⟩` existiert. Zusammen mit der allgemeinen unteren Schranke `R ≥ 68` (Yang) und dem bereits formalisierten Fall `char K ≠ 2` ergibt dies `R(⟨3,2,14⟩) ≥ 69` über jedem Körper `K`.

---

## Schritt 1: Prüfung der Tupelliste und Einordnung der Bausteine

### Befund
- **Tupelliste:** **Kein Fehler.** Die drei angegebenen Tupel `(3, 0, 0, 0, 1, 6, 3)`, `(3, 1, 0, 0, 0, 7, 4)` und `(4, 0, 0, 0, 0, 6, 2)` sind vollständig und exakt.
- **Zuordnung („ohne 2 ≠ 0“ vs. „braucht 2 ≠ 0“):** **Kein Fehleintrag** bei den im Dokument definierten Bausteinen.
- **Zwei Befunde/Lücken mit Fundstelle:**
  1. *Unvollständige Beweisskizze bei K35 (Anhang A, Prosa):* Die Aussage gilt in `char K = 2`, aber „nach z ableiten, K′ ∩ Z = 0“ allein bricht bei Polynomen mit rein geraden Exponenten zusammen und benötigt zwingend den Frobenius-Wurzel-Schritt nach Übergang zum algebraischen Abschluss.
  2. *Fehlende Definitionen im Dokument (Abschnitt „Was ohne 2 ≠ 0 gilt“ und Anhang A):* `FE` (bei der Faserinklusion), `DIM2`, `e`, `h*`, `Q(j)`, `w_λ(h)` und `c_λ` sind im Ausgangsdokument nicht explizit definiert; dadurch lassen sich die Faserinklusion (samt Gültigkeit von `FE` in den drei Tupeln) sowie `DIM2` und `e, h* ≥ 0` nicht allein aus dem Dokumenttext verifizieren.

### Nachgerechnet

#### 1. Prüfung der Tupelliste (`m = 14, r = 68`)
Aus den Gleichungen in Anhang A ergibt sich:
- `k = r − 3m = 68 − 42 = 26`.
- `x = 5r − 24m = 340 − 336 = 4`.
- `DIM1`: `v + g + 2d + 2e + h* = 4`.
- `DIM3`: `5n = 3m − 3x + 5(g + d + e) = 42 − 12 + 5(g + d + e) = 30 + 5(g + d + e)`, also `n = 6 + g + d + e`.
- Aus `v = n − s` folgt `s = n − v = 6 + g + d + e − v`.

Unter Nichtnegativität aller Variablen (`v, g, d, e, h*, n, s ≥ 0`, ganzzahlig):
- `DIM1` liefert `v ≤ 4`, damit `s = 6 + g + d + e − v ≥ 6 − 4 = 2`.
- Aus `s ≥ 2` folgt mit `K39b` sofort `v ≥ 3` (damit greifen `v = 0 ⇒ n = 0` und `K39a` automatisch mit).
- Aus `v ≥ 3` und `v + g + 2d + 2e + h* = 4` folgt `2d + 2e ≤ 1`, also `d = 0` und `e = 0`, sowie `v + g + h* = 4`.

Die vollständige Fallunterscheidung ergibt genau drei Tupel `(v, g, d, e, h*, n, s)`:
1. `v = 4 ⇒ g = 0, h* = 0, n = 6, s = 2 ⇒ (4, 0, 0, 0, 0, 6, 2)`.
2. `v = 3, g = 0 ⇒ h* = 1, n = 6, s = 3 ⇒ (3, 0, 0, 0, 1, 6, 3)`.
3. `v = 3, g = 1 ⇒ h* = 0, n = 7, s = 4 ⇒ (3, 1, 0, 0, 0, 7, 4)`.

Alle drei Tupel stimmen exakt mit der Liste im Dokument überein, und alle erfüllen `d = 0` (sowie `e = 0`).

#### 2. Prüfung der Bausteine „ohne 2 ≠ 0“

- **K35 in char K = 2:** Lineare Unabhängigkeit und alle Voraussetzungen sind invariant unter Übergang zum algebraischen Abschluss `K_bar` von `K`. Sei `h ∈ J \ {0}` mit `h·P_{D−1} ⊆ J`, und sei `f(a₁, a₂)·h = 0` eine nichttriviale Relation über `K_bar(z)` von minimalem Grad `d` (`1 ≤ d ≤ D`) und unter diesen von minimaler Monomanzahl `M`, normiert mit einem Koeffizienten `1`. An jeder Stelle `t ∈ supp(h)` gilt skalar `f(a₁(t), a₂(t)) = 0`; Ableiten nach `z` und Multiplikation mit `h` liefert:
  `f′(a₁, a₂)·h + c₁·((∂₁f)(a₁, a₂)·h) + c₂·((∂₂f)(a₁, a₂)·h) = 0`,
  wobei `f′` die nach `z` abgeleiteten Koeffizienten hat. Mit `j₁ = (∂₁f)·h`, `j₂ = (∂₂f)·h` und `j₀ = (Σ_{k=0}^{d−1} (d − k) f_k)·h` liegen `j₀, j₁, j₂` in `h·P_{d−1} ⊆ J`, und nach Euler gilt `σ(j) = d·f(a₁, a₂)·h = 0` (auch bei `2 | d`), also `j ∈ J³₀`. Weiter ist `Θ(j) = c₁j₁ + c₂j₂ = −f′(a₁, a₂)·h ∈ (h·P_D) ∩ Z ⊆ K′ ∩ Z = 0`. Aus Injektivität von `Θ` folgt `j = 0` und `f′·h = 0`. Wegen Minimalität von `d` und `M` folgt `∂₁f ≡ 0`, `∂₂f ≡ 0` und `f′ ≡ 0`.
  *Zusatz für char K = 2:* Anders als bei `char K = 0` erzwingt dies `f ∈ K_bar(z²)[X², Y²]`. Da `K_bar` perfekt ist, existiert `g ∈ K_bar(z)[X, Y]` mit `f = g²` und `deg g = d/2 < d`. Wegen Nullteilerfreiheit von `K_bar(z)` folgt `g(a₁(t), a₂(t)) = 0` auf `supp(h)`, also `g(a₁, a₂)·h = 0` — Widerspruch zur Minimalität von `d`. Ergebnis: **K35 gilt in jeder Charakteristik.**

- **Satz über invariante Räume und `v = 0 ⇒ n = 0`:** Ist `0 ≠ W ⊆ J` unter `a₁` (oder `a₁, a₂`) invariant, so hat `a₁` auf `W` über `L = alg_closure(K(z))` einen Eigenvektor `0 ≠ h ∈ W` mit `(a₁ − λ)h = 0`, Widerspruch zu K35 (`D = 1`). Ist `v = n − s = 0`, so ist `V₀ = H` ein `(a₁, a₂)`-invarianter Unterraum von `J`, also `H = 0` und `n = 0`. **Gilt ohne 2 ≠ 0.**

- **Wachstumslemma I und K39a:** Sei `0 ≠ W ⊆ J`, `n₀ = dim W`. Über `L = alg_closure(K(z))` liefert `P₁ = ⟨1, a₁, a₂⟩` einen 3-dimensionalen Raum linearer Abbildungen `W → W·P₁`, deren von `0` verschiedene Elemente nach K35 (`D = 1`) sämtlich injektiv sind. Da die Determinantal-Varietät der nicht-injektiven Abbildungen in `Hom(W, W·P₁)` über `L` die Kodimension `dim(W·P₁) − n₀ + 1` hat (charakteristikfrei), schneidet sie die projektive Ebene `P(P₁) ≅ P²` sicher, falls `dim(W·P₁) − n₀ + 1 ≤ 2`. Also gilt `dim(W·P₁) ≥ n₀ + 2`. Für `s > 0` ist `0 ≠ V₀ ⊆ J` und `V₀·P₁ ⊆ H`, also `n ≥ dim(V₀·P₁) ≥ s + 2`, d. h. `v ≥ 2` (`K39a`). **Gilt ohne 2 ≠ 0.**

- **Wachstumslemma II und K39b:** Sei `W ⊆ H` mit `n₀ = dim W ≥ 2`, `M = W·P₁ ⊆ J`. Angenommen `dim M = n₀ + 2`, also `dim(M/W) = 2`. Betrachte das Matrixbüschel `λ₁φ₁ + λ₂φ₂ : W → M/W` (mit `φ_i(w) = a_i w mod W`) über `L = alg_closure(K(z))`:
  - *Fall 1 (Rang ≤ 1 für ein `(λ₁, λ₂) ≠ (0, 0)`):* Nach Basiswechsel in `⟨a₁, a₂⟩` sei `rk(φ₁) ≤ 1`, also `dim(W + a₁W) = n₀ + 1`. Dann hat `K₁ = {w ∈ W : a₁w ∈ W}` Kodimension `1` in `W`. Da `W` keinen nichttrivialen `a₁`-invarianten Unterraum enthält (K35, `D = 1`), fällt `dim K_r = n₀ − r` exakt um `1` pro Schritt, und es gibt `w ∈ W \ {0}` mit `W = ⟨w, a₁w, ..., a₁^{n₀−1}w⟩` und `M = ⟨w, a₁w, ..., a₁^{n₀}w, a₂w⟩`. Wegen `a₁a₂w = a₂(a₁w) ∈ M` gilt `a₁a₂w = c·a₂w + Σ_{j=0}^{n₀} d_j a₁^j w`. Sei `r = max{j : d_j ≠ 0}` (oder `r = −1`, falls alle `d_j = 0`). Ist `r ≤ 2`, ergibt dies eine nichttriviale Relation vom Grad `≤ 2` auf `w ∈ H`, Widerspruch zu K35 (`D = 2`). Ist `r ≥ 3` (also `n₀ ≥ 4`) oder `d_{n₀} ≠ 0`, multipliziert man mit `a₁^{n₀+1−r}` (da `n₀ + 1 − r ≤ n₀ − 2` für `r ≥ 3` bzw. `= 1` für `r = n₀`, bleibt die linke Seite in `M`) und erhält `a₁^{n₀+1}w ∈ M`, also `a₁(M) ⊆ M`, Widerspruch zu K35 (`D = 1`).
  - *Fall 2 (Rang = 2 für alle `(λ₁, λ₂) ≠ (0, 0)`):* Die Kronecker-Normalform (charakteristikfrei über `L`) hat nur spaltenminimale Blöcke mit Zeilensumme `2`, also entweder einen Block `L₂` (`W = ⟨v₀, v₁, v₂⟩ ⊕ K₀` mit `a₂v₀, a₁v₂, a₁v₀ − a₂v₁, a₁v₁ − a₂v₂ ∈ W`) oder zwei Blöcke `L₁ ⊕ L₁` (mit `a₂u₀, a₁u₁, a₁u₀ − a₂u₁ ∈ W` und analog für `v`). Bei `L₂` folgt aus Kommutativität von `a₁, a₂` direkt `a₂(a₁v₀) = a₁(a₂v₀) ∈ M`, `a₁(a₂v₂) = a₂(a₁v₂) ∈ M` und `a₁(a₁v₀) − a₂(a₂v₂) ∈ M`, sodass `dim(M·P₁) ≤ dim M + 1` — Widerspruch zu Wachstumslemma I für `0 ≠ M ⊆ J`. Bei `L₁ ⊕ L₁` folgt sogar `a₁(M), a₂(M) ⊆ M`, ebenfalls Widerspruch.
  Daher gilt `dim(W·P₁) ≥ dim W + 3`. Für `s ≥ 2` und `W = V₀ ⊆ H` folgt `n ≥ dim(V₀·P₁) ≥ s + 3`, also `v ≥ 3` (`K39b`). **Gilt ohne 2 ≠ 0.**

- **Bewegter Rahmen (T-14 und T-05):** Bei Skalierung mit `s(z) = 1 + z·b₀^(0)` bleibt `K′` unabhängig von `z` (also `∂_z(K′) ⊆ K′`), es gilt `∂_z a_i = c_i`, und für die kanonischen Erzeuger `j_x` von `J` gilt `∂_z j_x = b₀j_x − π(j_x)`, also für jedes `j ∈ J` allgemein `Dj := ∂_z j − b₀j + π(j) ∈ J`.
  - *T-14 (`u(J³₀) ⊆ S`):* Für `j ∈ J³₀` gilt `σ(j) = 0`, also `0 = ∂_z(σ(j)) = Σ a_i(∂_z j_i) + c₁j₁ + c₂j₂ = Σ a_i(Dj_i + b₀j_i − π(j_i)) + Θ(j) = σ(Dj) − u(j)`, somit `u(j) = σ(Dj) ∈ S`. **Gilt ohne 2 ≠ 0.**
  - *T-05 (`dim(S ∩ L₀) = d`):* Die Abbildung `F: S → K^r / (K′ ⊕ Z)`, `σ(j) ↦ Θ(j) mod (K′ ⊕ Z)`, ist ein wohldefinierter Isomorphismus (da `ker σ = J³₀` und `Θ(J³₀) = Z`). Für jedes `j ∈ J³` liegt `σ(j)` in `S ⊆ K′`, also `∂_z(σ(j)) ∈ K′ ⊆ K″`, und `∂_z j_i ∈ K′`, also `Σ a_i(∂_z j_i) ∈ K″`. Aus `∂_z(σ(j)) = Σ a_i(∂_z j_i) + c₁j₁ + c₂j₂` folgt `c₁j₁ + c₂j₂ ∈ K″`. Wegen `Θ(j) = b₀σ(j) + c₁j₁ + c₂j₂` gilt daher `Θ(j) ∈ K″ ⇔ b₀σ(j) ∈ K″ ⇔ σ(j) ∈ L₀`. Folglich bildet `F` den Schnitt `S ∩ L₀` isomorph auf `K″ / (K′ ⊕ Z)` ab; insbesondere gilt `d = dim K″ − k − dim Z = dim(S ∩ L₀) ≥ 0`. **Gilt ohne 2 ≠ 0.**

- **Fehlerpaare:** Aus `D = {(u, w) ∈ K′ × K′ : (b₀u − w)|_Y = 0}` folgt sofort `ker(pr₁|_D) = {(0, w) : w ∈ K′, w|_Y = 0} = 0 × (K′ ∩ K^Ω) = 0 × U`. Mit der Standard-Definition `Q(j) = Σ b_i π(j_i) ∈ K′` gilt für `j ∈ J³₀` wegen `a_i b₀ = b_i − c_i`:
  `b₀u(j) − Q(j) = −(c₁π(j₁) + c₂π(j₂) + b₀Θ(j))`,
  was auf `Y` verschwindet (da `c₁ = c₂ = 0` auf `Y` und `Θ(j) ∈ K^Ω`). Also `(u(j), Q(j)) ∈ D`. **Gilt ohne 2 ≠ 0.**

#### 3. Prüfung der Bausteine „braucht 2 ≠ 0“
- **Kopplung des zweiten Fehlers (T-17 / T-18):** Für `j ∈ ker u ⊆ J³₀` gilt `u(j) = Σ a_i π(j_i) − Σ b_i j_i = 0`. Ableiten nach `z` im bewegten Rahmen (mit `∂_z(π(j_x)) = b₀π(j_x)`, `∂_z b_i = −b₀b_i`, `∂_z j_x = b₀j_x − π(j_x)` und `σ(Dj) = u(j) = 0`, also `Dj ∈ J³₀`) ergibt:
  `0 = ∂_z(u(j)) = [Σ b_i π(j_i) + Σ a_i π(Dj_i)] − [−Σ b_i π(j_i) + Σ b_i Dj_i] = 2·Q(j) + u(Dj)`.
  Bei `char K = 2` verschwindet `2·Q(j)` identisch; es bleibt nur `u(Dj) = 0`, ohne jede Kopplung zwischen `Q(j)` und `im u`. Analog für die gerichtete Fassung T-18. **Korrekt als „braucht 2 ≠ 0“ eingeordnet.**

### Skizze
- **Q18, E2 und Kernungleichung:** Q18 symmetrisiert quadratische Ausdrücke mit `1/2` (bzw. nutzt zweite Ableitungen, bei denen `2·c_i² = 0` in `char 2` wegfällt), und E2 sowie die Kernungleichung bauen auf T-17/T-18 und Q18 auf.
- **DIM1, DIM2, DIM3:** Dimensionsbilanzen aus exakten Sequenzen sind rein linear-algebraisch und damit charakteristikfrei.

### Offen
- **Faserinklusion und Definition von `FE` (Fundstelle: „Was ohne 2 ≠ 0 gilt“, Punkt 6):** `FE` ist im Ausgangsdokument nicht ausgeschrieben. Daher ist aus dem Text allein weder prüfbar, ob `d = 0 ∧ FE ⇒ K^Ω ⊆ K″` ohne `2 ≠ 0` gilt, noch ob `FE` bei den drei Tupeln erfüllt ist.
- **Definition von `DIM2`, `e` und `h*` (Fundstelle: „Was ohne 2 ≠ 0 gilt“, Punkt 1, und Anhang A):** Ohne explizite Definitionen lassen sich `e ≥ 0`, `h* ≥ 0` und `DIM1–DIM3` nicht allein aus dem Dokumenttext herleiten.

---

## Schritt 2: Verschwinden des ersten Fehlers bei `d = 0` und Claudes Vermutung

### Ergebnis
Unter `d = 0` und der Faserinklusion `K^Ω ⊆ K″` verschwinden **ohne `2 ≠ 0`** sowohl `u(J³₀) = 0` als auch `u₁(H) = u₂(H) = 0`. Alle zweiten Fehler `Q(J³₀)` und gerichteten Fehler `w_λ(H)` liegen in `U = K′ ∩ K^Ω`. Claudes Vermutung stimmt exakt: Es gilt `dim U = p − g ≤ g` (mit `U ⊆ D₁` und `dim D₁ = g`); für `g = 0` folgt `U = 0`, sodass sämtliche Brent-Fehler verschwinden, und für `g = 1` gilt `dim U ≤ 1`.

### Nachgerechnet

#### 1. Verschwinden des ersten Fehlers (`u(J³₀) = 0` und `u_i(H) = 0`) ohne `2 ≠ 0`
- **Inklusion `D₁ ⊆ L₀`:** Sei `u ∈ D₁ = pr₁(D)`. Nach Definition von `D = {(u, w) ∈ K′ × K′ : (b₀u − w)|_Y = 0}` existiert ein Partner `w ∈ K′` mit `(b₀u − w)|_Y = 0`. Da `{1, ..., r}` disjunkt in `Y` und `Ω` zerfällt, bedeutet `(b₀u − w)|_Y = 0` genau `b₀u − w ∈ K^Ω`. Mit der Faserinklusion `K^Ω ⊆ K″` (aus `d = 0` und `FE`) folgt `b₀u − w ∈ K″`. Wegen `w ∈ K′ ⊆ K″` ergibt sich:
  `b₀u = (b₀u − w) + w ∈ K″`.
  Da zudem `u ∈ D₁ ⊆ K′` gilt, liegt `u` in `L₀ = {u ∈ K′ : b₀u ∈ K″}`. Also gilt charakteristikfrei:
  `D₁ ⊆ L₀`.

- **Verschwinden von `u(J³₀)`:** Für jedes `j ∈ J³₀` liegt das Fehlerpaar `(u(j), Q(j))` in `D`, also `u(j) ∈ pr₁(D) = D₁ ⊆ L₀`. Gleichzeitig gilt nach Lean T-14 (ohne `2 ≠ 0`) `u(j) ∈ S`. Damit folgt `u(J³₀) ⊆ S ∩ L₀`. Nach Lean T-05 (ohne `2 ≠ 0`) ist `dim(S ∩ L₀) = d`. Für `d = 0` folgt `S ∩ L₀ = 0` und damit:
  `u(J³₀) = 0` (also `u(j) = 0` für alle `j ∈ J³₀`).

- **Verschwinden von `u₁(H)` und `u₂(H)`:** Für beliebiges `h ∈ H` liegen `a₁h` und `a₂h` in `J`. Setze `j^(1)(h) = (−a₁h, h, 0) ∈ J³` und `j^(2)(h) = (−a₂h, 0, h) ∈ J³`. Wegen `a₀ = 1` gilt `σ(j^(i)(h)) = −a_i h + a_i h = 0`, also `j^(i)(h) ∈ J³₀` für `i = 1, 2`. Weiter ist `Θ(j^(i)(h)) = b₀(−a_i h) + b_i h = (b_i − a_i b₀)h = c_i h`, und Auswerten von `u` liefert:
  `u(j^(i)(h)) = π(−a_i h) + a_i π(h) − c_i h = −(π(a_i h) − a_i π(h) + c_i h) = −u_i(h)`.
  Aus `u(J³₀) = 0` folgt daher ohne `2 ≠ 0`:
  `u₁(h) = 0` und `u₂(h) = 0` für alle `h ∈ H`, sowie `u_λ(h) = λ₁u₁(h) + λ₂u₂(h) = 0` für jede Richtung `λ = (λ₁, λ₂)`.

#### 2. Lage der zweiten Fehler `Q(J³₀)` und der gerichteten Fehler `w_λ(H)`
- **Lage von `Q(J³₀)`:** Für jedes `j ∈ J³₀` liegt `(u(j), Q(j))` in `D`. Mit `u(j) = 0` gilt `(0, Q(j)) ∈ D`, d. h. `(0, Q(j)) ∈ ker(pr₁|_D) = 0 × U` mit `U = K′ ∩ K^Ω`. Also:
  `Q(J³₀) ⊆ U`.

- **Lage von `w_λ(H)`:** Nach `D2*` gilt für jedes `h ∈ H` und jede Richtung `λ = (λ₁, λ₂)`:
  `b₀u_λ(h) − w_λ(h) = c_λ(π(h) + b₀h)`.
  Auf `Y` gilt `c₁ = c₂ = 0`, somit `c_λ = λ₁c₁ + λ₂c₂ = 0`, also `(b₀u_λ(h) − w_λ(h))|_Y = 0`. Da `u_λ(h), w_λ(h) ∈ K′` gilt, liegt `(u_λ(h), w_λ(h))` in `D`. Wegen `u_λ(h) = 0` folgt `(0, w_λ(h)) ∈ D` und damit:
  `w_λ(H) ⊆ U`.
  Zusätzlich liefert `D2*` mit `u_λ(h) = 0` sofort `w_λ(h) = −c_λ(π(h) + b₀h)`. Da `c_λ|_Y = 0` ist, hängt `w_λ(h)` nur von `(π(h) + b₀h)|_Ω = ψ(h)` ab; insbesondere gilt `w_λ(H_e) = 0` für `H_e = ker ψ` und `dim w_λ(H) ≤ rk ψ = b_e`.

#### 3. Beweis von Claudes Vermutung: `dim U = p − g ≤ g` und Verschwinden aller Brent-Fehler bei `g = 0`
- **Exakte Dimensionsformel `dim U = p − g`:**
  - `dim K′ = k = r − 3m`.
  - Aus `g = k − dim S` folgt `dim S = k − g`. Da `σ : J³ → S` surjektiv mit Kern `J³₀` und `dim J³ = 3m` ist, gilt `dim J³₀ = 3m − (k − g) = 3m − k + g`. Wegen Injektivität von `Θ` auf `J³` folgt:
    `dim Z = dim Θ(J³₀) = 3m − k + g`.
  - Aus `D1: p + |Y| = 2k` folgt `|Y| = 2k − p`. Mit `|Y| + |Ω| = r = k + 3m` ergibt sich:
    `dim K^Ω = |Ω| = (k + 3m) − (2k − p) = 3m − k + p`.
  - Wie in Schritt 1 gezeigt, liegt `Z` stets in `K″` (für `j ∈ J³₀` ist `Θ(j) = c₁j₁ + c₂j₂ = ∂_z(σ(j)) − Σ a_i(∂_z j_i) ∈ K″`). Zusammen mit `K′ ⊆ K″` und `K′ ∩ Z = 0` gilt `K′ ⊕ Z ⊆ K″`. Aus `d = dim K″ − k − dim Z` und `d = 0` folgt `dim K″ = k + dim Z = dim(K′ ⊕ Z)`, also `K″ = K′ ⊕ Z`.
  - Die Faserinklusion `K^Ω ⊆ K″ = K′ ⊕ Z` zusammen mit `Z ⊆ K^Ω` und `U = K′ ∩ K^Ω` liefert die direkte Zerlegung:
    `K^Ω = U ⊕ Z`.
    (Denn jedes `x ∈ K^Ω` schreibt sich eindeutig als `x = u + z` mit `u ∈ K′`, `z ∈ Z ⊆ K^Ω`, also `u = x − z ∈ K′ ∩ K^Ω = U`.)
  - Daraus folgt direkt:
    `dim U = dim K^Ω − dim Z = (3m − k + p) − (3m − k + g) = p − g`.

- **Beweis der Ungleichung `dim U = p − g ≤ g`:**
  - Einerseits ergibt die Dimensionsformel für `pr₁ : D → D₁` mit `ker(pr₁|_D) = 0 × U` und `dim D = p`:
    `dim D₁ = p − dim U = p − (p − g) = g`.
  - Andererseits liegt jedes `u ∈ U = K′ ∩ K^Ω` in `K′` und erfüllt `u|_Y = 0`. Setzt man `w = 0 ∈ K′`, so gilt `(b₀u − 0)|_Y = b₀|_Y · u|_Y = 0`, also `(u, 0) ∈ D`, d. h. `u = pr₁(u, 0) ∈ D₁`. Damit gilt (sogar ohne `d = 0` oder `FE`):
    `U ⊆ D₁`.
  - Dimensionsvergleich ergibt `dim U ≤ dim D₁`, also:
    `dim U = p − g ≤ g` (und `dim(D₁ / U) = 2g − p ≥ 0`).

- **Spezialisierung auf `g = 0` und `g = 1`:**
  - Für `g = 0` erzwingt `0 ≤ dim U = p − g ≤ g = 0` sofort `U = 0` (sowie `p = 0`, `D = 0`). Da `u(J³₀) = 0`, `u_i(H) = 0`, `Q(J³₀) ⊆ U` und `w_λ(H) ⊆ U` gelten, verschwinden für `g = 0` **sämtliche Brent-Fehler** (`u(j) = 0`, `Q(j) = 0`, `u_i(h) = 0`, `w_λ(h) = 0`).
  - Für `g = 1` gilt `0 ≤ dim U = p − 1 ≤ 1`: Entweder ist `p = 1` (dann `U = 0` und alle Brent-Fehler verschwinden ebenfalls), oder `p = 2` (dann `dim U = 1` und `U = D₁`, sodass `Q(J³₀)` und `w_λ(H)` in einem 1-dimensionalen Raum `U` liegen).

### Skizze
- Für die beiden Tupel `(3, 0, 0, 0, 1, 6, 3)` und `(4, 0, 0, 0, 0, 6, 2)` mit `g = 0` sind alle Brent-Fehler exakt `0`. Für `(3, 1, 0, 0, 0, 7, 4)` mit `g = 1` gilt `dim U ≤ 1`, sodass alle zweiten Fehler `Q(J³₀)` und `w_λ(H)` höchstens einen 1-dimensionalen Unterraum von `U ⊆ K′ ∩ K^Ω` aufspannen.

### Offen
- Die Faserinklusion `K^Ω ⊆ K″` setzt neben `d = 0` die Bedingung `FE` voraus, deren explizite Definition extern im Projekt geprüft werden muss.
- Der Nachweis `w_λ(H) ⊆ U` nutzt `(u_λ(h), w_λ(h)) ∈ D` und setzt voraus, dass `w_λ(h) ∈ K′` für alle `h ∈ H` im Projektbestand gesichert ist.

---

## Schritt 3: Quadratische Nullrelationen und direkte `s`-Schranken in Charakteristik 2

### Hauptergebnis
Die fehlende `1/2`-Symmetrisierung lässt sich bei `d = 0` vollständig umgehen. Über die Injektivität von `Θ`, `D2*` und `u_i(H) = 0` erhält man ohne zweites Ableiten und ohne Faktor `2` eine exakte quadratische Fehleridentität für alle Elemente von `V₀` sowie (mit der Standardformel für `Q`) für ganz `K₂(H)`. Sie liefert direkt ohne den Umweg über `dim K₂(H) ≤ 9` bzw. `≤ 16` scharfe Schranken an `s = dim V₀`:
- Bei `U = 0` (insbesondere `g = 0`): **`s = 0`** (`V₀ = 0`).
- Bei `dim U = 1` (einziger verbleibender Fall bei `g = 1`): **`s ≤ 1`** (und schon über ein Zweizeilen-Argument `s ≤ 2`).
- Allgemein bei `dim U = q`: **`s ≤ 2q ≤ 2g`**.

### Nachgerechnet

Alle folgenden Beweise gelten in beliebiger Charakteristik (ohne `2 ≠ 0`) unter den Voraussetzungen aus Schritt 2: `u(J³₀) = 0`, `u₁(H) = u₂(H) = 0` und `w₁(H), w₂(H), Q(J³₀) ⊆ U = K′ ∩ K^Ω`.

#### 1. Lemma L1 (Lineare `c`-Unabhängigkeit auf `H` über `Θ`-Injektivität)
Für alle `h₁, h₂ ∈ H` gilt:
`c₁h₁ + c₂h₂ = 0 ⇒ h₁ = h₂ = 0`.

*Beweis:* Da `h₁, h₂ ∈ H` gilt, liegen `a₁h₁` und `a₂h₂` in `J`, also auch `j₀ := −a₁h₁ − a₂h₂ ∈ J`. Setze `j := (j₀, h₁, h₂) ∈ J³`. Es gilt:
- `σ(j) = j₀ + a₁h₁ + a₂h₂ = 0`,
- `Θ(j) = b₀(−a₁h₁ − a₂h₂) + b₁h₁ + b₂h₂ = (b₁ − a₁b₀)h₁ + (b₂ − a₂b₀)h₂ = c₁h₁ + c₂h₂ = 0`.
Da `Θ` auf `J³` injektiv ist, folgt `j = 0`, also `h₁ = h₂ = 0`.

*Folgerung (Quadratische `c`-Injektivität):* Für jedes `h ∈ H` und jedes `i ∈ {1, 2}` gilt:
`c_i²h = 0 ⇒ h = 0`.
Denn an jeder Stelle `t ∈ {1, ..., r}` impliziert `c_i(t)²h(t) = 0` im Körper `K(z)` sofort `c_i(t)h(t) = 0`, also `c_i h = 0` und nach L1 (mit dem anderen Summanden `0`) `h = 0`.

#### 2. Lemma L2 (Rangschranke `b_e ≤ dim U`)
Es gilt `b_e = dim(H / H_e) ≤ dim U` (und damit `b_e ≤ g`).

*Beweis:* Setze `q := dim U`.
- Ist `q = 0` (also `U = 0`), so gilt `w₁(h) = w₂(h) = 0` für alle `h ∈ H`. Nach `D2*` mit `u_i(h) = 0` folgt `c₁(t)·ψ(h)(t) = c₂(t)·ψ(h)(t) = 0` für alle `t ∈ Ω`. Da an jeder Rang-zwei-Stelle `t ∈ Ω` mindestens eine der Zahlen `c₁(t), c₂(t)` ungleich `0` ist, folgt `ψ(h) = 0` für alle `h ∈ H`, also `H_e = H` und `b_e = 0 = q`.
- Ist `q ≥ 1`, so wähle eine Basis `u₁, ..., u_q` von `U ⊆ K(z)^Ω`. Die zugehörige `q × |Ω|`-Matrix hat Rang `q`, besitzt also `q` linear unabhängige Spalten an Stellen `T = {t₁, ..., t_q} ⊆ Ω`. Damit ist die Einschränkungsabbildung `U → K(z)^T`, `u ↦ u|_T`, injektiv.
  Betrachte die lineare Abbildung `L : H → K(z)^T`, `L(h) := ψ(h)|_T`. Für jedes `h ∈ ker L` gilt `ψ(h)(t) = 0` für alle `t ∈ T`, also nach `D2*` (mit `u_i(h) = 0`):
  `w_i(h)(t) = −c_i(t)·ψ(h)(t) = 0` für alle `t ∈ T` und `i ∈ {1, 2}`.
  Wegen `w_i(h) ∈ U` und Injektivität von `u ↦ u|_T` folgt `w₁(h) = w₂(h) = 0` auf ganz `Ω`, und wieder wegen `(c₁(t), c₂(t)) ≠ (0, 0)` auf `Ω` folgt `ψ(h) = 0`, also `h ∈ ker ψ = H_e`.
  Somit gilt `ker L ⊆ H_e` und daher:
  `b_e = dim(H / H_e) ≤ dim(H / ker L) ≤ |T| = q = dim U`.

#### 3. Lemma L3 (Quadratische `V₀`-Identität ohne `1/2` und ohne explizite `Q`-Formel)
Für jedes `h ∈ V₀` und alle `i, k ∈ {1, 2}` gilt (ausschließlich aus den Formeln `u_k(h) = 0` und `D2*` in Anhang A):
`c_i c_k h = w_i(a_k h) − a_k w_i(h)` (in `char K = 2`: `c_i c_k h = w_i(a_k h) + a_k w_i(h)`).
Insbesondere gilt für jedes `h ∈ V₀ ∩ H_e` (wo `w₁(h) = w₂(h) = 0` ist):
`c₁²h = w₁(a₁h) ∈ U`, `c₁c₂h = w₁(a₂h) = w₂(a₁h) ∈ U`, `c₂²h = w₂(a₂h) ∈ U`.

*Beweis:* Da `h ∈ V₀` liegt, gehören sowohl `h` als auch `a_k h` zu `H`.
- `D2*` angewandt auf `a_k h ∈ H` in Richtung `i` (mit `u_i(a_k h) = 0`) liefert:
  `−w_i(a_k h) = c_i(π(a_k h) + b₀a_k h)`.
- Aus `u_k(h) = π(a_k h) − a_k π(h) + c_k h = 0` folgt `π(a_k h) = a_k π(h) − c_k h`.
- Einsetzen ergibt:
  `−w_i(a_k h) = c_i(a_k π(h) − c_k h + b₀a_k h) = a_k·[c_i(π(h) + b₀h)] − c_i c_k h`.
- `D2*` angewandt auf `h ∈ H` in Richtung `i` (mit `u_i(h) = 0`) liefert `c_i(π(h) + b₀h) = −w_i(h)`.
- Einsetzen ergibt `−w_i(a_k h) = −a_k w_i(h) − c_i c_k h`, also `c_i c_k h = w_i(a_k h) − a_k w_i(h)`.

*Warum das Hindernis „2 = 0“ entfällt:* In `char K = 2` vernichtet das zweifache Ableiten nach `z` einer quadratischen Relation die Terme `a₁²` und `a₂²` (wegen `∂_z(a_i²) = 2a_i c_i = 0`). Die Kombination aus `D2*` (erste Faserrelation auf `a_k h`) und `u_k(h) = 0` extrahiert den quadratischen Term `c_i c_k h` direkt ohne zweite Ableitung und ohne Faktor `2`.

#### 4. Satz (Direkte Schranken an `s = dim V₀`)
- **Allgemeine Schranke (`s ≤ 2·dim U ≤ 2g`):** Nach L3 bildet `h ↦ c₁²h` den Raum `V₀ ∩ H_e` linear nach `U` ab; nach L1 (Folgerung) ist diese Abbildung injektiv. Also gilt `dim(V₀ ∩ H_e) ≤ dim U`. Zusammen mit L2 folgt:
  `s = dim V₀ = dim(V₀ ∩ H_e) + dim(V₀ / (V₀ ∩ H_e)) ≤ dim U + b_e ≤ 2·dim U ≤ 2g`.
- **Fall `U = 0` (insbesondere `g = 0`):** Sofort **`s = 0`** (`V₀ = 0`).
- **Verschärfung für `dim U = 1` (`s ≤ 1`):** Sei `U = ⟨u₀⟩` mit `u₀ ≠ 0`. Angenommen, es gibt `0 ≠ h ∈ V₀ ∩ H_e`. Nach L3 existieren Skalare `α, β, γ ∈ K(z)` mit:
  `c₁²h = αu₀`, `c₁c₂h = βu₀`, `c₂²h = γu₀`.
  Nach L1 (Folgerung) sind `c₁²h ≠ 0` und `c₂²h ≠ 0`, also `α ≠ 0` und `γ ≠ 0`. Betrachte den Vektor
  `v := (βc₁ − αc₂)h = c₁(βh) + c₂(−αh)`
  koordinatenweise an jeder Stelle `t ∈ {1, ..., r}`:
  - Für `t ∈ Y` ist `c₁(t) = c₂(t) = 0`, also `v(t) = 0`.
  - Für `t ∈ Ω` mit `c₁(t) ≠ 0` gilt `c₁(t)·v(t) = β(c₁(t)²h(t)) − α(c₁(t)c₂(t)h(t)) = (βα − αβ)u₀(t) = 0`, also `v(t) = 0`.
  - Für `t ∈ Ω` mit `c₁(t) = 0` folgt `αu₀(t) = c₁(t)²h(t) = 0`, wegen `α ≠ 0` also `u₀(t) = 0`, damit `c₂(t)²h(t) = γu₀(t) = 0`; da `t ∈ Ω` und `c₁(t) = 0` gilt, ist `c₂(t) ≠ 0`, also `h(t) = 0` und somit `v(t) = 0`.
  Folglich gilt `c₁(βh) + c₂(−αh) = 0` überall. Da `βh, −αh ∈ H` liegen, liefert L1 sofort `βh = 0` und `−αh = 0`; wegen `α ≠ 0` folgt `h = 0`, Widerspruch.
  Daher gilt `V₀ ∩ H_e = 0`, und mit L2 folgt:
  **`s = dim V₀ = dim(V₀ / (V₀ ∩ H_e)) ≤ b_e ≤ 1`.**

#### 5. Allgemeine Identität auf `K₂(H)` (in `char K = 2`, mit `Q(j) = Σ b_i π(j_i)`)
Sei `R = (h₀, h₁, h₂, h₁₁, h₁₂, h₂₂) ∈ K₂(H)`, also
`h₀ + a₁h₁ + a₂h₂ + a₁²h₁₁ + a₁a₂h₁₂ + a₂²h₂₂ = 0`.
Setze `j(R) := (h₀ + a₁h₁ + a₂h₂, a₁h₁₁ + a₂h₁₂, a₂h₂₂) ∈ J³`. Dann gilt `σ(j(R)) = 0`, also `j(R) ∈ J³₀`. Aus `u(j(R)) = 0` und `b₀u(j) − Q(j) = −c₁(π(j₁) + b₀j₁) − c₂(π(j₂) + b₀j₂)` folgt mit `π(a_i h) + b₀a_i h = a_i(π(h) + b₀h) + c_i h` (in `char 2`) und `D2*`:
`c₁²h₁₁ + c₁c₂h₁₂ + c₂²h₂₂ = Q(j(R)) + a₁w₁(h₁₁) + a₂w₁(h₁₂) + a₂w₂(h₂₂)`.

- Die `V₀`-Identitäten in L3 sind genau die Spezialfälle dieser Gleichung für die kanonischen `V₀`-Relationen `(0, a₁h, 0, h, 0, 0)`, `(0, a₂h, 0, 0, h, 0)` und `(0, 0, a₂h, 0, 0, h)` in `K₂(H)`.
- Für `U = 0` verschwindet die rechte Seite identisch, sodass die Projektion `π₂ : K₂(H) → H³`, `R ↦ (h₁₁, h₁₂, h₂₂)`, im Raum
  `Q_H := {(h₁₁, h₁₂, h₂₂) ∈ H³ : c₁²h₁₁ + c₁c₂h₁₂ + c₂²h₂₂ = 0}`
  landet (mit `ker π₂ = K₁(H)`, `dim K₁(H) = 3n − dim(HP₁) = 2s + Δ_H`). Da `K(z)` unendlich ist, existiert nach Basiswechsel in `⟨a₁, a₂⟩` ein `c₁` ohne Nullstelle auf `Ω`; Multiplikation mit `c₁` ist dann auf `K^Ω` injektiv, also `dim(c₁²H + c₁c₂H) = dim(c₁H + c₂H) = 2n` (nach L1) und daher:
  `dim Q_H = 3n − dim(c₁²H + c₁c₂H + c₂²H) ≤ 3n − 2n = n`.

### Skizze
- Die Schranken `s = 0` (bei `g = 0`) und `s ≤ 1` (bei `g = 1`) greifen für `m = 14, r = 68` unmittelbar, weil dort `x = 4` und `n = 6 + g` in allen drei Tupeln `s ≥ 2` erzwingen.
- In der Sprache des Matrixbüschels `(c₁, c₂) : H → K^Ω` bedeutet `c₁H ∩ c₂H = 0` aus L1 genau, dass es keine spaltenminimalen Kronecker-Blöcke `L₀` oder `L₁` gibt; `dim Q_H` zählt genau die Zahl der `L₂`-Blöcke (Syzygien vom Grad 2) und ist daher `≤ n`.

### Offen
- Eine allgemeine scharfe Schranke an `dim K₂(H)` bei `s = 0` in `char K = 2` (wie sie für kleinere `m`, etwa `m = 9, r = 44`, benötigt würde) bleibt hier offen, wird aber für `⟨3,2,14⟩` dank der `V₀`-Spezialisierung gar nicht mehr gebraucht.

---

## Schritt 4: Anwendung auf die drei Tupel von `⟨3,2,14⟩`

### Ergebnis
**Alle drei Tupel sind ausgeschlossen**, ohne dass `2 ≠ 0` oder eine Schranke an `dim K₂(H)` benötigt wird. Der direkte Widerspruch entsteht bereits zwischen der Dimensionsbilanz (`s = 2 + 2g + 3e + h* ≥ 2 + 2g`) und der in Schritt 3 bewiesenen charakteristikfreien Schranke `s ≤ 2·dim U ≤ 2g` (bzw. `s = 0` für `g = 0` und `s ≤ 1` für `g = 1`).

### Nachgerechnet

#### 1. Einzelprüfung der drei Tupel `(v, g, d, e, h*, n, s)` für `m = 14, r = 68`

| Tupel `(v, g, d, e, h*, n, s)` | `d`, `g` | `dim U = p − g` (Schritt 2) | Obere Schranke an `s` (Schritt 3) | Tatsächliches `s` | Befund |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `(3, 0, 0, 0, 1, 6, 3)` | `d = 0, g = 0` | `dim U = 0` (`p = 0`) | `s = 0` | `s = 3` | **Ausgeschlossen** (`3 > 0`) |
| `(4, 0, 0, 0, 0, 6, 2)` | `d = 0, g = 0` | `dim U = 0` (`p = 0`) | `s = 0` | `s = 2` | **Ausgeschlossen** (`2 > 0`) |
| `(3, 1, 0, 0, 0, 7, 4)` | `d = 0, g = 1` | `dim U ≤ 1` (`p ∈ {1, 2}`) | `s ≤ 1` (allgemein `s ≤ 2`) | `s = 4` | **Ausgeschlossen** (`4 > 1`, schon `4 > 2`) |

#### 2. Vereinheitlichter Widerspruch für `m = 14, r = 68` (mit `d = 0`)
- Aus `DIM1` (`v + g + 2d + 2e + h* = 4`) und `DIM3` (`n = 6 + g + d + e`) folgt mit `s = n − v` allgemein:
  `s = 2 + 2g + 3d + 3e + h*`.
- Wegen `s ≥ 2` liefert `K39b` (ohne `2 ≠ 0`) sofort `v ≥ 3`, und `DIM1` erzwingt `d = 0` und `e = 0`.
- Damit gilt für jedes verbleibende Tupel:
  `s = 2 + 2g + h* ≥ 2 + 2g`.
- Dagegen liefern Schritt 2 (`d = 0 ∧ FE ⇒ dim U = p − g ≤ g` und `u_i(H) = 0, w_i(H) ⊆ U`) und Schritt 3 (Lemma L1–L3 ohne `2 ≠ 0`):
  `s ≤ dim U + b_e ≤ 2·dim U ≤ 2g`.
- Zusammen ergibt sich `2 + 2g ≤ s ≤ 2g`, also `2 ≤ 0` — Widerspruch in jedem der drei Fälle (die Verschärfung `s ≤ 1` bei `dim U = 1` wird dafür nicht einmal benötigt).

#### 3. Vergleich mit dem ursprünglichen Weg über `dim K₂(H)`
Die Zielschranken (`dim K₂(H) ≤ 9` bei `n = 6, g = 0` bzw. `dim K₂(H) ≤ 16` bei `n = 7, g = 1`) werden für den Ausschluss gar nicht mehr gebraucht. Der Beweisweg für alle drei Tupel kommt vollständig ohne `HP₂ ⊆ S`, ohne die allgemeine Formel für `Q(j)` und ohne Kronecker-Normalform auf `K₂(H)` aus und benutzt nach Schritt 2 nur noch:
1. Injektivität von `Θ` auf `J³` (Lemma L1),
2. `D2*` mit `u_i(H) = 0` und `w_i(H) ⊆ U` (Lemma L2 und L3),
3. die Definition `V₀ = {h ∈ H : a₁h, a₂h ∈ H}` und `u_k(h) = π(a_k h) − a_k π(h) + c_k h`.

### Skizze
- Der hohe `s`-Boden bei `m = 14, r = 68` (`x = 4 ⇒ s ≥ 2 + 2g`) sorgt dafür, dass die `V₀`-Schranke `s ≤ 2g` allein genügt. Bei kleineren `m` mit gleichem `x = 4` (wie in der `m = 9, r = 44`-Fallliste im Anhang) treten dagegen Tupel mit `d = 0, g = 0, s = 0` oder `d = 0, g = 1, s = 1` auf, bei denen man zusätzlich eine schärfere `K₂(H)`-Schranke bräuchte.

### Offen
- **Externe Voraussetzungen für die Lean-Formalisierung:**
  1. Gültigkeit von `FE` bei `e = 0` und Charakteristikfreiheit der Faserinklusion (`d = 0 ∧ FE ⇒ K^Ω ⊆ K″`).
  2. Explizites Lemma `w_i(H) ⊆ K′` (bzw. `(u_i(h), w_i(h)) ∈ D`) ohne `2 ≠ 0`.
  3. Charakteristikfreiheit von `DIM1`, `DIM3` und `d, e, h* ≥ 0`.

---

## Schritt 5: Fazit

### Nachgerechnet
Ja, unter den im Dokument als charakteristikfrei geführten Bausteinen gilt `R(⟨3,2,14⟩) ≥ 69` auch in Charakteristik 2, da alle drei verbliebenen Tupel mit `d = 0` direkt an der Ungleichungskette `2 + 2g ≤ s ≤ 2·dim U ≤ 2g` scheitern. Die eigentliche char-2-Lücke (fehlende `1/2`-Symmetrisierung und T-17/T-18) wird dabei vollständig umgangen, weil `c_i c_k h = w_i(a_k h) − a_k w_i(h)` auf `V₀` ohne Faktor `2` allein aus `u_i(H) = 0`, `D2*`, `w_i(H) ⊆ U` und der Injektivität von `Θ` folgt.

### Skizze
Der Beweisgang ist damit überraschend kurz und direkt Lean-tauglich, weil der hohe `s`-Boden bei `m = 14` den gesamten Umweg über `Q18`, `E2` und scharfe Schranken an `dim K₂(H)` überflüssig macht.

### Offen
Der schwächste Schritt ist die im Dokument nur vorausgesetzte Faserinklusion (`d = 0` und `FE ⇒ K^Ω ⊆ K″`), da `FE` im Text nicht definiert ist und daher weder ihr Zutreffen auf die drei Tupel noch ihre Unabhängigkeit von `2 ≠ 0` intern nachgerechnet werden konnte. Für einen abgesicherten Gesamtbeweis müssen im Lean-Bestand daneben noch der Frobenius-Zusatz in `K35` (für rein gerade Polynome), die Zugehörigkeit `w_i(H) ⊆ K′` sowie die Charakteristikfreiheit von `DIM1`, `DIM3` und der Nichtnegativität von `d, e, h*` verifiziert werden.