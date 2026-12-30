Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, vierzehnter Teil – der Rang-eins-Normalentyp R13

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil XIII (`chatgpt-f2-x-drei-dreizehn.md`, Prüferordner `chatgpt-f2-x-drei-dreizehn/`) ist vom Begleitchat nachgelaufen, nicht gegengelesen. Es bleiben **9 Formen mit 74 Budgetzeilen**, alle vom Typ R13: U = (A⊗J) ⊕ (L₀⊗⟨e⟩), dim J = 4, Hyperebene mit Rang-eins-Normale α⊗η.
- Struktur nach §6.1: beide Y-Punkte außerhalb L₀, ihr Summenpunkt in L₀. Zwei Familien: 64 Zeilen mit gleicher Y-Nullfarbe (Formen 101 bis 177), 10 Zeilen mit verschiedenen Y-Nullfarben (Form 231).
- Teile XI bis XIII werden parallel gegengelesen. Das gehört nicht zu diesem Auftrag.

## Ziel

Ein Ziel: **Schließe R13**, als Normalentyp und nicht Zeile für Zeile.

Dein eigener Vorschlag (§6.2 [V]) ist der Ausgangspunkt, die Wahl des Wegs liegt bei dir: Die drei Punkte von L₀ erlauben je eine Richtung modulo J, die vier äußeren Punkte nur J. Ein gemeinsamer Quotientenrangpreis für die drei äußeren Koeffizientenrichtungen über der J-Hyperebene könnte die Familie mit gleicher Nullfarbe einheitlich treffen. Für Form 231 die Kopplung in J unter K13.2.

Findest du einen vollständigen Koeffizientenzeugen, prüfe ihn getrennt an den übrigen H6-Voraussetzungen und melde ihn als Gegenmodell. Das ist ein gleichwertiges Ergebnis.

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest. Eine gedeckelte Zeile gilt nicht als Ausschluss.

Eingänge: (IH_m), die Eingänge von Teil XIII und die Teile XI bis XIII. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an XI bis XIII hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-vierzehn.md` als Datei, mit der Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ am Anfang.
  - Danach eine Tafel: Satz, Voraussetzungen, Geltungsbereich, Belegart und offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt. Nenne die gemessene Laufzeit im Bericht.
  - Referenzen als `.txt`;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
