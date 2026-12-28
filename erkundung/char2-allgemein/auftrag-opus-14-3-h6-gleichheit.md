Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): 14.3, H6, u = 0, ρ′ = 1 – Gleichheit in Lemma S und die Klassen R_α

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-14-3-h6-gleichheit`. Lies `CLAUDE.md` und `versuche/` (besonders `V-OH6RER-h6-rho-eins-rest.md`).

## Lage

Dein Bericht `opus-14-3-h6-rho-eins-rest.md` (nicht gegengelesen) lässt bei u = 0, ρ′ = 1 offen (§9):
- (a) r = 0: drei Fälle, alle mit Gleichheit in Lemma S (dim B_in = f_j);
- (b) r ≥ 1: die Klassen R_α mit α ∉ ker r̄; bei r = 1 die Fälle mit k = 1;
- (c) r = 3.

Die Gegenlesung `opus-gegenlesung-h6-antigravity.md` schlägt in Teil 2 Punkt 1 (vermutet) für (b) vor, AG2s r_α-Konstruktion aus Satz 3 Schritt 4 von `antigravity-14-3-h6-u-eins-zwei-rest.md` zu übertragen:
- (r_α, r_α) ∈ ker Φ;
- K = K_loc aus der Dimensionszählung dim K_loc = Σ dim L_c − dim ker T gegen dim ker Φ = 2κ₀ − j;
- die Einzelindex-Bedingung |S₂| ≥ 2.

Für (a) brauchst du die Herleitung von f_j: `opus-14-3-kappa.md` und AGU §2. Die Gegenlesung nennt dazu eine Lücke in AGU Satz 2 (2), (3) bei u = 0 (§1.4). Prüfe, ob dein Strang davon abhängt.

## Ziel

Ein Ziel: **Schließe die Fälle (a) und (b)**, oder liefere ein kleineres Restregister mit genauer Stelle. Reihenfolge: (a), dann (b). (c) nur, wenn ein Werkzeug sich ohne Spaltenabstraktion ergibt. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-gleichheit.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/opus-14-3-h6-gleichheit/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten) und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Gescheiterte Ansätze nach `versuche/`.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
