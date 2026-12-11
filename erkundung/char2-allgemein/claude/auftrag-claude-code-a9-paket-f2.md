Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket F′ zum Starrheitssatz für ⟨3,2,9⟩ (Quotientenbasis G2a und Q2)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Anlass

Der Bauplan sah ein Paket F für Nr. 13–14 vor (Spektralschnitt, Brent-Budget). Nach `chatgpt-a9-q2-abhaengigkeit.md` und der Lesenotiz `pruefung-chatgpt-q2-und-reduzibel.md` entfällt es. An seine Stelle tritt F′: die Quotientenbasis (G2a) und daraus u ≥ 7 (Q2). Mit `finrank_Dsp_le_one` aus Paket E folgt dann dim D ≤ 1.

## Leseliste

- `erkundung/char2-allgemein/claude/chatgpt-a9-q2-abhaengigkeit.md`: die Eingänge von G2a und Q2, mit Nummern der Wegdatei.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`, §1 bis einschließlich Zeile 42: der Beweis der Quotientenbasis über die zehn Kubikmonome und die Unisolvenz. Der Absatz ab Zeile 44 (G2b) gehört nicht dazu.
- `erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md`, §1.1 (Zeilen 15–35): Q1 und Q2. Für A₉ ist s = |Ω| = 10, also ε = 3u − 20 ≥ 0 und u ≥ 7.
- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: nur Zeile 18 der Abgleichstabelle (QuotBasis) und die Pakettabelle zur Orientierung.
- die Pakete A bis E unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e}/`: Lean-Dateien und Berichte, vor allem die Hinweise für F′ in `bericht-a9-c.md`, `bericht-a9-d.md` und `bericht-a9-e.md`.

## Ziel

1. **G2a, `quot_basis`:** Die zehn Klassen [b_L ⊗ q_L], L ∈ Ω, bilden eine Basis von E/V. Grundlage sind die Unisolvenz aus Paket C und das Zeilenmodell aus Paket D. Nr. 13–16 der Wegdatei dürfen nicht eingehen. Gleichwertig darf man zeigen, dass die Θ-Matrix der zehn Stellen regulär ist und die Klassen [a_L ⊗ p_L] dieselben sind. Schreibe in den Bericht, welche Form du gewählt hast.
2. **Q2, `pair_rank_ge_seven`:** Mit S_sl = (A ⊗ U′) ∩ (V ⊕ V) gilt dim S_sl = 3u − 20. Daraus folgt u ≥ 7. Der Weg steht in GO §1.1: Die doppelte Quotientenbasis gibt 2s = 20 unabhängige Klassen in (A ⊗ U′) / ((A ⊗ U′) ∩ V²).
3. **Folgerung:** dim D ≤ 1 über `finrank_Dsp_le_one` aus Paket E.

Die Satzköpfe formulierst du selbst, passend zu den Paketen A bis E. Schwäche keine Aussage ab, ohne das im Bericht zu begründen. Exportiere so, dass Paket H (Nr. 16, mit D ≠ ⊥ aus Nr. 15) über `finrank_Dsp_eq_one` ohne Umbau an u = 7 und dim D = 1 kommt.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-f2/`, nämlich `.lean`-Dateien und `bericht-a9-f2.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis E importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht E. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen;
  - welche Nummern der Wegdatei tatsächlich eingehen;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für G und H.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Merkst du, dass G2a doch eine Aussage aus Nr. 13–16 braucht, hör an dieser Stelle auf und beschreibe die Abhängigkeit genau. Das wäre ein wichtiger Befund.
- Keine Arbeit an G oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-f2/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Quotientenbasis des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
