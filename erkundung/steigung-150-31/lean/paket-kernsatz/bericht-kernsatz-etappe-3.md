Außerhalb der Stufen, ungeprüft, kein Status.

# Kernsatz für Pappus-Blöcke in Lean, Etappe 3: Netzfamilie (Satz F) und drei Endpunkte

Vorlage: `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` §5.1 bis §5.4, mit `erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-kernsatz.md`. Baut auf Etappe 1 (`KernsatzAlgebra.lean`, PR #1057) und Etappe 2 (`KernsatzB.lean`, PR #1061) auf; der Zweig enthält beide.

## Dateien

- `KernsatzNet.lean` (Modul `YangBounds.KernsatzNet`): Netz, Atome, Umleitungen, `Cov`, Schällemma und Zählungen je Atom. Alle Aussagen sind endlich und mit `decide` geprüft.
- `KernsatzF.lean` (Modul `YangBounds.KernsatzF`): treue Realisierung, gepaartes System, Kern nach §5.1, `rk Ψ = 2ℓ`, Zählung, Satz F.
- `KernsatzEnd.lean` (Modul `YangBounds.KernsatzEnd`): Zweiparameterfamilie aus §5.3, Existenz einer treuen Realisierung, die Systeme F27, F40, F108 aus §5.4 und die drei Endpunkte.
- In `paket-a9-module.txt` nach `KernsatzB.lean` in dieser Reihenfolge eingetragen. Keine Zertifikatsdaten, kein `sorry`, kein `native_decide`. `decide` nur für endliche Netzaussagen und für die Nebenbedingungen der drei Systeme.

## Übersetzung der Begriffe

- Punkte `(c, i)`: Farbe `c` (0, 1, 2 für A, B, C), Index `i` (0-basiert). Geraden `(i, k)` für ℓ_{i+1,k+1}; sie enthält A_i, B_{k−i}, C_k. Das ist Fables Regel j ≡ k − i + 1 (mod 3) in 1-basierten Indizes.
- Atome: `.inl (a, b, c)` Dreieck, `.inr (x, s)` Punktatom. `missing`, `Pure`, `redir` (Umleitungsgerade je Farbe), `Runs` („läuft durch p auf τ“), `cov` wie in §5.1 und §5.2 Teil 2.
- `PairedSystem n np`: `n` Atome, `np` Paare. Paar `q` hat Farbe `col q`, Atome `red q 0`, `red q 1`, Geraden `line q 0`, `line q 1`. `inj` und `surj` sagen zusammen: Jede Umleitung (Atom, Farbe) kommt genau einmal vor.
- `Realization K`: Punkte `pt`, Normalen `nrm`, `nrm τ ⬝ᵥ pt x = 0 ↔ On x τ`.
- `PairedSystem.kern ρ : Kern K P.Term (Pt ⊕ Fin np) n` ist der Kern aus §5.1. Terme: reine Terme `(v, τ)` und je Paar zwei Terme. Die Ecken sind Netzpunkte, bei Paartermen in Farbe `col q` der Schnitt `η_σ × η_σ′`. Die Rahmen `g = α·P_A`, `h = β·P_B` mit `g + h = P_C` werden gewählt (`exists_frame`, Dimensionsargument in der Ebene `η^⊥`). Sterne: Netzpunkte und Paare.
- `nT`, `nS`: Anzahl der Dreiecks- und Punktatome.

## Beweisweg

- Satz C ist nicht als eigener allgemeiner Satz formalisiert. Sein Inhalt für die Netzkerne steht direkt im Beweis von `psi_injective`:
  1. Paarsterne: zwei Terme mit gleichem Gewicht auf zwei verschiedenen Geraden, also `μ = 0` für die Paarterme in ihrer Farbe (`mu_pair`).
  2. Netzpunkt p: Ψ ergibt `∑_r E_r · η_r = 0` über die drei Geraden durch p (`net_eq`). Die drei Normalen sind paarweise unabhängig, also verschwinden die E_r alle oder keiner (`all_or_none`).
  3. Geradengleichung `∑_k E_{k,τ} = 0` aus λ_0 + λ_1 + λ_2 = 0 (`line_eq`).
  4. `E ≠ 0` nur, wenn das Atom auf τ durch den Punkt läuft (`runs_of_ne`). Also liegen die Punkte mit `E ≠ 0` in `cov`, und `|cov| ≤ 4` (`card_cov_le`, per `decide`).
  5. Schälen (`peel`, per `decide` über alle Punktmengen mit höchstens vier Elementen) ergibt `E = 0` überall (`ecoef_eq_zero`).
  6. Aus `E = 0` auf jeder Geraden folgt `μ = 0` für alle Terme, zuerst für die Paarterme (eigene Koordinate des umgeleiteten Atoms), dann für die reinen Terme (`mu_inr`, `mu_inl`). Also ist Ψ injektiv und `rk Ψ = 2ℓ`.
- `D`: Jeder Netzstern liegt im Koordinatenraum der Atome, deren Fehlmenge p nicht enthält, jeder Paarstern hat Rang ≤ 1 (`starRank_inl`, `starRank_inr`). Mit der Zählung je Atom (`two_okCount_le`, per `decide`) folgt `2D ≤ 2ℓ + 3e` (`two_bigD_le`). Gleichheit liefert dann Folgerung B′ aus Etappe 2.
- `e = n`, weil jedes Atom einen reinen Term hat (`weightRank_eq`). `ℓ = 6 n_T + 7 n_S` und `2·np = Σ Umleitungen` über die Bijektion Paare ↔ Umleitungen (`card_term`, `two_np`).
- Satz F folgt aus `folgerungB'` (Etappe 2).
- Realisierung: Die 81 Skalarprodukte der Zweiparameterfamilie werden einzeln nachgerechnet. Inzidenzen mit `ring`, Nicht-Inzidenzen, indem jeder Wert mit `linear_combination` als ± ein Produkt aus b, t, b − 1, t + 1 erkannt wird. Formalisiert ist nur die Richtung „b ∉ {0, 1}, t ∉ {0, −1} ⇒ treu“, nicht Fables „genau dann“.
- Wahl der Realisierung wie im Auftrag: `(b, t) = (a, a)`, bei `a = −1` stattdessen `(a, 1)` (`exists_realization`).
- F27, F40, F108 sind die Tabellenzeilen aus §5.4, umgerechnet auf 0-basierte Indizes. Bei F108 sind die 27 Paare die Flips je Farbe. Die Paarliste wurde vorab mit einem Python-Skript erzeugt, das dieselben Definitionen nachbildet. Lean prüft alle Nebenbedingungen selbst mit `decide`.

## Satzköpfe (wörtlich)

`KernsatzF.lean`, Abschnittsvariablen `{K : Type*} [Field K]`, `{n np : ℕ} (P : PairedSystem n np) (ρ : Realization K)`:

```lean
structure Realization (K : Type*) [Field K] where
  /-- the vectors of the net points -/
  pt : Pt → Fin 3 → K
  /-- the normals of the net lines -/
  nrm : Ln → Fin 3 → K
  /-- faithfulness -/
  faithful : ∀ x τ, nrm τ ⬝ᵥ pt x = 0 ↔ On x τ
```

```lean
structure PairedSystem (n np : ℕ) where
  /-- the atoms -/
  atom : Fin n → Atom
  /-- the atoms are valid -/
  valid : ∀ v, AtomValid (atom v)
  /-- the colour of a pair -/
  col : Fin np → Fin 3
  /-- the two redirected atoms of a pair -/
  red : Fin np → Fin 2 → Fin n
  /-- the two redirection lines of a pair -/
  line : Fin np → Fin 2 → Ln
  /-- the redirections are redirections -/
  redir_eq : ∀ q s, redir (atom (red q s)) (col q) = some (line q s)
  /-- the two lines of a pair are disjoint -/
  disjoint : ∀ q x, ¬ (On x (line q 0) ∧ On x (line q 1))
  /-- each atom of a pair is pure on the line of the other -/
  partner_pure : ∀ q s, Pure (atom (red q (1 - s))) (line q s)
  /-- every redirection occurs at most once -/
  inj : ∀ q s q' s', red q s = red q' s' → col q = col q' → q = q' ∧ s = s'
  /-- every redirection occurs -/
  surj : ∀ v X τ, redir (atom v) X = some τ → ∃ q s, red q s = v ∧ col q = X
```

```lean
theorem rkPsi_eq : (P.kern ρ).rkPsi = 2 * Fintype.card P.Term
```

```lean
theorem satzF :
    (P.kern ρ).weightRank = P.nT + P.nS ∧
    Fintype.card P.Term = 6 * P.nT + 7 * P.nS ∧
    2 * (P.kern ρ).bigD = 15 * P.nT + 17 * P.nS ∧
    (P.kern ρ).rkPsi = 2 * Fintype.card P.Term ∧
    ∀ m, 2 * m = 11 * P.nT + 13 * P.nS → tensorRank K 3 2 m ≤ 27 * P.nT + 32 * P.nS
```

`KernsatzEnd.lean`, Abschnittsvariable `{K : Type*} [Field K]`:

```lean
theorem famReal_faithful {b t : K} (hb0 : b ≠ 0) (hb1 : b ≠ 1) (ht0 : t ≠ 0) (ht1 : t ≠ -1)
    (x : Pt) (τ : Ln) : famNrm b t τ ⬝ᵥ famPt b t x = 0 ↔ On x τ
```

```lean
theorem exists_realization (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : Nonempty (Realization K)
```

```lean
theorem tensorRank_3_2_25_le (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : tensorRank K 3 2 25 ≤ 123
```

```lean
theorem tensorRank_3_2_37_le (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : tensorRank K 3 2 37 ≤ 182
```

```lean
theorem tensorRank_3_2_99_le (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : tensorRank K 3 2 99 ≤ 486
```

## Axiomausgabe

Lokal (`lake build YangBounds.KernsatzEnd`, Lean 4.36.0, Mathlib wie im Repo):

```
'MatMulRank.Kernsatz.PairedSystem.satzF' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.PairedSystem.rkPsi_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.famReal_faithful' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.exists_realization' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.tensorRank_3_2_25_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.tensorRank_3_2_37_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Kernsatz.tensorRank_3_2_99_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Lauf in Actions

Stand `096fa84a` (Commit „Kernsatz: Netzfamilie und Endpunkte in Lean“), beide Läufe grün:

- Pakete (`erkundung-pakete.yml`, baut die eingetragenen Module mit Sorry-Prüfung und Axiomliste): https://github.com/Justus42/matmul-rank-n2m/actions/runs/49100996230
- Eigenes Projekt `lean/`: https://github.com/Justus42/matmul-rank-n2m/actions/runs/49100996243

Der folgende Commit ändert nur diesen Bericht.

## Offen

- Satz C als allgemeiner Satz (beliebige Kerne mit Koordinatenräumen I_c) ist nicht formalisiert, nur sein Einsatz im Netz.
- Die Umkehrung im Lemma zur Zweiparameterfamilie („nur wenn“) und Fables Aussage über F₂ sind nicht formalisiert.
- Ob die Lean-Kerne Termlisten liefern, die mit den gespeicherten Verfahren übereinstimmen, ist nicht geprüft. Die Endpunkte sind nur Schranken für `tensorRank`.
