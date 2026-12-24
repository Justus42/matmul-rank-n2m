Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Was liefert die Quadrik Q bei k_H = 15?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` und `versuche/`.

## Frage

Bei ⟨3,2,15⟩ über F₂, Klasse {15.9, 15.10}, sind die sieben Qp-Zeilen (k_H = 15) offen. Welche Bedingung aus der Quadrik Q mit Polarrang drei schließt sie aus?

## Lage

Den Stand fasst `erkundung/char2-allgemein/chatgpt-m15-theta-vier.md` zusammen (Opus, nicht gegengelesen). Davor stehen `chatgpt-m15-theta.md`, `-zwei.md` und `-drei.md`.
- Für dim K₀ = 1 ist der reine Sechserraum bei k_H = 15 vollständig registriert. Es bleiben 228 Modelle in 11 Relationentafeln.
- Bei u = 2 bleiben nach dem gemeinsamen Normalenpreis 54 Modelle in 3 Tafeln. Jedes enthält einen beweglichen Transporter vom Rang eins. Er legt die Normalenebene schon selbst fest, deshalb greift der Preis dort nicht (§4).
- Bei k_H = 14 lieferte der Relationsvektor R_v die fehlenden Zeilen der Stellenmatrix in U_r. Bei k_H = 15 gibt es ihn nicht. Gesucht ist das Gegenstück: eine Auswertung aus den Polarkoeffizienten von Q, die in U_r liegt, mit einer Gleichung zu den rechten Faktoren (H1, §5).
- An derselben Stelle hängen H2 (u = 3 und 4) und H3 (dim K₀ ≥ 2).
- Die Modelle und Prüfprogramme liegen in `chatgpt-m15-theta-vier/` (`src/sext15.cpp`, `check/verify.py`, `ref/`). Mit den 54 Modellen kann man eine Idee schnell testen.

## Rahmen

Den Lösungsweg wählst du selbst. Er muss nicht über Merkmalszeilen gehen. Auch unwahrscheinliche Wege sind erwünscht, etwa:
- ein geometrisches Argument zu Q über F₂ oder F₄;
- ein anderer Hebel als U_r;
- eine Rückführung auf 14.8 oder auf (IH_15).

Schreib einen Weg erst ab, wenn er wirklich nicht trägt, und begründe es.

Eingänge: (IH_15) und die genannten Berichte. R₂(15) ist kein Eingang.

Ein Ergebnis ist auch dann wertvoll, wenn es nur die u = 2-Zeilen trifft oder nur einen Teil der 54 Modelle.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/fable-m15-q-merkmal.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Rechnest du etwas, kommt ein gleichnamiger Ordner mit POSIX-`run.sh` dazu:
  - Rückgabecode 0, auch mit PYTHONSAFEPATH;
  - auf zwei Kernen in höchstens 30 Minuten;
  - mit Gegenproben.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `fable-m15-q-merkmal` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
