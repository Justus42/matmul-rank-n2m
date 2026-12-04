Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 453 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, Kopplung)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-3.md` und `antigravity-char2-r0-sieben-3-pruefung.py` (Antigravity, Gemini 4 Neon, high, Prompt vom Chat). Stand des PR wie am 04.12.2026 abgerufen. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In Satz 12 (§2, Ausschluss von N₂ = 4) und in §0.1 kein Fehler gefunden. Satz 12 habe ich Schritt für Schritt nachgerechnet. Die übrigen Abschnitte (§0.2, §1 mit Satz 11, §§3–5 zu N₂ = 3, 2, 1) habe ich nicht gelesen. Laut Text bleiben N₂ ∈ {1, 2, 3} offen, mit Teilergebnissen bei N₂ = 3.

## Nachgerechnet

- §0.1, K₂ für J₂ ⊕ J₁ mit I* = (XY, YZ, X²) in den Koordinaten (Z, X, Y):
  - V(I*) = {[1:0:0], [0:0:1]}. Die Korrektur der Punktbezeichnung aus PR 446 ist richtig.
  - Bei m_q = ⟨X, Y⟩ ist K₂ = I₂* + ⟨XZ⟩, bei m_q = ⟨X, Z⟩ ist K₂ = I₂* + ⟨Y²⟩. Beide haben Dimension 4.
- Satz 12, Vorbereitung:
  - |P₁| = 9 und Z(E*) = P₂ \ {p*} mit drei nicht kollinearen Punkten, also hat E* den Typ diag₃.
  - Die baryzentrischen Formen ℓ_k, mit α, β, γ ≠ 0, weil die q_k affin sind.
  - Die Gleichungen (E1)–(E3) auf allen Punkten von P₁ aus w|_P ∝ C_w(P)². Diese Formel ist im Nachtrag zu `pruefung-char2-r0-sieben-2.md` nachgerechnet.
- Fall A (p* nicht auf einer Dreiecksseite, p* = [1:1:1]):
  - ev_{P₂} ist ein Isomorphismus.
  - E₁ hat die Form E′ = [[0,0,0],[e₁,e₁,0],[e₂,0,e₂]] mit C = Z′(μe₁Y′(Z′+X′) + e₂X′(Z′+Y′)) ∈ Z′·⟨K₁, K₂⟩.
  - v_k ∈ E_k, und Φ₁, Φ₂, Φ₃ sind nicht identisch null.
  - Die Analyse der gemeinsamen Teiler, einschließlich des Falls ∂_{X′}F = ∂_{Y′}F = 0 ⇒ F = Z′. Hier würde ich die Begründung anders führen: Aus F² | Φ₁ folgen über ∂_{Z′} und ∂_{X′} zuerst F | Q₁ und F | Q₂. Das Ergebnis bleibt.
  - Zwei verschiedene Elemente des Büschels sind teilerfremd.
  - A1 (alle proportional): Zuordnung L·R ↔ L(A)²h_R und daraus r_λ ≤ 2.
  - A2: die Schnittvielfachheiten 4, 6, 6, 6, darunter γΦ₁ + βΦ₂ = αΦ₃ bei q₁. Bézout lässt im Inneren höchstens 3 Punkte, also |P₁| ≤ 6.
  - A3: die Seiten (höchstens 4, 1 und 1 Punkte), die Faktorisierung Φ₃ = Z′²(X′+Y′)²(γc₂²X′ + βc₃²Y′) und die Quadrik auf Y′ = tX′, also |P₁| ≤ 8.
- Fall B (p* = [1:1:0] auf Y′ = 0):
  - Kern von ev_{P₂} ist F̄·Y′²h₂′, und es gilt die Bedingung w|_{p*,h₂′} = w|_{q₁,h₂′} + w|_{q₂,h₂′}. Für v ∈ U₀ folgt v|_{q₁,h₂′} = t·v|_{q₂,h₂′}.
  - Die Seite Y′ = 0 enthält keinen Punkt von P₁: βtX′³Z′³(Z′ + X′) = 0.
  - Die Seiten Z′ = 0 und X′ = 0 enthalten je höchstens einen Punkt. Das nutzt Satz 8(3).
  - Die Formen von C_{v₁}, C_{v₂}, C_{v₃} aus den Randbedingungen.
  - (B1) und (B2). Fall B1 gibt |P₁| ≤ 8. Fall B2 gibt |P₁| ≤ 5 oder führt auf r_λ ≤ 2.
- Die Fallunterscheidung A/B ist vollständig: p* ist entweder mit zwei der q_k kollinear oder mit keinen zweien.

## Nur gelesen, nicht nachgerechnet

- Hilfssatz 2(1) (Σ_{P∈L} d_P ≤ 8 auf einer Geraden) aus der ersten Datei. Er wird in A-3 und A3 für die Schranke 4 gebraucht.
- Die Zuordnung L·R ↔ L(A)²h_R aus §0.2. Sie wird in A1 und B2 gebraucht.
- Korollar 5b (dim U₀P₁ = 7, Basis aus v⁽ⁱ⁾ und A_jv⁽ⁱ⁾).

## Nicht gelesen

§0.2, §1 (Satz 11, Kopplung über j*), §3 (N₂ = 3: Ausschluss von jordan₃, Satz 13), §§4–5 und §6.

## Skript

`python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-3-pruefung.py`: Exitcode 0, Laufzeit 3,6 s. Die SHA-256 `ad89ef6740d1bfd5f378c2b8b0338a819fbe6f2bdce4362f341930db8bbd3efe` stimmt mit dem PR überein. Das Skript nutzt nur die Standardbibliothek (random, time), ohne Datei- oder Netzzugriffe.

## Formales

Der PR enthält zwei neue Dateien, die Markdown-Datei mit Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Titel und PR-Text enthalten keine Urteile in eigener Sache.
