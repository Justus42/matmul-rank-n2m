Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 nichtbinär, der Rest bei u = 0

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-u-null-rest`. Lies `CLAUDE.md` und `versuche/`, besonders `V-OH6ST-h6-saettigt.md`.

## Lage

H4 außen im Profil 14.3 ist nach Dots Berichten leer. Beide Gegenlesungen (#2148, #2149) haben keine Lücke gefunden. **Für 70 bleibt im Profil 14.3 nur noch das nichtbinäre H6.**

Dein Bericht `opus-14-3-h6-saettigt.md` (nicht gegengelesen) schließt die gesättigte Lage bei u = 0 (ρ′ = 0, κ₀ = 12, s_* = 0) aus, für gleiche und für verschiedene Y-Punkte. Werkzeug ist der Brent-Test der Breite null mit Labels (Satz 1). Dein Restregister (§7):

1. ρ′ = 0, κ₀ = 12, verschiedene Y-Punkte, s_* = 1 (j = 13, b = 24): Satz 1 gilt wörtlich, es fehlt die Modellaufzählung.
2. κ₀ ≤ 11, ungesättigt: Die Struktur aus §3.1 fällt weg. Gebraucht würde der Quotiententest auf Breite 14 − j wie in `chatgpt-14-3-h5-saettigung.md` §3.
3. κ₀ = 12 mit ρ′ ≥ 1, falls diese Lage vorkommt.
4. u = 1 und u = 2: Die bearbeitet Antigravity in einem eigenen Auftrag. Sie sind hier nicht Gegenstand.

Bei H4 hat für den ungesättigten Fall ein gemeinsamer Transporterquotient getragen, mit einer gemeinsamen Defektlinie (J-Menge) statt unabhängig gewählter Schnittkerne, siehe `chatgpt-14-3-h4-sym.md` §§2–3. Die Gegenlesung `opus-gegenlesung-h4-schluss.md` hält ihn für tragfähig. Prüfe, ob er für Punkt 2 hilft.

## Ziel

Ein Ziel: **Schließe das nichtbinäre H6 bei u = 0 ganz aus.** Reihenfolge: Punkt 1, dann Punkt 3 (zuerst klären, ob die Lage vorkommt), dann Punkt 2. Ergebnis je Punkt: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Punkt nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird: `erkundung/char2-allgemein/opus-14-3-h6-u-null-rest/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen (längere Läufe nur als Zusatzschalter), pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
