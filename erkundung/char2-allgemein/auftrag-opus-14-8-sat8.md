Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.8, Sättigung acht, binäre Normalform der 328 Masken

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Bei 14.8 sind (2,2,1) und (2,2,2) offen. Nach `erkundung/char2-allgemein/opus-14-8-siebener.md` (nicht gegengelesen) gilt:
- Die D₃-Klasse fällt.
- Offen sind die D₂-Klassen (§8.1, gemeinsame Ω-Auswahl) und **dim V_sat = 8** (§8.2).
- Für V_sat = 8 fehlt die binäre Normalform der 328 Masken aus `chatgpt-14-8-d-vier.md` (DV). Ohne sie gibt es kein Modell der übrigen fünf Generatoren und der rechten Formen und damit keinen vollen Lift nach dem Muster von §4.

Dots Zweipunktmodell (`chatgpt-a2-webs-f2.md` §5) mit fester Rechtsform φ, 55 lokalen Typen und χ betrifft genau diesen Zweig. Beachte §7.3 des Siebener-Berichts zur Indexkonvention.

## Ziel

Ein Ziel: **der Zweig dim V_sat = 8 für beide Tupel.**
1. Die binäre Normalform der 328 Masken herleiten, analog DV §6.3 und DVR §3.1.
2. Darin den vollen gemeinsamen Lift nach §4 des Siebener-Berichts ausführen, mit Dots Zweipunktbedingungen und χ.

Für jedes Tupel ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Stelle. Die D₂-Klassen aus §8.1 sind nicht Ziel dieses Auftrags.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

Genau eine Datei `erkundung/char2-allgemein/opus-14-8-sat8.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten), Referenzen und Gegenproben. Eigener Zweig, Pull Request an `main`, Titel beginnt mit `opus-14-8-sat8`, ohne Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
