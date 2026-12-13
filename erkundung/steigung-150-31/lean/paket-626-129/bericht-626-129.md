Außerhalb der Stufen, ungeprüft, kein Status.

# Ranguntergrenze aus reinen Rückkehrfehlern und Liftquotienten

Ausgangsstand ist `main` nach #1037 und #1040 bei
`649f91d3e0b6afda82a9ae5825409f0fec4cfb54`.
Das Paket baut auf `YangBounds.Slope558` auf. Die Gleichungsnummern
beziehen sich auf [die Herleitung zum Rückkehrrand](../../chatgpt-qy-rueckkehr-rand.md).

## Satzköpfe in `YangBounds`

```lean
theorem lower_bound_slope_626_129 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
    626 * m ≤ 129 * tensorRank K 3 2 m

theorem lower_bound_slope_626_129_all (K : Type u) [Field K] (m : ℕ) :
    626 * m ≤ 129 * tensorRank K 3 2 m
```

## Rückkehr auf dem ganzen Raum

In `SlopePureReturn.lean` ist `pureY M` der Schnitt von im u_B mit dem
Raum der auf Y getragenen Vektoren. Seine Dimension p_Y zählt nur
tatsächlich auftretende reine Fehler. Dagegen ist q_Y die Dimension
der gesamten Y-Projektion von im u_B.

Für (19)/(20) verwendet `brentU_jDiag_on_Om` die Dreieckskopplung aus
`brentU_jDiag_eq_zero` anstelle der zweimaligen Liftidentität der Prosa.
Die Rechnung auf Ω benötigt keine Hypothese über den Y-Anteil.
Für x ∈ Mret liegen x und a₁²x in E₀. Das Tripel (a₁²x, x, 0) liegt in
D_E, denn die Diagonalauswertung ergibt 2a₁²x = 0. Die benötigten
Richtungsfehler verschwinden auf E₀. Sein Bild unter `jDiag` ist
(a₁²x, a₁x, 0). Damit verschwindet der erste Brent-Fehler dieses
Rückkehrtripels auf Ω. `retJ_pure` zeigt seine Zugehörigkeit zu
`pureY M` für jedes x ∈ Mret.

Folglich kostet der Übergang zu Mret₀ höchstens p_Y Dimensionen
(`Mret0_cost_pure`). Erst auf diesem Kern kommt `ret18` für den zweiten
Fehler zum Einsatz. Mit `ret17`, `H2_of_moves` und `alphaE_le_v` ergibt sich
(23) in `ret0_v_pure`. Der q_Y-Term aus `quadratic_budget_two` bleibt erhalten.

## Faktorisierung im Lift

`SlopePureLift.lean` verwendet die projizierte Form von (17).
Für F = im u_B und P_Y = `pureY M` ist der Kern von
z ↦ [pr_Y z] auf F genau F₀ + P_Y. Ist pr_Y z ∈ P_Y, dann liegt
z − pr_Y z in F und verschwindet auf Y, gehört also zu F₀.
Die umgekehrte Inklusion folgt aus pr_Y(F₀) = 0 und pr_Y|P_Y = id.

Lean realisiert den Quotienten durch die Abbildung `residualY` mit
Werten in V/P_Y. Ihr Bild liegt im Bild von pr_Y(F) unter der
Quotientenabbildung. Da P_Y ⊆ pr_Y(F), ergibt der Rangsatz
rang(residualY) + p_Y ≤ q_Y. Hier wird keine Zerlegung von F vorausgesetzt.

Für (26) bleibt die Ω-Projektion in `projected_lift_mem` stehen.
Auf dem Kern von `residualY` ist pr_Y u_λ(h) selbst ein erster Fehler.
Nach Subtraktion liegt pr_Ω u_λ(h) in U_S (`residualY_kernel`).
Die beiden Restterme liegen dann in c_λ U_S bzw. c₂ U_S.
Der erste verschwindet im Zielquotienten, der zweite ist in
`liftTarget` bereits berücksichtigt.

Damit genügt es, den injektiven Doppellift aus `lift_budget` auf
W′ × W′ mit W′ = W ∩ ker(residualY) anzuwenden. Dies ist die
Kernform der Faktorisierung aus der Prosa. Der Verlust beträgt für
jede Kopie höchstens q_Y − p_Y. `lift_budget_pure` erhält so (10′)
mit dem Abzug 2p_Y, ohne Unabhängigkeit der beiden Bilder zu verlangen.

## Kombination und Rückschluss

`Slope626.lean` kombiniert 3·(11′) + 2·(7) + (13′) mit (12).
In `pure_slack` stehen neben den nichtnegativen Defekten auch
q_Y + 5p_Y auf der linken Seite. Somit ist q_Y ≤ 115r − 558m.

Für die Gegenrichtung verwendet `slope_626_moving` die alten Zeilen
(11) und (13) mit den Faktoren 50 und 10. Mit x = 5r − 24m ergibt
die ganzzahlige Form von (R) nach Weglassen nichtnegativer Terme
84m ≤ 314x + 20q_Y. Einsetzen der oberen Schranke für q_Y liefert
18 780m ≤ 3 870r. Division durch 30 ergibt 626m ≤ 129r.

Wie in `brent_slope_lengths` erfolgt der Übergang zum bewegten Rahmen
über rationale Funktionenkörper. Das Entfernen verschwindender linker
Formen erhöht die Länge nicht. Außerhalb der Charakteristik 2 liefert
`lower_bound_slope_1626_335` die Aussage wegen
1626 · 129 = 209 754 > 209 710 = 626 · 335.

## GitHub Actions und Axiome

Auf [PR #1042](https://github.com/Justus42/matmul-rank-n2m/pull/1042)
waren der [Paketbau mit Axiomprüfung](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49039936615)
und der [Projektbau](https://github.com/Justus42/matmul-rank-n2m/actions/runs/49039936641)
für `0c980a6472b63c017f6c2dd38b561bd9fbfb3eb3` erfolgreich.
Im Anschluss wurde in `retJ_pure` der veraltete Name `if_pos` durch
Vereinfachung mit der bereits vorliegenden Zugehörigkeit zu Ω ersetzt.

Ausgabe von `#print axioms` im Paketlauf

```text
'YangBounds.Slope.Brent.retJ_pure' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.Mret0_cost_pure' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.residualY_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.residualY_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.lift_budget_pure' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.pure_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_626_129' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_626_129_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```
