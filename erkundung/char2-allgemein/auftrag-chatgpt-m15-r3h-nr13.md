Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, R3h Nr. 13 mit dem gemeinsamen Farblift

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Deine Berichte `chatgpt-m15-r3h.md` und `chatgpt-m15-r3h-nr19-farblift.md` (beide nicht gegengelesen) liegen jetzt mit Prüferordnern auf `main`. Der Begleitchat hat beide Prüfer nachlaufen lassen, mit gleichen Ergebnissen.
- Nr. 19 fällt relativ zum Register: 272 → 48 → 0 Schnitte. Getragen hat der Zweipunkt-Farblift im gemeinsamen Rohquotienten.
- Nr. 13 liegt auf derselben Tafel T = (81, 1024, 16544). Ihre 552 Schnitte stehen in `chatgpt-m15-r3h/ref/rest/13-cuts.txt`, in der Fassung, die du im Ordner abgelegt hast. Nr. 13 hat zwei außergewöhnliche Blöcke statt eines Dreiers.

## Ziel

Ein Ziel: **Entscheide Nr. 13** mit dem gemeinsamen Farblift aus `chatgpt-m15-r3h-nr19-farblift.md`. Prüfe zuerst, was sich durch zwei außergewöhnliche Blöcke ändert. Reichen zwei Punkte nicht, nimm weitere gewöhnliche Punkte hinzu. Bleibt danach Zeit, prüfe, ob derselbe Lift die B* = 26-Teile von Nr. 11 und Nr. 17 (je eine T-Tafel) entscheidet. Ergebnis: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-m15-r3h-nr13.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
