Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): C₁₂ über F₂, exakter Resttest

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Über F₂ ist bei m = 12 nur noch das Profil C₁₂ (4,0,1,0,1,4,0) offen. A₁₂ ist ausgeschlossen und gegengelesen: `erkundung/a10-a12/codex-astra-a11-a12-f2.md` und `antigravity-gegenlesung-a11-a12.md`.

Astra hat C₁₂ eingeengt (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`, Programm im Ordner daneben):
- k = 10 fällt.
- Es bleiben (k_H, L) ∈ {(11, 20), (11, 21), (12, 23)}.
- In §7 steht ein exakter Resttest ohne Ausgabevariablen. Je Stelle wählt man eine binäre 3×2-Linksmatrix (auf Y einer der 21 Rang-eins-Typen, auf Ω einer der 42 Rahmen) und zwei binäre rechte Zeilen der Länge m. Verlangt sind gleichzeitig Produktrang 5m − 1 und Pfadrang 2m − 1. Laut Astra ist das notwendig und für die Ausgabeergänzung hinreichend.

Gerechnet hat er den Test nicht. E₁₁ bearbeitet parallel ChatGPT, das gehört nicht zu diesem Auftrag.

## Frage

Lässt sich Astras Resttest für C₁₂ in eine endliche Rechnung übersetzen, die in vertretbarer Zeit läuft? Wenn ja, rechne sie.

1. **Prüfe zuerst §7.** Ist der Test wirklich notwendig und hinreichend? Stimmen die Zahlen für C₁₂ (|Ω|, |Y|, die Ränge)?
2. **Schätze die Größe** des Suchraums. Welche Bedingungen aus Astras §§2–7 und aus den Profilfiltern schneiden ihn vorab? Welche Symmetrie lässt sich herausteilen (GL₃(F₂) × GL₂(F₂), Vertauschungen)?
3. **Rechne,** wenn es geht, für die drei Paare (k_H, L) getrennt. Positivkontrolle: Der Test muss ein bekanntes binäres Verfahren der Länge 5m für ein kleines m finden, zum Beispiel aus `verfahren/`.
4. Wenn die volle Rechnung zu groß ist, beschreibe genau, warum, und was der kleinste Zwischenschritt wäre, der noch etwas ausschließt.

## Lieferung

- Ein Bericht `erkundung/a10-a12/opus-c12-resttest.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh` und Logs in `erkundung/a10-a12/opus-c12-resttest/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-c12-resttest`.
