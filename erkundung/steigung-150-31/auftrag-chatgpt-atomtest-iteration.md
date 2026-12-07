Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die Restlücke des Atomtests

Ergebnis als neue Datei `chatgpt-atomtest-iteration.md`; Justus legt sie unter `erkundung/steigung-150-31/quadratisch/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Dein Bericht `quadratisch/chatgpt-atomtest-rangschranke.md` führt den Fall d = d_Ω = 1, g = d_Y = 0 auf eine Formfrage zurück:

ψ(K²H_λ) = 0  (AT3).

Dabei ist K die Hilfsabbildung aus einer Hebung von κ, und φ = ψ∘K (AT2). Ein aktives h hätte h, Kh, K²h unabhängig mit ψ(h) = ψ(Kh) = 0 ≠ ψ(K²h). Dazu kommt der Sieben-Faser-Test (AT7, AT9). Eine Gegenlesung durch Opus läuft parallel. Sollte sie einen Fehler finden, reicht Justus ihn nach.

## Ziel

1. **Herleitung von (AT3):**
   - Suche eine zweite Brent-Relation, die die Iteration schließt. Etwa aus a_ia_ka_l j modulo K″, aus der Einbettung von Kh in H_λ oder aus der Wirkung von K auf Syzygien.
   - Prüfe, ob K(H_λ) ⊆ H_λ oder eine schwächere Stabilität aus Brent und FE folgt. Das hast du bisher ausdrücklich nicht vorausgesetzt.
   - Benutze die Faserstruktur aus §2 und §3: die Ausnahmegerade, die Form L und die sieben Momente.
2. **Getrennt nach Normalform:** Behandle FP5-Grad 0 und Grad 1 einzeln, wenn das hilft. Ein Ergebnis nur für Grad 1, wo schon sechs Ω-Fasern nötig sind, ist ein brauchbarer Teilerfolg.
3. **Oder Gegenbeispiel:** Wenn (AT3) falsch sein kann, konstruiere ein vollständiges Verfahren mit SC und FE, Brent-geprüft, mit t_λ ≥ 1 in diesem Profil. Zuerst im Grad 0 mit drei Ω-Fasern und mindestens vier Y-Fasern auf der Geraden. Ein Modell, das nur die abstrakten Relationen erfüllt, getrennt ablegen.
4. **Prüfstein:** Antigravitys vier Charakteristik-2-Profile (H_λ ≠ 0, t_λ = 0) müssen zulässig bleiben.

Das Abbruchkriterium der Wegekarte (§7, Punkt 2) gilt weiter: Ein Erfolg nur für d_Ω = 1 ist ein Kleinfallresultat.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` §1 bis §2.6
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.1 bis B.5
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §1, §2, §5
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md` §3

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: (AT3) hergeleitet (für welche Normalform und Charakteristik), Gegenbeispiel gefunden, oder offen mit der neuen Restlücke.
- Jeder Schritt mit Angabe, welche Gleichung (Brent, FE, SC, Symmetrie) er benutzt. Rechnungen mit Code und Rohausgabe im Anhang.
