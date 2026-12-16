Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): Gegenlesung Astras Rechtecklemma (⟨5,2,5⟩, ⟨4,2,6⟩) und Opus' Abkürzung zu Stapleton + 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand ist der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Teil 1: `erkundung/n2n/codex-astra-werkzeug-s0.md` (Codex, Astra)

Der Bericht behauptet ein neues Lemma: Auf jedem über k(z) definierten p × b-Rechteck mit p, b ≥ 3 hat die tatsächliche Produktauswertung Rang ≥ p + b. Der Beweis läuft über die gemischte Brent-Identität auf einem bewegten 3 × 3-Rechteck. Damit sollen bei ⟨5,2,5⟩ (Länge 38) alle Zustände bis auf drei fallen, und bei ⟨4,2,6⟩ ein weiterer.

Prüfe streng, in dieser Reihenfolge:
1. das Rechtecklemma selbst, auch in Charakteristik 2, mit jeder Voraussetzung;
2. jede Anwendung bei ⟨5,2,5⟩, Zeile für Zeile der Prüftabelle (§7), einschließlich SL5 bei 21 und 63;
3. die Anwendung bei ⟨4,2,6⟩ auf (5,8,12,0,1) mit Δ = 1, γ = 0, und die Zweige mit vollem Faserbild;
4. das lokale Blockmodell zur Frage e ≤ 1: Was zeigt es, und was zeigt es nicht?
5. ob die Programme laufen und was sie tatsächlich testen.

Eingänge sind die Restliste `opus-gegenlesung-525-rest-tv.md` §5 und `opus-werkzeuge-n2m-allgemein.md` §3, dazu die gegengelesenen Werkzeuge aus m = 8 und 9. Prüfe nur, ob sie richtig angewandt werden.

## Teil 2: `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §3.3 (Opus)

Opus ersetzt im Beweis von Stapleton + 1 (`chatgpt-stapleton-plus-eins.md`) die Segre-Geometrie (7). An ihre Stelle setzt Opus die schwache Fassung (7w) über Lemma 8 und die Kopplungsschranke `coupling_bound`, die beide schon in Lean stehen (§3.3, §7.2/7.3). Prüfe:
- ob diese Abkürzung für 4 ≤ n ≤ m trägt;
- ob die Lean-Fassungen von Lemma 8 und `coupling_bound` genau das liefern, was dort benutzt wird.

## Regeln

Lies keine Dateien mit dem Präfix `begleitchat-` und keine andere Gegenlesung dieser beiden Berichte.

## Form

Arbeite in Teilschritten. Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-gegenlesung-astra-s0.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“

Der Bericht enthält:
- ein Gesamturteil je Teil;
- je Prüfpunkt ein Urteil (trägt, trägt mit Reparatur oder Lücke) und die erste Lücke;
- am Ende eine Tabelle der Zustände von ⟨5,2,5⟩, die nach deiner Lesung offen sind.

Lege einen eigenen Branch von `main` an und öffne einen Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Mails, keine Posts, keine Einreichung.
