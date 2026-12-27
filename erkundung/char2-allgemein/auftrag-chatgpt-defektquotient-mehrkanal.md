Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Defektquotient für mehrere bewegliche Kanäle

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-f2-rohrelationssatz.md` (nicht gegengelesen; Opus liest ihn parallel gegen) bringt Satz Z, Satz A und die Handsätze G und E für **ein** linear bewegliches Labelpaar. Deine Priorität 1 (§7): ein analoger Defektquotient für mehrere linear oder quadratisch bewegliche Kanäle. Satz Z bleibt dort exakt. Entscheidend ist, den w-Kern und die gemeinsamen Koeffizientenräume so zu beschreiben, dass der Zusatz klein bleibt.

Offene Mehrkanalfälle bei m = 15:
- die R3h-Zeilen Nr. 14, 20, 23 (D = 4) mit h ≥ 7 (`chatgpt-m15-r3h.md` §§5–6);
- die Qm-Zeilen mit h ≥ 7 und die D = 3-Zeilen Nr. 37 und 43 außerhalb des linearen Sechserraums (`chatgpt-f2-rohrelationssatz.md` §4).

## Ziel

Ein Ziel: **Defektquotient und Zielkernpreis für den Mehrkanalfall.** Leite die Entsprechung von Satz A und, wo möglich, von G und E her. Wende sie dann auf die R3h-Zeilen Nr. 14, 20, 23 an, zuerst Nr. 23 (ε = 1). Ergebnis je Zeile: ausgeschlossen, kleineres Restregister mit genauer Stelle, oder die Begründung, warum der Preis dort nicht greift. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht oder am Eingang (4) aus theta-drei, kennzeichne das.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-defektquotient-mehrkanal.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
