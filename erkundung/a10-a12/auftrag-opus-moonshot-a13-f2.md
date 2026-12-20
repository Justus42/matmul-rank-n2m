Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Moonshot A₁₃ über F₂ mit Astras Abstieg

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Astras Abstieg (`erkundung/a10-a12/codex-astra-a11-a12-f2.md` mit `test.py`) schließt über F₂ die A-Profile für m = 10, 11, 12 aus. Er ist zweimal gegengelesen: Helium (`antigravity-gegenlesung-a11-a12.md`) und du selbst für A₁₁ (`opus-gegenlesung-m11.md`). Der Abstieg ist eine Induktion über 8 ≤ m ≤ 12 mit Kodimension m + 1 ≤ k ≤ 13. Am Ende fehlt Kapazität: Erlaubt sind höchstens M = 11 Stellen nach Zusammenfassung gleicher Rahmen, verlangt wären 12 oder 13.

Helium vermutet in Teil 2, Punkt 2: Für m = 13 wäre S = 17, also N ≥ 14 nötig. Gilt M ≤ 11 allgemein, schließt derselbe Test auch A₁₃ über F₂ aus.

Warum das wichtig ist: Beim binären ⟨3,2,13⟩ (`erkundung/moonshots/3213-fanokern/`) haben die zwei gesättigten Profile mit k = 39 genau die Daten des A-Typs bei m = 13 (|Ω| = 14, |Y| = 50). Fällt A₁₃ über F₂, bleiben für R_F₂(⟨3,2,13⟩) = 65 nur noch die fünf ungesättigten Profile. Über GF(3) und ℚ gibt es einen 64er, über F₄ realisiert sich das Profil laut Dots Kontrollrechnung.

**Eingebaute Negativkontrolle:** Über F₂ gibt es binäre Verfahren der Länge 5m − 1 für m = 16, 17, 18 (`erkundung/katalog-export/bausteine/3x2x1{6,7,8}-*-gf2*.json`). Laut `opus-c12-resttest.md` haben sie |Ω| = m + 1 und u = 0, also A-Gestalt. Ein Argument, das A₁₃ ausschließt, darf deshalb nicht auch m = 16 ausschließen.

## Frage

Lässt sich Astras Abstieg auf m = 13 (Kodimension bis 14) verlängern, und schließt er dann A₁₃ über F₂ aus?

1. **Verlängern:** Induktion und Hilfsfälle auf 8 ≤ m ≤ 13 und k ≤ 14 ausdehnen. Prüfe, welche Schritte aus §§3–5 sich ändern, etwa die Defektschranken, die Ausnahmefälle mit e_c > 0 oder die Rangsummen 11 und 14 für b′ = 2, 3. Neu ist k = 14 ≥ 14: Der Schluss b ≤ 2 aus „k ≤ 13 < 14“ fällt weg. Was tritt an seine Stelle?
2. **Rechnen:** `test.py` entsprechend erweitern. Die Budgets S = 17 und gegebenenfalls weitere Partitionen. Gilt M ≤ 11, oder was ist das Maximum?
3. **Negativkontrolle:** An welcher Stelle versagt das Argument bei m = 16? Prüfe es an den echten binären 79ern: Welche Zwischengrößen (r_c, Defekte, b, M) haben sie? Ein Argument, das dort nicht versagt, ist falsch.
4. Wenn A₁₃ fällt: Welche Teile des binären Dreizehners sind damit erledigt? Vergleiche mit `erkundung/moonshots/3213-fanokern/chatgpt-3213-binaer-14er-fanokern.md` und Dots späteren Berichten dort.

Wenn der Abstieg bei m = 13 bricht, beschreibe genau, wo und warum. Auch das ist ein Ergebnis.

## Lieferung

- Ein Bericht `erkundung/a10-a12/opus-moonshot-a13-f2.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh` und Logs in `erkundung/a10-a12/opus-moonshot-a13-f2/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-moonshot-a13-f2`.
