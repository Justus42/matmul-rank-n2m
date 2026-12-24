Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.8, die D₂-Klassen im Siebenerraum und der Sechserraum

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Bei 14.8 (Tupel (2,2,1) und (2,2,2)) ist nach `erkundung/char2-allgemein/opus-14-8-sat8.md` und `opus-14-8-siebener.md` (beide nicht gegengelesen) Folgendes ausgeschlossen:
- bei h = 7 die D₃-Klasse;
- bei h = 7 der Zweig dim V_sat = 8;
- bei h = 7 der Fall c = 4.

Offen sind:
1. **h = 7, D₂-Klassen** (gleicher Außenpunkt und verschiedene Außenpunkte). Nach Siebener §8.1 hängt es an der **gemeinsamen Ω-Auswahl**: Der Punktpreis erlaubt an jedem der sieben Punkte eine eigene Kandidatenmenge, aber ein Verfahren braucht dieselbe Ω-Auswahl überall, zusammen mit Ausgaberang, Schlüsselraum und r − |Y| Ω-Produkten. Die überlebenden Konfigurationen stehen als PASS-Zeilen in `opus-14-8-siebener/ref/lift-*.txt`.
2. **h = 6, der Sechserraum.** Nach Dots Flaggenpilot (`chatgpt-sechzehner-flaggenpilot.md` §§3–5) bleiben bei u = 1 27 Bahnen und bei u = 2 44 Bahnen (31 davon an der Zustandskappe). Dort scheiterten 11 Zeugen an der vollen Punktpreisaddition in derselben Ω-Auswahl.

Beide Reste haben dieselbe Hängestelle: die **simultane** Ω-Auswahl über alle sieben Punkte.

## Ziel

Ein Ziel: **eine simultane Ω-Auswahlsuche**, die beide Reste entscheidet. Fang mit h = 7, D₂ an, weil der Kandidatenvorrat dort schon gepinnt ist. Danach h = 6.
- Eine exakte Suche (ganzzahlig oder SAT, mit nachgeprüften Modellen und Gegenproben wie in `opus-14-3-kappa/`) ist zulässig, wenn ihre Kodierung gegen eine direkte Rechnung geprüft ist.
- Für jede Klasse und jedes Tupel ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

Genau eine Datei `erkundung/char2-allgemein/opus-14-8-d2.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten), Referenzen und Gegenproben. Eigener Zweig, Pull Request an `main`, Titel beginnt mit `opus-14-8-d2`, ohne Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
