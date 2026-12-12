Außerhalb der Stufen, ungeprüft, kein Status.

# Untere Rangschranken aus dem zweiten Brent-Fehler

Basis ist `main` bei `6bbe763d39db3e7eb5310fe189678580ee821817`.
Die Nummerierung folgt [Astra](../../astra-steigung-558-115.md).
Die beiden Endsätze in `YangBounds` gelten für alle natürlichen m,
einschließlich null, und für beliebige Körper der angegebenen Charakteristik.

```lean
theorem lower_bound_slope_558_115 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
    558 * m ≤ 115 * tensorRank K 3 2 m
theorem lower_bound_slope_1626_335 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    1626 * m ≤ 335 * tensorRank K 3 2 m
```

## Zeile (7)

`SlopeBrentImage` behandelt die vollen Fehler auf `J30`. Es gelten
B = `bE M`, T = `finrank F (EE M)`, b = `uS M`, f = `firstRank M` und
y = g + 2d. Für (5) verwendet `first_budget` die beiden Projektionen
aus `le_dS` für alle Brent-Paare. So folgt f ≤ b + q_Y ≤ y.

Für (6) setzt `actualSpace` den Raum U_S mit dem Bild von
G = b₀u_B − w_B zusammen. Seine Dimension sei μ. Wie in der
[Gegenlesung zu §3.2](../../antigravity-gegenlese-558-115-s32.md)
ist die Unterscheidung zwischen dem zweiten Fehler und G wesentlich.
Lean zählt direkt auf dem Urbild des Kerns von γ. Für
L = ker(G mod U_S) liefert `moving_second_brent_range'` die Inklusion
ker(u_B) ⊆ L. Über die negierten Richtungssyzygien folgt EE ⊆ u_B(L).
Der Rangsatz für u_B auf L und auf J30 gibt daher μ + T ≤ b + f.
Die Multiplikation mit cλ ist auf ψ(H) injektiv, und ihr Bild liegt
in `actualSpace`. Also B ≤ μ und insgesamt B + T + q_Y ≤ 2y.
Der Y-Anteil bleibt während der ganzen Rechnung erhalten.

## Zeile (11)

`SlopeBrentLift` definiert die Räume D_a und D_c als `lossA` und
`lossC`. Für (9) beschränkt `loss_lower` den zweiten Richtungsfehler
u₂ auf P = ker(uλ) ∩ ker(u₂|_Y). Die gemischte Syzygie
`brentU_mix_eq` legt sein Bild in D_a. Auf dem verbleibenden Kern
landet cλψ in D_c, mit Kern enthalten in E₀. Damit gilt
B + a_* ≤ i_a + i_c + f + q_Y.

Die beiden Abzüge in (10) betreffen verschiedene Abbildungen, wie in
der [Gegenlesung zu §§4–6](../../chatgpt-gegenlese-558-115-s4-s6.md)
ausgeführt. `target_budget` zählt zuerst im Ausgangsraum. Beim Anfügen
von aλ𝓜 an 𝓜 liegt D_a im Kern modulo 𝓜. Nach Hinzunahme von cλU_S
liegt D_c im Kern der Multiplikation mit c₂ modulo der bisherigen Summe.
`lift_budget` zeigt die Injektivität auf W′ × W′ direkt nach Projektion
modulo cλU_S. Die Projektion zieht b Dimensionen ab. Die beiden
Verluste erfordern keine Disjunktheit von D_a und D_c. Daraus folgen
2s + i_a + i_c ≤ 2μ + b + 2q_Y und mit (9), (6), (5) schließlich
2s + B + a_* + 2T ≤ 6y.

## Steigungen

`Slope558` wählt eine gemeinsame gute Richtung. In Charakteristik zwei
folgt (13) aus `quadratic_budget_two`, `ret20`, `ret0_v` und dem
Rangvergleich für das geordnete Paar. Im anderen Zweig ergibt sich
(15) aus `quadratic_dimension_budget` und `quadratic_target_bound`.
Die folgenden Gewichte beziehen sich auf die beiden Gleichungen
aus `slope_dimension_identities` in ihrer Lean-Reihenfolge.

| Ziel | (11) | (7) | (13) | (15) | Gleichung 1 | Gleichung 2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| (14) | 3 | 2 | 1 | 0 | −7 | −2 |
| (16) | 10 | 2 | 0 | 2 | −19 | −6 |

Beide Rechnungen behalten die nichtnegativen Defekte. Wie im
[Paket 1722/355](../paket-1722-355/Slope1722.lean) erfolgen
Körpererweiterung, Streichen der Summanden mit verschwindender linker
Form und Rahmenwechsel. `brent_slope_lengths` überträgt die Schranken
auf die ursprüngliche Länge. Die Anwendung auf `tensorRank_attained`
liefert die Endsätze.

## Satzköpfe im bewegten Rahmen

