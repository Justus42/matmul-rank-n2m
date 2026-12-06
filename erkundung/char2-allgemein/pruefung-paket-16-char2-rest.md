Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Paket 16 in Charakteristik 2, Rest (PR #531, Auftrag `auftrag-lean-c16-char2-rest.md`)

**übernommen (Quelle)** — Claude Code (Opus 5.5, zwei Blöcke ab 14:40 UTC, Abschluss 15:08 UTC) meldet neue Sätze in `SlopeSixteenCharTwo.lean`:
- **Ziel 1, erreicht:** `pencil_rank_lsc`, `pencil_rank_generic`, `generic_good_directions`. Es gibt unendlich viele gute Richtungen mit demselben R und demselben Y-Rang.
- **Ziel 4, erreicht unter `FiberProp`** (wie bei B = 4): `c16_R1_u_ne_false` (§5.2) und `c16_R1_u0_false` (§5.3/§5.4). Für §5.4 ersetzt ein Rangschluss über die Paarabbildung die Ratio-Gruppen.
- **Zusammenbau für w = 1:** `c16_B3_w1_Yline` und `c16_B3_w1_Yline_of_alg` schließen (ν, R) = (0, 0) und (0, 1) aus. Es bleibt nur der Y-Linien-Zweig (ν, R, u, q, σ, ε) = (1, 0, 1, 1, 1, 2).
- **Ziel 2 (w = 0) offen:** Es fehlen das δ_T-Budget, die Diagonalsurjektivität und das Normalformlemma.
- **Ziel 3 (ν = 1) offen:** Das Teilergebnis `theta_grad_E0` deckt nur q_Y = 0 ab. Bei q_Y = 1 bleibt der Anteil des ersten Brent-Fehlers außerhalb von Ω.
- **Befund zur Prosa:** §4.2 von `chatgpt-c16.md` übernimmt (33) nur als notwendige Bedingung; die Herleitung hängt an (24) aus der Vorarbeit. §4.2 ist also nicht in sich geschlossen. Kein Prosaschritt hat sich als falsch erwiesen.
- **Ziel 5 offen**, keine neuen Challenge- und Solution-Dateien.
- **Prüfungen:** Build mit Exitcode 0, 35 Axiomzeilen nur mit den Standardaxiomen, Probe über ZMod 2 fehlerfrei.
- **Regelabweichung:** Claude Code hat versehentlich nicht committete Änderungen mit `git checkout` verworfen und sie aus der Kopie unter `lean/YangBounds/` wiederhergestellt. Die Kopien sind danach gelöscht worden.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, ohne eigenen Lean-Lauf:
- `SlopeSixteenCharTwo.lean` hat jetzt 2254 Zeilen; die SHA-256 beginnt mit `3681b3b1` und endet mit `d62c`, wie gemeldet.
- Es gibt keine `sorry`, `admit`, `native_decide`, `axiom` oder `opaque` außerhalb von `#print axioms`, dafür 35 `#print axioms`-Zeilen.
- Die neun genannten Sätze stehen in der Datei.
- PR #531 ändert nur Dateien unter `paket-16/`.

**offen** — Für m = 16 in Charakteristik 2 fehlen in Lean noch w = 0 bei B = 3 und der Y-Linien-Zweig ν = 1. Für beide ist die Prosa nicht in sich geschlossen: Sie hängt an (24) und am δ_T-Budget der Vorarbeit `chatgpt-restprofile-15-16.md`.

Hinweis: ChatGPTs Gegenlesung `steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §2 und §3 enthält eine eigenständige, charakteristikfreie Herleitung des Dreieckszeugen und der Kappen δ_T ≤ min(h* + v + B, 2v + B, 2N). Das könnte das fehlende δ_T-Budget für w = 0 liefern.

Keine Gegenlesung durch ein Nicht-Claude-Modell.
