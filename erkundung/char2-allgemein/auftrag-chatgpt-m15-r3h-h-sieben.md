Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, R3h Nr. 14, 20, 23 – die Reste bei h = 7, dann Nr. 23 bei h ≤ 6

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-f2-transporterbuedel-pole.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) bringt die Sätze B, Pol, 9, S und F. Damit fallen bei den R3h-Zeilen Nr. 14, 20 und 23 alle h = 8 und bei j(ℒ) = 3 auch alle h = 7. Dein Restregister steht in §7 dort:
- h = 7, j(ℒ) = 2, m′ = 15, B* = 25, s_k = 2, Faktorfall: nur die Diagonalebene auf einer einzigen Q-Tafel, mit den Markierungen aus §4;
- h = 7, j(ℒ) = 2, m′ = 15, B* = 25, s_k = 1: die reine Verlustlinie exakt heben;
- der echte Einpunkt-Singularfall: zusätzliche Faserdefizite auf der Defektlinie und nichtlineare Kurven;
- h = 7, j(ℒ) = 2, m′ = 14: nur bedingt durch (4) aus theta-drei.

Die h ≤ 6-Register stehen in `chatgpt-m15-r3h/ref/rest/` (Nr. 23: B* = 26 12 Markierungen, m′ = 14 2 Markierungen).

## Ziel

Ein Ziel: **Schließe die h = 7-Reste der drei Zeilen**, zuerst den Faktorfall auf der Diagonaltafel, dann s_k = 1, dann den Einpunkt-Singularfall. Danach, wenn Zeit bleibt, Nr. 23 bei h ≤ 6, sodass Nr. 23 ganz entschieden ist. Ergebnis je Teil: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Hält ein Teil nur unter (4), kennzeichne das getrennt.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- Ein Bericht `chatgpt-m15-r3h-h-sieben.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
