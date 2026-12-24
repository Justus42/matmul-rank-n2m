Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Sechzehner-Satz, straffer punktdirekter Fall bis m = 15

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`, dann `versuche/V-SZ-sechzehner-satz.md`.

## Lage

Fable (`erkundung/moonshots/claude/fable-sechzehner-satz.md`, #2033, nicht gegengelesen) hat für straffe, punktdirekte binäre Verfahren mit k = 1 gezeigt:
- Jede Ω-Relation hat mindestens zehn Gruppen. Zehn Gruppen hat nur der Keim (Satz E).
- Zwei Keime teilen keine Gruppe und haben zusammen mindestens 17 Stellen (Satz F).
- Daraus folgt Satz G: Für m ≤ 13 gibt es kein solches Verfahren der Länge 5m − 1.

Bei m = 14 und 15 fehlt nach §8.1 der Gruppenrang von **Paaren, in denen höchstens eine Relation ein Keim ist**. Dafür braucht man die Typen mit elf bis vierzehn Gruppen und für jedes Typenpaar eine Aufzählung wie in §6. Das ist endlich und von derselben Art wie §6, nur größer: bis zu 20 Rahmen.

## Ziel

Ein Ziel: **Satz G auf m = 14 und m = 15 ausdehnen**, also kein straffes, punktdirektes binäres Verfahren der Länge 5m − 1 für m ≤ 15. Eingänge sind dieselben wie bei Fable: Ränge bis zur Breite 9, Lemma F und DIM. Die Werte R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter sind **keine** Eingänge.

Schritte:
1. Fables Programme `atome.py`, `keimpaare.py` und `straff.py` nachvollziehen und auf Typen mit zwölf bis vierzehn Gruppen erweitern.
2. Für jedes Typenpaar mit höchstens einem Keim den Gruppenrang bestimmen oder ein Zertifikat angeben.
3. Prüfen, ob die Preisbilanz D aus Fables §4 damit bei m = 14 und 15 schließt.

Nutze Symmetrien (Stabilisatoren der Typen), um die Aufzählung klein zu halten. Ist sie für einen Rechenblock von 30 Minuten zu groß, schreib das Programm in C.

**Abbruchregel:** Schließt die Bilanz bei einem m nicht, benenne die Typenpaare, an denen es hängt, und ihre Zahl.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel mit Ergebnis, Belegart und Geltung. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Dazu ein gleichnamiger Ordner mit allen Programmen, einer Referenzausgabe und einem POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH).
- **Gegenproben:** Lass mindestens eine Filterstufe absichtlich verfälscht laufen und zeige, dass der Referenzvergleich das erkennt. Vorbild ist `erkundung/char2-allgemein/chatgpt-f2-jordan-pilot.md` §3.3.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `opus-sechzehner-keimpaare` und nennt keine Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
