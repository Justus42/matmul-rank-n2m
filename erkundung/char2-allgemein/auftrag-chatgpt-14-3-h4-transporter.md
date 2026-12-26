Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die letzten acht Masken

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h4-rest.md` (nicht gegengelesen) hat die nichtbinären H4-Reste von 196 auf 8 Masken mit 256 Auswahlzweigen verkleinert, alle k = 1, κ₀ ∈ {7, 8, 9}. Register: `chatgpt-14-3-h4-rest/ref/rest.jsonl`, `rest-branches.jsonl`, `raw-reps.jsonl` (39 Vertreter, 69 untere Graphmodelle).

Die Werkzeuge der H5-Kette, auf die du dich stützt, sind inzwischen gegengelesen: `opus-gegenlesung-h5-kette.md`, alle Punkte tragen mit Präzisierungen.

Deine Hängestelle (§6): die gemeinsame Wahl der κ₀ inaktiven Ω mit genau b Gruppen- und j Rechtsdimensionen, unabhängigen Kreuzklassen und einem gemeinsamen Slotmuster. Der Pilot an Zeile 215 lässt genau ein kanonisches U übrig. Dein Vorschlag (§7): zuerst die vollständigen U-Register für alle 39 Vertreter, dann auf jedem U den gemeinsamen Inaktivspann als **Farb-Koeffizienten-Transporter** mit festen fehlenden Slots.

## Ziel

Ein Ziel: **Entscheide die acht Masken.** Ergebnis: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Die k = 1-Zweige dürfen nicht durch einen k = 0-Lift ausgeschlossen werden. Aus einer Suchgrenze folgt kein Ausschluss. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-transporter.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
