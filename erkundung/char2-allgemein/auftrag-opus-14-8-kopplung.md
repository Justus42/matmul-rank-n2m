Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.8, h = 6, (2,2,2), Kopplung über U_r in drei Tafeln

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Bei 14.8 ist nach `erkundung/char2-allgemein/opus-14-8-d2.md` (nicht gegengelesen) nur noch h = 6 mit u = 2 offen, in drei Tafeln:
- (81,1024,8226,131072)
- (81,1024,65536,8224)
- (81,1024,65536,16544)

Die gemeinsame Ω-Auswahl ist dort erfüllbar. Die Zeugen stehen in `opus-14-8-d2/ref/h6sim.txt` (Zeilen WITNESS, PICKS). `h6inst.py` liest sie ein.

Was fehlt, steht in §6 des Berichts:
- Der Überschuss d_p − h_p ≤ u entsteht an jedem Punkt aus den Ausgaberelationen in U_r.
- Die Suche erlaubt ihn an jedem Punkt unabhängig. Eine wirkliche Zerlegung hat aber an allen Punkten **dieselben** u = 2 Relationen.
- Die Zeugen schöpfen den Spielraum fast überall aus: d_p − h_p = 2 an sechs oder sieben Punkten.

## Ziel

Ein Ziel: **Formuliere die gemeinsame Kopplung über U_r und entscheide damit die drei Tafeln.**

Vorgaben:
- Eine Gleichungsrechnung mit den wirklichen Koeffizienten der Y-Pfade und der Ausgaben ist ausdrücklich erlaubt, also Gleichungen statt nur Ränge.
- Fang an den vorhandenen Zeugen an. Prüfe dann, ob die Bedingung alle Zeugen der Tafel ausschließt, nicht nur die gefundenen.
- Für jede Tafel gibt es ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.
- Findest du in einer Tafel eine Zerlegung, die alle Bedingungen erfüllt, prüfe sie als volles Verfahren der Länge 69 nach. Das wäre ein Befund gegen den Sechzehner-Satz, also besonders wichtig.
- Eingänge: (IH_14) und die genannten Berichte. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-14-8-kopplung.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Dazu ein gleichnamiger Ordner mit POSIX-`run.sh`:
  - Rückgabecode 0, auch mit PYTHONSAFEPATH;
  - auf zwei Kernen in höchstens 30 Minuten;
  - pip, falls nötig, in einer eigenen venv ohne geerbtes `PIP_TARGET`;
  - Referenzen und Gegenproben.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-8-kopplung` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
