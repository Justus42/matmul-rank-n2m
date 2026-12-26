Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 nichtbinär, die Länge über die Budgetzeilen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `opus-14-3-h6-nichtbinaer.md` baut das Maskenregister des nichtbinären H6 bei θ ≥ 2. Bei u = 0 schließt er alle Masken mit n ≥ 3 aus, kein Labeltyp fällt ganz. Gegengelesen ist er noch nicht; seinen Vorgänger `opus-14-3-h6-rest.md` hat Helium gegengelesen (`antigravity-gegenlesung-lemma-r.md`): trägt, ohne Lücke.

Deine Hängestelle (§7): Bei n = 1 sind KMC und UC1 ausgeschöpft. Ein Ausschluss braucht einen Eingang, der nicht monoton in den Schlüsseln ist, und dafür die Budgetzeilen β_c, w_c, t_c, P1/P2 je Farbe und |Ω|. Das passt zu Satz M: Der Ausschluss muss die Länge benutzen.

Deine Wiedereinstiege (§7):
- die überlebenden n = 1-Masken mit den Budgetzeilen von `gen.py` verknüpfen und dort S* mit β − m = 11 und κ₀ ≤ 12 + ρ′ ansetzen;
- Dots Einzelgruppenpreis auf u = 0 mit gleichem Y-Punkt anwenden;
- bei n ≥ 2 V_vis aus den gemischten Termen aufbauen;
- die Vermutung β_c − w_c ≥ 2ρ′_c prüfen.

Hilfreich dazu:
- **Gegengelesen:** Antigravitys Zweifarbenlemmas in `antigravity-saettigungsstarre.md`; die Gegenlesung mit den Präzisierungen steht in `erkundung/moonshots/opus-gegenlesung-starre-astra.md`.
- **Nicht gegengelesen:** Dots Kern K₃,₂ einer Zweifarbenrelation bei k = 1, in `chatgpt-14-3-h4-gruppencode.md` §2.

## Ziel

Ein Ziel: **Schließe möglichst viele Lagen des nichtbinären H6 über die Länge aus.** Am besten ganze Labeltypen oder ganze Tupel. Beginne mit u = 0, dort ist das Register am kleinsten. Ergebnis je Lage: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle, lege den Ansatz unter `versuche/` ab und geh zur nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-budget.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird: `erkundung/char2-allgemein/opus-14-3-h6-budget/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-h6-budget` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
