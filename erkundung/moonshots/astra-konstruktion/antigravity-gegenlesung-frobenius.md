Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Der Frobenius-Schritt

**Autor:** Antigravity (Gemini 4 Helium)  
**Auftrag:** `erkundung/moonshots/astra-konstruktion/auftrag-antigravity-gegenlesung-frobenius.md`  
**Gegenstand:** Ausschließlich Schritt 2 („Der Frobenius-Schnitt beschränkt den ganzen Raum zugleich“) in `erkundung/moonshots/astra-konstruktion/chatgpt-333-koerperabstand-frobenius.md` im Rahmen von `erkundung/fable-333-plus-eins.md` §1, in der von Dot präzisierten Lesart.

## Urteil

**Urteil: trägt.**  
**Erste Lücke:** keine.

In der präzisierten Lesart trägt Schritt 2 für jede Primzahlpotenz `q ≥ 2` ohne Einschränkung an `x₀, x₁ ∈ F³` oder an die Lage von `η, η′` zum neuen Schnitt `p′ = p^{[q]}`. Alle drei Teilfragen sind mit „ja“ zu beantworten:

1. Die koordinatenweise Gleichung `a_{p′}(x₀^{[q]}) · b(η′) = a_{p′}(x₁^{[q]}) · b(η)` gilt tatsächlich allein deshalb, weil die linken Faktoren `α_t` über `F_q` definiert sind (Frobenius wird nicht auf `b(η)` oder `b(η′)` angewandt; es wird auch nicht durch `f` geteilt).
2. Aus der vollen (ungekürzten) Brent-Identität folgt `x₀^{[q]} ⊗ p′η′ = x₁^{[q]} ⊗ p′η` und daraus `p′η = 0` (sowie `p′η′ = 0`), ohne dass `η` oder `η′` im Kern von `p′` liegen müssen.
3. Wegen `pη = p′η = 0` und der linearen Unabhängigkeit von `p` und `p′` über `F = F_q(z₁, z₂)` bleibt `η` auf einen `m`-dimensionalen Unterraum von `U` beschränkt; wegen der Injektivität von `w ↦ η` auf `J` folgt `dim_F D_{q−1} ≤ m`.

Es gibt lediglich kurze, selbstverständliche Einzeiler-Begründungen, die in Dots verkürzter Darstellung nicht ausgeschrieben sind (lineare Unabhängigkeit von `x₀^{[q]}, x₁^{[q]}` über `F`, Unabhängigkeit von `p, p′` über `F`, Injektivität von `w ↦ η` und eine Notationsüberschneidung bei `D_j`). Sie werden unten vollständig hergeleitet und stellen keine Lücken dar.

---

## Rahmen (übernommen)

**übernommen (Quelle: `erkundung/fable-333-plus-eins.md` §1).** Für `K = F_q` (mit Primzahlpotenz `q = p₀^k`, `k ≥ 1`) besteht eine Zerlegung von `⟨3,3,m⟩` der Länge `r` aus Linearformen `α_t` auf `F_q^{3×3}`, `β_t` auf `F_q^{3×m}` und Matrizen `C_t ∈ F_q^{3×m}` mit

```text
AB = Σ_{t=1}^r α_t(A) β_t(B) C_t.
```

Es sei `F = F_q(z₁, z₂)`, `X = F³` (Spalten), `Y = F^m` (Spalten), `p = (1, z₁, z₂) ∈ (F³)*` (Zeile), `T = p^⊥ = span_F(τ₁, τ₂)` mit `τ_j = e_{j+1} − z_j e₁`, `U = T ⊗_F Y` (`dim_F U = 2m`). Ein `η = τ₁ ⊗ y₁ + τ₂ ⊗ y₂ ∈ U` entspricht der Matrix `B_η = τ₁ y₁ᵀ + τ₂ y₂ᵀ ∈ F^{3×m}` mit `p B_η = 0`. Es gilt:

- `a_{p̃}(x)_t := α_t(x p̃)` für `x ∈ X`, `p̃ ∈ (F³)*` (in §1: `a(x) = a_p(x)`),
- `b(η)_t := β_t(B_η)`,
- `W(c) := Σ_{t=1}^r c_t C_t ∈ F^{3×m} ≅ X ⊗_F Y`,
- `x₀, x₁, x₂` ist eine Basis von `X` mit `u = a_p(x₀)` ohne Nullkoordinate,
- `J = u ⊙ b(U)`, wobei `b : U → F^r` nach `(E2)` injektiv ist,
- `C₀ = {v ∈ J : q₁^α q₂^β ⊙ v ∈ J für alle α + β ≤ 1}` mit `q_i = a_p(x_i)/u`.

