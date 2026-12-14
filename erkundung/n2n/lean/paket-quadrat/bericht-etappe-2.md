Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „quadrat“, Etappe 2: Kern von Satz C für beliebiges n

Gegenstand ist der Bauplan `erkundung/n2n/claude/lean-bauplan.md`, §3.3. Er gehört zum Beweisvorschlag `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, im Folgenden „die Prosa“, dort §2.2 bis §2.4.

**Lesestand.** `main` auf Commit `4f9dd39` (nach dem Merge von #1121). Gelesen habe ich `CLAUDE.md`, die Prosa, den Bauplan, `lean/YangBounds/SatzC444Kern.lean` und zum Nachschlagen Mathlib (`Sym2.sortEquiv`, `Sym2.card`). Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Gebaut ist eine neue Datei, `SquareKern.lean` mit 402 Zeilen, ohne `sorry`. Jeder Satz hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab.

**Hauptsatz:**

```lean
theorem satzC_kern_sq {F : Type u} [Field F] {d r : ℕ}
    (alg : BilinearAlgorithm F (d + 1) 2 (d + 1) r) {D : F → F} (hD : IsDeriv D)
    (hr : 2 * r < (d + 1) * (3 * (d + 1) + 1))
    (hα : ∀ t i j, D (alg.alpha t (unitMatrix i j)) = 0)
    (hβ : ∀ t i j, D (alg.beta t (unitMatrix i j)) = 0)
    (p v : Fin 2 → F) (hpv : p ⬝ᵥ v = 0) (hc : (fun j => D (p j)) ⬝ᵥ v ≠ 0)
    (hb : ∀ t, (∀ z, alg.beta t (outer v z) = 0) →
      ∀ z, alg.beta t (outer (fun j => D (v j)) z) = 0)
    (E : (Fin (d + 1) → F) →ₗ[F] (Fin (d + 1) → F)) (hE : Function.Injective E)
    (μ : Fin r → F)
    (hS : ∀ t x, alg.beta t (outer v (E x)) = μ t * alg.alpha t (outer x p)) : False
```

Die Längenbedingung 2r < n(3n+1) mit n = d + 1 heißt: dim ker W = r − n² ist kleiner als n(n+1)/2, die Zahl der quadratischen Monome. Für r ≤ n² + 3n − 3 und n ≥ 4 gilt sie, denn n(3n+1) − 2(n² + 3n − 3) = (n − 2)(n − 3) > 0.

**Zähllemma** (der einzige Teil ohne Vorlage):

```lean
theorem two_mul_card_UTIdx (d : ℕ) : 2 * Fintype.card (UTIdx d) = (d + 1) * (d + 1 + 1)
```

`UTIdx d` ist die Menge der Paare (i, j) in `Fin (d+1)` mit i ≤ j. Der Beweis überträgt mit `Sym2.sortEquiv` auf `Sym2 (Fin n)` und nimmt dann `Sym2.card` (Binomialkoeffizient (n+1) über 2). Das sind wenige Zeilen. Sie ersetzen `card_UTIdx = 10` (`decide`) der Vorlage.

**Übrige Teile.** `identD`, `qf`, `qf_add`, `qf_smul`, `qf_basisVec`, `UT`, `UT_apply`, `UT_eq_zero`, `contr_entry` und der Beweis von `satzC_kern_sq` sind aus `SatzC444Kern` übernommen. Dabei ist `Fin 4` durch `Fin (d + 1)` ersetzt, und `G3 (d := 3) (m := 4)` steht als `G3` mit `(d + 1) * (d + 1)` statt 16. Inhaltlich geändert ist nur die Zählung in `hker`: An die Stelle von `≤ 9 < 10` tritt die Ungleichung aus `hr` und dem Zähllemma. Wo die Vorlage die veralteten Namen `dif_pos` und `dif_neg` benutzt, stehen `dite_eq_left` und `dite_eq_right`, wie der Linter vorschlägt.

**Importe.** `YangBounds.SatzC444Kern` (für `IsDeriv` mit `IsDeriv.form_outer` und für `outer_zero_left`), `Mathlib.Order.Sym2` und `Mathlib.Data.Sym.Card`. `lean/` ist unverändert.

## Abweichungen von der Prosa

Alle drei stehen schon so in `SatzC444Kern` und sind übernommen:

1. **μ_t ≠ 0 nicht vorausgesetzt.** Terme mit μ_t = 0 deckt die Voraussetzung `hb` ab. Sie ersetzt den vollen Koordinatenträger von J (Prosa §2.1). Am generischen Punkt wird sie in Etappe 3 gezeigt, als Verallgemeinerung von `beta_eq_zero_of_vT`.
2. **Quadrik in ker W statt in P.** Die Quadrik wird im Kern von q ↦ (μ_t q(a_t))_t gesucht. Das Bild dieser Abbildung liegt in ker W mit Dimension r − n², nicht in P (Prosa §2.3). Die Gegenlesung (525, §4 d) bestätigt, dass ker W genügt.
3. **Ableitung von (S) an einem Punkt eines Körpers mit Ableitung, statt d/dz auf K(z).** Der Körper wird in Etappe 3 der Funktionenkörper des generischen Punkts sein, mit (d+1)² + 4 Variablen und ∂/∂T₀₁. Diese Abweichung ist vom Begleitchat freigegeben.

Der Schluss in Charakteristik 2 läuft wie in der Prosa (§2.4) und wie in der Vorlage: Aus Q + Qᵀ = 0 folgt, dass q additiv ist; q verschwindet auf den a_t mit μ_t ≠ 0, und diese spannen F^{d+1} auf.

## Workflow und Modulliste

- `.github/workflows/erkundung-n2n.yml` hat jetzt einen eigenen Anzeigenamen, `Lean build (erkundung n2n)`, und eine eigene `concurrency`-Gruppe, `erkundung-n2n-${{ github.ref }}`. Sonst ist unter `.github/` nichts geändert.
- `erkundung/n2n/lean/paket-quadrat-module.txt` ist um `SquareKern.lean` ergänzt.

## Bau

Lokal mit Lean `v4.36.0` und dem Mathlib-Cache, wie in Etappe 1. Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` lokal nachgespielt, für alle drei Paketdateien:
- Bau erfolgreich, ohne Warnung in den Paketdateien;
- `sorry-check` ohne Befund;
- `AXIOM-SUMMARY|theorems=35|nonstandard=0`.

Die Dateien waren dafür nur zeitweise nach `lean/YangBounds/` kopiert und sind wieder entfernt.

## Nächste Etappe

Etappe 3 ist `SquareGeneric.lean`, nach Bauplan §3.4: der generische Punkt für `Var d`, (N1) und (N2) dort, die Ableitung ∂/∂T₀₁ und `not_isSymmSq_genAlgSq`. Dieser letzte Satz verbindet `SquareSymm.IsSymmSq` mit `satzC_kern_sq`. Wie mit dem Begleitchat vereinbart, wird nur m = n gebaut, kein Rechteckfall.
