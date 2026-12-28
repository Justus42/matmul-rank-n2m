Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, dritter Teil – Rest 1 vollständig schließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil I `chatgpt-f2-x-drei-satz.md` (X3) ist gegengelesen von Antigravity (`antigravity-gegenlesung-x-drei.md`, #2186): Alle Punkte tragen, einige mit Präzisierung. Beachte die Präzisierungen.
- Teil II `chatgpt-f2-x-drei-zwei.md` ist nicht gegengelesen und vom Begleitchat nachgelaufen. Er schließt in Rest 1 den verdrehten Zweig mit zwei Punkten (X3-ZW), beide reinen Kollisionstypen (X3-ZA) und Teile des gemischten Typs.

Offen sind nach §9 dort:
1. π′ = 3, zwei Punkte: m = 15, σ = 0, h = 4, voll/billig mit billigem Kernanteil ≥ 4 (drei Tripel in §7);
2. π′ = 2, zwei Punkte: bei m = 14 der Rand β = (7, 10, 8) mit j = i = 9, e = 2, k_* = billiges k; bei m = 15 die Ränder aus §7 und die drei Tripel bei Kernanteil ≥ 4;
3. π′ = 2, drei gleiche Y-Punkte: zusätzliche Punktorte nicht klassifiziert, sonst die direkten Tripel aus §8.

Dein Vorschlag dort (vermutet): den gemischten Kernanteil ≥ 4 auf höchstens vierdimensionale rohe Relationsstücke einschränken und mit dem exakten Kreuzschnitt prüfen.

## Ziel

Ein Ziel: **Schließe Rest 1 vollständig**, sodass θ = 1, (u, d_Ω, q) = (0, 0, 1) für 13 ≤ m ≤ 15 einheitlich entschieden ist. Gleiche Bauweise:
- lineare Algebra;
- kleine endliche Rechnungen ohne m-Abhängigkeit;
- keine Profilregister.

Gelingt es nicht ganz: Liefere den Rest als Strukturbedingung oder die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m). R₂(14) und R₂(15) sind keine Eingänge. Kennzeichne Schlüsse, die an Teil II hängen; dessen Gegenlesung kommt noch.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-drei.md` als Datei, mit einer Tafel am Anfang: Satz, Voraussetzungen, Geltungsbereich, offene Teile. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt: ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
