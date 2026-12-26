Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT-6.2 Astra, Reasoning medium): Erzwingt eine Ersparnis von eins über F₂ m ≥ 16? Dritter Anlauf

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `astra-sechzehner`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Frage

Ein Verfahren für ⟨3,2,m⟩ über F₂ habe die Länge 5m − 1. Folgt dann m ≥ 16?

Daraus folgt R₂(⟨3,2,m⟩) = 5m für alle m ≤ 15 in einem einzigen Satz. Er würde die Fallanalysen bei 12 bis 15 ersetzen, vor allem ihre Formalisierung in Lean. Auch eine allgemeinere Form, etwa „Ersparnis k erzwingt m ≥ 16k“, ist willkommen.

## Bisherige Anläufe

Fable hat den Satz zweimal nicht erreicht:
- `erkundung/moonshots/claude/fable-sechzehner-satz.md`: Teilsätze, Flaggenlemma.
- `erkundung/moonshots/claude/fable-sechzehner-eins.md`: Kernsatz N1, Transporter als lineare Syzygien, Gradidentität, Normalformen, Sparblöcke. §9 nennt, wo es hängt. Offen sind die Vermutungen (V1′) und (V-h).

Die straffe Seite ist für m ≤ 15 gegengelesen erledigt (`opus-sechzehner-schlupf.md`, `-keimpaare.md`, `-defekt.md` in `erkundung/moonshots/claude/`). Offen ist die Klasse θ ≥ 1 (`opus-sechzehner-theta-karte.md`, `opus-vh-ersparnis-eins.md`).

## Neu seit Fables zweitem Anlauf

Bei der Fallanalyse von 14.3 sind Werkzeuge entstanden, die nach den Gegenlesungen nicht an m hängen. Sie stehen alle in `erkundung/char2-allgemein/`; den Stand jedes Berichts zeigt `erkundung/stand.yml`.
- **Sättigungslemma S\*** (`chatgpt-14-3-h5-saettigung.md` §1): Erzeugen die inaktiven Gruppentupel den ganzen Kern J der Summenabbildung, so liegen alle Relationen im beobachteten Teil, und die fehlenden reinen Pfade sind global unabhängig.
- **Slotcode und Farb-Koeffizientenpreis** (`chatgpt-14-3-h5-ungesaettigt.md` §2, §4): Der Relationscode der fehlenden Slots ist R_\* mit dim R_\* = (β − m) − t. Dazu die lineare Abbildung D mit d₀ + d₁ + d₂ = 0, die auf dem Inaktivraum verschwindet.
- **Gegenlesung dieser Kette** (`opus-gegenlesung-h5-kette.md`): Sie trägt. Teil 2 nennt den Übertrag und zwei offene Strukturfragen.
- **Punktpreis B″ ohne Direktheit der Farbhüllen** (`opus-14-3-h6-ungesaettigt.md` §2, gegengelesen in `antigravity-gegenlesung-h6-ungesaettigt.md`).
- **Einzelgruppenpreis für erlaubte Slots** (`chatgpt-14-3-h4-rest.md` §2, nicht gegengelesen).

## Rahmen

Den Lösungsweg wählst du selbst. Ein Vorschlag, kein Muss: Teste zuerst (V1′), (V-h) oder eigene Vermutungen rechnend an den vorhandenen Registern und Sparblöcken. Beweise erst danach, was die Rechnung trägt.

- **Eingänge:** Nicht verwenden darfst du die R₂-Werte bei 10 bis 15 und die Fallanalysen dahinter. Erlaubt sind B-040, B-043, A₉ (B-045), Lemma F, DIM, der Kopplungspreis 44/9, s = 0, ρ_H = 0 über F₂ und die oben genannten Werkzeuge. Hängt ein Schluss an einem nicht gegengelesenen Werkzeug, kennzeichne das.
- **Teilergebnisse zählen**, etwa die ganze Klasse θ ≥ 1 für m ≤ 15 auf einmal oder ein Beweis von (V-h).
- **Unwahrscheinliche Wege** sind ausdrücklich erwünscht. Schreib einen Weg erst ab, wenn er wirklich nicht trägt, und begründe es.
- **Abbruch:** Kommst du nicht weiter, benenne die genaue Hängestelle und lege die gescheiterten Ansätze unter `versuche/` ab.
- **Lean:** Nenne am Ende kurz, welche Teile deines Arguments in Lean einfach wären und welche schwer.

## Lieferung

- `erkundung/moonshots/astra-sechzehner.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel der Ergebnisse. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Falls gerechnet wird: `erkundung/moonshots/astra-sechzehner/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, mindestens eine absichtlich verfälschte Gegenprobe; der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `astra-sechzehner` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
