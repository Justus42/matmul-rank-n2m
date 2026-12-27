Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6, ρ′ = 0 – der n = 1-Rand bei u = 1 und n = 2 bei u = 0

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-n-eins`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `antigravity-14-3-h6-rho-null.md` (nicht gegengelesen) leert bei u = 1, ρ′ = 0, κ₀ ≤ 11 die Register n = 2 und n = 3. Es bleiben nur n = 1-Masken:
- θ = 3, n = 1: 2 268 Masken, nur das Muster (0, 3, 5);
- θ = 2, n = 1: 828 Masken.

Deine eigenen Vorschläge zum Wiedereinstieg (§7):
- die gekoppelte Bildraumhebung aus H5NB §5 auf θ = 3, n = 1 (dort ist k = 0 erzwungen), dann auf θ = 2, n = 1, beginnend bei δ = 112;
- ein günstiger Lauf von KMC-f + Satz P auf die 465 n = 2-Masken bei u = 0 (OBU §6.1).

## Ziel

Zwei Teile, in dieser Reihenfolge:
1. **Leere den n = 1-Rand bei u = 1** mit der gekoppelten Bildraumhebung, oder liefere ein kleineres Restregister mit genauer Stelle.
2. **Lauf KMC-f + Satz P (und, wo anwendbar, UC1–UC3) auf die 465 n = 2-Masken und die 126 n = 1-Masken bei u = 0.** Liefere das Restregister.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zum nächsten.

## Lieferung

- `erkundung/char2-allgemein/antigravity-14-3-h6-n-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichnung [H], [N], [Ü], [V].
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/antigravity-14-3-h6-n-eins/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten), vor der Abgabe einmal am Stück ausgeführt, und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Schreibe die Dateien selbst ins Repo, eigener Zweig, eigener Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
