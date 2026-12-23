Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): ⟨3,2,15⟩ über F₂, Lage und erste Ausschlüsse

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Ziel ist R₂(⟨3,2,15⟩) = 75. Bekannt ist 74 ≤ R₂ ≤ 75. Damit wäre R₂ für alle m von 10 bis 19 bekannt.

Bisheriges zu m = 15:
- `chatgpt-m15-frobenius-koszul.md` (2g ≤ d + e, Restliste).
- `chatgpt-typ-3000.md`: Bei 15.1 fällt der Zweirelationenfall.
- `opus56-moonshot-m14-m15.md` (#1900): Quotientenlemma; im Einrelationenrest von 15.1 bleiben 62 Datensätze; nicht gegengelesen.
- `chatgpt-f2-architektur.md`: Restliste mit fünf Profilen bei m = 15; der H-Quadrikpreis lässt k_H = 12, 13 bei 15.10 entfallen.
- Offen sind laut `erkundung/lage-n2m.md` 15.1, 15.3, 15.9, 15.10. Gleiche das mit der Architekturkarte ab.

Seitdem ist m = 14 weit vorangekommen. Das Vorbild für diesen Auftrag ist deine Lage bei m = 14, `opus-m14-f2-lage.md`. Die Werkzeuge findest du dort und in den Berichten zu 14.7 und 14.8 (Büschel, Sättigungssatz, Nullfarbensatz, Satz P und Satz P′, straffer Zweig aus #1967). Für m = 15 setze R₂(k) = 5k für k ≤ 14 als Eingang voraus. Die 70 ist noch offen; sag ausdrücklich, wo sie gebraucht wird.

## Ziel

**Eine belastbare Lage für m = 15 über F₂ und so viele Ausschlüsse wie möglich.** Konkret:
1. Die Restliste der Profile eines hypothetischen binären 74ers, aus der Quelle nachgerechnet und mit der Architekturkarte abgeglichen.
2. Für jedes Profil: Welche Werkzeuge von m = 13 und m = 14 übertragen sich wörtlich, welche brauchen eine neue Zahl, welche fallen weg?
3. Schließe aus, was sich mit übertragenen Werkzeugen schnell schließen lässt. Fang mit dem straffen Zweig an (15.1 und gegebenenfalls θ = 0 von 15.3, analog #1967).
4. Teil 2: der Plan für den Rest, mit Reihenfolge und höchstens fünf vorgeschlagenen Aufträgen.

**Abbruchregel:** Gibt es nach drei Ansätzen am selben Profil keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Form und Rahmen

- Tafel am Anfang: Profil, Ergebnis, Belegart, verwendete Eingänge.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens sechs Stunden.
- Lieferung: genau eine Datei `erkundung/char2-allgemein/opus-m15-f2-lage.md`. Falls du rechnest, dazu ein gleichnamiger Ordner mit Programmen, Referenzausgabe und POSIX-`run.sh`, Rückgabecode 0 auch mit PYTHONSAFEPATH. Erste Zeile der Datei: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
