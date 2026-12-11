Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket C zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 7)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan. Für dich gelten Zeile 7 der Abgleichstabelle und Zeile „C“ der Pakettabelle. Zeile 8 und Paket D liest du nur, um die Schnittstelle zu sehen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 7.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, §1: die Prosa zu Unisolvenz und Quotientenbasis. Den Rest nur bei Bedarf.
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean` und `paket-a9-b/RigidWitnessB.lean`, dazu die Berichte `bericht-a9-a.md` und `bericht-a9-b.md`. Vor allem die Hinweise für Paket C und die Struktur `DiagWitness`.
- die Lean-Dateien, die der Bauplan in Zeile 7 nennt (`K327Defs:184 Theta_apply` u. a.), nur an den genannten Stellen.

## Ziel

Setze Zeile 7 des Bauplans in Lean um, auf Paket B aufbauend: `normal_basis (hf : DiagWitness f)`. In Charakteristik 2 soll gelten:

- **`IsBasisFamily f`:** Der Diagonalzeuge ist eine H-Basis. Quadratwurzeln brauchst du nur an der Koeffizientenmatrix.
- **`PureRelation R₀`:** R₀, das Tripel der Koordinatenquadrate in der f-Basis, ist eine Relation.
- **λ ≠ 0:** An jeder Ω-Stelle ist der Skalar λ (in Paket B c) ungleich null. Das hat Paket B ausdrücklich offengelassen.
- **Unisolvenz:** Die Kubikauswertung an den zehn Ω-Normalen ist bijektiv. Die zehnte Spalte ist λn₀n₁n₂.
- **`AtMostFourThrough n`:** Durch jeden projektiven Punkt gehen höchstens vier Normalen, auch nach Körpererweiterung, über den Rang der Kubikauswertung.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an den Bestand und an `CaseA` und `DiagWitness` an. Schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere die Ergebnisse so, dass Paket D (Zeilenmodell, Nr. 8) sie ohne Umbau nutzen kann. Später braucht auch das neue Paket F′ (Quotientenbasis G2a und Q2) die Unisolvenz.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-c/`, nämlich `.lean`-Dateien und `bericht-a9-c.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Pakete A und B importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht B. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen vom Bauplan;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für Paket D und F′.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht als Text: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an Paket D oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-c/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Normalenbasis des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
