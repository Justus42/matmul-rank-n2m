Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 466 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, N₂ = 3, nichtkollinearer Fall)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-6.md` und `antigravity-char2-r0-sieben-6-pruefung.py` (Antigravity, Gemini 4 Neon, high, Prompt vom Chat). Der PR wurde vor dieser Lesung gemergt. Gelesen am 04.12.2026 auf main (`40fe36a`) vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler. Laut Text sind alle drei offenen Zweige aus `-4.md` §4.2 ausgeschlossen, damit der nichtkollineare Fall von N₂ = 3 und zusammen mit `-5.md` der ganze Fall N₂ = 3. Die Fallunterscheidung ist lang. Ich habe den Kern und die Grenzfälle nachgerechnet, einen großen Teil der Routinefälle nur gelesen.

## Der Kern: Hilfssatz 16a

- p*·Q*(p*) = 0 gilt für beide Normalformen. Nachgerechnet: (μ+1) + μ + 1 = 0 bei diag₃; ZXY + X(XY + YZ) + YX² = 0 bei J₂ ⊕ J₁.
- Quadrieren in Charakteristik 2 gibt p*^[2]·Q*(p*)^[2] = 0. Also ist v ↦ v·Q*(p*)^[2] ein Funktional auf W_{p*} = F̄³/⟨p*^[2]⟩. Es ist nicht null, weil Q*(p*) ≠ 0.
- Die Identität φ(w_D|_{p*}) = ((Ep*)·Q*(p*))² = C_{w_D}(p*)² folgt aus D = E^[2] und (Ep)^[2] = E^[2]p^[2]. Das Skript bestätigt sie über GF(64).
- φ verschwindet auf w* und v⁽²⁾. Weil U₀ die Faser aufspannt (Satz 8(2)), ist φ(v⁽¹⁾) ≠ 0, also Q̃₃(p*) ≠ 0.
- Dieselbe Auswertung der Faseridentität ℓ₃u₁ = ℓ₁u₃ gibt Φ̃₂^(v)(p*) = Φ̃₃^(v)(p*) = 0 für alle v ∈ U₀. Das ist derselbe Mechanismus, der Φ̃ auf S′ verschwinden lässt, jetzt an der zweidimensionalen Faser p*.

Ein starkes und einfaches Werkzeug. Es trägt den ganzen Rest.

## Nachgerechnet

- **§2.1:**
  - K(p*) = 0 aus L₁₂L̃₃²K = c₃L₁₂C_w² + L·L₁₂²Q̃₃² in p*.
  - Die erzwungene Teilbarkeit Y′ | M̃₁ bei diag₃: Die Vielfachheiten 3 + 3 = 6 > 5 liegen auf der Geraden q₁q₂.
  - Bei J₂ ⊕ J₁ X | M̃₁ über Hilfssatz 14a: ⌈5/2⌉ + 3 = 6 > 5.
- **§2.2(1), K₂ reduzibel, t₂ ≠ 0:** Ein Kegelschnitt, der in q₁ doppelt ist und durch q₂, q₃ geht, ist cX′Y′. Wegen Y′(p*) ≠ 0 folgt X′(p*) = 0. Richtig.
- **§2.2(2):** mult_{q₃}K ≤ 1. P² hat in Charakteristik 2 nur Anteile geraden Grades, L ist der Anteil vom Grad 1. Also N ≠ cK.
- **§3.1 und §3.2, die Grenzfälle 4 + 2 + 4:**
  - Q_{XY} ist nicht null (Koeffizient βc² bzw. γc²).
  - Auf der Geraden durch p* hat die Quadrik aus Φ̃₂^(v₀) den gemischten Koeffizienten αc²t₁ bzw. αc²t₁² ≠ 0, weil in Charakteristik 2 das Quadrat keinen gemischten Term beiträgt. Also ist sie nicht null, und p* verbraucht eine ihrer höchstens zwei Nullstellen: 3 + 2 + 4 = 9.
  - Lagen (ii) und (iii) mit 4 + 2 + 3 bzw. 4 + 1 + 4.
- **§4.1, diag₃:**
  - d = 3: Das Minimum 14 der vier Terme wird nur bei (1,1,1,0) erreicht. Dort gilt off_G = 4 − 6 = −2, also mindestens eine Einheit Reserve.
  - d = 4: Der Basiswert 25 − 17 = 8, weil off_G ≥ 0 bei m₃ = 1 m_p ≥ 1 erzwingt.
  - Der Gleichheitsfall q₃ ∈ P₁ über Z′² | Φ̃₃ mit Φ̃₃/Z′² vom Grad 4 und Vielfachheit 4 in q₁: on(G′) ≤ 4.
- **§4.2, J₂ ⊕ J₁:**
  - d = 3: der Fall G = Y·L₁·L₂ mit Reserven aus g̃₂(0) = 6 und g̃₁(4) = 10.
  - d = 4, ε_Y = 1, p* ∈ {Y = 0}, k₁ = 1: H besteht aus zwei Geraden durch q₂, Summe 9.
- **Skript:** im Chat selbst mit `python3 -I -B` gelaufen, Exitcode 0. Die SHA-256 beider Dateien stimmen mit dem PR überein. Nur Standardbibliothek.

## Nur gelesen

- §2.2(3) und §2.3 (Randfälle c₁c₂ = 0, Fälle D = X, D = Y bei J₂ ⊕ J₁) in den Einzelzahlen.
- Die Liste §3.3.
- §4.1 d = 1, 2 und die Unterfälle ε_Z = 1, p* ∉ {Z′ = 0}.
- Die gemischte Funktionalrechnung L̃_j in §4.2 (Mittel aus Φ̃₂ und Φ̌₃) in den Einzelzahlen.
- Das Gerüst aus `-3.md` bis `-5.md` (Satz 8, Satz 9, Hilfssatz 14b, Grundungleichung, Lage von P₁) wird übernommen.

## Stand N₂ = 3

Laut Text vollständig ausgeschlossen: kollinear (`-4.md` mit `-5.md`) und nichtkollinear (`-6.md`). Jeweils einmal vom Chat gelesen, zum großen Teil nachgerechnet. Eine zweite Lesung durch ein anderes Modell steht aus.

## Formales

Beide Dateien beginnen mit der Statuszeile. Jeder Abschnitt trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Ältere Dateien sind unverändert.
