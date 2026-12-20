Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): A₁₁ und A₁₂ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Dein Ausschluss von A₁₀ über F₂ (`erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`) ist zweimal gegengelesen, ohne falschen Schritt:
- `erkundung/a10-a12/antigravity-gegenlesung-farben.md` (zwei Präzisierungen in §3);
- `erkundung/a10-a12/opus-gegenlesung-f2-kette.md`.

Nach `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` bleiben über F₂ bei m = 11 die Profile A₁₁ (L = 18) und E₁₁, bei m = 12 die Profile A₁₂ (L = 18) und C₁₂. E₁₁ und C₁₂ bearbeitet ein anderer Agent.

## Frage

Trägt deine Maschine (Farbzerlegung, binäre Relationen, endlicher Test) auch für A₁₁ und A₁₂ über F₂? Wenn ja, schließe sie aus. Wenn nein, zeige genau, wo sie bricht und was dort fehlt.

Opus nennt in seiner Gegenlesung (Teil 2, Punkt 2) zwei Stellen, die bei A₁₁ nicht automatisch gelten:
- AF (9), weil die Relationsmatrix nicht automatisch rational unabhängig ist (`erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, §1.3);
- h_ω ≠ 0, weil dort j = 2 ist.

Helium schlägt eine schärfere Fassung des lokalen Farbtests vor (Teil 2, Punkt 1). Die A₁₂-Daten stehen in `erkundung/chatgpt-m12-defektreduktion.md`. Bei A₁₁ ist h* = 3, bei A₁₂ ist h* = 4: Prüfe, welche deiner Zählungen sich dadurch verschieben.

Fang mit A₁₁ an. Wenn A₁₁ an einer Stelle hängen bleibt, die du nicht überwindest, berichte das und versuche A₁₂ nur, wenn es dort anders liegt.

## Lieferung

- Ein Bericht `erkundung/a10-a12/codex-astra-a11-a12-f2.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen, und gib eine Liste aller übernommenen Eingänge.
- Programme mit `run.sh` und `run.log` in `erkundung/a10-a12/codex-astra-a11-a12-f2/`. Positivkontrolle wie zuletzt.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `codex-astra-a11-a12-f2`.
