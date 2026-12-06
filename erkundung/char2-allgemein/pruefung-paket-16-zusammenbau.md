Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Paket 16, Folgeauftrag (PR #531, Zusammenbau für 2 ≠ 0)

**übernommen (Quelle)** — Claude Code (Opus, drei Blöcke ab 10:35 UTC, bis 11:16 UTC) meldet für `erkundung/steigung-150-31/lean/paket-16/`:
- **B ≠ 4:** `c16_B_ne_four` und `c16_B_ne_four_of_alg`, in jeder Charakteristik.
- **B ≠ 3:** `c16_B_ne_three`, nur für 2 ≠ 0. B = 3 läuft dort auf den Restzweig `c16_B3_branch` hinaus. Diesen schließt §3.1 von `chatgpt-c16.md`, mit den neuen Sätzen `theta_grad`, `grad_pair_dependent`, `quad_gradient`, `koszul_false` und dem vorhandenen `quad_triple_false`.
- **Gradientensatz:** Er läuft nicht über den ggT wie in der Prosa, sondern über die Einschränkung auf Geraden. Dabei wird 2 ≠ 0 benutzt.
- **Hauptsätze:** `yang_plus_one_sixteen_algorithm_length` und `lower_bound_yang_plus_one_sixteen`, also 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩) für Körper mit (2 : K) ≠ 0.
- **Challenge und Solution:** Die Challenge-Aussage heißt `MatMulRank.rank_three_two_yang_plus_one_sixteen`. Die `#check`-Ausgaben sind nach `cmp` gleich. Der Definitionsblock hat dieselbe SHA-256 wie in den Paketen 14 und 15.
- **Bau:** Exitcode 0, 73 Axiomzeilen nur mit `propext`, `Classical.choice` und `Quot.sound`. Die Probe über ZMod 2 und ZMod 3 ist gelöscht, `lean/` ist unverändert.
- **Abweichung vom Auftrag:** Die drei verlangten Ungleichungen sind nicht formalisiert, nämlich ν + σ ≤ g + 2d, „R = 1 und a_U = 0 ⇒ ν ≥ 1“ und die Ungleichungen mit p. Für 2 ≠ 0 werden sie nicht gebraucht; für Charakteristik 2 bleiben sie offen.
- **Regelabweichungen:** Das Wort „bewiesen“ steht einmal im Bericht und meint den Weg der Prosa, keinen Status. Der Commit-Betreff `e657612` enthält ein Zahlwort; ohne Force-Push ist das nicht korrigierbar. Beides ist im Bericht vermerkt.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, ohne eigenen Lean-Lauf:
- PR #531 fügt nur die vier Dateien unter `paket-16/` hinzu; unter `lean/` gibt es keine Änderung gegenüber `main`.
- In `SlopeSixteen.lean` (3764 Zeilen) und `SolutionYangPlusOneSixteen.lean` stehen weder `sorry`, `admit`, `native_decide`, `axiom` noch `opaque` außerhalb von `#print axioms`. Es gibt 73 `#print axioms`-Zeilen.
- Der Hauptsatz verlangt nur `[Field K]` und `(2 : K) ≠ 0`. Er stützt sich sichtbar auf `c16_restriction`, `c16_B_ne_two` und `c16_B_ne_three`.
- Die Challenge-Aussage ist dieselbe Ungleichung mit derselben Voraussetzung.

**offen** — Kein eigener Build und kein eigener `cmp`. Keine Gegenlesung der Lean-Aussagen gegen `chatgpt-c16.md`. Dafür ist ein Nicht-Claude-Modell nötig, weil Autor und Begleitchat Claude sind. Charakteristik 2 für m = 16 (§4, §5 der Vorlage) ist nicht begonnen. Ein Status ergibt sich erst aus einer Prüfung nach Abschnitt 5.
