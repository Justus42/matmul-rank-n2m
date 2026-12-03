Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zur Astra-Antwort über die Bridge (Rangschranke (9))

Gegenstand: `openrouter/antwort.md` (GPT 6.2 Astra über OpenRouter, Batch, Denkstufe high, Auftrag vom Chat außerhalb des Projekts, Go von Justus). Kosten laut OpenRouter 0,72 US-$. Von Hand gelesen am 03.12.2026; die Steigungsformel ist mit exakter rationaler Arithmetik nachgerechnet.

**Ergebnis der Lesung:** Kein Fehler gefunden in der Geradenschranke (G1)/(G) und in der Steigungsrechnung (S). (9) ist **nicht** hergeleitet, und es gibt keine neue allgemeine Steigung. Neu ist eine bedingte Steigung im Stratum „beitragende Blöcke auf höchstens L Geraden“: 267/55 ≈ 4,8545 bei L = 1, 1407/290 ≈ 4,8517 bei L = 2, gegenüber 606/125 = 4,848.

## Nachgerechnet

- **Schranke (K) für den Richtungsabschluss mit Rest.**
  - x ↦ [(−ℓx, x, 0)] bildet D_ℓ(J) in J³₀ modulo dem Koszul-Bild von H³ ab; dieser Quotient hat Dimension h*.
  - Liegt das Bild im Koszul-Bild, so ist x = y ± ℓ_⊥w mit w ∈ D_ℓ(H), und wegen ℓ_⊥V₀ ⊆ H kostet das modulo H höchstens dim D_ℓ(H)/V₀.
  - Die zweite Zeile folgt genauso mit Kokern e.
- **(G1).**
  - Für eine Gerade P = a_μ − t gilt bei y ∈ D_ℓ(H): Py ∈ J und ℓPy = P(ℓy) ∈ J, also P·D_ℓ(H) ⊆ H_λ.
  - Die Multiplikation mit P ist injektiv (K35a). Ihr Bild verschwindet auf allen Blöcken über der Geraden, also auch b₀c_λPy und dessen Blockkomponente in F^Ω/M.
  - Rangschranke: dim H_λ − dim D_ℓ(H) ≤ n + h* + (dim D_ℓ(H) − s) − dim D_ℓ(H) = v + h*. Der Rest aus (K) kürzt sich tatsächlich heraus.
  - Nicht beitragende Blöcke liefern wegen B(E) = P(b₀Z) (Astra (4a)) keine Komponente. Die Summe über L Geraden gibt (G).
- **(S).**
  - Verdopplung der ersten Zeile von (7), Einsetzen von u ≤ (1 − q)(d + g) + qL(v + h*) mit u ≤ d + g aus (4c) und Elimination von d über DIM1.
  - Koeffizienten: v gleich 9 − 12q(1 + 2L) = 0 bei q = 3/(4(1 + 2L)); h* gleich 8; g gleich 5 + 12q; e gleich 48 − 24q; x gleich 25 − 12q.
  - Exakt: L = 1, 2, 3 gibt 267/55, 1407/290, 2013/415. Die Formel 606/125 + 54/(125(16 + 50L)) stimmt.

## Hinweise

- **Reichweite.**
  - (G) braucht nur, dass die beitragenden Blöcke auf L Geraden liegen, nicht δ_B = 1.
  - δ_B = 1 mit R_B = 1 liefert die Geraden blockweise (lokale Fassung von D1a), aber keine feste Schranke für L.
  - Die Steigung gilt also nur in Strata mit beschränktem L; über L ist bei echten Verfahren nichts bekannt.
- **Nicht nachgerechnet:**
  - die summierbare g-Aussage zu D1a;
  - (G2);
  - die Unterraumfassung von (A-K) und die Schranke (Q);
  - die Verallgemeinerung von A15.2 auf s > 0 ohne n = 4 und dim E ≤ 2;
  - die B.7-Rechnung zur Mindestzahl der Geraden.
- **Gegenprofile.**
  - B.6 bleibt ausdrücklich unberührt.
  - B.7 wird nur bei fester Geradenzahl ausgeschlossen; eine Realisierung bräuchte mindestens etwa 5D/48 Geraden.
- **Kleinste fehlende Aussage (laut Antwort).** Eine proportionale Einbuße im gemeinsamen gerichteten Rang bei vielen beitragenden Geraden und v + h* = o(d), oder die Trennungsaussage zu (v + g + e + h* + ν + d_Y + D_verl)/d im Abschnitt „offen“. Das ist der nächste Angriffspunkt für eine allgemeine Steigung über 606/125.
