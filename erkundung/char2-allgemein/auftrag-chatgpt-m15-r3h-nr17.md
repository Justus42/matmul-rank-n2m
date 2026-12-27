Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, R3h Nr. 17 und Nr. 11 mit zwei fehlenden reinen Richtungen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Nach deinen Berichten (alle nicht gegengelesen, mit Prüferordnern auf `main`, vom Begleitchat nachgelaufen) fallen Nr. 19 und Nr. 13 relativ zum R3h-Register: `chatgpt-m15-r3h-nr19-farblift.md` und `chatgpt-m15-r3h-nr13.md`. Für Nr. 11 und Nr. 17 hat der gelockerte Pilot in `chatgpt-m15-r3h-nr13.md` §5 noch nichts entschieden.

Deine Hängestelle (§5 dort): Bei B = 25 < B* = 26 fehlen gegenüber Σ dim L_p = 27 zwei lokale Dimensionen, nicht eine. Sie liegen an einem Punkt oder an zwei Punkten. Das nächste Register muss diese beiden Fehlstellen gleichzeitig mit den möglichen zusätzlichen Ausnahmeorten festhalten.

Register (alle unter `chatgpt-m15-r3h/ref/rest/`):
- Nr. 17: `17-r14-B24.txt`, `17-r15-B25.txt`, `17-r15-B26.txt`.
- Nr. 11: `11-r14-B24.txt`, `11-r15-B25.txt`, `11-r15-B26.txt`.

## Ziel

Ein Ziel: **Entscheide Nr. 17**, zuerst den Teil B* = 26, dann B* = 25 und das Register bei m′ = 14. Bleibt Zeit, geh mit demselben Werkzeug an Nr. 11. Ergebnis je Register: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-m15-r3h-nr17.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