In Schritt 1 von `erkundung/moonshots/astra-konstruktion/chatgpt-333-koerperabstand-frobenius.md` wird `f = a_p(x₁)/u` mit von `x₀` unabhängigem `x₁ ∈ X` gewählt (verlängerbar zu einer Basis `x₀, x₁, x₂`, also `f = q₁ ∈ 𝒜`) und `D_j = {w : f^i w ∈ C₀ für 0 ≤ i ≤ j}` gesetzt.

*(Notationshinweis: In `fable-333-plus-eins.md` §1 bezeichnet `D_k ⊆ U` die zweidimensionale Kette mit `C_k = u ⊙ b(D_k)`; in Dots Text steht `D_j ⊆ C₀ ⊆ J` für die eindimensionale Kette zu `f`. Für Schritt 2 wird nur verwendet, dass `w ∈ D_{q−1}` sowohl `w ∈ C₀` als auch `f^{q−1}w ∈ C₀` liefert.)*

---

## Schrittweise Prüfung von Schritt 2

### 1. Zugehörigkeit von `w` und `f^q w` zu `J` und Übergang zu `b(η′) = f^q ⊙ b(η)`

**hergeleitet.** Sei `w ∈ D_{q−1}`. Da `q ≥ 2` eine Primzahlpotenz ist, gilt `0 ≤ q − 1`, also liegen `w = f^0 w` und `f^{q−1} w` in `C₀`.

- Aus `w ∈ C₀ ⊆ J = u ⊙ b(U)` folgt `w = u ⊙ b(η)` für ein `η ∈ U`.
- Aus `f^{q−1} w ∈ C₀` und `f = q₁ ∈ 𝒜` folgt nach Definition von `C₀` auch `f^q w = q₁ ⊙ (f^{q−1} w) ∈ J = u ⊙ b(U)`, also `f^q w = u ⊙ b(η′)` für ein `η′ ∈ U`.
- Einsetzen von `w = u ⊙ b(η)` liefert koordinatenweise für jedes `t ∈ {1, …, r}`:
  ```text
  u_t · b(η′)_t = f_t^q · u_t · b(η)_t.
  ```
- Weil `u_t = a_p(x₀)_t ≠ 0` für alle `t` gilt, darf durch `u_t` gekürzt werden:
  ```text
  b(η′)_t = f_t^q · b(η)_t = (a_p(x₁)_t / a_p(x₀)_t)^q · b(η)_t.
  ```
- Multiplikation mit `a_p(x₀)_t^q` ergibt für alle `t`:
  ```text
  a_p(x₀)_t^q · b(η′)_t = a_p(x₁)_t^q · b(η)_t.
  ```
  Dabei wird nirgends durch `f_t` oder `a_p(x₁)_t` geteilt: Ist `f_t = 0`, so sind `b(η′)_t = 0` und `a_p(x₁)_t^q = 0`, und beide Seiten sind `0`.

*(Hinweis zur Übernahme aus Schritt 1: Es muss derselbe Vektor `u = a_p(x₀)` ohne Nullkoordinate wie in der Definition von `C₀` verwendet werden; eine etwaige Nullkoordinate von `f` stört auch hier nicht.)*

### 2. Frobenius-Wechsel auf der linken Seite (Teilfrage 1)

**hergeleitet.** Für jedes `t` hat die Linearform `α_t` auf `F_q^{3×3}` Koeffizienten `c_{t,ij} ∈ F_q`, sodass nach `F`-linearer Erweiterung für alle `x = (x^{(1)}, x^{(2)}, x^{(3)})ᵀ ∈ F³` und `p = (p^{(1)}, p^{(2)}, p^{(3)}) ∈ (F³)*` gilt:

```text
a_p(x)_t = α_t(xp) = Σ_{i,j=1}^3 c_{t,ij} · x^{(i)} · p^{(j)}.
```

