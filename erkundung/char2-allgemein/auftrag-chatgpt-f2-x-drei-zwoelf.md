Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, zwölfter Teil – gemeinsame Ergänzung für die 41 Restformen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Die Teile VIII, IX und X sind gegengelesen (`antigravity-gegenlesung-x-drei-acht-bis-zehn.md`): Kein Punkt trägt nicht, einige mit Präzisierung. Lies die Präzisierungen und berücksichtige sie.
- Teil XI (`chatgpt-f2-x-drei-elf.md`, Prüferordner `chatgpt-f2-x-drei-elf/`) ist nicht gegengelesen und vom Begleitchat nachgelaufen. T11 und R11 lassen **41 Formen** stehen: 8 alte mit k₂ = 1, 33 injektive mit k₂ = 0, dazu 51 gedeckelte Budgetzeilen in schon positiven Formen.
- Deine Hängestelle (§4): R11 nimmt alle einzeln möglichen Ergänzungen zusammen, obwohl sie sich gegenseitig ausschließen können. Offen ist, ob dieselben erzwungenen F_{cP} gleichzeitig zu M_{cP} ergänzt werden können, mit den exakten β_c, g_c und E8, und ob dieselben 10 oder 11 inaktiven Rahmen dabei gemeinsam eine Brent-Basis liefern. Bei k₂ = 1 kommen die Kernhebung ξ und der E8d-Relationshomomorphismus dazu.
- Weise zum Status: Statuswörter setzt nur Justus. Schreib in Tafeln „Belegart“, nicht „Status“, und verwende „geprüft“ nicht für eigene Rechnungen. Am Anfang des Berichts steht die Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

## Ziel

Ein Ziel: **Schließe die 41 Formen mit einer gemeinsamen Ergänzung.**

Deine eigenen Vorschläge (§4 [V]) sind der Ausgangspunkt, die Wahl des Wegs liegt bei dir:
- (iii) zuerst eine exakte Kernhebung an den festen Karten für die 8 alten Formen;
- (i) gemeinsame Basiswahl oder Rang-Matching auf den fehlenden reinen Richtungen und den Inaktiven;
- (ii) wenn möglich der Nachweis, dass eine Ergänzung schon an einem oder zwei überbelegten Slots scheitert. Das wäre der kurze, Lean-taugliche Baustein.

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest. Die 51 gedeckelten Budgetzeilen gehören dazu; eine gedeckelte Zeile gilt nicht als Ausschluss.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung, getrennt nach Familie;
- die genaue Bruchstelle mit einem kleinen Gegenmodell zum gemeinsamen Ergänzungstest.

Eingänge: (IH_m), die Eingänge von Teil XI und Teil XI selbst. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an Teil XI hängen (nicht gegengelesen).

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-zwoelf.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt. Nenne die gemessene Laufzeit im Bericht.
  - Referenzen als `.txt` (das Repo ignoriert `.out`);
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
