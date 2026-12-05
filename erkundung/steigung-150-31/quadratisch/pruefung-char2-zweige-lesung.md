Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu C39 (Lesung der Zweig-Erkundung N₂ = 2 und 1)

Gegenstand ist `chatgpt-39-char2-zweige-lesung.md`. Das ist eine Lesung durch ChatGPT im frischen Fenster mit Positivliste, also ein anderes Modell als der Autor der Zweig-Datei (Claude Code). Der Chat außerhalb der Stufen hat die Datei am 05.12.2026 gelesen. Das ist keine Prüfung nach Abschnitt 5.

## Was C39 bestätigt

Nachgerechnet laut C39:

- die Quintiken, ihr Verschwinden auf S, an den Eigenpunkten und in p*;
- die ersten vier Leitteile in q, (39.7);
- die Reduktion auf den Zweig D;
- die Interpolation auf L: b_L ≤ 1 gilt stets;
- die Tabellenzeilen N₂ = 2, q = J auf Y (Rand +1 für k = 0 und k = 1) und N₂ = 1, jordan₂₊₁ (Rand +2 mit der gewichteten Regel);
- der SHA-256 des Skripts.

## Was C39 korrigiert

1. **Leitteil von Ψ₅.** Dass er ein Vielfaches von B₀ ist, folgt aus (V2) nicht. Das ist harmlos, weil §2.4 der Zweig-Datei ohnehin nur Ψ₁ bis Ψ₄ verwendet.
2. **(Z8) gilt im allgemeinen Wortlaut nicht.** Ist eine tatsächliche Ordnung größer als 2r, kann der gemeinsame Faktor verloren gehen. Die Reparatur ist (Z8′) mit den garantierten Ordnungen a = b = 2r, getrennt nach dem Fall „Ordnung genau 2r“ (Tangentenargument) und „Ordnung höher“ (Produktschranke 4r + 2). Das genügt für alle Tabellenzeilen.
3. **(F2) muss über dem algebraischen Abschluss formuliert werden.** Die Wurzel γ in (39.9) kann außerhalb von F liegen. (F2_K) ist hinreichend, aber stärker als nötig. Genau gebraucht wird V₊ ≠ 0 bei N₂ = 2 und dim P₀ ≥ 2 bei N₂ = 1.
4. **Kleinere Punkte:**
   - V₊ wird als Kern von L_q definiert. Damit ist der Fall B₀ = 0 sauber erfasst.
   - Das Ersatzelement Ψ′ ist nicht notwendig Ψ₊.
   - Im Fall δ = 0 gibt es keine zweite Wurzel.
   - d = 0 betrifft die gekürzten Formen.

## Kontrolle des Chats

- **(39.11) nachgerechnet.** Aus μ_k² = λ_k (n_L a)²/t_q und (Z7) folgt nach Kürzen durch λ_k t die Gleichung t_q δ² t² + (n_L a)² t + t_q γ² = 0. Einsetzen von t = t_q ergibt t_q(δ²t_q² + γ² + δ²t_q² + γ²) = 0 in Charakteristik 2.
- **Gegenbeispiel zu (Z8) nachgerechnet.** Für F = x⁵, G = y³ und r = 2 ist die Schnittlänge 15. Die gewichteten Ordnungen sind 5 und 6, die Formel mit +1 verlangt ⌈31/2⌉ = 16. Die Lücke ist also echt, die Reparatur (39.17) ⌈(2r+1)·2r/r⌉ = 4r + 2 stimmt.
- **Zählung N₂ = 2 nachgerechnet.** Die Grade nach Kürzung sind 5 und 4, Bézout gibt 20. Abzuziehen sind J mit ⌈12/2⌉ = 6, s mit 4 + k und p* mit 0. Das ergibt 10 − k bei einer Schwelle von 12 − k, also nach der „+1“ einen Rand von +1. Das stimmt mit Z §5 überein.

## Stand

- (F2_K) ist offen. Claude Code arbeitet daran.
- Offen sind weiterhin M_q ≢ 0, die Teilerfremdheit und alle Fälle mit d > 0.
- Die Zweig-Datei sollte bei Gelegenheit (Z8′) statt (Z8) und (F2_K) statt (F2) nennen. Das ist Sache ihres Autors.
