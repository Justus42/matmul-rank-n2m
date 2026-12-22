Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der straffen Typen bei m = 14 über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-typ-3000.md` (mit `chatgpt-typ-3000/`, darin `mark14.py`) und `erkundung/char2-allgemein/chatgpt-typ-4001.md`, beide von Dot und nicht gegengelesen. Behauptet ist: 14.1 und 14.2 fallen. Nach `opus-m14-f2-lage.md` §0 fällt damit auch der Zweig θ = 0 von 14.3 (über (H5)). Davon hängt ab, was bei m = 14 überhaupt offen ist (Plan dort §8, Punkt 1).

Eingänge zum Abgleich: `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4, §9; `erkundung/a10-a12/fable-beweisarchitektur.md` §§1–3, 7; `erkundung/a10-a12/opus-moonshot-a13-f2.md` §4; `erkundung/a10-a12/chatgpt-a13-restfall.md` (gegengelesen in `opus-gegenlesung-a13-restfall.md`).

## Teil 1: Urteil (zuerst und vollständig)

- Tragen die Ausschlüsse von 14.1 und 14.2 unter ihren Eingängen? Lass die Programme selbst laufen und baue mindestens eine tragende Zählung unabhängig nach.
- Welche Rangeingänge brauchen sie? Braucht S1 bei j = 2, 3 die volle C₁₂-Kette und die 55, oder genügen straffe 59er und 54er? Hängt m = 14 hier an E₁₁?
- Trägt der Schluss „θ = 0 von 14.3 fällt mit 14.2“ aus `opus-m14-f2-lage.md` §0?

Urteil je Prüfpunkt: trägt, trägt mit Korrektur oder trägt nicht, dazu ein Gesamturteil. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.

## Teil 2

Höchstens drei vermutete Punkte.

## Rahmen

- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens vier Stunden.
- Lieferung: genau eine Datei `erkundung/char2-allgemein/opus-gegenlesung-typ-3000-4001.md`, dazu ein gleichnamiger Ordner. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
