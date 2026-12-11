Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket I zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 18–20, G1–G4)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan, die Zeilen 18–20 der Abgleichstabelle und Zeile „I“ der Pakettabelle. Hinweise dort: Für G3 die Diagonalisierbarkeit auf Teilraum und Quotient über ein zerfallendes, quadratfreies Minimalpolynom transportieren. Für G4 Frobeniuswurzeln und Eigenraumdimensionen nur in dem dort genannten Rahmen benutzen. Die Zeilen 21–22 und Paket J liest du nur, um die Schnittstelle zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 18–20.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, §1: G1–G4 in Prosa. G2a (Quotientenbasis) ist schon in Paket F′ formalisiert. Übernimm `quotBasis`, beweise es nicht neu.
- `erkundung/char2-allgemein/claude/chatgpt-a9-q2-abhaengigkeit.md`: Teilung von G2 in G2a und G2b.
- die Pakete A bis H unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g,h}/`: Lean-Dateien und Berichte, vor allem die Hinweise für I in `bericht-a9-h.md` (Blockprojektion `blkProj`).

## Ziel

Setze die Zeilen 18–20 des Bauplans in Lean um, auf A bis H aufbauend:

- **Nr. 18, `global_ranks`:** G1 und G2b. Gemeint sind range lSum = Alt, dim Alt = 9, rk qSum = 7, zSum injektiv und ker T ≠ ⊥. QuotBasis bq und QuotBasis ap übernimmst du aus F′.
- **Nr. 19, `singular_block`:** G3. Ist ker(T_P) ≠ ⊥, dann gilt dim X_P = 2, rk T_P = 1, NoCommonLine(T_P, N_P), und keine reguläre Gerade geht durch P.
- **Nr. 20, `singular_mem_support`:** G4. Ist ker(T_P) ≠ ⊥, dann gilt P ∈ support k₀.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an die Pakete A bis H an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere so, dass Paket J (Geradenträger, Nr. 21–22) ohne Umbau anschließen kann.

**Teilung erlaubt:** eine Datei je Nummer. Schließt Nr. 19 oder 20 nicht, liefere alles Geschlossene ohne `sorry` und beschreibe den Rest im Bericht.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-i/`, nämlich `.lean`-Dateien und `bericht-a9-i.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis H importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht H. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen;
  - welche Nummern der Wegdatei eingehen;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für J und K.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an J oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-i/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zu den globalen Rängen des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
