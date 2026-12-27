Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6, u = 0, ρ′ = 1 – Lagen mit Gruppenrelation und ungesättigte Lagen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-rho-eins-rest`. Lies `CLAUDE.md` und `versuche/` (besonders `V-OH6PR-h6-punktrelation.md` und `V-OH6PRR-h6-punktrelation-rest.md`).

## Lage

Dein Bericht `opus-14-3-h6-punktrelation-rest.md` (nicht gegengelesen) schließt ρ′ = 1, κ₀ = 12 ohne Gruppenrelation bei u = 0 aus (Satz 2, Satz 3). Sein Restregister (§6) nennt bei u = 0 als offen:
- ρ′ = 1, κ₀ = 12 mit Gruppenrelation (ker T ≠ 0 oder ungesättigt);
- ρ′ = 1, κ₀ ≤ 11;
- ρ′ = 0, κ₀ = 11 ohne Gruppenrelation (gesättigt);
- ρ′ = 0, κ₀ ≤ 11 mit Gruppenrelation und κ₀ ≤ 10 ohne.

Deine Vermutung dort: Satz 2 braucht ker T = 0 nur für (B) über Σ_c dim L_c = 24 − j. Eine angepasste Fassung könnte die Lagen mit ρ′ = 1 und Gruppenrelation tragen.

## Ziel

Ein Ziel: **Schließe bei u = 0 alle Lagen mit ρ′ = 1**, also κ₀ = 12 mit Gruppenrelation und κ₀ ≤ 11, oder liefere ein kleineres Restregister mit genauer Stelle. Prüfe zuerst die angepasste Fassung von Satz 2 für ker T ≠ 0. Für ungesättigte Lagen ohne die Zerlegung (E6) ist ein Ersatz gesucht. ρ′ = 0 gehört nicht zu diesem Auftrag. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-rho-eins-rest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/opus-14-3-h6-rho-eins-rest/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten) und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
