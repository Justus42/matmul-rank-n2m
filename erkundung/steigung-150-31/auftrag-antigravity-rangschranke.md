Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Rangschranke (9) und Steigung 39/8 bei 2 ≠ 0

Modell: **Gemini 4 Neon**, Reasoning **hoch**. Ergebnisdatei: `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md`, als Pull Request an `main`.

## Lage

Bei 2 ≠ 0 ist die beste Steigung ohne Zusatzannahme 606/125 = 4,848. Astra hat in `erkundung/astra-lage-3/antwort.md` (Abschnitt „Steigungen und genaue Lücke“, Formeln (6) bis (9)) gezeigt: Die Bedingung 4(t_λ − d_Y) ≤ d + 3g liefert die Steigung **39/8 = 4,875**. Diese Bedingung folgt aus der Rangschranke (9) für die Abbildung (6). (9) ist offen; ChatGPT (`chatgpt-8-rangschranke.md`) und ein zweiter Astra-Lauf (`astra-rangschranke/`) haben sie nicht hergeleitet. Der zweite Lauf hat dafür bedingte Steigungen im Stratum „beitragende Blöcke auf höchstens L Geraden“ gefunden. Bisher gemessen ist t_λ nur an Hopcroft–Kerr-Summen, dort immer null.

## Frage

1. Leite (9) für generisch gerahmte Zerlegungen bei 2 ≠ 0 her, oder die schwächere Bedingung 4(t_λ − d_Y) ≤ d + 3g direkt.
2. Gelingt das nicht, gib ein Gegenbeispiel oder benenne die kleinste offene Teilaussage genau, mit einer exakten endlichen Rechnung, die sie entscheiden würde. Ein Weg: Für welche Profile ist (9) schon aus den hinreichenden Bedingungen 2d_Ω + g ≤ d oder 8d_Ω + g ≤ 5d abgedeckt, und was bleibt übrig?
3. Prüfe dabei die Schritte aus Astras Text, auf die du dich stützt. Behandle sie nicht als gegeben, besonders die Identifikation in (6) und die Elimination zu (7) und (8).

Ein Argument nur über die Zahl der Geraden genügt nicht; die Grenze dieses Wegs zeigt `astra-rangschranke/`.

## Lies

- `CLAUDE.md`, `erkundung/begleitchat-einstieg.md` (Begriffe)
- `erkundung/astra-lage-3/antwort.md` (ganz, vor allem ab „Eine einzelne Matrix für t_λ“)
- `erkundung/astra-rangschranke/openrouter/antwort.md` und `erkundung/astra-rangschranke/pruefung.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md` (Herleitung von 606/125)

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Exakte Rechnungen als Skript mit Code und Rohausgabe, wo möglich über 𝔽₃, 𝔽₅ oder ℚ.
- Am Ende eine Bilanz: erreicht, offen, was eine Gegenlesung braucht.
- Commit-Betreff und PR-Titel ohne Ziffern, Zahlwörter und Urteil.
