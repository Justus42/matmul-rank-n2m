Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket H zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 16)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan, Zeile 16 der Abgleichstabelle und Zeile „H“ der Pakettabelle. Hinweise dort: Erst nach dim D = 1 einen Generator wählen. Die drei Koeffizientengleichungen an P ohne Division formulieren, n(P) ≠ 0 erst für den lokalen Schluss verlangen. Die Zeilen 18–20 und Paket I liest du nur, um die Schnittstelle zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 16.
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`: die Prosa zu G0 und zu den nichtdefekten Geraden.
- die Pakete A bis G unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g}/`: Lean-Dateien und Berichte, vor allem die Hinweise für H in `bericht-a9-g.md` und `bericht-a9-f2.md`.

## Ziel

Setze Zeile 16 des Bauplans in Lean um, auf A bis G aufbauend: `defect_line` in der Fassung des Bauplans, also u = 7, dim R = 3 und ein k₀ ≠ 0 mit D = F·k₀ und G0 k₀.

- **G0:** Zu jeder Geraden L gibt es einen Skalar s mit A_n z = s·k₀ und A_n M(x) z = s·M(x) k₀.
- **Nichtdefekte Geraden:** die Folgerungen, die der Bauplan in Zeile 16 nennt, mit der Dichotomie aus G.

u = 7 und dim D = 1 liefert G bereits (`defect_line`). Übernimm das, statt es neu zu beweisen. Passe die Köpfe an die Pakete A bis G an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere so, dass Paket I (G1–G4, Nr. 18–20) ohne Umbau anschließen kann.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-h/`, nämlich `.lean`-Dateien und `bericht-a9-h.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis G importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht G. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen;
  - welche Nummern der Wegdatei eingehen;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für I.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an I oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-h/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Defektgeraden des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
