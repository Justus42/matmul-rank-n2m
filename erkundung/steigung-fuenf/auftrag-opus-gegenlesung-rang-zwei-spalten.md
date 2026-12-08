Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-rang-zwei-spalten.md` (B2)

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/steigung-fuenf/opus-gegenlesung-rang-zwei-spalten.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

ChatGPT leitet für jeden Konik-Rahmen her: dim ∩_{Paare}(W_{y_i} + W_{y_k}) ≤ binom(p−2, 2)·⌊b₂/2⌋, wobei b₂ die Zahl der Rahmenspalten mit Rang B_s = 2 ist (B2-P1), und die entsprechende Form für d ≤ Σ c_{ik} + … (B2). Das ist ein allgemeiner Satz ohne Rang-eins-Annahme. Diese Gegenlesung klärt, ob er trägt.

## Kontrollpunkte

1. **§1.1:** Direktheit der Y_{ik} ohne Rang-eins-Annahme; jede Rang-eins-B-Spalte liegt in H ⊗ L; daraus 2h ≤ b₂ (1).
2. **§1.2:** die Identität X_i ∩ L = L_{¬i} (2); res(Γ_i) = ⊕_{k≠i} Y_{ik}^*; e_i = f_i − a_i und Σ e_i = 2h (3).
3. **Hebungsstörung (4) und Schranke (5):** Wohldefiniertheit von δ_{ik}, Kern, Dimension des Zielraums h − e_i − e_k + z_{ik}.
4. **(6):** globale Direktheit der Γ_i ∩ Γ_k über alle Paare.
5. **(7) und die Kastenformeln:** Summation, Koeffizient 1 + binom(p, 2) − 2(p − 1) = binom(p−2, 2); Γ_i ∩ Γ_k ⊂ (W_{y_i} + W_{y_k})^⊥; Übergang zum Schnitt.
6. **§2:** b₂ ≥ 6 am Kern 24 über F₄ aus Schnitt 8 und p ≤ 5; Δ_B = b₂ bei Δ_A = 0; Verträglichkeit mit der Länge 119.

**Rechenblock (erlaubt):** Prüfe (B2-P1) an vorhandenen Rahmen mit b₂ > 0, falls es welche gibt, zum Beispiel an den HK-Rahmen über F₄ aus `claudecode-kern-24-f4_rahmen-hk4-F2.txt` und `…-hk5-F2.txt`: b₂ zählen, Schnitt rechnen, Ungleichung prüfen. Gibt es keinen Rahmen mit b₂ > 0, sag das.

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/chatgpt-rang-zwei-spalten.md` (ganz)
- `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-paarzerlegung.md` §1, §3, §4
- `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md` §1, §4
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- für den Rechenblock: `erkundung/steigung-fuenf/claudecode-paartest-f4.py` und die Rahmendateien unter `erkundung/steigung-fuenf/`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2- und |K|-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
