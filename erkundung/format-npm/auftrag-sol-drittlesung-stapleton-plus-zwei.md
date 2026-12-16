Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.2 Sol): unabhängige Lesung von (KD), (K-DG) und R(⟨4,4,5⟩) ≥ 44

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Gegenstand

`erkundung/format-npm/antigravity-stapleton-potential.md`, §2.1 (2.1.1 bis 2.1.3). Das ist ein Beweisentwurf für Stapleton + 2, also R(⟨n,p,m⟩) ≥ (n+p)m + n über jedem Körper:
- **(KD), elementar (Δ = 0):** für m ≥ n ≥ 5 und ⌊(n−1)/2⌋ + 2 ≤ p ≤ n;
- **(K-DG), über den linearen Kneser-Satz:** für p ≥ 4, n ≥ 5 bzw. p = 3, n ≥ 7, jeweils ab m ≥ m₀(n,p);
- **insbesondere R(⟨4,4,5⟩) ≥ 44.**

Die Vorarbeiten nimmst du als gegeben hin; sie sind schon mehrfach gelesen:
- S1: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`;
- S2: `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`, mit den Aussagen (DG) und (Q-out).

Der Kneser-Satz ist Mirandola–Zémor, arXiv:1501.06419, Thm 3.3. Lies ihn dort im Wortlaut.

**Lies bewusst nicht:** die Gegenlesungen anderer Modelle zu dieser Datei (`opus-gegenlesung-stapleton-kdg.md`), die Lesenotizen des Begleitchats und die Literaturwachen. Deine Lesung soll unabhängig sein.

## Fragen

1. **(KD):** Trägt der Schluss bei Δ = 0, insbesondere die Eigenraumzerlegung, die Segre-Inzidenz und die Ungleichung l ≥ min(ad, d + (a−1)j)? Rechne die Fallunterscheidung für gerades und ungerades d nach.
2. **(K-DG):**
   - Stimmt die Anwendung des Kneser-Satzes mit seinem Wortlaut überein: Voraussetzungen, Stabilisator, Körper?
   - Trägt die Stabilisator-Blockzerlegung?
   - Trägt die Ungleichung σ_w ≥ d − l/a?
   - Stimmt die Formel für m₀(n,p)? Prüfe sie an drei Wertepaaren (n,p) mit einem kleinen Programm.
3. **⟨4,4,5⟩ ≥ 44:** Welche Orientierung und welcher Zweig tragen diese Zahl? Folgt sie wirklich für m = 5, oder braucht sie ein größeres m?

Urteil je Frage: trägt, trägt mit Reparatur oder trägt nicht. Zu jeder Lücke nenne die genaue Stelle.

## Regeln

- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.
- Scheitert ein Schritt ohne Reparatur, lege eine Datei unter `versuche/` an.

## Form

Bericht `erkundung/format-npm/sol-drittlesung-stapleton-plus-zwei.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne, was hergeleitet, übernommen, vermutet oder offen ist. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
