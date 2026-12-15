Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: Lean für die bilineare Schranke (⟨4,2,5⟩, Etappe E6)

Auftrag: `erkundung/n2n/auftrag-opus-lean-425-bilinear.md`. Vorlagen: `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §6 (im Folgenden „die Fassung“) und `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` §§1.5, 2.3 und 4 („die Bestandsaufnahme“).

## Ergebnis

Die allgemeine Schranke ist in Lean formuliert und baut ohne `sorry`. Die beiden Formate sind als Folgerungen enthalten. Die Datei ist `paket-425/Bilinear425.lean` mit 359 Zeilen; sie importiert nur Mathlib. Der Weg folgt der Skizze in §2.3 der Bestandsaufnahme und weicht in Schritt 4 ab: Statt Jacobson in T verwende ich den Nullstellensatz in der Form `vanishingIdeal (zeroLocus P') = radical P'`.

Die Bestandsaufnahme schätzte für E6 800 bis 1 500 Zeilen und 1 bis 2 Sitzungen. Gebraucht wurden 359 Zeilen in einer Sitzung, weil alle drei schweren Bausteine am gepinnten Stand in Mathlib vorhanden und gut nutzbar waren:

| Baustein | Mathlib (Rev. `fc4f59e`, Tag v4.36.0) |
|---|---|
| Höhensatz | `Ideal.height_le_card_of_mem_minimalPrimes_span_finset` (`RingTheory/Ideal/KrullsHeightTheorem.lean`) |
| minimales Primideal unter 𝔪 | `Ideal.exists_minimalPrimes_le` |
| Höhe über Ketten | `Order.length_le_height_last`, `PrimeSpectrum.height_eq_orderHeight`, `LTSeries.mk` |
| Nullstellensatz | `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical` (`RingTheory/Nullstellensatz.lean`) |
| Primideale | `RingHom.ker_isPrime`, `Ideal.comap_isPrime`, `Ideal.IsPrime.radical` |

Eine fehlende API ist mir nicht begegnet.

## Die Lean-Aussagen

Alle in `namespace Bilinear425`, mit `k` ein Körper und `[IsAlgClosed k]`.

```lean
theorem exists_ne_zero_bilin_eq_zero [IsAlgClosed k] {V W U : Type*}
    [AddCommGroup V] [Module k V] [FiniteDimensional k V]
    [AddCommGroup W] [Module k W] [FiniteDimensional k W]
    [AddCommGroup U] [Module k U] [FiniteDimensional k U]
    (hV : 0 < Module.finrank k V) (hW : 0 < Module.finrank k W)
    (hN : Module.finrank k U + 2 ≤ Module.finrank k V + Module.finrank k W)
    (β : V →ₗ[k] W →ₗ[k] U) :
    ∃ v : V, v ≠ 0 ∧ ∃ w : W, w ≠ 0 ∧ β v w = 0

theorem exists_ne_zero_bilin_eq_zero_fin [IsAlgClosed k] {p q N : ℕ} (hp : 1 ≤ p) (hq : 1 ≤ q)
    (hN : N + 2 ≤ p + q) (β : (Fin p → k) →ₗ[k] (Fin q → k) →ₗ[k] (Fin N → k)) :
    ∃ u : Fin p → k, u ≠ 0 ∧ ∃ w : Fin q → k, w ≠ 0 ∧ β u w = 0

theorem format_three_four_five [IsAlgClosed k]
    (β : (Fin 3 → k) →ₗ[k] (Fin 4 → k) →ₗ[k] (Fin 5 → k)) :
    ∃ u : Fin 3 → k, u ≠ 0 ∧ ∃ w : Fin 4 → k, w ≠ 0 ∧ β u w = 0

theorem format_four_four_six [IsAlgClosed k]
    (β : (Fin 4 → k) →ₗ[k] (Fin 4 → k) →ₗ[k] (Fin 6 → k)) :
    ∃ u : Fin 4 → k, u ≠ 0 ∧ ∃ w : Fin 4 → k, w ≠ 0 ∧ β u w = 0
```

Dazu die Koordinatenform, aus der die übrigen folgen:

```lean
theorem exists_coeffs_zero [IsAlgClosed k] (hp : 1 ≤ p) (hq : 1 ≤ q) {N : ℕ}
    (hN : N + 2 ≤ p + q) (b : Fin N → Fin p × Fin q → k) :
    ∃ c : Fin p × Fin q → k, c ≠ 0 ∧
      (∀ i i' j j', c (i, j) * c (i', j') = c (i, j') * c (i', j)) ∧
      ∀ l, ∑ ij, b l ij * c ij = 0
```

## Beweisweg in Lean

Seien A = k[z_ij] (i < p, j < q), B = k[u_i, w_j] und `segre : A → B`, z_ij ↦ u_i w_j. Der Segre-Ring ist T = A ⧸ ker segre (`SegreRing`). Er ist als Quotient eines Polynomrings noethersch; das liefert Mathlib als Instanz.

1. **Kette.** Jede Variable von B bekommt einen Rang: u_i ↦ i und w_j ↦ j + p − 1 für i, j ≥ 1, u_0 ↦ p + q − 1, w_0 ↦ p + q (`rk`). `kill t : B → B` setzt die Variablen vom Rang ≤ t null. Q_t ⊆ T ist der Kern von `kill t ∘ segre` (`lvl`). Als Kern in einen Integritätsring ist Q_t prim. Die Q_t steigen in t (`kill_comp`, `lvl_mono`). Ein z_ij liegt genau dann in Q_t, wenn eine seiner beiden Variablen Rang ≤ t hat (`kill_segre_X`). Für t + 1 ≤ p + q − 1 gibt es ein Paar (i, j), dessen kleinerer Rang genau t + 1 ist (`exists_witness`). Also ist Q_t ⊊ Q_{t+1} (`lvl_lt_succ`). Die Kette Q_0 ⊊ … ⊊ Q_{p+q−1} hat die Länge p + q − 1 (`chain`), also ist height Q_{p+q−1} ≥ p + q − 1 (`le_height_top`). Dabei ist Q_0 = 0, und Q_1, …, Q_{p+q−1} sind die Glieder der Skizze in derselben Reihenfolge: erst u_1, …, u_{p−1}, dann w_1, …, w_{q−1}, zuletzt u_0. Q_{p+q−1} spielt die Rolle von 𝔪; es enthält alle z_ij (`mk_X_mem_top`).
2. **Höhensatz.** Die Formen f_l = Σ b_lij z_ij liegen in Q_{p+q−1}. Ein minimales Primideal P über (f_1, …, f_N) mit P ⊆ Q_{p+q−1} hat Höhe ≤ N < p + q − 1. Also ist Q_{p+q−1} ⊄ P.
3. **Nullstellensatz.** P′ ist das Urbild von P in A, also prim, also radikal, also vanishingIdeal (zeroLocus P′) = P′. Wäre 0 die einzige Nullstelle von P′, so enthielte P′ jedes Polynom mit a(0) = 0. Jedes a mit a mod ker segre ∈ Q_{p+q−1} erfüllt a(0) = 0 (`aeval_zero_kill_segre`), also läge Q_{p+q−1} in P. Das widerspricht Schritt 2. Also hat P′ eine Nullstelle c ≠ 0. Sie annulliert ker segre ⊆ P′, insbesondere alle 2 × 2-Minoren z_ij z_i′j′ − z_ij′ z_i′j, und alle f_l.
4. **Rang eins.** Eine Matrix c ≠ 0 mit verschwindenden 2 × 2-Minoren ist u ⊗ w mit u, w ≠ 0 (`exists_outer`: u_i = c_{i j₀}, w_j = c_{i₀ j}/c_{i₀ j₀}). Mit b_lij = β(e_i, e_j)_l folgt β(u, w)_l = Σ b_lij c_ij = 0.

Die allgemeine Fassung für V, W, U geht über Koordinaten aus `Module.finBasis` auf die Fassung mit `Fin` zurück.

## Abweichungen von der Prosa

1. **Beweisweg.** Die Fassung (§6.1) argumentiert geometrisch: Segre-Kegel irreduzibel von Dimension p₀ + q₀ − 1, Schnitt mit dem Kern der linearisierten Abbildung durch den Ursprung hat Dimension ≥ 1. Die Lean-Datei geht den algebraischen Weg der Bestandsaufnahme. Die Aussage ist dieselbe: N ≤ p₀ + q₀ − 2 ist in ℕ gleichwertig zu N + 2 ≤ p₀ + q₀. Die Randvoraussetzung p₀, q₀ ≥ 1 der Fassung steht als `hp`, `hq` bzw. `hV`, `hW` in den Aussagen. Ohne sie wäre die Aussage falsch (p = 0 lässt kein u ≠ 0 zu), wie die Fassung selbst anmerkt.
2. **Schritt 4 der Skizze.** Die Skizze nimmt ein maximales Ideal M ⊇ P mit M ≠ 𝔪 aus der Jacobson-Eigenschaft von T und dann S/M = k. In Lean ersetzt der Nullstellensatz für das Urbild P′ ⊆ k[z] beide Schritte, ohne T als k-Algebra endlichen Typs ansprechen zu müssen. Gebraucht wird nur, dass k algebraisch abgeschlossen ist (`vanishingIdeal_zeroLocus_eq_radical` verlangt `IsAlgClosed` und endlich viele Variablen).
3. **Länge der Kette (Bestandsaufnahme, nicht Fassung).** Die Skizze in §2.3 zählt die Glieder (u₂), …, 𝔪. Das sind p + q − 1 Ideale, also Länge p + q − 2. Die Länge p + q − 1 entsteht erst mit dem Nullideal davor (Zeuge u₂w₁ bzw. der erste Zeuge der Kette). In Lean ist das Q_0 = ker segre/ker segre = 0. Das ist eine Ungenauigkeit der Zählung in der Bestandsaufnahme, kein Fehler im Argument und keiner in der Fassung.
4. **Körper.** Die Sätze gelten über algebraisch abgeschlossenem k, wie in der Fassung (§6, Körperkonvention). Die Bestandsaufnahme schlägt in §2.1 vor, A und Z1–Z6 über F zu führen und nur die Schranke über F̄ anzuwenden. Dafür braucht E5 noch die Skalarerweiterung von β auf `AlgebraicClosure F` und den Abstieg der Nullteiler. Beides ist hier nicht enthalten.

Einen Fehler in der Prosa der Fassung habe ich nicht gefunden.

## Axiome und Bau

Lokal gebaut mit Lean v4.36.0 und Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (wie `lean/lake-manifest.json`), über die Staging-Schritte des Workflows (`erkundung_pakete.py stage`, `lake build YangBounds.Bilinear425`, `gen-axioms`, `axiom-report`). Der Bau meldet keine Warnungen und kein `sorry`. Die Achsenprüfung des Workflows ergab für alle 49 Sätze des Moduls `AXIOM-SUMMARY|theorems=49|nonstandard=0`. Für die Hauptsätze lautet `#print axioms`:

| Satz | Axiome |
|---|---|
| `Bilinear425.exists_coeffs_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `Bilinear425.exists_ne_zero_bilin_eq_zero_fin` | `propext`, `Classical.choice`, `Quot.sound` |
| `Bilinear425.exists_ne_zero_bilin_eq_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `Bilinear425.format_three_four_five` | `propext`, `Classical.choice`, `Quot.sound` |
| `Bilinear425.format_four_four_six` | `propext`, `Classical.choice`, `Quot.sound` |
| `Bilinear425.le_height_top` | `propext`, `Classical.choice`, `Quot.sound` |
| `Bilinear425.exists_outer` | `propext`, `Classical.choice`, `Quot.sound` |

In Actions lief der Workflow „Lean build (erkundung n2n)“ als Lauf 49513390570 auf Commit `1912a4df6fac`; alle vier Matrixeinträge endeten mit Erfolg, darunter `paket-425` (Bau, Prüfung auf `sorry`, Axiomliste).

## Bauliste und Workflow

- Neue Bauliste `erkundung/n2n/lean/paket-425-module.txt` mit der einen Datei.
- `.github/workflows/erkundung-n2n.yml`: Matrixeintrag `paket-425` und die beiden Pfade in `on.pull_request.paths` und `on.push.paths`, dazu die Kopfzeile. Sonst ist der Workflow unverändert.
- `main` unter `lean/` bleibt unverändert. Die Datei wird nur auf dem Runner nach `lean/YangBounds/` kopiert.

## Was offen bleibt

- Die Schnittstelle zu E5: Anwendung auf 𝔐̂ × X → 𝓑 ⊕ kϑ (Z3) und (𝔐̂/kμ*) × X → Y (Z6) über F mit Skalarerweiterung nach F̄ oder mit (SN) über F̄. Die allgemeine Fassung `exists_ne_zero_bilin_eq_zero` nimmt beliebige endlichdimensionale Räume, sodass Teilräume und Quotienten direkt eingesetzt werden können.
