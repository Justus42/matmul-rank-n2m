Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket G zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 17 und 15)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan. Für dich gelten die Zeilen 15 und 17 der Abgleichstabelle und Zeile „G“ der Pakettabelle (17 vor 15; Zweierblock zählt bei m und j; Auswertungsrang min(5, j) per homogener Interpolation einschließlich Fernpunkt; Kapazitätsfälle als endliche Inzidenzzählung ausgliedern).
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 15 und 17.
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`: die Prosa zum Ausschluss von D = 0 (§2) und zur Einteilung (C8)–(C10).
- `erkundung/char2-allgemein/claude/neon-gegenlesung-a9-dq.md`: die Gegenlesung dieser Stellen mit den Rechnungen im Einzelnen, eine nützliche Beweisskizze.
- die Pakete A bis E und F′ unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2}/`: Lean-Dateien und Berichte, vor allem die Hinweise für G in `bericht-a9-e.md` und `bericht-a9-f2.md`.

## Ziel

Setze die Zeilen 17 und 15 des Bauplans in Lean um, auf den Paketen A bis F′ aufbauend:

- **Nr. 17, `quartic_cut`:** Es gilt dim(XL L) = marks L + j L und dim(U L ⊓ XL L) = dim(XL L) − min 5 (j L). Daraus folgt die Dichotomie: Eine reguläre Gerade hat m_L = 3 bei j_L ≤ 5, eine Ausnahmegerade hat dim X_L = 8 bei j_L > 5.
- **Nr. 15, `defect_ne_bot`:** D ≠ ⊥. Nimm D = ⊥ an. Dann gibt es diese Fälle, und alle führen zum Widerspruch:
  - drei oder mehr Ausnahmegeraden;
  - genau zwei oder genau eine Ausnahmegerade (Kapazität 17 bzw. 5);
  - keine Ausnahmegerade, wo 30 Markierungen bei Kapazität ≤ 29 nötig wären (27 bei fünf vierfach markierten Punkten).
- **Folgerung mit F′:** u = 7 und dim D = 1 über `defect_eq_one`.

Gliedere die Kapazitätsfälle wie im Bauplan als endliche Inzidenzzählung aus, möglichst in einer eigenen Datei. Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere so, dass Paket H (Nr. 16, nichtdefekte Geraden) die Dichotomie und u = 7 ohne Umbau nutzen kann.

**Teilung erlaubt:** Schließt Nr. 15 nicht vollständig, liefere Nr. 17 vollständig und von Nr. 15 alle geschlossenen Fälle ohne `sorry`. Die offenen Fälle beschreibst du im Bericht genau.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-g/`, nämlich `.lean`-Dateien und `bericht-a9-g.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis F′ importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht F′. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch. `decide` auf endlichen Inzidenzfällen ist erlaubt, `native_decide` nicht.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen;
  - welche Nummern der Wegdatei eingehen;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für H.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an H oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-g/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Quartik und Defektgeraden des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
