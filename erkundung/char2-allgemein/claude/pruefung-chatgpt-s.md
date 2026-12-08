Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-s-zeilen.md` (S-1) und `chatgpt-s-hh.md` (S-2)

Zwei parallele ChatGPT-Läufe zu Schritt S, Aufträge `auftrag-chatgpt-s-zeilen.md` und `auftrag-chatgpt-s-hh.md`. Beide lesen auf `a8bf282`. Abgelegt unverändert, SHA-256 beginnt mit `5ae8d78394b5b77d` bzw. `4867b8accfc9c839`.

## S-1: Zeilenfassung (K5)

**Urteil des Berichts: offen.**
- Neu (L1): Ein gemeinsamer Vektor zweier generischer Zeilen hat in jeder Zeile Grad mindestens 2. Damit fallen alle Bigrade (1,b) und (a,1), nicht nur (1,1).
- Neu (L2, Charakteristik 2): Bei Grad 2 in einer Zeile gilt Quadratteilbarkeit, F = λ_x² h(y).
- Der erste offene Fall ist der Bigrad (2,2). Er ist genau äquivalent zur Quartik-Bedingung (Q-V)/(Q-P): C_i²C_j² h ∈ V und C_i C_j² h ∈ P (Satz Q22).
- Offen sind außerdem ein Gradabstieg für höhere Bigrade, der beide P-Lifts und die V-Zugehörigkeit erhält, sowie (Q0).
- Ohne Rechnungen. Die Kontrollen an AltS(1,1) und `Tri` sind nur logische Abgleiche.

## S-2: Schnittaussage (HH)

**Urteil des Berichts: (HH) ist im allgemeinen generischen Rahmen falsch.**
- Ein explizites rohes Brent-Modell in Charakteristik 2 mit m = 9, nur Rang-zwei-Stellen und höchstens 84 Summanden. Es enthält einen gemeinsamen H-Eingabevektor η = x ⊗ v mit v = uu′b₀ + (u+u′)b₁ + b₂, für jede reguläre Zeile x.
- Die Lücke γ = 0 ist also nicht schließbar: γ = (u + u′)·𝟏_Ω.
- **Aber:** In dem Modell ist G₀ = 0, also T₀ = 0. Es verletzt weder S noch die Zeile 2t₀ ≤ N₀. Nur der Weg über (HH) ist versperrt.
- Zusatz: Die Vollschicht aus Fables Skizze ist bei geradem e mit (N) unverträglich. Ungerades e und Teilschichten sind nicht entschieden.
- Notwendiges und hinreichendes Kriterium (7) für FB bei einer konkreten Skizze.

## Nachrechnung

- Das Kontrollskript von S-2 lief mit `python -I -B`, Ausgabe zeichengleich: 108 FB-Identitäten, 84 verschiedene Exponenten.
- Die Formel (4) für q_w(y ⊗ v) habe ich von Hand nachgerechnet. Die w²-Terme heben sich in Charakteristik 2 weg, und bei w = u und w = u′ verschwindet der letzte Faktor (w + u)(w + u′). Damit liegt η an beiden Scherwerten in H: Die ersten Multiplikate sind q_w(y ⊗ v) ∈ J.
- S-1 hat keine Rechnungen. L1 und L2 habe ich gelesen und halte sie für schlüssig, Satz Q22 nicht im Einzelnen geprüft.

## Einordnung

- **Der Weg über (HH) ist versperrt.** Für S bleiben die Zeilenfassung (K5) mit dem nächsten Schritt (Q0) und ein Gradabstieg, oder ein direkter Angriff auf T₀.
- **Stand nach drei Fable-, vier ChatGPT- und einem Astra-Lauf:** Die Linie wird enger und genauer, ist aber nicht geschlossen. Eine Fortsetzung lohnt nur mit einer neuen Idee für den Gradabstieg.
