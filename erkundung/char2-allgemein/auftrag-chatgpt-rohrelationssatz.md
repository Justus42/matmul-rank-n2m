Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ein allgemeiner Rohrelationssatz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Nach deinen R3h-Berichten (nicht gegengelesen, mit Prüferordnern auf `main`, vom Begleitchat nachgelaufen) fallen Nr. 13, 17 und 19. Bei Nr. 17 hat ein neuer Schluss getragen (`chatgpt-m15-r3h-nr17.md` §2): Die Summe der rohen Punktpfadräume E_p hat genau einen Kern, und die dadurch erzwungene gemeinsame Rohrelation koppelt die Farbwahl an allen gewöhnlichen Punkten.

Dein eigener Vorschlag: diesen Schluss als allgemeinen Satz für ganze Relationsräume fassen, etwa in der Form

    dim ker(⊕_p E_p → E_Y) = Σ dim E_p − (2m − k − u),

und ihn dann an zwei verschiedenen offenen Fällen prüfen. Erst wenn er beide trifft, ist es ein methodischer Fortschritt und nicht nur ein weiterer Spezialschluss.

## Ziel

Ein Ziel: **Formuliere den Rohrelationssatz allgemein, leite ihn her und prüfe ihn an zwei Prüfsteinen.**
1. Formulierung und Herleitung mit genauen Voraussetzungen: unabhängige Produkte, welche Profile, welche Rolle d − d_Ω spielt, wann ein Fano-Summenträger die Farbwahl koppelt. Gib an, was nur im linearen Sechserraum gilt.
2. Prüfstein R3h: Nr. 11, zuerst die zwei offenen Markierungen 16 und 63 bei B* = 26 (Rohkern der Dimension 5, siehe `chatgpt-m15-r3h-nr17.md` §5 und `chatgpt-m15-r3h-nr17/ref/`), dann die 648 Markierungen bei B* = 25.
3. Prüfstein Qm: eine noch offene Qm-Zeile mit D = 2 aus `antigravity-m15-qm-d-zwei.md` §5 (nicht gegengelesen), etwa nr 38. Gib an, ob der Satz dort greift und was er ausschließt.

Ergebnis je Prüfstein: ausgeschlossen, kleineres Restregister mit genauer Stelle, oder die Begründung, warum der Satz dort nicht greift. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht oder am Eingang (4) aus theta-drei, kennzeichne das.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-rohrelationssatz.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
