Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3 mit θ ≥ 1, der Zweig π′ = 4 (H3a, H3b, H4) und H2 (b)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

`erkundung/char2-allgemein/opus-14-3-kappa.md` (nicht gegengelesen):
- H2 (a) fällt mit einem gekoppelten SAT-Modell.
- Bei H3a ist die Zählgröße nicht κ₀, sondern κ_out ≥ 8. Der Vorgänger hatte eine Lücke: Neben (innen, außen) = (9, 14) ist auch (8, 15) möglich. Offen sind (9, 14) mit κ_out ≥ 9 und (8, 15) ganz.
- H2 (b) ist bei β = (6, 9, 9) erfüllbar. Die Aufteilungen {7, 8, 9} und {7, 7, 10} sind nicht entschieden.
- H3b, H4, H5 und H6 sind unverändert offen (`opus-14-3-theta-zwei.md`).

## Ziel

Ein Ziel: **der Zweig π′ = 4, also H3a, H3b und H4**, mit dem Kopplungsmodell aus `opus-14-3-kappa/` (gemeinsames α_ω in allen drei Farben, Normalen spannen A* ⊗ M, Lemma S an Urbildern). Fang mit H3a an, bei (9, 14) mit κ_out ≥ 9 und bei (8, 15). Danach H3b und H4. Bleibt Zeit, H2 (b) mit den beiden offenen Aufteilungen.
- Für jeden Punkt ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.
- Eingänge: (IH_14) und die genannten Berichte. R₂(14) ist kein Eingang.
- SAT-Rechnungen nur mit nachgeprüften Modellen, Kodierung gegen direkte Rechnung geprüft und mit Gegenproben, wie im Vorgänger.

**Abbruchregel:** Gibt es bei einem Punkt nach drei Ansätzen keinen Fortschritt, geh zum nächsten.

## Lieferung

Genau eine Datei `erkundung/char2-allgemein/opus-14-3-h3.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH). Fehlende Python-Pakete legt das Skript in einer eigenen venv unter `$TMPDIR` an und ruft sie über deren `bin/python` auf, nicht über das `python3` des Systems. Dazu Referenzen und Gegenproben. Eigener Zweig, Pull Request an `main`, Titel beginnt mit `opus-14-3-h3`, ohne Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
