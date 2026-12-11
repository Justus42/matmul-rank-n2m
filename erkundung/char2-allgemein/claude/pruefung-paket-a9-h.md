Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket H (`erkundung/steigung-150-31/lean/paket-a9-h/`, PR #950)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und der Stand der Actions.

**übernommen (Quelle)** — `RigidG0H.lean` hat 475 Zeilen und 34 Sätze, ohne `sorry`, nur Standardaxiome.

- **`defect_line_G0`:** u = 7, dim R = 3, k₀ ≠ 0 mit D = F·k₀ und G0 k₀.
- **G0:** Je Gerade gibt es einen Skalar s, auch für T z, N z und M(x, y).
- **Defekte Geraden (s ≠ 0):** die Blockgleichungen ohne Division. Eine defekte Gerade meidet den Träger von k₀.
- **Nichtdefekte Geraden:** s = 0 genau dann, wenn U_L ≤ X_L, mit der Dichotomie aus G.
- **Für Paket I neu:** die Blockprojektion `blkProj`.

Σδ = 11 ist nicht formalisiert. Das gehört zum entfallenen Paket F und wird laut Wegdatei nicht gebraucht. Ersatz ist dim S_sl = 1 (`finrank_Ssl_eq_one`).

**hergeleitet (Prosa)** — Beide Actions-Läufe sind grün. Die Pakete A bis H sind fertig, rund 7.100 Zeilen. Es fehlen I bis O, nach Bauplan zuerst I (G1–G4, Nr. 18–20).