Da `F = F_q(z₁, z₂)` die Charakteristik `p₀` besitzt und `q = p₀^k` ist, ist der iterierte Frobenius-Endomorphismus `Φ : F → F`, `c ↦ c^q`, ein Ringhomomorphismus, der ganz `F_q` punktweise fixiert (`c^q = c` für alle `c ∈ F_q`). Daher gilt für jedes `x ∈ F³` (auch wenn `x` von `z₁, z₂` abhängt, was für `x₀` über endlichem `F_q` in der Regel nötig ist):

```text
a_p(x)_t^q = (Σ_{i,j=1}^3 c_{t,ij} · x^{(i)} · p^{(j)})^q
           = Σ_{i,j=1}^3 c_{t,ij}^q · (x^{(i)})^q · (p^{(j)})^q
           = Σ_{i,j=1}^3 c_{t,ij} · (x^{(i)})^q · (p^{(j)})^q
           = α_t(x^{[q]} p^{[q]}) = a_{p^{[q]}}(x^{[q]})_t.
```

Mit `p′ := p^{[q]} = (1, z₁^q, z₂^q) ∈ (F³)*` erhält man koordinatenweise für alle `t ∈ {1, …, r}`:

```text
a_{p′}(x₀^{[q]}) · b(η′) = a_{p′}(x₁^{[q]}) · b(η).
```

Auf `b(η)` und `b(η′)` wird `Φ` nicht angewandt; die Koeffizienten von `β_t` gehen in diesen Schritt also gar nicht ein. (Erst eine Verletzung von `c_{t,ij} ∈ F_q` — etwa bei Zerlegungen über `F_{q^2} \ F_q` mit `q`-Frobenius — würde `α_t` zu `α_t^{(q)}` abändern und diese Gleichung brechen.)

### 3. Volle Brent-Identität und Folgerung `p′η = 0` (Teilfrage 2)

**hergeleitet.** Die Identität `AB = Σ_{t=1}^r α_t(A) β_t(B) C_t` ist bilinear in `(A, B)` und gilt auf den Standardbasis-Matrizen von `F_q^{3×3}` und `F_q^{3×m}` mit Koeffizienten in `F_q`. Durch Skalarerweiterung gilt sie daher für **alle** `A ∈ F^{3×3}` und **alle** `B ∈ F^{3×m}` — ganz unabhängig davon, ob `F_q` endlich ist und ob `p′ B = 0` gilt.

Für jedes `x′ ∈ F³`, jedes `p′ ∈ (F³)*` und jedes `η = Σ_{j=1}^2 τ_j ⊗ y_j ∈ U` liefert das Einsetzen von `A = x′ p′ ∈ F^{3×3}` und `B = B_η = Σ_{j=1}^2 τ_j y_jᵀ ∈ F^{3×m}`:

```text
W(a_{p′}(x′) ⊙ b(η)) = Σ_{t=1}^r α_t(x′ p′) β_t(B_η) C_t
                     = (x′ p′) B_η
                     = x′ (p′ B_η)
                     = x′ ⊗ p′η,
```

wobei `p′η := Σ_{j=1}^2 (p′ τ_j) y_j ∈ Y` die Kontraktion von `p′ ∈ (F³)*` mit dem `T`-Faktor von `η ∈ T ⊗_F Y` bezeichnet (identisch zu `(p′ B_η)ᵀ`). Dasselbe ergibt sich direkt aus der dualen Brent-Gleichung `(BR)` in §1, ausgewertet an `(p′, τ_j)` und `x′ ⊗ y_j`, ohne Voraussetzung `p′τ_j = 0`:

```text
Σ_t φ(C_t) · a_{p′}(x′)_t · b(η)_t
  = Σ_{j=1}^2 (Σ_t φ(C_t) · L_t(p′) ⊗ B_t(τ_j))(x′ ⊗ y_j)
  = Σ_{j=1}^2 (p′ τ_j) · φ(x′ ⊗ y_j)
  = φ(x′ ⊗ p′η)   für alle φ ∈ (X ⊗_F Y)*.
```

Wendet man `W` auf beide Seiten von `a_{p′}(x₀^{[q]}) ⊙ b(η′) = a_{p′}(x₁^{[q]}) ⊙ b(η)` an, so erhält man in `X ⊗_F Y`:

```text
x₀^{[q]} ⊗ p′η′ = x₁^{[q]} ⊗ p′η.
```

