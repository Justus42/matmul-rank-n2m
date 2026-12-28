Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6, ρ′ = 0, h = 5 – direkte Einbettung bei κ₀ = 12

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-einbettung`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `antigravity-14-3-h6-fuenf.md` (nicht gegengelesen) leert u = 0, n = 2 ganz. Bei h = 5 bleibt im Fall ρ′ = 0, κ₀ = 12 nur s_* = 0, j = 14, b = 25, sorted(B) ∈ {(7, 9, 9), (8, 8, 9)}. Das gilt für u = 0, n = 1 (126 Masken) und für u = 1, θ = 2, n = 1 (828 Masken).

Deine Hängestelle (§3.3):
1. Bei κ₀ = 12, s_* = 0 ist der Quotienten-Brent-Test leer, weil Z = 0. Ein Ausschluss braucht die direkte Einbettung der aktiven Ω und der Y-Referenzen in die expliziten Inaktivmodelle mit j = 14, b = 25: 10 026 bei k = 0 und 37 396 bei k = 1, mit N_in = N und 155 zulässigen 2-Ebenen C ⊂ N.
2. Bei κ₀ ≤ 11 fehlt ein Gegenstück zu S* für ungesättigte Lagen.

Die Gegenlesung `opus-gegenlesung-h6-antigravity.md` (#2177) bestätigt deine Vorberichte, teils mit Präzisierungen. Beachte diese, besonders (P-c) nur bei drei besetzten Labels.

## Ziel

Ein Ziel: **Schließe Hängestelle 1 (κ₀ = 12, s_* = 0) durch die direkte Einbettung**, oder liefere ein kleineres Restregister mit genauer Stelle. Nutze die Bahnzerlegung unter GL₃(F₂) und den Farbsymmetrien, um die Inaktivmodelle vorher zu reduzieren. Hängestelle 2 nur, wenn sich dabei ein Werkzeug ergibt. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- `erkundung/char2-allgemein/antigravity-14-3-h6-einbettung.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichnung [H], [N], [Ü], [V].
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/antigravity-14-3-h6-einbettung/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten), vor der Abgabe einmal am Stück ausgeführt, und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Schreibe die Dateien selbst ins Repo, eigener Zweig, eigener Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
