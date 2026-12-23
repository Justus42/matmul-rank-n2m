Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): ⟨3,2,14⟩ über F₂, Profil 14.3 mit θ ≥ 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Bei m = 14 über F₂ (Ziel R₂ = 70) gilt:
- 14.1, 14.2 und θ = 0 von 14.3 fallen (`f2-m14-straffer-zweig`, #1967).
- 14.7 fällt (#2010).
- 14.8 bearbeitet Dot gerade (offen sind (2,2,1) bis (2,2,3)). Fass 14.8 nicht an.
- Offen und ohne Bearbeiter ist **14.3 mit θ ≥ 1**.

Laut deiner Lage bei m = 14 (`erkundung/char2-allgemein/opus-m14-f2-lage.md`, `f2-m14-lage` in `erkundung/stand.yml`) braucht 14.3 mit θ ≥ 1 die 65 und hat in den Schlussbilanzen von 13.3 null Spielraum.

13.3 mit θ ≥ 1 ist über F₂ in allen π′ gegengelesen. Die Kette liegt unter `erkundung/moonshots/3213-fanokern/` (`f2-m13-…` in `stand.yml`, Lesenotiz `begleitchat-lesenotiz.md`). Die wichtigsten Werkzeuge:
- Paarzahl;
- Normalenpreis;
- Lemma K;
- Satz P;
- Klassen- und Schlüsselzählungen;
- Register mit Lemma D.

Neuere Werkzeuge kommen aus 14.7 und 14.8 (`chatgpt-bueschel-r2.md` und die Berichte `chatgpt-14-8-…`):
- Büschel;
- Sättigungssatz;
- Nullfarbensatz.

Dazu kommen aus `chatgpt-f2-architektur.md` der H-Quadrikpreis und das Festigkeitslemma.

## Ziel

**14.3 mit θ ≥ 1 ausschließen**, unter der Eingangsannahme R₂(k) = 5k für k ≤ 13. Nenne jede weitere Eingangsannahme ausdrücklich.
- Übertrage die 13.3-Kette Zweig für Zweig (π′, Nebentupel). Sage für jeden Zweig, ob er wörtlich, mit neuer Zahl oder gar nicht mitkommt.
- Wo null Spielraum bleibt: Prüfe, ob die neuen Werkzeuge aus 14.7 und 14.8 die fehlende Einheit liefern.
- Liefere für jeden Zweig ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle.

**Abbruchregel:** Gibt es nach drei Ansätzen am selben Zweig keinen Fortschritt, beende diesen Zweig und benenne die Hängestelle. Gib nicht vorschnell auf. Auch weniger wahrscheinliche Wege sind erwünscht, wenn du sie begründest.

## Form und Rahmen

- Tafel am Anfang: Zweig, Ergebnis, Belegart, verwendete Eingänge.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens sechs Stunden.
- Lieferung: genau eine Datei `erkundung/char2-allgemein/opus-14-3-theta.md`. Falls du rechnest, dazu ein gleichnamiger Ordner mit allen Programmen, einer Referenzausgabe und einem POSIX-`run.sh`, das auch mit gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet. Erste Zeile der Datei: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
