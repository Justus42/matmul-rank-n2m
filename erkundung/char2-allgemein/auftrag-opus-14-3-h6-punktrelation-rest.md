Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6, u = 0, ρ′ = 1, κ₀ = 12 – die Restfälle

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-punktrelation-rest`. Lies `CLAUDE.md` und `versuche/` (besonders `V-OH6PR-h6-punktrelation.md`).

## Lage

Dein Bericht `opus-14-3-h6-punktrelation.md` (nicht gegengelesen) zeigt Satz 1 und Lemma L, W, Ü. Bei ρ′ = 1, κ₀ = 12 ohne Gruppenrelation bleiben:
- bei j = 14 der Fall (B): eine Sondergruppe mit dim L_{c_ρ,P₁} = 2, deren Spaltenraum P₁ nicht enthält;
- bei j = 14 der Fall (C): zwei Sondergruppen der Dimension eins, beide mit Defektträgern; 21 von 189 Geradenlagen fallen;
- bei j = 13 die Fälle mit dim L_{c_ρ} = 3.

Antigravitys Bericht `antigravity-14-3-h6-u-eins-zwei-rest.md` (nicht gegengelesen) beweist für u = 1, 2 den Ausschluss von ρ′ = 1, κ₀ = 13. Dabei benutzt er für Fall A (j = 14) ein Argument, das u nicht braucht: ker Φ = K, dim L₂ = n₂(M) = 3, und die Punktrelation erzwingt n = (3, 3, 3) und m ∈ {9, 10}; dazu Satz P (P-a)–(P-e). Prüfe, ob sich dieses Argument auf κ₀ = 12 und auf u = 0 übertragen lässt.

## Ziel

Ein Ziel: **Schließe die Fälle (B), (C) und j = 13 bei u = 0, ρ′ = 1, κ₀ = 12**, oder liefere ein kleineres Restregister mit genauer Stelle. Reihenfolge: (C), dann (B), dann j = 13. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es bei einem Fall nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-punktrelation-rest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/opus-14-3-h6-punktrelation-rest/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten) und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
