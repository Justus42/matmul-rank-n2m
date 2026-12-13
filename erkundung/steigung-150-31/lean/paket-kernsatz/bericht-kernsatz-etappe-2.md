Außerhalb der Stufen, ungeprüft, kein Status.

# Kernsatz für Pappus-Blöcke in Lean, Etappe 2: Kernsatz (Satz B)

Vorlage: `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` §3 und „Plan für Lean“, Stufe 3, mit den Präzisierungen aus `erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-kernsatz.md` §1.3 bis §1.6. Baut auf Etappe 1 auf (`KernsatzAlgebra.lean`, PR #1057).

## Datei

- `KernsatzB.lean` (Modul `YangBounds.KernsatzB`), in `paket-a9-module.txt` nach `KernsatzAlgebra.lean` eingetragen.
- Keine Zertifikatsdaten, kein `sorry`, kein `native_decide`, kein `decide`.

## Übersetzung der Begriffe

- Kern: `Kern K T S n` mit Termen `T`, Sternmarken `S` und `n` Gewichtskoordinaten. Felder: Rahmen `g`, `h`, Gewichte `a`, Sternzerlegung `star k : T → S` je Farbe `k`, `normal_ne` (g × h ≠ 0, also g, h unabhängig) und `prop` (im Stern sind die Ecken der Sternfarbe proportional). Ein Stern ist ein Paar `(k, c)`; leere Sterne sind erlaubt und haben Rang 0.
- Die Spalten `(t, ρ)` und `(t, s)` sind die beiden Komponenten eines Paares `(x, y) ∈ Kᵀ × Kᵀ`. `λₖ(x, y) = ![y, −x, x − y] k` gibt die Tabelle von §3 wieder.
- `relMap` ist R als lineare Abbildung; der Block des Sterns `(k, c)` hat den Wert `∑_{t ∈ c} λₖ(x t, y t) • a t ∈ Kⁿ`. `rkR` ist sein Rang.
- `psiMap` ist Ψ: dieselben Spalten, mit `a t ⊗ η t` statt `a t`. `rkPsi` ist sein Rang.
- `starRank k c` ist k_c, `bigD` ist D, `weightRank` ist e.
- `terms φ` baut aus `m` Vektoren `φ r = (x, y)` die Kernterme `(g t, h t, ρ t, s t)` mit `ρ t r = (φ r).1 t`, `s t r = (φ r).2 t`. Für eine Basis von `ker R` ist das Fables Φ.

## Beweisweg

- (i) `satzB_i`: R faktorisiert über das Produkt der lokalen Gewichtsräume; die Summenabbildung verschwindet auf dem Bild von R (weil λ₀ + λ₁ + λ₂ = 0) und hat ein Bild, das alle Gewichte enthält. Rangsatz.
- Schritt 2 (`star_bound`, `corner_sum_add_bigD_le`): dim P₀ + dim P₁ + dim P₂ + D ≤ 3ℓ, je Stern über die Abbildung `β ↦ ∑ β t • v t`, deren Kern den lokalen Zeilenraum enthält (Zeilenrang gleich Spaltenrang: `finrank_span_transpose`).
- Schritt 1 (`three_m_le`): Für linear unabhängige `φ r` im Kern von R ist 3m + rk Ψ ≤ dim U + 2ℓ. Nur die Richtung U⊥ ↪ ker Ψ wird gebraucht: Θ ⟂ U gibt Spalten x_t η_t, y_t η_t (`eq_smul_cross`, ohne Annahme an die Charakteristik), die Vektoren `∑ r Θ j r • φ r` liegen im Kern von R, das ist Ψ(x, y) = 0, und aus x = y = 0 folgt Θ = 0.
- Zusammen mit `satzA'` aus Etappe 1 gibt das `satzB_general`: R(⟨3,2,m⟩) + 2D + 2 rk Ψ ≤ 11ℓ. Daraus folgen (ii), (iii), die injektive Fassung und B′ durch Arithmetik.

Abweichungen von der Vorlage:

- Schritt 1 wird nur als Ungleichung bewiesen. Sie genügt für (ii) und (iii).
- `satzB_general` und `satzB_injective` gelten für jedes m bis zur Kerndimension, nicht nur für m = 2ℓ − rk R. `satzB_injective` braucht die Bedingung 2D ≤ 2ℓ + 3e von B′ nicht. Diese Fassung ist für Satz F gedacht.

## Satzköpfe (wörtlich)

Gemeinsamer Rahmen: `namespace MatMulRank.Kernsatz`, `variable {K : Type*} [Field K]`; im Abschnitt `Kern` zusätzlich `variable {T S : Type*} [Fintype T] [Fintype S] [DecidableEq S] {n : ℕ}`. Die Hilfsgrößen `lamX = ![0, -1, 1]`, `lamY = ![1, 0, -1]`, `normal t = crossProduct (g t) (h t)` und `starSet k c = Finset.univ.filter fun t => star k t = c`.

```lean
structure Kern (K : Type*) [Field K] (T S : Type*) (n : ℕ) where
  /-- first frame vector -/
  g : T → Fin 3 → K
  /-- second frame vector -/
  h : T → Fin 3 → K
  /-- weights -/
  a : T → Fin n → K
  /-- the star of a term in colour `k` -/
  star : Fin 3 → T → S
  /-- `g t` and `h t` are linearly independent -/
  normal_ne : ∀ t, crossProduct (g t) (h t) ≠ 0
  /-- in each star the corners of its colour are proportional -/
  prop : ∀ k t t', star k t = star k t' →
    ∃ c : K, ![g t', h t', g t' + h t'] k = c • ![g t, h t, g t + h t] k

def relMap (κ : Kern K T S n) : ((T → K) × (T → K)) →ₗ[K] (Fin 3 × S → Fin n → K) where
  toFun z kc := ∑ t ∈ κ.starSet kc.1 kc.2, (lamX kc.1 * z.1 t + lamY kc.1 * z.2 t) • κ.a t

def psiMap (κ : Kern K T S n) :
    ((T → K) × (T → K)) →ₗ[K] (Fin 3 × S → Matrix (Fin n) (Fin 3) K) where
  toFun z kc := ∑ t ∈ κ.starSet kc.1 kc.2,
    (lamX kc.1 * z.1 t + lamY kc.1 * z.2 t) • vecMulVec (κ.a t) (κ.normal t)

noncomputable def rkR (κ : Kern K T S n) : ℕ := finrank K (LinearMap.range κ.relMap)

noncomputable def rkPsi (κ : Kern K T S n) : ℕ := finrank K (LinearMap.range κ.psiMap)

def starSpan (κ : Kern K T S n) (k : Fin 3) (c : S) : Submodule K (Fin n → K) :=
  span K (Set.range fun t : {t // κ.star k t = c} => κ.a t)

noncomputable def starRank (κ : Kern K T S n) (k : Fin 3) (c : S) : ℕ :=
  finrank K (κ.starSpan k c)

noncomputable def bigD (κ : Kern K T S n) : ℕ := ∑ kc : Fin 3 × S, κ.starRank kc.1 kc.2

noncomputable def weightRank (κ : Kern K T S n) : ℕ := finrank K (span K (Set.range κ.a))

def terms (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K)) : T → KernTerm K 3 m :=
  fun t => ⟨κ.g t, κ.h t, fun r => (φ r).1 t, fun r => (φ r).2 t⟩

theorem satzB_i (κ : Kern K T S n) : κ.rkR + κ.weightRank ≤ κ.bigD := …

theorem satzB_ii (κ : Kern K T S n) : κ.rkPsi + κ.bigD ≤ 3 * κ.rkR := …

theorem satzB_iii (κ : Kern K T S n) (hx : κ.rkPsi + κ.bigD = 3 * κ.rkR) :
    tensorRank K 3 2 (2 * Fintype.card T - κ.rkR) ≤
      6 * (2 * Fintype.card T - κ.rkR) - Fintype.card T := …

theorem satzB_general (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K))
    (hφ : LinearIndependent K φ) (hZ : ∀ r, κ.relMap (φ r) = 0) :
    tensorRank K 3 2 m + 2 * κ.bigD + 2 * κ.rkPsi ≤ 11 * Fintype.card T := …

theorem satzB_general' (κ : Kern K T S n) {m : ℕ} (hm : m + κ.rkR ≤ 2 * Fintype.card T) :
    tensorRank K 3 2 m + 2 * κ.bigD + 2 * κ.rkPsi ≤ 11 * Fintype.card T := …

theorem satzB_injective (κ : Kern K T S n) (hΨ : κ.rkPsi = 2 * Fintype.card T) {m : ℕ}
    (hm : m + κ.bigD ≤ 2 * Fintype.card T + κ.weightRank) :
    tensorRank K 3 2 m ≤ 7 * Fintype.card T - 2 * κ.bigD := …

theorem folgerungB' (κ : Kern K T S n) (hΨ : κ.rkPsi = 2 * Fintype.card T)
    (hD : 2 * κ.bigD ≤ 2 * Fintype.card T + 3 * κ.weightRank) :
    κ.rkR + κ.weightRank = κ.bigD ∧ 2 * κ.bigD = 2 * Fintype.card T + 3 * κ.weightRank ∧
      ∀ m, 2 * m + κ.weightRank = 2 * Fintype.card T →
        tensorRank K 3 2 m ≤ 5 * Fintype.card T - 3 * κ.weightRank := …

```

## Axiomausgabe

Lokaler Bau (Lean 4.36.0, Mathlib laut `lean/lake-manifest.json`), Ausgabe der `#print axioms` am Dateiende:

```
'MatMulRank.Kernsatz.Kern.satzB_i' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.Kern.satzB_ii' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.Kern.satzB_iii' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.Kern.satzB_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.Kern.satzB_general'' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.Kern.satzB_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.Kern.folgerungB'' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Lauf in Actions

Stand `3b15bf4e` (Commit „Kernsatz: Kernsatz in Lean“), beide Läufe grün:

- Pakete (`erkundung-pakete.yml`, baut die eingetragenen Module mit Sorry-Prüfung und Axiomliste): https://github.com/Justus42/matmul-rank-n2m/actions/runs/49099098997
- Eigenes Projekt `lean/`: https://github.com/Justus42/matmul-rank-n2m/actions/runs/49099098984

Der folgende Commit ändert nur diesen Bericht.

## Offen

- Netz, Satz C bzw. Satz F und die Endpunkte folgen in Etappe 3.
- Nichts hiervon ist geprüft.
