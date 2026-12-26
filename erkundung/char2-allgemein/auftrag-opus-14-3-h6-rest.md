Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 bei θ ≥ 2, der Rest

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Lage

Dein Bericht `opus-14-3-h6-ungesaettigt.md` lässt im binären Teil von H6 bei θ ≥ 2 noch 33 Zeilen übrig: 24 bei θ = 3 und 9 bei θ = 4, alle in der Klasse (R1′) mit dim D_c = 13. Der nichtbinäre Teil von H6 bei θ ≥ 2 ist offen.

Die Gegenlesung `antigravity-gegenlesung-h6-ungesaettigt.md` sagt: B″ trägt, mit Präzisierungen. Sie fand aber zwei Fehler in `core.hpp`, die mit dem Flag `full` kamen:
- Z. 111: In `models()` fehlt bei der Dominanzprüfung `if(b.full && !a.full) continue;`.
- Im `b2cache`-Schlüssel fehlen die `full`-Flags.

Auf den 312 Zeilen mit θ ≤ 3 ändern beide das Ergebnis nicht, so hat Helium nachgerechnet. Vor jeder Weiterverwendung sind sie zu beheben.

Neu seit deinem Bericht: Opus hat Dots H5-Kette gegengelesen (`opus-gegenlesung-h5-kette.md`), sie trägt. Danach hängen Slotcode und Farb-Koeffizientenpreis (D2), (D3) aus `chatgpt-14-3-h5-ungesaettigt.md` nur an W = X, der Punktdirektheit, der Ausrichtung und Satz D. Profilabhängig ist nur der skalare Filter auf Breite eins (Teil 2, Punkt 1).

## Ziel

Ein Ziel: **Entscheide H6 bei θ ≥ 2.**
1. Behebe die beiden Fehler in `core.hpp` und zeige, dass die bisherigen Ausschlüsse bestehen bleiben.
2. Entscheide die 33 binären Zeilen, etwa über deine Vermutung zu (R1′) oder über Slotcode und Farbpreis.
3. Dann der nichtbinäre Teil: Bestimme zuerst den skalaren Filter von H6, dann Sättigung, Slotcode und Farbpreis.

Ergebnis je Teil: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-rest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird: `erkundung/char2-allgemein/opus-14-3-h6-rest/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. `opus-14-3-h6-ungesaettigt/` bleibt unverändert; die korrigierte Fassung liegt im neuen Ordner.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-h6-rest` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
