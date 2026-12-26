Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, die nichtbinären Reste

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei H4 außen hat dein Bericht `chatgpt-14-3-h4-nichtbinaer.md` (gegengelesen in `antigravity-gegenlesung-reste.md`, Teil A: trägt mit Präzisierungen) 844 von 1 040 nichtbinären Masken ausgeschlossen. Es bleiben 196 (§6, `chatgpt-14-3-h4-nichtbinaer/ref/rest.jsonl` und `rest-branches.jsonl`): verschiedene Paketpunkte, h = 5, ω_L ≥ 1, 8 336 Auswahlzweige mit k = 0, 1, 2. Die k = 0-Fälle sind am Rohlift an der Suchgrenze geblieben.

Bei H5 hast du seitdem stärkere Werkzeuge entwickelt (alle nicht gegengelesen):
- `chatgpt-14-3-h5-nichtbinaer-rest.md`: gemeinsamer K₂-Lift affiner Rechtskarten, gemeinsame Signaturanpassung über alle sieben Kontraktionen.
- `chatgpt-14-3-h5-saettigung.md`: Sättigungslemma S* und der exakte Inaktivtest.
- `chatgpt-14-3-h5-ungesaettigt.md`: Slotcode mit skalarem Brent-Filter und Farb-Koeffizientenpreis (D1)–(D3). Du hast dort selbst vermerkt, dass diese Werkzeuge nicht an H5 gebunden sind.

## Ziel

Ein Ziel: **Entscheide die 196 H4-Reste mit diesen Werkzeugen.** Bestimme zuerst die Paket- und Labelgleichungen von H4 außen für den Skalarfilter und die Lage von κ₀. Prüfe dann Sättigung, Slotcode und Farbpreis. Ergebnis: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Die k ≥ 1-Zweige dürfen nicht durch einen k = 0-Lift ausgeschlossen werden. Aus einer Suchgrenze folgt kein Ausschluss. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-rest.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
