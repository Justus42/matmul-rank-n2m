Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6 nichtbinär, Punktrelation und K4 (ρ′ = 1 bei u = 0)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-punktrelation`. Lies `CLAUDE.md` und `versuche/`, besonders `V-OH6UN-h6-u-null-gesaettigt.md` und `V-OH6UNG-h6-u-null-gesaettigt.md`.

## Lage

Zum Auftrag `opus-14-3-h6-u-null-gesaettigt` liegen zwei unabhängige Läufe vor (beide nicht gegengelesen):
- `opus-14-3-h6-u-null-gesaettigt.md`, Ordner daneben;
- `opus-14-3-h6-u-null-gesaettigt-b.md`, Ordner daneben.

Beide schließen ρ′ = 1, κ₀ ∈ {13, 14} bei u = 0 aus, mit verschiedenen Hebeln:
- der erste über Lemma P: eine Punktrelation braucht drei Zweifarbenrelationen, dazu der Code R ≅ A*;
- der zweite über Lemma R, Lemma V und die Beobachtung, dass jeder Kandidat mit Punktrelation K4 verletzt.

Der zweite stellt **Vermutung P** auf (§5.2 dort): In jeder gesättigten Lage mit einer Punktrelation im In-Teil ist K4 verletzt. Gilt sie, fällt ρ′ = 1 bei u = 0 ganz.

Offen bei u = 0 sind:
- ρ′ = 1, κ₀ = 12 ohne Gruppenrelation (j = 14; j = 13 nur bei verschiedenen Y-Punkten);
- ρ′ = 0, κ₀ = 11 ohne Gruppenrelation (laut Schätzung 10¹¹ bis 10¹² Bahnen, Aufzählung nicht machbar);
- die ungesättigten Lagen.

## Ziel

Ein Ziel: **Beweise oder widerlege Vermutung P**, mit Lemma P als Werkzeug. Gelingt der Beweis, schließe damit ρ′ = 1 bei u = 0 ganz aus, auch die ungesättigten Lagen, soweit der Beweis sie trägt. Bleibt Zeit, prüfe, ob ein Strukturargument dieser Art (statt Aufzählung) auch ρ′ = 0, κ₀ = 11 ohne Gruppenrelation angreift. Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zur nächsten Lage.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-punktrelation.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird: `erkundung/char2-allgemein/opus-14-3-h6-punktrelation/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
