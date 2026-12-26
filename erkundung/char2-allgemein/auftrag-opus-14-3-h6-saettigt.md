Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 nichtbinär, die gesättigte Lage und die Brücke zu U_C

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-saettigt`. Lies `CLAUDE.md` und `versuche/`, besonders `V-OH6BU-h6-budget.md`.

## Lage

Dein Bericht `opus-14-3-h6-budget.md` (nicht gegengelesen) leitet Lemma A und Lemma B her und verbindet die Budgetzeilen mit dem Maskenregister. Muster fallen, bei u = 1 und u = 2 auch ganze Masken. Kein Tupel, kein Labeltyp und keine Lage fällt ganz.

Deine Hängestelle (§7): Die Tests sind linear in U_C und S_L. Sie sehen weder t, g und s_* noch die Orientierungen der Inaktiven. Es fehlt eine Brücke, die dim U_C oder das Muster (k, v) mit j, s_* und dem Slotcode verbindet.

Deine Wiedereinstiege (§7):
- Brent-Test aus `chatgpt-14-3-h5-saettigung.md` §2 auf die gesättigte Lage κ₀ = 12, s_* = 0 bei u = 0 mit gleichem Y-Punkt übertragen;
- die Muster mit v = 3 über den F-Rang von U_C und die Zahl der Lifts mit der Länge verbinden;
- die beiden Texte lesen, die du noch nicht gelesen hast:
  - `antigravity-saettigungsstarre.md`, gegengelesen in `erkundung/moonshots/opus-gegenlesung-starre-astra.md`;
  - Dots Kern K₃,₂ in `chatgpt-14-3-h4-gruppencode.md` §2.

Bei H4 hat zuletzt eine gemeinsame Orientierungsklebung mit einem kleinen Quotienten getragen. Dot hat dort mit dem Farbtransporter T_in auf X₀ gearbeitet, mit gemeinsamem Slottransport und allen Schnitten zugleich, siehe `chatgpt-14-3-h4-asym.md` §§2–4 (nicht gegengelesen). Prüfe, ob sich das auf die gesättigte H6-Lage übertragen lässt.

## Ziel

Ein Ziel: **Schließe die gesättigte Lage bei u = 0 aus. Danach so viel vom übrigen nichtbinären H6 wie möglich.** Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zur nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-saettigt.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird: `erkundung/char2-allgemein/opus-14-3-h6-saettigt/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-h6-saettigt` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
