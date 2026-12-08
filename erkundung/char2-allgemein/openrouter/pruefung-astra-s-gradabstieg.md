Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `astra-s-gradabstieg.md`

Antwort von GPT 6.2 Astra auf `auftrag-astra-s-gradabstieg.md`.
- Batch `openrouter:batch-1796706031-ZtHMtFtjmeoZSZ8w1C5O`, Denkstufe high, Lesestand `aa1718b`.
- Tokens: 36.840 Eingabe, 15.173 Ausgabe, davon 8.639 Denken. Kosten 0,45 US-$, `finish_reason: stop`.
- Von Justus freigegeben am 08.12.2026.

## Ergebnis

1. **(Q0) ist falsch, laut Astra.** Astra baut ein rohes Brent-Modell in Charakteristik 2 mit m = 420 (21 Labels mal 20 Koeffizientenschichten).
   - Bestandteile: Polynomgewichte H, U_j, g_q, g_p vom Grad 15 bis 19 im Scherparameter, deren Koeffizienten getrennte Stellenvariablen sind, und eine Y-Komponente.
   - Es gilt G₀ ≠ 0, und es gibt einen nichtnullen Schnittvektor F = λ_x² λ_y² h für zwei unabhängige generische Zeilen.
   - **Damit wäre die Zeilenfassung (K5) selbst falsch, und ein allgemeiner Gradabstieg ist unmöglich.**
2. **Brent-Nachweis** (§3): Eine Hilfstabelle auf zwei affinen Karten wird über die Homogenisierung (11)/(12) zu einem konstanten Ausgabeoperator für alle 420 Eingaben. Ohne Skript und ohne numerische Instanziierung.
3. **Nicht entschieden:** 2t₀ ≤ N₀ und damit die Zeile 2t ≤ N + 2R. Ein gemeinsamer Vektor zweier Unterräume verletzt die Dimensionsschranke nicht. Die Profilgrößen des Modells sind nicht berechnet.

## Einordnung

- **Wenn das Modell trägt, sind beide hinreichenden Wege zu S widerlegt:** (HH) durch S-2 und (K5) durch dieses Modell. Für die Zeile 2t₀ ≤ N₀ bliebe nur eine direkte Dimensionsschranke.
- **Ungeprüft**, und eine Prüfung ist nicht trivial:
  - die Hilfstabelle §3.1, besonders die Wohldefiniertheit von (10) und die Restzuweisung für C_k U_j und B_k U_j;
  - der Homogenisierungsschluss §3.2 mit den Gradschranken;
  - die endliche Realisierung §4.
- **Vorschlag:** eine Gegenlesung mit Rechnung durch Claude Code, die das Modell für ein kleines D numerisch instanziiert und den rohen Brent-Test laufen lässt. Danach S als Versuch ablegen oder neu bewerten.
