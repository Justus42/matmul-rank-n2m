Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: E₁₁ und C₁₂ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 5, 6, 9, 11).

## Lage

Über F₂ ist A₁₀ ausgeschlossen (`erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`, zweimal gegengelesen). Nach `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` bleiben über F₂ noch:
- bei m = 11: A₁₁ und E₁₁ (4,0,1,0,0,4,0);
- bei m = 12: A₁₂ und C₁₂ (4,0,1,0,1,4,0).

A₁₁ und A₁₂ bearbeitet Codex.

Dein Kartenbericht (`erkundung/a10-a12/chatgpt-a10-binaere-kartenblaetter.md`) hat gezeigt: Über F₂ liegen die Y-Punkte im Bild der Fano-Ebene, und Dimensionsbudgets leeren ganze Zweige. Astra hat dazu drei binäre „Farben“ und zwei binäre Relationen benutzt.

Material zu E₁₁:
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`;
- `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` (Δ_A ≤ 1 ausgeschlossen);
- `chatgpt-b10-b11-deltaA-zwei-gram.md` (Δ_A = 2: 60 Hilfstupel bleiben).

Zu C₁₂: `erkundung/chatgpt-m12-defektreduktion.md`.

## Frage (ein Ziel)

Fällt E₁₁ über F₂, wenn man die Fano-Binarität benutzt (Punktzahl, Farben, binäre Relationen)?

**Abbruchregel:**
- Wenn E₁₁ nach einem ersten Durchgang durch die Zweige keinen Hebel zeigt, hör auf und liefere eine Tabelle mit den Gründen.
- Nur wenn E₁₁ fällt oder fast fällt, prüfe kurz, ob dasselbe Argument C₁₂ trifft.

## Lieferung

Ein Bericht als .md-Datei mit einer Tabelle: Zweig, Lage vorher, Lage über F₂, Begründung. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen bitte als Skript mitliefern.
