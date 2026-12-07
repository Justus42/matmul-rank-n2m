Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `astra-zweiv.md`

Antwort von GPT 6.2 Astra auf `auftrag-astra-zweiv.md`.
- Batch `openrouter:batch-1796673623-zEe15Qou6MUFP42yckWK`, Denkstufe high, Lesestand `96f3779`.
- Tokens: 62.662 Eingabe, 13.110 Ausgabe, davon 8.442 Denken. Kosten 0,51 US-$, `finish_reason: stop`.
- Von Justus freigegeben am 07.12.2026.

## Ergebnis

1. **Z2-2 ist nicht hergeleitet.** Astra gibt aber eine genaue Bilanz (4) an:
   - dim 𝒟_K − 2v = ρ + γ + β − s₁ − s₂.
   - Die Zerlegung beruht auf zwei Zahlungen in die beiden Quotienten von (V ⊕ V)/im F_K:
     - λ = [a₁f₁ + a₂f₂] mod I₁;
     - μ = Transport des Eingangs von f₀ zu einem zweiten Scherwert z′, modulo I₂(z′).
   - Offen bleibt die Schranke ρ + γ + dim(P(z) ∩ B₂(z′)) ≤ s₁ + s₂.
2. **AltS(1,1):** Die zweite Zahlung bezahlt den eindimensionalen tiefen Kern, den die Hasse-Ableitung erster Ordnung nicht sieht (Paritätsargument in den C′-Exponenten). Nicht nachgerechnet.
3. **Lockerung des Ziels (5)/(6).**
   - Aus den GA-Zeilen allein folgt 25x ≥ 6m + 9v + 5g + 48e + 19h* + 10ν − 2δ_T.
   - Für 606/125 genügt deshalb schon 2·(unbezahlter Rest) ≤ 5v + 5g + 48e + 17h* + 10ν.

## Nachrechnung von (5)

Mit dem LP-Code aus `chatgpt-zweiv.md` Anhang A in Claude Science gerechnet:
- Das Minimum von 25x − 9v − 5g − 48e − 19h* − 10ν + 2δ_T im GA-Modell (m = 1) ist genau 6. Die Ungleichung (5) gilt also im Modell und ist scharf.
- Kappen der Form δ_T ≤ k·v + h* geben 606/125 für k = 2, 3, 4 und 9/2. Erst für k = 5 fällt der Wert auf 223/46. Ebenso gibt δ_T ≤ (9/2)v ohne h* noch 606/125.

**Folge: Das Ziel ist deutlich schwächer als bisher angenommen.** Für 606/125 genügt δ_T ≤ (9/2)v + h* statt 2v + h*. Zum Vergleich trägt die Rückkehrzeile δ_T ≤ N + 4v + q_Y + 4R − 2EE + 2ν schon 4v. Zu beseitigen ist also im Kern der Summand N, besonders im Bereich v = 0, in dem der 63/13-Punkt liegt.

## Einordnung

- Kein Abschluss. Aber die Lockerung auf 9/2 v ist ein echter neuer Hebel für Fable und einen späteren Versuch.
- Ungeprüft: (1) bis (4), die Prüfung an AltS(1,1) und die Behauptung zu CopyY. Astra hat nichts selbst gerechnet.
