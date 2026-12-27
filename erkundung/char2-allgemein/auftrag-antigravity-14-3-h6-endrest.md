Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6, ρ′ = 0 – Endrest bei u = 1 (θ = 2, n = 1) und u = 0

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-endrest`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `antigravity-14-3-h6-n-eins.md` (nicht gegengelesen) leert bei u = 1 den ganzen θ = 3-Teil. Es bleiben (§4):
- bei u = 1, θ = 2, n = 1: 828 Masken;
  - δ ∈ {112, 121, 211}: nur die Muster (0, 3, 5) und (1, 3, 4);
  - δ ∈ {022, 202, 220}: (0, 3, 5) und (1, 3, 4) überleben; (1, 4, 1) und (2, 3, 3) sind wegen der Suchgrenze `max_exam` offen.
- bei u = 0, n = 2: 174 Masken ohne D1, 72 mit D1;
- bei u = 0, n = 1: 126 Masken.

D1 hängt an der Behauptung f(U) = N aus `chatgpt-14-3-h5.md` §5, die für H6 nicht eigens geprüft ist.

## Ziel

Drei Teile, in dieser Reihenfolge:
1. **Kläre (1, 4, 1) und (2, 3, 3) ohne Suchgrenze**, etwa über die GL₃(F₂)-Kanonisierung von U_C. Leere dann θ = 2, n = 1 bei u = 1, oder liefere ein kleineres Restregister.
2. **Prüfe D1 für H6 eigenständig.** Hält D1, ist das Ergebnis mit D1 unbedingt. Hält D1 nicht, nenne das Gegenmodell.
3. **Wende die gekoppelte Bildraumhebung bei u = 0 an**, auf die 126 n = 1-Masken und die verbliebenen n = 2-Masken (zwei Y-Referenzen, |Ω| = 17).

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/antigravity-14-3-h6-endrest.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichnung [H], [N], [Ü], [V].
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/antigravity-14-3-h6-endrest/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten), vor der Abgabe einmal am Stück ausgeführt, und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Schreibe die Dateien selbst ins Repo, eigener Zweig, eigener Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
