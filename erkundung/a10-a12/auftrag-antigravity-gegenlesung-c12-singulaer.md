Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung Dot, C₁₂ singuläre Projektionen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-c12-singulaer`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Gegenstand

Dots Bericht `erkundung/a10-a12/chatgpt-c12-singulaere-projektion.md` mit Programmen unter `chatgpt-c12-singulaere-projektion/` (`search.cpp`, `search4orb.cpp`, `beweglich-exakt.py`, `run.sh`). Er überträgt Astras Projektionstest (`codex-astra-c12-rest3.md`, von dir gegengelesen in `antigravity-gegenlesung-c12-rest3.md`) auf die Reste mit k_H = 11 und behauptet: Nr. 4 fällt, der Fünferteil von Nr. 6 fällt, Nr. 5 fällt, wo U keinen linearen Annullator hat. Der Begleitchat hat `run.sh` nachgelaufen, die Ausgaben sind zeichengleich.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Punkt: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel).

1. **§1:** Was aus Astras Rahmen übernommen wird, gilt das bei k_H = 11 und in Nr. 4 bis 6 genauso? Trägt Dots Ersatz „U hat keinen Annullator“ für „S hat keinen Annullator“ bei Nr. 5 (L = 21)?
2. **§2, Rangbedingung:** rk M(c(v)) = 2 bei j = 0 und 3 bei j = 1, a₀ = 3 + j, die Punktsumme Σ_P(5 − h + dim D_P) ≥ 21 − j (mit Fables (B4)), der Sollrang 2 + 9h − 3a₀ − dim F, h ≥ 2.
3. **§2, Aufzählung:** Erfasst `search4orb.cpp` bei a₀ = 4 alle Matrixräume (drei Achtdimensionalräume, Stabilisatoren links und rechts)? Bleiben die Tests unter diesen Identifikationen invariant? Lies den Code an den Stellen, die das tragen.
4. **§3:** die Herleitung R = (D, E, 0, 0) in Nr. 6 bei annullierbarem U, der bedingte Ausschluss ohne gemischte Syzygie, und dass `beweglich-exakt.py` wirklich nur das Normalenmodell bezeugt.
5. **§4:** dim K_uw = 3 in Nr. 1, 2, 8 und in Nr. 7 außer im Rang-2-Fall, und die Schranke δ_Y ≤ 2ℓ₀.

Benenne, wo F₂ gebraucht wird, und ob ein Schritt stillschweigend mehr verlangt, als die Quellen geben.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/a10-a12/antigravity-gegenlesung-c12-singulaer.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
