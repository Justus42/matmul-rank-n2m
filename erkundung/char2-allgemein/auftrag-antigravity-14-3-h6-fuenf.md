Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6, ρ′ = 0 – die h = 5-Reste

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-fuenf`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `antigravity-14-3-h6-endrest.md` (nicht gegengelesen) leitet D1 für H6 her und verkleinert die Restregister (§5):
1. u = 1, θ = 2, n = 1: 828 Masken, nur noch h = 5, k ≤ 1, also die Muster (0, 3, 5) und (1, 3, 4);
2. u = 0, n = 1: 126 Masken, nur noch h = 5;
3. u = 0, n = 2, P ≠ Q:
   - 36 Masken bei dim J = 0, davon zwei wegen Suchgrenze;
   - bei dim J = 1 und δ ∈ {112, 121, 211} 24 Fälle wegen Suchgrenze offen.

Dein Vorschlag (§5): für h = 5 von der maximalen affinen Relaxation auf den tatsächlichen Längenpreis übergehen. Dazu gehören:
- die Einzelwahl von ν_b ∈ vs_k;
- die 25 reinen Gruppenpfade;
- bei ρ′ = 0, κ₀ = 12 die S*-Sättigung mit Slotcode.

Für u = 0, n = 2 schlägst du UC23 mit gekoppelter Hebung vor und die GL₃(F₂)-Kanonisierung von J und U_C.

## Ziel

Ein Ziel: **Leere die drei Restregister**, oder liefere kleinere mit genauer Stelle. Reihenfolge: zuerst u = 0, n = 2 (klein), dann die h = 5-Reste. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Opus liest deinen Strang derzeit gegen. Ändert seine Gegenlesung einen Eingang, gilt sie.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/antigravity-14-3-h6-fuenf.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichnung [H], [N], [Ü], [V].
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/antigravity-14-3-h6-fuenf/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten), vor der Abgabe einmal am Stück ausgeführt, und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Schreibe die Dateien selbst ins Repo, eigener Zweig, eigener Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
