Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): 14.3, H6, ρ′ = 0, κ₀ ≤ 11 bei u = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-14-3-h6-rho-null`. Lies `CLAUDE.md` und `versuche/`.

## Lage

Dein Bericht `antigravity-14-3-h6-u-eins-zwei-rest.md` (nicht gegengelesen) leert u = 2 ganz. Bei u = 1 bleibt nur ρ′ = 0, κ₀ ≤ 11, in vier Registern:
- θ = 2, n = 1: 828 Masken;
- θ = 3, n = 1: 2 484;
- θ = 3, n = 2: 10 260;
- θ = 3, n = 3: 702.

Opus' Bericht `opus-14-3-h6-punktrelation.md` (nicht gegengelesen) greift ρ′ = 0, κ₀ = 11 bei u = 0 nicht an, weil Satz 1 eine Relation als Hebel braucht (§7). Lemma L (lokales K4-Kriterium ohne Zusatzannahme) und Lemma W (ρ_in + δ als Schnitt dreier Bildräume) gelten dort aber und sind Kandidaten für ein Werkzeug ohne Punktrelation.

## Ziel

Ein Ziel: **Leere die vier u = 1-Register**, oder liefere ein kleineres Restregister mit genauer Stelle. Prüfe dabei, ob Lemma L, Lemma W oder dein Satz P die Masken ohne Punktrelation erfassen. Wenn Zeit bleibt: Gilt das Werkzeug auch für ρ′ = 0, κ₀ = 11 bei u = 0? Dort genügt eine Einschätzung mit Begründung; keine große Aufzählung.

Eingänge: (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen. Aus einer Suchgrenze folgt kein Ausschluss.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- `erkundung/char2-allgemein/antigravity-14-3-h6-rho-null.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichnung [H], [N], [Ü], [V].
- Programme und Referenzen im Ordner `erkundung/char2-allgemein/antigravity-14-3-h6-rho-null/` mit POSIX-`run.sh` (Rückgabecode 0, zwei Kerne, höchstens 30 Minuten), vor der Abgabe einmal am Stück ausgeführt, und mindestens zwei Gegenproben, darunter eine verfälschte Bedingung.
- Schreibe die Dateien selbst ins Repo, eigener Zweig, eigener Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle, keine Subagenten.
