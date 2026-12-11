Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket D zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 8–9)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan. Für dich gelten die Zeilen 8 und 9 der Abgleichstabelle und Zeile „D“ der Pakettabelle (Risiko: Γ² als symmetrische Arrays, Eigenbasis faserweise auch bei mehrfachen β). Die Zeilen 10–12 und Paket E liest du nur, um die Schnittstelle zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 8–9.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, §1: die Prosa zum Zeilenmodell. Den Rest nur bei Bedarf.
- die Pakete A, B und C unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c}/`: Lean-Dateien und Berichte, vor allem die Hinweise für Paket D.
- die Lean-Dateien, die der Bauplan in den Zeilen 8 und 9 nennt (`SlopeFrame:98`, `FamBrent:51` und `:124`, `K327Fibers:231`, `K327Operators:88`), nur an den genannten Stellen.

## Ziel

Setze die Zeilen 8 und 9 des Bauplans in Lean um, auf den Paketen A bis C aufbauend:

- **Nr. 8, `row_model`:** Zeilenraum V = ker tr auf Γ²F³ ⊗ F³ mit dim V = 17 und Zeilenauswertung `Module.Dual F V ≃ₗ[F] S`.
  - An allen Stellen gilt z = a⊗q, Tz = b⊗q + a⊗p und Nz = b⊗p.
  - Auf Ω gilt z = λa²⊗ν, und das Büschel pencil x y = x²I + xyT + y²N erfüllt `pencil x 1 (z L) = λ L • pureSq (x • a L + b L) (ν L)` mit ν = n^[2].
- **Nr. 9, `block_model`:** V ist die innere direkte Summe der Y-Blöcke X P = P²⊗G P, mit P₀ = 1, G P ≤ (P^[2])^⊥ und 1 ≤ dim G P ≤ 2. T und N erhalten jeden Block. Es gibt eine Basis von V × V, indiziert durch Y, mit Werten (zₛ, βₛzₛ) zum Begleiteigenwert βₛ. Das muss auch bei mehrfachen β gelten.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an den Bestand und an die Pakete A bis C an, und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere die Ergebnisse so, dass Paket E (Nr. 10–12) und das neue Paket F′ (Quotientenbasis G2a und Q2) sie ohne Umbau nutzen können. Für F′ brauchen wir vor allem z, Tz und Nz auf Ω und die Zeilenauswertung.

**Teilung erlaubt:** Nr. 8 und Nr. 9 dürfen in zwei Dateien stehen. Wird Nr. 9 zu groß, liefere Nr. 8 vollständig und Nr. 9 so weit wie möglich ohne `sorry`. Den Rest beschreibst du im Bericht.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-d/`, nämlich `.lean`-Dateien und `bericht-a9-d.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis C importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht C. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen vom Bauplan;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für Paket E und F′.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an Paket E oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-d/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zum Zeilenmodell des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
