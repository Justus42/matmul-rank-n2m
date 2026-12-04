Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 459 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, N₂ = 3)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4.md` und `antigravity-char2-r0-sieben-4-pruefung.py` (Antigravity, Gemini 4 Neon, high, Prompt vom Chat). Stand des PR wie am 04.12.2026 abgerufen. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen, nur teilweise. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung (ergänzt am selben Tag nach Lesung von §§2–3):** **Lücke in Satz 14 und Satz 15.** Die Klassifikation der irreduziblen Teiler von Φ̂₂ und Φ̂₃ (§2.2 und §3.2) ist unvollständig. Laut Text ist bei N₂ = 3 der kollineare Fall ausgeschlossen, für diag₃ (Satz 14) und J₂ ⊕ J₁ (Satz 15). Wegen der Lücke trägt dieser Ausschluss in der vorliegenden Form nicht. Ob er sich reparieren lässt, ist offen. Die übrigen gelesenen Teile enthalten keinen Fehler. §4 habe ich nicht gelesen.

## Lücke: Teiler mit einer verschwindenden partiellen Ableitung

- §2.2 von Satz 14 sagt: „Ist ∂_{X′}F = 0, so ist F = aZ′ + bY′.“ Das gilt nur für Linearformen. Ein irreduzibles homogenes F mit ∂_{X′}F = 0 ist ein beliebiges Polynom in Z′, Y′ und X′². Beispiel: die glatte Quadrik X′² + Z′Y′. Sie ist irreduzibel, und ihre Ableitung nach X′ verschwindet in Charakteristik 2.
- §3.2 von Satz 15 hat dieselbe Lücke („Wegen ∂_YΦ̂₂ = 0 … liegen alle irreduziblen Faktoren F ≠ X in der vollständigen Liste“). Beispiel dort: Y² + ZX.
- In Satz 12 (PR 453) tritt sie nicht auf. Dort verschwinden im letzten Unterfall zwei Ableitungen, und dann muss F gleich Z′ sein. Das habe ich nachgerechnet.
- **Folge:** Ein solcher Teiler F von Φ̂₂ teilt Φ̂₃ nur, wenn F = Q₃. Denn sonst wäre ∂_{Z′}F ≠ 0, also F² | Φ̂₃ und damit F | ∂_{X′}Φ̂₃ = βQ₃². Seine Punkte auf S lassen sich also über Bézout mit Φ̂₃ allein beschränken: on(F) ≤ 5·deg F − 3m₁(F) − m₂(F) − 2m₃(F). Die Grundungleichung braucht aber on(F) ≤ 5·deg F − 2(m₁ + m₂ + m₃). Das folgt daraus nur bei m₁(F) ≥ m₂(F). Für Faktoren mit m₂(F) > m₁(F), etwa Quartiken X′²·(binäre Quadrik) + binäre Quartik, ist die Ungleichung (2.3) in der vorliegenden Form nicht belegt.
- **Mögliche Reparatur:** solche Faktoren gesondert führen, mit der Φ̂₃-Schranke und den tatsächlichen Vielfachheiten, und prüfen, ob die Fälle d ≤ 4 weiter unter |S| bleiben. In Satz 15 entsprechend mit Φ̂₃ und der gewichteten Ordnung bei q₁.

## Kleinere Begründungslücke, schließbar

In §2.1, Fall D = Y′, reduzibles K₂: Die Schranke „höchstens 4 Punkte je Gerade via Φ̌₂ bzw. Φ̌₃“ setzt voraus, dass die Gerade nicht beide teilt. Eine Gerade l ≠ Y′, die Φ̌₂ und Φ̌₃ teilt, muss nach demselben Ableitungsschluss L₃ sein. Dann teilt Y′L₃ alle drei Kubiken von v⁽²⁾, und es folgt r_λ ≤ 2, ein Widerspruch. Der Text sagt das nicht, das Ergebnis bleibt.

## Nachgerechnet

- **Teil 0, Hilfssatz 2(1):** ev_{2,L} verschwindet auf H ⊗ ℓP₁ (Dimension 9) und auf R, und R liegt nicht in H ⊗ ℓP₁, weil seine h₀-Komponente 1 ist. Der Kern hat also mindestens Dimension 10, und daraus folgt Σ_{P∈L} d_P ≤ 18 − 10 = 8. Damit ist der in Satz 12 nur gelesene Eingang nachgerechnet.
- **Hilfssatz 14a:** F̄[[u,v]] ist über F̄[[X,Y]] mit Y = v² frei vom Rang 2. Die Ordnung von F(u,v²) ist die gewichtete Ordnung von F, daraus folgt 2·I ≥ ab.
- **Hilfssatz 14b:** Aus gcd(Q₃, Q̃₃) = 1 folgen C_v = PQ₃ und C_w = PQ̃₃ mit P nicht parallel zu L₁₂. Über die Zuordnung L·R ↔ L(A)²h_R verschwinden λ_P und λ_{L₁₂} auf einem zweidimensionalen Raum. Sie sind dann proportional, und es folgt r_λ ≤ 2.
- **§1.1:** jordan₃ ist ausgeschlossen, weil dort |Z(E*)| = 1 ist. Der Kern von ev_{P₂}|_{W_even} ist im kollinearen Fall A₂²H_Y (Rang 5).
- **§2, Aufstellung:** Φ̂₂ und Φ̂₃ entstehen aus den Gleichungen vom Typ (E2) und (E3) nach Kürzen von Y′².
- **§2.3, Grundungleichung:**
  - Die Schranke 5d₀ − 2Σm_i für den zu Φ̂₂ und Φ̂₃ teilerfremden Teil folgt aus dem Mittel der beiden Bézout-Schranken.
  - Für die teilerfremden Kofaktoren A und B gilt (5 − d)² − Σf(m_i), mit f aus den Vielfachheiten (3,2,2) und (2,3,2).
  - Daraus folgt |S| ≤ 14 − 5d + d² + ε_X + ε_Z, und die Fälle d = 0 bis 3 geben |S| ≤ 9.

## Nur gelesen, nicht nachgerechnet

- §1.1: die Herleitung von P₁ ∩ L₀ = ∅ und der Teilbarkeit durch L₀ (Kurzfassung von Satz 13).
- §2.1 im Fall D = Z′ und die reduziblen Unterfälle. §2.2 Unterfälle (a) und (b) für Geraden durch q₁ und q₂, abgesehen von der Lücke oben.
- §2.3 im Fall d = 4 mit den Tangenten- und Vielfachheitsargumenten bei q₃ ∈ P₁.
- §3.1 und §3.2 Punkt 2 (Geraden durch q₂). §3.2 im Fall d = 4 mit ε_Y = 1.
- Die Zuordnung L·R ↔ L(A)²h_R aus `-3.md` §0.2.

## Nachgerechnet in §3 (Satz 15)

- Q* = (XY, XY + YZ, X²), Z(E*) = {[1:0:0], [0:0:1]}.
- Die gewichtete Ordnung bei q₁ (Gewichte 1 und 2) passt, weil I* dort lokal (Y, X²) ist.
- Alle Gewichts- und Vielfachheitsangaben für C_{v₂}, C_{v₁}, M̃₁, M̃₂, Φ̂₂ und Φ̂₃.
- Die Grundungleichung |S| ≤ 14 − 5d + d² + ε_Y mit min g₁ = 7 und min g₂ = 4, die Schranken je Faktor für X, L_{q₁}, L_{q₂}, Q₃ und Y, und die Fälle d = 0 bis 3. Das alles gilt unter dem Vorbehalt der Lücke oben.

## Nicht gelesen

§4 (nichtkollinearer Fall, Satz 16 und Restzweige) und §5. Satz 16 verwendet nach der Überschrift dieselbe Technik. Die Lücke könnte dort ebenfalls auftreten.

## Skript

`python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4-pruefung.py`: Exitcode 0. Die SHA-256 `b27de7635afa838522fde95a5170ae6fb9d38e902a5d20a279a7dd5ea627985f` stimmt mit dem PR überein. Das Skript nutzt nur die Standardbibliothek (math, random, time), ohne Datei- oder Netzzugriffe. Im Arbeitsprotokoll, das Justus weitergegeben hat, stehen Aufzählungsskripte über Teilertypen. In der Prosa sind sie durch die analytische Grundungleichung ersetzt. Das Prüfskript dient laut Text nur der Verifikation einzelner Identitäten.

## Formales

Zwei neue Dateien, die Markdown-Datei mit Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Titel ohne Zahlen und Urteil.
