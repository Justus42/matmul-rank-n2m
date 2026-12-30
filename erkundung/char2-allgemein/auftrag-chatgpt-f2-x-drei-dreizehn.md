Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, dreizehnter Teil – die 21 injektiven Restformen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil XII (`chatgpt-f2-x-drei-zwoelf.md`, Prüferordner `chatgpt-f2-x-drei-zwoelf/`) ist nicht gegengelesen und vom Begleitchat nachgelaufen. N12, S12 und M12 lassen **21 Formen** stehen, alle injektiv (k₂ = 0), mit 142 offenen Budgetzeilen. Teil XI ist ebenfalls nicht gegengelesen.
- Deine Hängestelle (§5): Gesucht sind gemeinsam H_P^c mit F_{cP}(u) ⊆ H_P^c ⊆ M_P, exakte β_c, g_c, direkte Punktfarben, Nullschnitt, alle G11-Pfade und Br12. Die lokalen Normalen und der gemeinsame Aktivspaltenpreis schließen die offenen Bäume noch nicht.

## Ziel

Ein Ziel: **Schließe die 21 Formen.**

Deine eigenen Vorschläge (§6 [V], Punkte 2 und 3) sind der Ausgangspunkt, die Wahl des Wegs liegt bei dir:
- die Teilmengenform von M12.2 (Hall-Bedingungen für aktiv markierte Slots), auch als Paar- oder Dreiernormale;
- Br12 auf affinen Familien wirklicher H-Budgets, zuerst an den drei Einzelzeilen 212, 224 und 234.

Findest du einen vollständigen Koeffizientenzeugen, prüfe ihn getrennt an den übrigen H6-Voraussetzungen und melde ihn als Gegenmodell. Das ist ein gleichwertiges Ergebnis.

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest. Eine gedeckelte Zeile gilt nicht als Ausschluss.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m), die Eingänge von Teil XII, Teil XI und Teil XII selbst. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an XI oder XII hängen (beide nicht gegengelesen).

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-dreizehn.md` als Datei, mit der Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ am Anfang.
  - Danach eine Tafel: Satz, Voraussetzungen, Geltungsbereich, Belegart und offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt. Nenne die gemessene Laufzeit im Bericht.
  - Referenzen als `.txt`;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
