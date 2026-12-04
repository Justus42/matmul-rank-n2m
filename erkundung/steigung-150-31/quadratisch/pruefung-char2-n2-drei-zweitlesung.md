Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-33 (zweite Lesung von N₂ = 3 in Charakteristik 2)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-33-char2-n2-drei-lesung.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C33), unverändert abgelegt, wie von Justus übergeben. Gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis:** Die zweite Lesung bestätigt den tragenden Kern, also Hilfssatz 16a, Hilfssatz 14a und die Reservearithmetik. Sie findet aber echte Lücken, die meine Lesungen zu `-4.md`, `-5.md` und `-6.md` übersehen haben. Für jede Lücke schlägt sie eine lokale Reparatur vor. Eine Gegenkonfiguration zum Ausschluss behauptet sie nicht. Sie empfiehlt keine Freigabe der jetzigen Fassung und verlangt eine zusammengeführte Fassung. Dem schließe ich mich an. **N₂ = 3 ist damit wieder offen, bis die Reparaturen zusammengeführt und gelesen sind.**

## Die Befunde und was ich davon nachgerechnet habe

1. **Fehlende Geradenfamilie (33.4).** Bei diag₃ kann Q₃ = Y′(aX′ + bZ′) mit ab ≠ 0 zerfallen. Die Gerade aX′ + bZ′ geht durch q₃ und steht in keiner Teilerliste von `-4.md` bis `-6.md`, auch nicht im Skript zu `-6.md`.
   - Nachgerechnet: Y′(aX′ + bZ′) liegt in span{X′Y′, Y′Z′, X′Z′}. Im Beispiel Q₃ = M₁ = Y′(X′ + Z′) verschwindet M₁ in q₂, und Φ̂₂ = (c₃Y′ + αZ′)Q₃².
   - Die Schranke 5 − 2 = 3 im kollinearen Fall ist genau das lineare Vergleichsfunktional. Ebenso 6 − 2 − 2 = 2 im nichtkollinearen Fall. Die Gerade trägt also keinen Überschuss.
   - Meine Lesung zu `-5.md` hat die Liste „F ∈ {X′, L_{q₁}, Q₃}“ in Klasse 1 als vollständig durchgehen lassen. Das war ein Fehler der Lesung.
2. **Frobenius-Skalierung (33.1):** C_{aw+bv} = √a·C_w + √b·C_v. In Hilfssatz 14b und den Proportionalitätszweigen ist ℓ also mit quadrierten Koeffizienten anzusetzen. Die Schlüsse bleiben, die Formeln sind zu korrigieren. Nur gelesen, plausibel.
3. **Fehlende Teilerfremdheit bei Bézout in `-4.md` §2.1 und §3.1:**
   - Nachgerechnet sind die Ersatzschranken: (33.5) 15 − (1 + 3 + 4) = 7 bei diag₃, D = Z′, K₃ | N. Bei J₂ ⊕ J₁, D = Y, X | P: 15 − ⌈9/2⌉ = 10 mit Φ̂₂ bei b ≠ 0, und 15 − ⌈15/2⌉ = 7 mit Φ̂₃ bei b = 0.
   - Dazu kommt der binäre Kubikzweig a = 0 mit ≤ 9. Nur gelesen.
4. **`-6.md` §4.1, Fall mit zwei Koordinatenseiten:** Die Teilerfremdheit von Φ̃₃/(X′Z′²) zu G″ ist nicht belegt. Die Reparatur in §8.3 von C33 gibt ≤ 8. Nur gelesen.
5. **`-6.md` §4.2:** Die Behauptung „L_{q₂,p} teilt G′ nicht“ folgt nicht. Sie wird aber nicht gebraucht. Nur gelesen.
6. **Kleinere Punkte:**
   - Der Fall s = 0 in `-6.md` §3.2 ist mitzuführen.
   - Die Buchführung wiederholter Koordinatenseiten in C33 §8.2 ist schärfer zu fassen.
   - In `-6.md` §2.2(1) muss die Bedingung für den Faktor Y′ a = 0 heißen, nicht b = 0.

## Was die zweite Lesung bestätigt

- **Hilfssatz 16a:** A_i wirkt auf W_{p*} mit p*_i, nicht mit p*_i². Das Quadrat betrifft nur die Darstellung der Kubik.
- Hilfssatz 14a.
- Teil 0.
- Satz 16 in bedingter Form.
- Die Tangentenrechnung in q₃ bei d = 4.
- Die Grenzfälle 4 + 2 + 4 mit der Nullstelle p*.
- **Alle elementaren Minima:** Das eigene Skript von ChatGPT liefert dieselben Werte wie meine Lesungen.

## Skripte

ChatGPT konnte die Originalskripte nicht ausführen. Es hat die SHA-256 aus den GitHub-Bytes unabhängig berechnet, und sie stimmen überein. Ich habe die Skripte zu `-5.md` und `-6.md` mit Exitcode 0 laufen lassen (Teile 73 und 75). Das belegt nur, dass sie ohne Fehler durchlaufen. Die fehlende Gerade (33.4) ändert daran nichts.

## Selbstkritik

Meine Lesungen zu `-5.md` und `-6.md` haben die Klassifikation der Teiler mit ∂F ≠ 0 als gegeben genommen und die Teilerfremdheit vor Bézout nicht in jedem Zweig geprüft. Die zweite Lesung durch ein anderes Modell war hier nötig.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Der Lesestand nennt den Main-SHA.
