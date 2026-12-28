Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, R3h Nr. 14, 20, 23 – Kurventest bei s_k = 1, mit Restliste vorab

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Mit `chatgpt-m15-b23-kern.md` ist der B23-Rand bei h = 7, j(ℒ) = 2, m′ = 14 für Nr. 14, 20 und 23 entschieden (relativ zu nicht gegengelesenen Eingängen). Bei m = 15 sind über viele Berichte verteilt noch Reste offen. Darunter, nach `chatgpt-m15-r3h-h-sieben.md` §6:
- h = 7, j(ℒ) = 2, m′ = 15, B* = 25, s_k = 1: Der H(v)-Kurventest auf den elf T-Vertretern in `chatgpt-m15-r3h-h-sieben/ref/liftiso.jsonl` fehlt. Bei Nr. 14 und 20 sind es zehn Vertreter mit linearen Kurven, bei Nr. 23 elf, dazu die nichtlinearen Minimalindizes (1,2).
- Echter Einpunktfall bei Nr. 23: nur die (1,2)-Annullatorkurve auf der alten Tafel.
- Nr. 23 bei h ≤ 6: 248 bzw. vier Markierungen, nach `chatgpt-m15-theta-drei-vier.md` §3.3 noch die zwei B24-Markierungen.

## Ziel

Zwei Teile, in dieser Reihenfolge:
1. **Restliste (kurz).** Eine vollständige Tafel aller noch offenen Teilfälle von ⟨3,2,15⟩ über F₂, über alle R3h- und Qm-Zeilen, je mit Datei und Abschnitt, in dem das Restregister steht. Keine neue Rechnung, nur Zusammenstellung. Was du nicht sicher zuordnen kannst, kennzeichne so.
2. **Kurventest bei s_k = 1** auf den elf T-Vertretern: Schließe ihn, oder liefere ein kleineres Restregister mit genauer Stelle. Die Werkzeuge aus deinen B23-Berichten (gemeinsamer K₁-Kanal, Spur-Diagonal-Obstruktion, freier Farbquotient, EK′) dürfen übertragen werden, wenn ihre Voraussetzungen ausdrücklich geprüft sind.

Eingänge: (IH₁₅) und die Berichte zu m = 15. R₂(15) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es bei Teil 2 nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-m15-sk-eins.md` als Datei, mit der Restliste und einer Ergebnistafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
