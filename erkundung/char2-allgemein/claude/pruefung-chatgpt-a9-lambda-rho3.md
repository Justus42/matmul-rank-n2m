Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-lambda-rho3.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-lambda-rho3.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `37449130492756e4`), Lesestand `e71a30f`. Gelesen ganz. Keine Rechnungen; die Kette LR4 bis LR9 hat der Chat Schritt für Schritt nachvollzogen.

## Ergebnis

**übernommen (Quelle)** —
1. **Teilfrage 1 trägt:** G §2 (Fernvektoren bis sechs unabhängig) benutzt nur Markierungen, Direktheit, Frobenius-Injektivität und kubische Unisolvenz, nicht ρ.
2. **K₅ ohne zwei disjunkte Kanten (s = 8):** Alle Kantenziele liegen in K (LR3); fünf Zweierblock-Knoten plus mindestens acht Zieldimensionen ergeben dim V ≥ 18 > 17.
3. **K₄ (s = 6):** Alle Markierungen liegen in K. Für eine defekte Gerade H überträgt A_{n_H}^{−1} die sechs Fernvektoren in reine Tensoren Q_L² ⊗ ν_L mit Q_L = L ∩ H (LR4 bis LR6). Im achtdimensionalen Raum W_H folgt d_H ≤ 2 (LR7). Die Spezialisierung bei x = γ_A (nicht bei einer Nullstelle von K₂) lässt drei Dreieckskanten übrig, deren drei verschiedene Schnittpunkte mit H nach Quartik-Unabhängigkeit (DQ C10) Blockpunkte sein müssten, also d_H ≥ 3 (LR8, LR9). Widerspruch.
4. **Folgerung (LR10):** r ≤ 7 und R ∩ F^Λ = 0 bei ρ = 3; (9,1,0), (8,1,1), (8,2,0) entfallen. Kein Ausschluss von ρ = 3 insgesamt; der Kompensationsteil bei r ≤ 7 bleibt.

## Einordnung

**hergeleitet (Prosa)** —
- **Der neue Hebel ist sauber und kurz:** Fernvektoren liegen blockweise in X_K, nach der Übertragung aber tensoriell im Raum einer defekten Geraden. Die Dimensionszählung in W_H (LR7) und die Quartikzählung auf H (LR9) widersprechen sich. Beim Nachlesen keine Lücke gefunden; kritisch sind (i) LR3 mit den Zielkosten, (iii) die reine Tensorform LR6 und (v) LR9, falls Q_L im Unendlichen liegt oder ein Y-Punkt auf H ist.
- Damit ist bei ρ = 3 der Teil von FP9 erreicht, der vorher nur für ρ ≤ 2 vorlag. Übrig bleibt die Kompensation bei r ≤ 7, also (7, t, e) mit t ≥ 1.
- **Gegenlesung nötig** durch ein Nicht-OpenAI-Modell; Auftrag an Opus: `auftrag-opus-gegenlesung-a9-lambda-rho3.md`.

**offen** — Gegenlesung der Punkte (i) bis (v) aus §3 des Berichts; danach der Kompensationsteil bei r = 7.
