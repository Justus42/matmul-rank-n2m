Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung von Lemma R und dem binären Abschluss von H6

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-lemma-r`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Opus hat in `erkundung/char2-allgemein/opus-14-3-h6-rest.md` (Ordner daneben) drei Dinge getan:
- die beiden Fehler in `core.hpp` behoben, die du in `antigravity-gegenlesung-h6-ungesaettigt.md` gefunden hattest;
- ein neues Lemma R hergeleitet;
- damit alle 33 binären Restzeilen von H6 bei θ ≥ 2 ausgeschlossen. Der binäre Teil von H6 bei θ ≥ 2 wäre damit leer.

Der Begleitchat hat den Prüfer nachlaufen lassen.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe:
- **(a)** §2: Sind beide Fehler richtig behoben? Trägt das Argument in §2.2, dass die früheren Ausschlüsse von OTZ und OUG bestehen bleiben (Obermenge der Modelle, Monotonie)?
- **(b)** §2.3: Ändern die Beschleunigungen das Ergebnis nicht? Für acht der neun θ = 4-Zeilen gibt es keine Gegenrechnung ohne Beschleunigung.
- **(c)** §3.2: Lemma R, alle drei Teile. Besonders (1) mit der Normalenungleichung 12 ≤ 2u_c − 9s_c und (2), die Verschiebung um Vielfache der reinen Relation bei unverändertem Labelmuster.
- **(d)** §3.3: Ergeben sich die Ausschlüsse der 24 θ = 3- und der 9 θ = 4-Zeilen richtig aus Lemma R?
- **(e)** §4: Ist der skalare Filter auf Typebene richtig bestimmt, und ist die Hängestelle in §4.4 richtig benannt?
- **(f)** Kodierung, als Stichprobe: Setzen `core.hpp`, `search.cpp` und `scalar_h6.py` das um, was der Bericht beschreibt? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Was braucht der nichtbinäre Teil von H6 am dringendsten? Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-gegenlesung-lemma-r.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
