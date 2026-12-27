Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): Gegenlesung von Dots Mehrkanal- und Polberichten

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-mehrkanal-pole`. Lies `CLAUDE.md`.

## Lage

Zwei Berichte von Dot (nicht gegengelesen, je mit Prüferordner, vom Begleitchat nachgelaufen) bauen auf dem gegengelesenen Rohrelationssatz auf (`chatgpt-f2-rohrelationssatz.md`, gelesen in `opus-gegenlesung-rohrelationssatz.md`). Sie stellen allgemeine Sätze auf, die über m = 15 hinaus gelten sollen:
- `chatgpt-defektquotient-mehrkanal.md`: Sätze A+, G+, Kε, der Hüllengradpreis (H+), Satz P (Labelprojektion) und der Fano-Vollpunktpreis;
- `chatgpt-f2-transporterbuedel-pole.md`: Satz B (Bündelfestigkeit), Satz Pol, Satz 9, Satz S, Satz F und der Ein-Defekt-Satz. Daraus folgt: Bei den R3h-Zeilen Nr. 14, 20, 23 fallen alle h = 8 und bei j(ℒ) = 3 alle h = 7.

## Teil 1: Urteil (zuerst und vollständig)

- **(a)** Mehrkanal §1: (L+) mit gemeinsamer v_i-Liste, Satz A+ (12s Variablen, Umkehrung), Satz G+ und die 3s-Reduktion bei der Fehlerebene, Satz Kε samt Blockanschluss Σ dim W_p ≤ ε.
- **(b)** Mehrkanal §2: der Hüllengradpreis (H+) und (Y+), die Tafel in §2.2 und die Vollständigkeit der Kurvenregister in §2.3, besonders die Normalform als disjunkte Ketten.
- **(c)** Mehrkanal §3: Satz P (eine Labelprojektion verliert höchstens eine reine Richtung) und der Vollpunktpreis mit 175 Mustern. Gilt Satz P wirklich nicht für die Projektion in theta-drei (4)?
- **(d)** Pole §1: Satz B und Satz Pol (höchstens zwei einfache Pole über F₂, kein beweglicher dreidimensionaler Rang-eins-Zusatz), Satz 9 mit seinem Neunkoordinaten-Test.
- **(e)** Pole §2: Satz S und Satz F, und ihre Anwendung auf h = 7, 8.
- **(f)** Pole §§3–5: Ein-Defekt-Satz, Reduktion auf die binäre Zweiermatrixebene, Polpreis für feste Matrixebenen, Diagonalrest und Einpunkt-Singularfall.
- **(g)** Kodierung, als Stichprobe: Prüfen die Programme das, was die Berichte behaupten? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Lassen sich Bündel- oder Polpreis auf H6 bei 14.3 übertragen? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-mehrkanal-pole.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
