Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-moonshot-operatorstarrheit-I.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz. Das Programm aus Anhang A habe ich nicht neu ausgeführt.

## Inhalt

**übernommen (Quelle)** — ChatGPT, selbst gewählter Forschungsangriff zur allgemeinen Steigung, beschränkt auf den exakten A-Split-Fall Δ_A = 0. Er gilt ohne A-Profil, ohne Frobeniusrelation und in jeder Charakteristik. Behauptet:

- **Operatorbrücke (M1), (M2):** Sie trägt im ganzen exakten Split-Fall.
- **Kernlemma als Rangfrage:** Das gesuchte Lift-Kernlemma ist eine Normalrangschranke h ≤ η für das Büschel M(t) = M_{f₀} + t·M_{f₁}.
- **Neue Symmetrie (M7), (M8):** π_h M_f = π_f M_h, die Abbildung 𝒮 landet in Γ²H_∞ ⊗ W und ist injektiv.
- **Minimalindizes:** Alle rechten Minimalindizes sind mindestens 2 (M9). Die Zahl h₂ der Indizes gleich 2 ist dim G₂ (M10).
- **Bilanz:** 7r ≥ 34m + 4η − h₂ (M11) und 5r ≥ 24m + 3(d+η) (M12).
- **Schwelle (M13):** Gilt h₂ ≤ 4η + c·d, so folgt die Steigung (102+24c)/(21+5c). Für c = 1 ist das 63/13, für c < 1 mehr, für c = 0 genau 34/7.
- **Kontrollen:** Exakt über Q, für HK3, HK8 und Mischungen. Überall h = 0 und h₂ = 0. Alle Kontrollen haben η = 0 und B_f = 0.

## Im Begleitchat nachgerechnet

**hergeleitet (Prosa)**

- **(M9):** Schreibe 𝒮(v) = a·e₀² + b·(e₀e₁ + e₁e₀) + c·e₁². Dann ist M_{f₀}v = a·e₀ + b·e₁ und M_{f₁}v = b·e₀ + c·e₁. Aus M(t)v = 0 folgt a = −tb und b = −tc, also 𝒮(v) = (e₁ − t·e₀)² ⊗ c. Weil 𝒮 injektiv ist, gilt deg v = deg c + 2. Damit sind die Indizes 0 und 1 ausgeschlossen. Das trägt, wenn man (M8) und die Injektivität aus §3 voraussetzt.
- **(M11):** Rechte Kronecker-Blöcke brauchen ν + 1 Spalten, also ℓ ≥ 3h₂ + 4(h − h₂). Mit (M6) folgt 7ℓ ≤ 8m − 4η + h₂ und daraus r = 6m − ℓ wie angegeben.
- **(M12):** Aus 3u ≥ 2ℓ und u = 2m − ℓ − d − η folgt 5ℓ ≤ 6m − 3(d+η).
- **(M13):** Dreimal (M11) plus c-mal (M12), mit h₂ ≤ 4η + c·d. Für c = 1 ergibt das 126/26 = 63/13, für c = 0 genau 34/7. Es ist 34/7 − 63/13 = 1/91.

Die Herleitung von (M1), (M2) und (M7) aus der Kommutation habe ich nur auf Plausibilität gelesen. Die Injektivität von 𝒮 stützt sich auf die Ω-Quotientenbasis.

## Einordnung

**hergeleitet (Prosa)** — Das ist der erste Ansatz in dieser Linie, der eine genaue Schwelle über 63/13 benennt: c < 1 im Paketbudget. Ehrlich bleibt festzuhalten:

- Es geht nur um den exakten Split-Fall. Für Δ_A > 0 fehlt die Stabilisierung, und die allgemeine Untergrenze verbessert sich dadurch nicht.
- Das Paketlemma h₂ ≤ 4η + c·d ist weder für c = 1 noch für c < 1 belegt.
- Die Kontrollen haben alle η = 0, B_f = 0 und h₂ = 0. Sie prüfen den kritischen Fall also nicht.

## Offen

**offen** — Gegenlesung außerhalb von OpenAI, vor allem §1 (Herleitung aus dem exakten Split), (M7) und (M9)/(M10) samt Spaltenbudget. Ein zweiter Lauf des Programms. Ein Testfall mit η > 0 oder B_f ≠ 0.
