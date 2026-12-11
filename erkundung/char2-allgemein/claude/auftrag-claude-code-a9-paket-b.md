Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket B zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 5–6)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan. Für dich gelten die Zeilen 5 und 6 der Abgleichstabelle und die Zeile „B“ der Pakettabelle. Zeile 7 und Paket C liest du nur, um die Schnittstelle zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 5–6.
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean` und `bericht-a9-a.md`: Paket A mit der Schnittstelle `CaseA alg M` und den Hinweisen für Paket B.
- `erkundung/char2-allgemein/claude/codex-a9-rahmen-lean.md`: die Lean-Inventur.
- die Lean-Dateien, die der Bauplan in den Zeilen 5 und 6 nennt, nur an den genannten Stellen.

## Ziel

Setze die Zeilen 5 und 6 des Bauplans in Lean um, auf Paket A aufbauend:

- **Nr. 5, `eval_spaces`:** range(ev 2) = S, dim ker(ev 2) = 1, `evOneToJ` ist bijektiv, range(ev 3) = C. Dazu: Jede H-Basis liefert die J-Basis aᵢhⱼ.
- **Nr. 6, `diagonal_witness`:** Es gibt f ≠ 0 mit DiagZeros, und an jeder Ω-Stelle ist vals f L = c · sq(normal L).

Ab Nr. 6 gilt Charakteristik 2 (`[CharP (RatFunc k) 2]` bzw. `[CharP k 2]`). Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an den Bestand und an `CaseA` an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das im Bericht zu begründen. Laut Bericht A musst du `Jspace` qualifizieren.

Schnittstelle zu Paket C: Exportiere den Diagonalzeugen so, dass Paket C (`normal_basis`, Nr. 7) ihn ohne Umbau benutzen kann.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-b/`, nämlich `.lean`-Dateien und `bericht-a9-b.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Paket A importierst du, du änderst es nicht.
- **Bau:** wie in Bericht A. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Gibt es auf `main` schon `erkundung/steigung-150-31/lean/paket-a9-module.txt`, ergänze dort nur deine eigenen Zeilen. Dann prüft Actions dein Paket mit.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen vom Bauplan;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für Paket C.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht als Text: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an Paket C oder später.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-b/` und gegebenenfalls deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zum Diagonalzeugen des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
