Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket I (`erkundung/steigung-150-31/lean/paket-a9-i/`, PR #954)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und der Stand der Actions.

**übernommen (Quelle)** — Drei Dateien, ohne `sorry`, nur Standardaxiome:

- **`RigidRanksI.lean`, Nr. 18 (`global_ranks`, G1 und G2b):** range lSum = Alt, dim Alt = 9, die Quotientenbasen aus F′, rk qSum = 7, zSum injektiv, ker T ≠ ⊥.
- **`RigidSingularI.lean`, Nr. 19 (`singular_block`, G3):** dim X_P = 2, rk T_P = 1, keine gemeinsame invariante Gerade, keine reguläre Gerade durch P.
- **`RigidSupportI.lean`, Nr. 20 (`singular_mem_support`, G4):** P ∈ blkSupp k₀.

Abweichungen:

- rk T_P ist als Bilddimension im Gesamtraum geführt.
- „Keine gemeinsame invariante Gerade“ gilt nur über F. Laut Autor reicht das für J und K.
- `Regular` ist neu definiert.
- G4 kommt ohne Wurzelmatrix aus, mit dem eigenen Satz `scalar_of_many_eigvecs`.

**hergeleitet (Prosa)** — Beide Actions-Läufe sind grün. Fertig sind A bis I, also Wegdatei Nr. 1–20 ohne die entfallenen Nr. 13–14. Es fehlen J bis O (Nr. 21–31 und der Abschluss). Die Einschränkung auf F bei G3 ist im Auftrag für J zu beachten: Braucht J die Aussage über einem Erweiterungskörper, muss sie dort nachgezogen werden.
