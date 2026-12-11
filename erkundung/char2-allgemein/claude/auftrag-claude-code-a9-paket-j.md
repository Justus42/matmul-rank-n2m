Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket J zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 21–22, G5–G6)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan, die Zeilen 21 und 22 der Abgleichstabelle und Zeile „J“ der Pakettabelle. Hinweis dort: Blockvereinigungen über ihre endlichen Punktmengen gewichten, damit Schnittpunkte bei G6 richtig zählen. Die Zeilen 23–24 und Paket K liest du nur, um die Schnittstelle zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 21–22.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`: G5 und G6 in Prosa.
- die Pakete A bis I unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g,h,i}/`: Lean-Dateien und Berichte, vor allem die Hinweise für J in `bericht-a9-i.md`.

**Achtung:** `singular_block` (G3) aus Paket I gilt für „keine gemeinsame invariante Gerade“ nur über dem Grundkörper F. Prüfe, ob G5 oder G6 die Aussage über einem Erweiterungskörper brauchen. Wenn ja, ziehe sie in J nach und vermerke das im Bericht.

## Ziel

Setze die Zeilen 21 und 22 des Bauplans in Lean um, auf A bis I aufbauend:

- **Nr. 21, `no_line_support` (G5):** Für ℓ ≠ 0 gilt S ⊓ KOn(sitesOn ℓ) = ⊥. Alle 44 Stellen zählen. Gebraucht wird die formale Identität ℓF₂ = gR₀ aus Nr. 11, also aus Paket E.
- **Nr. 22, `two_exceptions` und `singular_intersection` (G6):** eN = 2, und es gibt genau einen singulären Punkt P. Dazu: P = meet E₁ E₂, ker T ≤ X P und dim(ker T) = 1.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an die Pakete A bis I an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere so, dass Paket K (Deformation und ρk = 3, Nr. 23–24) und L (eN aus J) ohne Umbau anschließen können.

**Teilung erlaubt:** eine Datei je Nummer, die endliche Zählung gern in einer eigenen Datei. Schließt Nr. 22 nicht, liefere Nr. 21 vollständig und von Nr. 22 alles Geschlossene ohne `sorry`.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-j/`, nämlich `.lean`-Dateien und `bericht-a9-j.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis I importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht I. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch. `decide` auf endlichen Fällen ist erlaubt, `native_decide` nicht.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen;
  - welche Nummern der Wegdatei eingehen;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für K und L.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an K oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-j/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zu Geradenträger und singulärem Schnitt des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
