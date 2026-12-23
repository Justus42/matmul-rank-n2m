Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Kostet über F₂ jedes gesparte Produkt sechzehn Spalten?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` und `versuche/`, vor allem `V-ES-ersparnis-zwei-rahmen.md`.

## Frage

Ein Verfahren für ⟨3,2,m⟩ über F₂ habe die Länge 5m − k. Gilt dann **m ≥ 16k**?

Daraus folgt R₂(⟨3,2,m⟩) = 5m − ⌊m/16⌋ für jedes m. Die obere Schranke steht schon in B-043. Für das Projekt reicht schon der erste Schritt: **Ersparnis k ≥ 1 erzwingt m ≥ 16.** Er gäbe R₂ = 5m für alle m ≤ 15 in einem einzigen Satz.

## Warum gerade jetzt

Der F₂-Eintrag soll die Werte für m = 10 bis 19 bringen.
- Auf Papier stehen sie für 10 bis 13 und für 17 bis 19. Bei 14 und 15 fehlen noch wenige Zweige.
- Der Weg dorthin sind lange Fallanalysen je m (Profile, Register, Suchprogramme).
- Nach dem Lean-Plan `erkundung/lean-machbarkeit/opus-f2-lean-plan.md` kosten 60 bis 75 in Lean grob 100 bis 200 Sitzungen.

Ein übergreifender Satz würde diese Fallanalysen ersetzen. Benutze deshalb die Werte R₂(m) = 5m für 10 ≤ m ≤ 15 **nicht** als Eingang, auch nicht die Fallanalysen dahinter. Erlaubt sind:
- B-040, B-043, A₉ (B-045);
- deine Identitäten aus `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md`;
- Lemma F, DIM, Kopplungspreis 44/9, s = 0 und ρ_H = 0 über F₂ (Fundstellen im Lagebild und in `stand.yml`).

## Ausgangspunkt

Dein Bericht `fable-ersparnis-und-steigung.md` §8 übersetzt m ≥ 16k in die Profilungleichung 8v + 11s ≤ 3h* + 14g + 17(d + e). Die binären 79er erfüllen sie mit Gleichheit. Zählen allein reicht nach §8 nicht. Die Erklärung über Pappus gegen Fano ist bisher nur eine Deutung. Über F₂ ist aber jede lokale Konfiguration endlich. Vielleicht trägt dort ein geometrisches oder ein endliches Argument, das über größeren Körpern fehlt.

Den Lösungsweg wählst du selbst. Unwahrscheinliche Wege sind ausdrücklich erwünscht. Schreib einen Weg erst ab, wenn er wirklich nicht trägt, und begründe es.

## Lieferung

- Eine Datei `erkundung/moonshots/claude/fable-sechzehner-satz.md`, dazu bei Rechnungen ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH) und Referenzausgabe. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Am Anfang eine Tafel: Was ist hergeleitet, was nachgerechnet, was übernommen, was vermutet? Welche Eingänge werden benutzt?
- Erreichst du den Satz nicht ganz: Was ist der stärkste Teilsatz, den du zeigen kannst, und wo genau hängt es? Wie viel Fallanalyse würde der Teilsatz ersetzen?
- Ein kurzer Abschnitt zur Lean-Tauglichkeit: Wie groß wären die endlichen Prüfungen, und welche Bausteine aus `erkundung/char2-allgemein/lean/` passen?
- Eigener Zweig, Pull Request an `main`, Titel beginnt mit `fable-sechzehner-satz`, ohne Ziffern, Zahlwörter und Urteile. Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.

Rechenblöcke höchstens 30 Minuten.
