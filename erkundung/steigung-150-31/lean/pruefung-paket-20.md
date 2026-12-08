Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket 20 (Pull Request 711)

Bericht `paket-20/bericht-20.md` von Claude Code (Opus 5.5), Auftrag `auftrag-lean-paket-20-zusammenbau.md`. Gelesen auf dem Zweig `claude/festive-lamport-ncbgjo`: Bericht in Auszügen, Kopf von `weighted_Z63`. Lean nicht gebaut.

## Ergebnis

**übernommen (Quelle)** —
1. **Zertifikat:** `weighted_Z63` (`SlopeSixtyThree.lean`) gibt 63m ≤ 13r aus den Zeilen der Bestandstabelle, mit δ als Parameter und zwei Annahmen in ℤ:
   - LPQ: 6(n − B) ≤ dim HP₂ + q_Y + 3·dim EE + δ;
   - RET-v: δ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν.

   Die Gewichte stehen im Satzkommentar und im Beweis (`linear_combination`). Laut Bericht sind sie das Dual mit Nenner 416 aus `opus-kette-63-13.md`.
2. **2 ≠ 0:** `slope_63_13_moving_ne_two`, `slope_63_13_algorithm_length_ne_two` und, ungefragt, `lower_bound_slope_63_13_ne_two` mit dem Tensorrang. Der Zusatz 2070/427 ist weggelassen.
3. **Gute Richtung mit t ≠ 0:** `exists_good_direction'`. Private Hilfssätze aus `SlopeQuadratic.lean` sind unter gestrichenem Namen kopiert. `lean/` ist unverändert.
4. **2 = 0:** `triangle_witness'` mit 𝒟′ (`DEprime`, `SlopeSixtyThreeCharTwo.lean`). Dazu `quadratic_budget_two` und `weighted_Z63_two`: LPQ folgt dort mit δ = dim 𝒟′.
5. **Probe:** Axiome nur `propext`, `Classical.choice`, `Quot.sound`; Instanz über `ZMod 3` übersetzt; lokaler Bau ohne `sorry`.

## Einordnung

**hergeleitet (Prosa)** — Für 63/13 über jedem Körper bleibt damit genau eine Aussage: bei 2 = 0 die Schranke dim 𝒟′ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν. Das ist das Ziel der Pakete B bis E. Weil 𝒟′ ⊆ 𝒟, reicht die Prosa aus RET. Der Bauplan erlaubt mit 𝒟′ auch die Fassung ohne 2ν; die Annahme in Lean ist die schwächere mit 2ν und nimmt beide.

**hergeleitet (Prosa)** — Neu gegenüber der Prosa: Der Ω-Teil des ersten Brent-Fehlers verschwindet bei Diagonalgestalt, weil das Gradiententupel 2·j ist (`brentU_jDiag_eq_zero`). Das ist kürzer als der Weg über `triangle_coupling` in `opus-kette-63-13.md` §3.4.

**hergeleitet (Prosa)** — **Actions:** Der Lauf `lean-project.yml` am Pull Request ist grün, baut aber nur `lean/`. Die neuen Dateien sind dort nicht übersetzt. Das galt auch für die Pakete 14 bis 19, die nur lokal gebaut sind. Die Forderung „Build in Actions“ im Auftrag war ein Fehler des Begleitchats: Sie stammt aus der Übergabe und passt nicht zum Workflow. Übersetzt in Actions werden die Dateien erst bei der Portierung in Stufe 15.

**offen** — Die Sätze sind ungeprüft. Den lokalen Bau und die Gewichte hat der Begleitchat nicht nachgerechnet. `linear_combination` prüft die Gewichte beim Bau selbst. Ob die kopierten privaten Hilfssätze bei der Portierung doppelt vorkommen dürfen, entscheidet der Portierungsauftrag.
