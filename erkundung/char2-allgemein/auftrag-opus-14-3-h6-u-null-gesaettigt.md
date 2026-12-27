Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6 nichtbinär, die gesättigten Restlagen bei u = 0

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-u-null-gesaettigt`. Lies `CLAUDE.md` und `versuche/`, besonders `V-OH6UR-h6-u-null-rest.md`.

## Lage

Dein Bericht `opus-14-3-h6-u-null-rest.md` (nicht gegengelesen) schließt ρ′ = 0, κ₀ = 12, s_* = 1 aus. Er zeigt außerdem: ρ′ = 1 kommt bei u = 0 vor, mit κ₀ ≤ 14. Mit Satz 1′ und dem Sättigungskriterium (§§4.2–4.3) sind mehrere offene Lagen **gesättigt**, und es fehlt dort nur die Modellaufzählung (§6):
- ρ′ = 0, κ₀ = 11 ohne Gruppenrelation;
- ρ′ = 1, κ₀ ∈ {13, 14};
- ρ′ = 1, κ₀ = 12 ohne Gruppenrelation.

Den Teil bei u = 1 und u = 2 bearbeitet Antigravity (`auftrag-antigravity-14-3-h6-u-eins-zwei-rest.md`). Überschneide dich nicht damit. Wenn dort zwischenzeitlich ein PR mit dem Titelanfang `antigravity-14-3-h6-u-eins-zwei-rest` erscheint, lies ihn und nutze, was passt (etwa zu ρ′ = 1, κ₀ = 13).

## Ziel

Ein Ziel: **Schließe die gesättigten Restlagen bei u = 0 aus**, in der Reihenfolge oben, mit den Stufen A bis C und dem Brent-Test aus `opus-14-3-h6-saettigt.md` bzw. Satz 1′. Bleibt Zeit, beginne mit der ungesättigten Lage. Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zur nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-u-null-gesaettigt.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Programme in `erkundung/char2-allgemein/opus-14-3-h6-u-null-gesaettigt/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen (längere Läufe nur als Zusatzschalter), pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
