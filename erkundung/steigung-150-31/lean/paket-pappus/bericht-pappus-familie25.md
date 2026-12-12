Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Familienschranke und asymptotische Ranggrenzen

Ausgangsstand ist `main` bei `03b83c9661b7ceceb0f4d88bbfb99a690af667b8`
mit dem Verfahren aus PR #1034 und dem Auftrag aus PR #1036.
Das neue Modul ist `YangBounds.PappusAsymptotic`.
Im Folgenden steht R(m) für `tensorRank K 3 2 m`.

## Familienschranke

Für Körper mit einem Element außerhalb von {0, 1} spart jeder vollständige
Block von 25 Spalten zwei Produkte gegenüber 5m. Ab 13 Restspalten kommt
eine weitere Einsparung hinzu. Die starke Induktion verwendet die folgenden
Basisfälle.

| Spalten m | Verwendete Bausteine | Obergrenze |
| --- | --- | --- |
| 3 bis 12 | `hopcroft_kerr` | 5m |
| 13 bis 16 | `rank13_of_third`, `rank14_of_third`, `ranks_of_third` | 5m − 1 |
| 17 bis 24 | 13 und Hopcroft–Kerr für m − 13 | 64 + 5(m − 13) |
| 25 | `rank25_upper_of_third` | 123 |
| 26 | 13 + 13 | 128 |
| 27 | 13 + 14 | 133 |

Ab m = 28 setzt man n = m − 25 ≥ 3. Die Spaltenaddition liefert
R(m) ≤ 123 + R(n). Wegen ⌊2m/25⌋ = 2 + ⌊2n/25⌋ ergibt die
Induktionsannahme genau die geforderte Schranke.

## Einheitliche Untergrenze

Über `tensorRank_eq_yangBounds` lassen sich beide Sätze aus
`YangBounds.Slope558` verwenden. In Charakteristik 2 gilt die verlangte
Untergrenze direkt. Sonst gilt 1626m ≤ 335R(m). Der Vergleich
1626 · 115 = 186 990 > 186 930 = 558 · 335 liefert auch in diesem Fall
558m ≤ 115R(m). Die Aussage schließt m = 0 ein.

## Grenzwert

`rank_add_columns` liefert nach dem Übergang zu ℝ die Subadditivität.
Die Quotienten sind durch 0 nach unten beschränkt. Das gilt auch für
den in Lean bei m = 0 definierten Quotienten 0. Das Infimum in
`Subadditive.lim` läuft nur über positive Breiten.

`rankSlope K` bezeichnet dieses Infimum. Nach dem Lemma von Fekete
(`Subadditive.tendsto_lim`) konvergieren die Quotienten R(m)/m dagegen.
Für m > 0 kann man die endlichen Untergrenzen durch die positiven
Nenner teilen und mit `le_of_tendsto_of_tendsto` zum Grenzwert übergehen.
Die obere Schranke folgt unmittelbar aus `Subadditive.lim_le_div`
bei m = 25 und R(25) ≤ 123.

## Satzköpfe und Grenzwertdefinition

```lean
namespace MatMulRank.Pappus

universe u

theorem upper_bound_floor25 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25

theorem lower_bound_slope_558_115_all (K : Type u) [Field K] (m : ℕ) :
    558 * m ≤ 115 * tensorRank K 3 2 m

open Filter
open scoped Topology

theorem rank_subadditive (K : Type u) [Field K] :
    Subadditive (fun m : ℕ => (tensorRank K 3 2 m : ℝ))

noncomputable def rankSlope (K : Type u) [Field K] : ℝ :=
  (rank_subadditive K).lim

theorem tendsto_rankSlope (K : Type u) [Field K] :
    Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 (rankSlope K))

theorem rankSlope_lower (K : Type u) [Field K] :
    558 / 115 ≤ rankSlope K

theorem rankSlope_bounds (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    1626 / 335 ≤ rankSlope K ∧ rankSlope K ≤ 123 / 25

end MatMulRank.Pappus
```

## GitHub Actions und Axiome

Zu [PR #1037](https://github.com/Justus42/matmul-rank-n2m/pull/1037)
liefen für den Commit `4b22f692bc9f728f5836a3a99b7f16d5b0cff603`
der [Paketbau mit Axiomprüfung](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49035728197)
und der [Projektbau](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49035728242).

Ausgabe von `#print axioms` im Paketlauf

```text
'MatMulRank.Pappus.upper_bound_floor25' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.lower_bound_slope_558_115_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank_subadditive' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.tendsto_rankSlope' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rankSlope_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rankSlope_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```
