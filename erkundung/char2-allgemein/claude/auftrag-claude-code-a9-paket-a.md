Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket A zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 1–4)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan. Für dich gelten die Zeilen 1–4 der Abgleichstabelle und die Zeile „A“ der Pakettabelle. Den Rest liest du nur, um die Schnittstellen zu Paket B zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 1–4.
- `erkundung/char2-allgemein/claude/codex-a9-rahmen-lean.md`: die Lean-Inventur mit den Bestandsköpfen.
- `erkundung/steigung-150-31/lean/paket-11/bericht-11.md`, Abschnitt „Build“: das Rezept, nach dem du baust.
- die Lean-Dateien, die der Bauplan in den Zeilen 1–4 nennt, und zwar nur an den genannten Stellen.

## Ziel

Setze die Zeilen 1–4 des Bauplans in Lean um:

- **Nr. 1:** Den Bestand verdrahten. Aus `NoCaseA (RatFunc K)` und P11 (`nine_short_scaled_caseA`, `nine_algorithm_length_bound_of_noCaseA`) entstehen `M`, `Scaled M`, `Moves alg M`, `FiberProp M` und `ProfileA M`. Fasse die Voraussetzungen in einer Struktur `hA` zusammen, an die Paket B ohne Umbau anschließen kann.
- **Nr. 2:** `frame_dims` mit den Dimensionen (17, 9, 3, 10, 0, 27) und S = K′.
- **Nr. 3:** `frame_split` mit `SplitData M`.
- **Nr. 4:** `pi_on_parts`, also HE = ⊤ und die π-Werte auf Ω und Y.

Die Satzköpfe im Bauplan sind Entwürfe aus einem Quelltextabgleich ohne Lean-Lauf. Weicht ein Kopf vom Lean-Bestand ab, weil Namen, Typen oder Voraussetzungen anders sind, dann passe ihn an und schreibe die Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das im Bericht zu begründen.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-a/`, nämlich eine oder mehrere `.lean`-Dateien und `bericht-a9-a.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
- **Bau:** wie in Bericht 11. Die Abhängigkeiten aus P11 und dein neues Modul kopierst du nur für die Läufe bytegleich nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die Liste der neuen Sätze mit ihren Köpfen und Abweichungen vom Bauplan;
  - die Build-Tabelle mit Befehlen, Exitcodes und Zeiten;
  - die Axiomausgabe;
  - Hinweise für Paket B, besonders falls die Schnittstelle `hA` anders aussieht als im Bauplan.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht als Text: Kopf, Stand, genaue Stelle des Hängers, vermuteter Weg. Er kommt nicht als `sorry` in die Datei.
- Keine Arbeit an Paket B oder später.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-a/`. PR-Titel und Commit-Betreff sind gleich und enthalten keine Ziffern, keine Zahlwörter und kein Urteil, etwa „Lean-Paket zum Profilrahmen des Starrheitssatzes“. Die Lesenotiz und den LOG-Eintrag ergänzt der Begleitchat.
