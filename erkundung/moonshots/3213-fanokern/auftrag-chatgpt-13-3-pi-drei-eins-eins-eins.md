Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 3, Rest des Nebentupels (1,1,1)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`.

**π′ = 4.** Deine Kette dort ist jetzt in zwei Teilen gegengelesen, beide Male „trägt“, ohne Lücke:
- Zählteil: `gegenlesung-13-3-pi-vier-zaehlung.md`;
- Strukturteil: `gegenlesung-13-3-pi-vier-struktur.md`.

**π′ = 3.** Nach deinem Bericht `chatgpt-13-3-pi-drei-nebentupel.md` (nicht gegengelesen) bleiben beim Nebentupel (1,1,1), also u = 1:
- 5 Zeilen, 8 Breitensignaturen, 20 lokale Modelle;
- alle mit κ₀ = 9, j ∈ {12, 13} und Kapazität genau 8 (`final/final-1.jsonl`, `pencilout/contract-1.jsonl` in deinem ZIP).

Die Fünferbild-Prüfung aus §8 hast du für u = 1 ausdrücklich nicht übertragen.

Die Strukturgegenlesung nennt in Teil 2 zwei Punkte, die bei einem Paket zu beachten sind (vermutet):
- **(a)** Der gelockerte U-Test trägt nur bei einer Untergrenze von 21 für den Bildrang der Farbhüllen. Bei reinem Rang 19 und 20 erreicht er 33.
- **(b)** Bei u = 1 ist k_H = 12 nicht von selbst gesichert. Dein Satz in §4.1 soll das leisten.

Andere Sitzungen bearbeiten das Nebentupel (0,0,1) und den Rest von u = 0.

## Ziel

**Die fünf Zeilen von (1,1,1) leeren**, oder so weit wie möglich. Dein eigener Vorschlag aus §9:
- das Fünferbild mit gemeinsamem Konstantenrang neun, Z der Dimension 2, 3 oder 4;
- die Klasse b mit der wirklichen Zusatz-Ω als einem fest gewählten Schlüssel;
- die Kopplung des Ausgabebudgets der neun inaktiven Ω (j = 12/13) mit dem gemeinsamen Normalenspann der acht aktiven Schlüssel.

Der Weg ist deine Wahl. Prüfe dabei (a) und (b) ausdrücklich für deine Modelle: Wie groß ist dort die Summe der Farbhüllen-Dimensionen, und gilt die Untergrenze 21?

**Abbruchregel:** höchstens drei Stunden, nur diese fünf Zeilen. Gelingt es nicht ganz, nenne die überlebenden Modelle und Zeilen und das fehlende Werkzeug. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- Ein Bericht `chatgpt-13-3-pi-drei-eins-eins-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung: „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage ist als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) gekennzeichnet.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP. Nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