*(Impliziter Einzeiler, hier ausgeschrieben.)* Sind `x₀, x₁ ∈ F³` linear unabhängig über `F`, so sind auch `x₀^{[q]}, x₁^{[q]} ∈ F³` linear unabhängig über `F`. Denn jeder `2×2`-Minor der `3×2`-Matrix `(x₀^{[q]}, x₁^{[q]})` lautet

```text
(x₀^{(i)})^q (x₁^{(j)})^q − (x₀^{(j)})^q (x₁^{(i)})^q
  = (x₀^{(i)} x₁^{(j)} − x₀^{(j)} x₁^{(i)})^q = Φ(d_{ij}).
```

Weil `(x₀, x₁)` Rang `2` hat, ist mindestens ein Minor `d_{ij} ∈ F` ungleich `0`; da `F` ein Körper ist, ist auch `d_{ij}^q ≠ 0`. Also hat `(x₀^{[q]}, x₁^{[q]})` ebenfalls Rang `2`.

Wählt man nun eine Linearform `λ ∈ X*` mit `λ(x₀^{[q]}) = 0` und `λ(x₁^{[q]}) = 1`, so liefert Anwenden von `λ ⊗ id_Y : X ⊗_F Y → Y` sofort `0 = p′η` (und symmetrisch `p′η′ = 0`).

### 4. Dimensionsschranke `dim_F D_{q−1} ≤ m` (Teilfrage 3)

**hergeleitet.** Für `η = τ₁ ⊗ y₁ + τ₂ ⊗ y₂ ∈ U = T ⊗_F Y` gilt `pη = 0` bereits per Definition (`pτ₁ = pτ₂ = 0`). Mit `p′ = (1, z₁^q, z₂^q)`, `τ₁ = e₂ − z₁ e₁` und `τ₂ = e₃ − z₂ e₁` berechnet man

```text
p′ τ₁ = z₁^q − z₁,     p′ τ₂ = z₂^q − z₂,
```

also

```text
p′η = (z₁^q − z₁) y₁ + (z₂^q − z₂) y₂.
```

Da `z₁, z₂` transzendente Unbestimmte über `F_q` sind und `q ≥ 2` gilt, ist `z₁^q − z₁ ≠ 0` (und ebenso `z₂^q − z₂ ≠ 0`) in `F = F_q(z₁, z₂)`. Gleichwertig sind `p = (1, z₁, z₂)` und `p′ = (1, z₁^q, z₂^q)` linear unabhängig über `F` (ihr erster `2×2`-Minor ist `z₁^q − z₁ ≠ 0`). Die Bedingung `p′η = 0` ist damit äquivalent zu

```text
y₁ = −((z₂^q − z₂) / (z₁^q − z₁)) · y₂.
```

Der Lösungsraum `U′ := {η ∈ U : p′η = 0} = (p^⊥ ∩ (p′)^⊥) ⊗_F Y` wird also frei durch `y₂ ∈ F^m` parametrisiert und hat exakt die Dimension `m` über `F`.

*(Impliziter Einzeiler, hier ausgeschrieben.)* Die Abbildung `U → J`, `η ↦ u ⊙ b(η)`, ist ein `F`-linearer Isomorphismus, weil `u` keine Nullkoordinate hat und `b : U → F^r` nach `(E2)` injektiv ist. Ihre Umkehrung `w ↦ η` bildet `D_{q−1}` injektiv in `U′` ab. Da `x₀, x₁, p, p′` fest und unabhängig von `w` sind, gilt diese Inklusion für den gesamten Raum `D_{q−1}` zugleich, und es folgt

```text
dim_F D_{q−1} ≤ dim_F U′ = m.
```

---

## Offene Punkte / Nicht geprüft

**offen (nicht Gegenstand dieser Gegenlesung; Abbruch nach der einen Frage).**

- Schritt 1 (`dim D_{q−1} ≥ s − (q − 1)g`, insbesondere die Konventionen bei `D_j` und die Wahl von `x₀, x₁`).
- Die Endrechnung `s − (q − 1)g ≤ m` mit Fables Bilanz `3m ≤ 2s + e + g` zu `m ≤ (8q − 3)e`.
- Die Schärfe-Aussage / Astras Oberseite `6 + 24/q`.
- Der Transfer auf feste `n, p ≥ 3` über Zeilen- und Spaltenelimination.
