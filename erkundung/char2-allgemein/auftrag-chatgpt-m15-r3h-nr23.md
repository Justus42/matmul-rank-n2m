Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, R3h Nr. 23 ganz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-defektquotient-mehrkanal.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) bringt die Sätze A+, G+ und Kε, den Hüllengradpreis (H+), Satz P und den Fano-Vollpunktpreis. Für Nr. 23 heißt das:
- h = 9 fällt;
- bei h = 7 bleiben 13, bei h = 8 32 Kurvenvertreter (`chatgpt-defektquotient-mehrkanal/ref/rest-curves.jsonl`);
- dim(Y_max ∩ Z) = B* ohne Zusatz.

Der h = 6-Teil von Nr. 23 steht in `chatgpt-m15-r3h/ref/rest/23-*.txt`:
- m′ = 15, B* = 25: leer;
- B* = 26: 12 Markierungen;
- m′ = 14: 2 Markierungen.

Dein Rohrelationssatz (`chatgpt-f2-rohrelationssatz.md`) ist von Opus gegengelesen (`opus-gegenlesung-rohrelationssatz.md`): Alle Punkte tragen, einige mit Präzisierung, keine Lücke.

## Ziel

Ein Ziel: **Entscheide Nr. 23 ganz.** Nimm zuerst die 32 Kurvenvertreter bei h = 8: T-Erzeugung im Rang-14-Modell, gestützt auf die 175 Fano-Kapazitätsmuster, und Kopplung mit der Ω-Signatur, wie du es in §4 vorschlägst. Dann h = 7, dann die h = 6-Register. Ergebnis je Teil: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht oder am Eingang (4) aus theta-drei, kennzeichne das.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-m15-r3h-nr23.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
