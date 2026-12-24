Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Sechzehner-Satz, die Klasse θ ≥ 1 auf die bekannten Profile abbilden

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`, dann `versuche/V-SS-sechzehner-schlupf.md`.

## Lage

Der Bericht `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` (nicht gegengelesen) zeigt in S4: Bei k = 1 und m ≤ 15 ist g = 0. Ein binäres Verfahren der Länge 5m − 1 hat dann entweder einen Produktspann mit straffer Basis, oder es liegt in der **Klasse θ ≥ 1** mit |Ω| ≥ m + 2. Die straffen Fälle sind fast erledigt (Satz G bis m = 15, dazu der Parallelauftrag `opus-sechzehner-defekt`). Für den ersten Schritt des Sechzehner-Satzes bleibt damit vor allem die Klasse θ ≥ 1 bei m = 13, 14 und 15.

Diese Klasse ist bekannt. Laut `opus-sechzehner-schlupf.md` §4 und Fables `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§6, 9 ist sie der nicht straffe Zweig der Profile 13.3, 14.3 und 15.3 (θ ≥ 1). Für 13.3 mit θ ≥ 1 gibt es eine gegengelesene Kette auf Papier, siehe `erkundung/stand.yml` (f2-m13-…) und die Lesenotiz `erkundung/moonshots/3213-fanokern/begleitchat-lesenotiz.md`. 14.3 mit θ ≥ 1 ist offen, mit den Hängestellen H1 bis H7 (`erkundung/char2-allgemein/opus-14-3-theta.md`). 15.3 mit θ ≥ 1 ist offen (`opus-m15-f2-lage.md`).

## Ziel

Ein Ziel: **eine genaue Karte der Klasse θ ≥ 1 für k = 1 und m = 13, 14, 15**, als Grundlage für den nächsten Angriff.
1. Ist die Klasse θ ≥ 1 genau der Zweig θ ≥ 1 der Profile x.3, oder fallen auch andere Profile hinein? Bei m = 15 gehören 15.9 und 15.10 dazu. Leite es her oder rechne es nach, Profil für Profil, aus der Restliste der Architektur (`erkundung/char2-allgemein/chatgpt-f2-architektur.md` §1.1) und den Identitäten S1 bis S4.
2. Welche Eingänge braucht die vorhandene 13.3-Kette? Kommt sie mit (IH_13) aus, also R₂(j) ≥ 5j für j < 13? Damit wäre m = 13 im Sechzehner-Rahmen ganz geschlossen. Prüfe das an den Fundstellen und sag, was fehlt.
3. Was folgt für m = 14 und 15? Welche der Hängestellen H1 bis H7 von 14.3 sind echte Fälle der Klasse θ ≥ 1, und welche entfallen durch die neuen Aussagen S1 bis S4 und P1 bis P5? Bei m = 15: Was bleibt nach S4?
4. Teil 2: höchstens drei vermutete Angriffspunkte für die Klasse θ ≥ 1 bei m = 14, mit Begründung.

**Abbruchregel:** Lässt sich ein Punkt nach drei Ansätzen nicht klären, benenne die Hängestelle und geh weiter.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Bei Rechnungen dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH) und Referenzausgabe.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `opus-sechzehner-theta-karte` und nennt keine Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
