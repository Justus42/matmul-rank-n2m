Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 436 (Antigravity: Charakteristik 2, Restzweig r₀ = 7)

Gegenstand: `antigravity-char2-r0-sieben.md` und `antigravity-char2-r0-sieben-pruefung.py` (Antigravity, Gemini 4 Neon, Reasoning high, Prompt vom Chat), Kopf `ada6523`. Von Hand gelesen am 03.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden in Hilfssatz 0a, 0c, Satz 1, der Rang-eins-Zerlegung §3.1, Satz 4, Satz 3 Teil 5 (|Ω_E| ≤ 5) und den Korollaren 5a, 5b. **Satz 5 hat eine Lücke im Fall N₂ = 3** (siehe unten). Der Zweig ist laut Text über allgemeinen Körpern offen. Das bestätigt die Lesung.

## Nachgerechnet

- **Satz 1 (rk M = 10).**
  - Die Voraussetzung π(J)|_Ω ⊆ J|_Ω gilt nur im Restzweig (r₀ = 7). Deshalb gibt es keinen Widerspruch zu rk M = 9 im Zweig (V1).
  - Auf Ω gilt in Charakteristik 2: a₁²h₁₁ + a₂²h₂₂ = λ(a₁c₂ + a₂c₁)² = λΔ² = h₀. Der b₀-Anteil fällt also weg, und x|_Ω = λc₁c₂Δ.
  - Mit V₉ und rk Sym³ = 10 folgt im M = F^Ω.
- **Hilfssatz 0a.** Gradvergleich des h₀-Koeffizienten mit R, danach H_{K′} = J.
- **Hilfssatz 0c.**
  - Die acht Koeffizienten parametrisieren W_even. Die Gestalt von g₁ und g₂ entsteht aus h₀ = A₁²h₁₁ + A₂²h₂₂.
  - Teilerfremdheit über die drei Fälle eines gemeinsamen Faktors.
  - Bézout: zwei Kegelschnitte mit einem gemeinsamen Punkt im Unendlichen haben höchstens 3 affine Schnittpunkte. Frobenius ist injektiv. Also N₂ ≤ 4.
- **§3.1.**
  - ⋂ ker φ_ω = W_good hat Kodimension 1, also ist der Spann der φ_ω eindimensional.
  - (2) und (3) folgen aus L = M∘T, N = M∘S₀ und [T, A_i] = [S₀, A_i] = 0.
- **Satz 4.** Aus S₀w* = σw* und Tw* = 0 folgt koordinatenweise (b₀ + √σ)²w* = 0, also b₀w* = √σ·w*. Das widerspricht W ⊕ b₀W (über F̄).
- **Satz 3, Teil 5.**
  - Linkseigenpunkte einer nichtskalaren 3×3-Matrix: höchstens 3 Punkte, oder eine Gerade und ein Punkt.
  - Fünf kollineare Normalen würden rk Sym³ = 10 verletzen.
- **Satz 5, Schritte 1 und 2.**
  - Q̃ × Q = C·P (Vektoridentität). Daraus g₁⁽¹⁾g₂⁽²⁾ + g₂⁽¹⁾g₁⁽²⁾ = C(1,x,y)².
  - Die Idealdimensionen habe ich mit einem eigenen Skript über GF(2) nachgerechnet: dim I₃ = 7 und dim (I²)₆ = 19 für diag, jordan_2+1 und jordan_3, für rank-1 dim I₃ = 5 und dim (I²)₆ = 12. Alle Werte wie angegeben.
  - Daraus folgt dim K ≥ 5.
- **Korollar 5a:** M(W_P) = L(W_P) ⊆ V₉ überall dort, wo T_P invertierbar ist.
- **Korollar 5b:** T(W_even) ⊆ ker M wegen L = M∘T, und die Dimensionen stimmen.
- **Skript.** Mit `python3 -I -B` wiederholt: Exitcode 0, etwa 1 s, „All assertions passed“. Die sha256 der Datei stimmt mit dem Bericht überein (`9edd0b59…485c`).

## Lücke in Satz 5 (Fall N₂ = 3)

- Das Verschwinden von K auf einer 1-dim Faser P folgt aus C | w(Q̃^{[2]}) bzw. C | w(Q^{[2]}). Das gibt nur dann etwas her, wenn Q̃(P) ≠ 0 oder Q(P) ≠ 0 ist, also wenn P kein gemeinsamer affiner Eigenpunkt von E₁ und E₂ ist.
- Eine 1-dim Faser in Z(E₁) ∩ Z(E₂) wird im Text nicht ausgeschlossen. Dort verschwinden w₁* und w₂* von selbst, und die Richtung der Faser ist nicht festgelegt.
- **N₂ = 2:** Höchstens zwei solche Fasern, also ev-Rang ≤ 1 + 1 + 2 = 4 < 5. Das trägt.
- **N₂ = 4:** Z(E₂) = {p₁*, p₃, p₄} ist voll, es gibt keine solche Faser. Das trägt.
- **N₂ = 3:** Z(E₁) ⊇ {p₂*, p₃} und Z(E₂) ⊇ {p₁*, p₃} lassen je einen weiteren Punkt zu, also möglicherweise eine gemeinsame 1-dim Faser q. Dann ist der ev-Rang ≤ 1 + 1 + 2 + 1 = 5, und das ist nicht kleiner als dim K ≥ 5. **Der Schluss fehlt hier.**
- Zu schließen wäre die Lücke zum Beispiel mit ev-Rang ≤ 1 bei p₃, etwa durch einen Faktor-Trick wie bei N₂ = 4. Oder man schließt aus, dass E₁ und E₂ einen gemeinsamen affinen Eigenpunkt auf einer 1-dim Faser haben.
- **Folge:** Für N₂ = 3 ist dim ker T = 1 nicht hergeleitet. Korollar 5a und 5b und die Zählung in §7 benutzen Satz 5, für N₂ = 3 also nur unter dieser Annahme.

## Nicht nachgerechnet

- Satz 2. Die Übertragung der Vandermonde-Dichotomie auf l_ω und der Verweis auf den Doppelzählungs-Widerspruch des früheren PR.
- Satz 3, Teile 1 bis 4 im Einzelnen. Die Trägerschranke 3d_S ≤ 2|S| + 1 in §3.1.
- Satz 5, Schritt 3 für N₂ = 4 (der Faktor-Trick mit Z′).
- §6 (trial=6) und die Zählung in §7.1 mit 199 Profilen. Beide stützen sich auf das Skript. Ich habe nur geprüft, dass es läuft, nicht jeden Teil gelesen.

## Hinweise

- **Satz 6 (GF(2), GF(4)).** Das Argument ist eine Herleitung und keine Rechnersuche, die Marke stimmt. Die Reichweite ist aber klein. Der generische Scherrahmen wird in der Regel erst nach Körpererweiterung erreicht, und für die Rangfrage genügt ein algebraisch abgeschlossener Körper. Ein Ausschluss bei kleinem Grundkörper ist daher kein Schritt zum allgemeinen Fall.
- **Die Zufallsläufe über GF(8) und GF(16)** (955 Y-Modelle, 89 Ω-Modelle) sind laut Text nur Orientierung. So ist es auch formuliert.
- **Gesamtbild.** Der Restzweig ist stark eingeengt: rk M = 10, eine einzige 2-dim Faser mit det T_{p*} = 0, N₂ ≤ 4. Ein allgemeiner Ausschluss fehlt noch. Der Text nennt als nächsten Hebel Korollar 5b (dim V_inv ≥ 3) zusammen mit 5a.
