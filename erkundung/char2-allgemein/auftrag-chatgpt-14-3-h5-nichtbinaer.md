Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H5 bei θ = 2 und 3, der nichtbinäre Teil

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei H4 außen hat dein Bericht `chatgpt-14-3-h4-nichtbinaer.md` (nicht gegengelesen) 844 von 1 040 nichtbinären Masken geschlossen, über den gemeinsamen Verdrehungsschnitt (D1)/(D2), die affinen Rechtskarten und den Aktiv-/Inaktiv-Lift. Der binäre Teil von H4 und H5 ist gegengelesen ausgeschlossen (`antigravity-gegenlesung-theta-zwei.md`).

Den **nichtbinären** Teil von H5 hat noch niemand angefasst. Die Register stehen in `chatgpt-14-3-h5.md`:
- §5: u = 0, θ = 2, 6 540 Keilmasken mit h ≤ 6, davon 4 496 bei P = Q und 2 044 bei P ≠ Q;
- §6: u = 1, θ = 2 und 3, 508 bzw. 26 162 Masken (`uone-nonbin.jsonl`).

Rahmen:
- Fables Satz M: Ein Ausschluss muss die Länge benutzen.
- Opus' `opus-theta-zwei-laenge.md`: Satz P als Gleichung, Labelisomorphismus.
- Deine Werkzeuge aus h4-nichtbinaer: §1.1 nichtbinärer Codepreis, §2 Koeffiziententypen, §3 affine Rechtskarten, §4 Verdrehungsschnitt, §5 Lift.

## Ziel

Ein Ziel: **Entscheide die nichtbinären Masken von H5 bei θ = 2 und 3**, zuerst u = 0, dann u = 1. Ergebnis je Register: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. H4 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Register nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5-nichtbinaer.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
