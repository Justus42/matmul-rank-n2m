Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, vierter Teil – Rest 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil I `chatgpt-f2-x-drei-satz.md` (X3): gegengelesen von Antigravity (`antigravity-gegenlesung-x-drei.md`). Alle Punkte tragen, einige mit Präzisierung.
- Teil II `chatgpt-f2-x-drei-zwei.md`: gegengelesen von Antigravity (`antigravity-gegenlesung-x-drei-zwei.md`, Punkte (a) bis (i)). Alle Punkte tragen, einige mit Präzisierung. Beachte die Präzisierungen (b), (c), (d) und (i).
- Teil III `chatgpt-f2-x-drei-drei.md`: nicht gegengelesen, vom Begleitchat nachgelaufen. Nach §7 ist Rest 1 leer: θ = 1, (u, d_Ω, q) = (0, 0, 1) in einer Paarbasis, 13 ≤ m ≤ 15. Die Gegenlesung läuft parallel.
- Offen nach X3 §8: Punkt 2 (θ = 1 mit u > 0, d_Ω > 0 oder q = 0, hier „Rest 2“) und Punkt 3 (θ ≥ 2).
- Dazu die Basispräzisierung aus Teil III §1: Ein Wechsel der Paarbasis kann (0, 1, 0) erzeugen. Dieser Fall gehört in Rest 2.

## Ziel

Ein Ziel: **Schließe Rest 2** für 13 ≤ m ≤ 15. Das heißt: θ = 1 mit (u, d_Ω, q) ≠ (0, 0, 1), einschließlich des Basiswechsels aus Teil III §1.

Bauweise wie in Teil I bis III:
- lineare Algebra;
- kleine endliche Rechnungen ohne m-Abhängigkeit;
- keine Profilregister.

Prüfe zuerst, welche Werkzeuge aus I bis III (SKl, L-SKl, Kt, NP, N2R, O, O2, Affinlemma) bei u > 0 oder d_Ω > 0 unverändert gelten. Benenne, wo eine Voraussetzung bricht.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

θ ≥ 2 ist nicht Gegenstand.

Eingänge: (IH_m). R₂(14) und R₂(15) sind keine Eingänge. Kennzeichne Schlüsse, die an Teil III hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-vier.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
