Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket E zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 10–12)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan. Für dich gelten die Zeilen 10–12 der Abgleichstabelle und Zeile „E“ der Pakettabelle (beide Inklusionen für das Bild von B auf V∞; Annihilator mit J identifizieren, dann dualisieren).
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 10–12.
- `erkundung/char2-allgemein/claude/pruefung-chatgpt-q2-und-reduzibel.md`, Abschnitt A₉: Danach entfällt Paket F, und an seine Stelle tritt F′ (G2a und Q2). F′ braucht von dir Nr. 12, also u + dim D = 8.
- die Pakete A bis D unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d}/`: Lean-Dateien und Berichte, vor allem die Hinweise für Paket E in `bericht-a9-d.md`.
- die Lean-Dateien, die der Bauplan in den Zeilen 10–12 nennt (`Fam3K3:54`, `FamBasics:120`), nur an den genannten Stellen.

## Ziel

Setze die Zeilen 10–12 des Bauplans in Lean um, auf den Paketen A bis D aufbauend:

- **Nr. 10, `block_contraction`:** π₀ ist surjektiv, dim V∞ = 8, π n = π₀ ∘ A n, A(n L)(z L) ∈ D für jedes L, und u + dim D ≤ 8.
- **Nr. 11, `cubic_kernel`:** ker(ev 3) = range(mulR₀) und firstProlong S = J.
- **Nr. 12, `pair_lifts`:** Lifts (0, q L, p L) und (q L, p L, 0) unter B, dazu V∞.map B = zeroPair U′ und **u + dim D = 8**.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an die Pakete A bis D an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere u + dim D = 8 und die Lifts so, dass F′ (Q2: u ≥ 7 aus der Quotientenbasis) und H (Nr. 16) sie ohne Umbau nutzen können.

**Teilung erlaubt:** Die drei Nummern dürfen in getrennten Dateien stehen. Schließt Nr. 12 nicht, liefere Nr. 10 und 11 vollständig. Den Rest beschreibst du im Bericht.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-e/`, nämlich `.lean`-Dateien und `bericht-a9-e.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis D importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht D. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen vom Bauplan;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für F′, G und H.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an F′ oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-e/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zu Kontraktion und Lifts des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