```lean
namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Gmap cLam lVec Usp)

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

theorem direction_errors (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    ∃ j : J30 M, brentU M j = uOnH M l h ∧ discrepancy M j = cLam M l * psi M h

theorem direction_ranks (hs : Scaled M) (l : Fin 2 → F) :
    finrank F (LinearMap.range (uOnH M l)) ≤ firstRank M ∧
    finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) ≤ qY M

theorem first_budget (hm : Moves alg M) (hs : Scaled M) :
    firstRank M ≤ uS M + qY M ∧ (uS M : ℤ) + qY M ≤ g M + 2 * d M

theorem image_growth {K X Y : Type*} [Field K] [AddCommGroup X] [Module K X]
    [AddCommGroup Y] [Module K Y] [FiniteDimensional K X] [FiniteDimensional K Y]
    (A : Submodule K Y) (B : Submodule K X) (f : X →ₗ[K] Y) :
    finrank K ↥(A ⊔ B.map f) + finrank K ↥(B ⊓ LinearMap.ker (A.mkQ.comp f)) =
      finrank K A + finrank K B

theorem discrepancy_kernel (hm : Moves alg M) (hs : Scaled M) :
    LinearMap.ker (brentU M) ≤ LinearMap.ker ((USp M).mkQ.comp (discrepancy M))

theorem discrepancy_zero (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (h : H M) (hu : uOnH M l h = 0) : cLam M l * psi M h ∈ USp M

theorem actual_budget (hm : Moves alg M) (hs : Scaled M) :
    finrank F (actualSpace M) + finrank F (EE M) ≤ uS M + firstRank M

theorem actual_mem (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    cLam M l * psi M h ∈ actualSpace M

theorem cancel_psi (l : Fin 2 → F) (hgood : GoodDirection M l) (h : H M)
    (hz : cLam M l * psi M h = 0) : psi M h = 0

theorem brent_row_seven (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    (bE M : ℤ) + finrank F (EE M) + qY M ≤ 2 * (g M + 2 * d M)

theorem loss_lower (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    bE M + aStar M ≤ finrank F (lossA M l) + finrank F (lossC M l) +
      firstRank M + qY M

theorem target_budget (l : Fin 2 → F) :
    finrank F (liftTarget M l) + finrank F (lossA M l) + finrank F (lossC M l) ≤
      2 * finrank F (actualSpace M) + 2 * uS M

theorem actual_lift_mem (hs : Scaled M) (l ν : Fin 2 → F) (h : H M)
    (hv : (h : V) ∈ V0 M) (hY : onSet (Yset M) (uOnH M l h) = 0) :
    cLam M ν * (cLam M l * (h : V)) - cLam M ν * uOnH M l h ∈
      actualSpace M ⊔ (actualSpace M).map (LinearMap.mulLeft F (lVec M l))

theorem lift_budget (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    2 * finrank F (V0 M) + finrank F (lossA M l) + finrank F (lossC M l) ≤
      2 * finrank F (actualSpace M) + uS M + 2 * qY M

theorem brent_row_eleven (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hl : l 0 = 1) (hgood : GoodDirection M l) :
    2 * s M + bE M + aStar M + 2 * (finrank F (EE M) : ℤ) ≤ 6 * (g M + 2 * d M)

theorem pair_rank_le :
    aStar M ≤ rE M (direction 0) + rE M (direction 1)

theorem quadratic_row_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    4 * s M ≤ 5 * (bE M : ℤ) + 5 * v M + 2 * qY M + 3 * finrank F (EE M) + aStar M

theorem brent_rows (hm : Moves alg M) (hs : Scaled M) :
    (bE M : ℤ) + finrank F (EE M) + qY M ≤ 2 * (g M + 2 * d M) ∧
    2 * s M + bE M + aStar M + 2 * (finrank F (EE M) : ℤ) ≤ 6 * (g M + 2 * d M)

theorem slope_558_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    5 * g M + 2 * v M + 44 * e M + 17 * hStar M + 2 * aStar M +
      5 * finrank F (EE M) ≤ 115 * (r : ℤ) - 558 * m

theorem slope_1626_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0) :
    15 * g M + 7 * v M + 128 * e M + 49 * hStar M + 10 * aStar M +
      16 * finrank F (EE M) ≤ 335 * (r : ℤ) - 1626 * m

end YangBounds.Slope.Brent

namespace YangBounds
universe u

theorem brent_slope_lengths {K : Type u} [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) :
    ((2 : K) = 0 → 558 * m ≤ 115 * r) ∧ ((2 : K) ≠ 0 → 1626 * m ≤ 335 * r)

end YangBounds
```

## Lokaler Bau

Lean 4.36.0 mit Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
Das Workflow-Skript `erkundung_pakete.py` kopierte die Modulliste nach
`lean/YangBounds/`. Der lokale Lake-Lauf umfasste die drei angehängten
Module mit ihren Abhängigkeiten. Die Abhängigkeiten waren vorgebaut.
Die Modulzeiten stammen aus der Lake-Ausgabe.

| Schritt | Dauer |
| --- | ---: |
| SlopeBrentImage | 3,1 s |
| SlopeBrentLift | 3,9 s |
| Slope558 | 2,3 s |
| Gemeinsamer Lake-Bau einschließlich der drei Module | 11,530 s |
| Lean-Lauf des generierten Axiomscans | 5,740 s |
| Lean-Lauf für die direkte Axiomausgabe | 2,810 s |
| Separater Import mit beiden Endsätzen als Anwendungsbeispiele | 2,518 s |

## Axiomausgabe

```text
SORRY-COUNT|0
AXIOM-MODULE|YangBounds.SlopeBrentImage|18
AXIOM-MODULE|YangBounds.SlopeBrentLift|14
AXIOM-MODULE|YangBounds.Slope558|13
AXIOM-SUMMARY|theorems=45|nonstandard=0
'YangBounds.Slope.Brent.brent_row_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.brent_row_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_558_115' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_1626_335' depends on axioms: [propext, Classical.choice, Quot.sound]
```
