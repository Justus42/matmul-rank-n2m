Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 4, Schlüsselzählung auf Fables Klassen 1 bis 10

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Nicht gegengelesen sind deine beiden Berichte:
- `chatgpt-13-3-klassen-elf-bis-dreizehn.md`: Klassen 11 und 12 leer durch die Schlüsselzählung in §2.
- `chatgpt-13-3-klasse-dreizehn-schnitt.md`: Klasse 13 leer.

Damit sind von Fables 14 Klassen (`fable-13-3-rest.md` §5.2) die Klassen 11 bis 14 leer. Das Register ist `chatgpt-13-3-klasse-dreizehn-schnitt/ref/rest-new.jsonl` (60 Zeilen, 2 731 Signaturen).

Die Klassen 1 bis 10 haben eine starre Fünferfarbe (5,5) mit t = 2. Andere Sitzungen bearbeiten sie mit anderen Mitteln:
- Opus `opus-13-3-klassen-eins-zwei.md`: Klassen 1 und 2, d = 1 leer, d = 2 offen.
- Opus Gleichheitsfälle (läuft): Klasse 3, Klassen 8 bis 10 mit ŵ = 8.

Deine Schlüsselzählung ist dort noch nicht versucht. Sie braucht nur label-direkte Farben und die lokalen Labelmengen der übrigen Farben. Nach deinem §1.1 ist jede Farbe mit t = 2 label-direkt, also auch die Fünferfarbe. Mehrere Klassen haben zwei Farben mit t = 2, zum Beispiel Klasse 2 mit (5,5), (5,5), (11,11), t = 0, oder Klasse 5 mit (5,5), (7,6), (9,9).

## Ziel

**Die Schlüsselzählung und die Modelle aus §§1–4 deines Berichts auf die Klassen 1 bis 10 anwenden.** Lass das Programm alles ausschließen, was dabei fällt, in jeder Zeile und jeder Farbreihenfolge.

Prüfe zuerst, ob die Eingänge in diesen Klassen gelten:
- κ₀ ≤ 8 mit mindestens acht aktiven, verschiedenen Schlüsseln;
- die Labelmengen der Fünferfarbe;
- die Unabhängigkeit der Labels bei fester Linksmatrix (§4.1).

Fables starre Farben und der Überschuss zwei (`opus-13-3-klassen-eins-zwei.md` §1) können dabei andere Lagen erzwingen als bei 11 bis 13. Wo eine Farbe β > w und t < 2 hat, zum Beispiel (11,10) in Klasse 1, fehlt dein Werkzeug. Ergänze es, wenn das innerhalb der Abbruchregel geht, sonst nenne den Fall.

**Abbruchregel:** höchstens drei Stunden, nur die Klassen 1 bis 10. Gelingt es nicht ganz, nenne die überlebenden Klassen, t-Muster und Zeilen. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- Ein Bericht `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung: „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) gekennzeichnet.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP. Nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
