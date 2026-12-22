Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 4, Fables Klassen 11 bis 13

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Nach deinem Bericht `chatgpt-13-3-klasse-siebensiebensieben.md` (nicht gegengelesen) ist Fables Klasse 14 leer. Zwei Zeilen fallen ganz; 69 Zeilen und 3 723 Signaturen bleiben (`chatgpt-13-3-klasse-siebensiebensieben/ref/rest.jsonl`).

Dein Hebel dort: Eine Farbe mit β_c = w_c und t_c = 1 hat genau eine Rechtsrelation. Fremde Labelvertreter liegen dann höchstens an einem Fano-Punkt. Dazu kommen die gemeinsame Schlüsselzählung, der Querquotient aus Fables Satz 1 und der gemeinsame Normalenpunkt. Du schreibst selbst, die Idee sei nicht auf (7,7,7) beschränkt.

Fables übrige Klassen ohne starre Fünferfarbe (Tabelle in `fable-13-3-rest.md` §5.2) sind:

| Nr. | Farbe 1 | Farbe 2 | Farbe 3 |
|---:|---|---|---|
| 11 | (6,6): t = 2 | (6,6): t = 2 | (9,9): t ∈ {0,1,2} |
| 12 | (6,6): t = 2 | (7,6): t = 2 | (8,8): t ∈ {0,1,2} |
| 13 | (6,6): t = 2 | (7,7): t ∈ {1,2} | (8,8): t ∈ {0,1,2} |

Opus' V1 aus `gegenlesung-fable-13-3-rest.md` hast du in deinem Bericht §1 hergeleitet. Danach gilt in Klasse 11 t₉ ≤ 1 und in Klasse 13 aus t₇ = 2 auch t₈ ≤ 1.

Die Klassen 1 und 2 (S1) und die Gleichheitsfälle (S2) bearbeiten andere Sitzungen, ebenso π′ = 3.

## Ziel

**Klassen 11 bis 13 als leer nachweisen**, in jeder Zeile und jeder Farbreihenfolge, oder so weit wie möglich. Dein Werkzeug muss auf Farben mit β_c < w_c oder t_c = 0 erweitert werden. Wo das nicht geht, sag genau, woran es hängt. Lass das Programm den Rest ausrechnen. Eingang ist das Register aus deinem letzten Bericht.

**Abbruchregel:** höchstens drei Stunden. Nur diese drei Klassen. Gelingt es nicht ganz, nenne die überlebenden Muster und Zeilen und das fehlende Werkzeug. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- Ein Bericht `chatgpt-13-3-klassen-elf-bis-dreizehn.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
