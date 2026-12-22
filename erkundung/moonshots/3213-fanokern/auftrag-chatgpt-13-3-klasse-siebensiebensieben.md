Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 4, Fables Klasse (7,7,7) (Schritt S4)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`.

- Fables Sätze sind gegengelesen (`fable-13-3-rest.md`, `gegenlesung-fable-13-3-rest.md`): Klassenraum, starre Farben, Satz U. Bis auf die Farbreihenfolge bleiben 14 Klassen. Register: `fable-13-3-rest/rest-nach-farbquotient.jsonl`.
- Die Klassen 1 und 2 (S1) und die Gleichheitsfälle (S2) bearbeiten andere Sitzungen.
- **Klasse 14, β = w = (7,7,7) mit t_c ∈ {1, 2}**, berührt keiner von Fables Sätzen. Sie kommt in vielen Zeilen vor, auch bei κ₀ = 0.

Was es dazu gibt:
- Opus' Gegenlesung, Teil 2 (vermutet):
  - V1: Sind zwei Farben rechts direkt, so ist t ≤ 1 in der dritten. Das Muster (2,2,2) fällt, es bleiben (2,2,1), (2,1,1), (1,1,1).
  - V3: Dann hat jede Signatur eine Farbe mit t = 1. Dort liegt eine Labelkombination in W_c, und Hilfssatz K und Lemma H geben lineare Bedingungen. Er schlägt einen endlichen Test über die t-Muster vor, mit dem Gradsatz Δ ≤ e in punktdirekten Farben.
- Dein Bericht `chatgpt-13-3-stationaritaet.md` (nicht gegengelesen) hat Werkzeuge für die Zeile (8, 13, (7,7,7)): die Koeffizientenschranke dim G ≥ 4 + t, Satz N und den Einzel-Slot-Schluss.

## Ziel

**Klasse 14 als leer nachweisen**, in jeder Zeile und jeder Farbreihenfolge, oder so weit wie möglich. Prüfe zuerst V1 und benutze es erst danach. Den Weg wählst du. Lass das Programm den Rest ausrechnen.

**Abbruchregel:** höchstens drei Stunden. Nicht an anderen Klassen, nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Gelingt es nicht ganz, nenne die überlebenden Muster und Zeilen genau und das fehlende Werkzeug. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- Ein Bericht `chatgpt-13-3-klasse-siebensiebensieben.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
