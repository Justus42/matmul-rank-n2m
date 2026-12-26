Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung von Opus zu H6 bei θ ≥ 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-h6-ungesaettigt`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Opus hat in `erkundung/char2-allgemein/opus-14-3-h6-ungesaettigt.md` (Ordner daneben) einen neuen Punktpreis B″ für nicht direkte Farbhüllen hergeleitet und damit den binären Teil von H6 bei θ = 2 ganz ausgeschlossen. Bei θ = 3 bleiben 24 Zeilen, bei θ = 4 neun. Der Begleitchat hat den Prüfer nachlaufen lassen. Deine eigene Gegenlesung des Vorgängers (`antigravity-gegenlesung-reste.md`, Teil B) ist Bezug; dort stand offen, ob hinter einer ungesättigten Zeile eine gesättigte Realisierung stecken kann.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe:
- **(a)** §2.2: Satz B″. Folgt |Ω| ≤ 2(u_c + s_c) + E_c(N) + d ohne Direktheit der Farbhüllen? Ist er bei ε = 0 genau B′?
- **(b)** §2.3–2.5: die Inzidenztafeln für ε ≤ 4 (exakt) und die Zählschranke für ε = 5.
- **(c)** §2.6: Injektivitätsdefekt und Kernvervollständigung.
- **(d)** §3–4: Einbau in die Suche. Sind die Ausschlüsse bei θ = 2 und die Reduktion bei θ = 3 richtig? Ist die Grenze zu θ = 4 und zur bedingten Rechnung in §5.2 sauber gezogen?
- **(e)** Kodierung, als Stichprobe: Setzen `search.cpp`, `evtab.cpp` und `core.hpp` B″ so um, wie der Bericht ihn beschreibt? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Trägt B″ im nichtbinären Teil von H6 oder bei den H4-Resten? Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-gegenlesung-h6-ungesaettigt.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
