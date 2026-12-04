Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 459 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, N₂ = 3)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4.md` und `antigravity-char2-r0-sieben-4-pruefung.py` (Antigravity, Gemini 4 Neon, high, Prompt vom Chat). Stand des PR wie am 04.12.2026 abgerufen. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen, nur teilweise. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den gelesenen Teilen kein Fehler gefunden.
- Laut Text ist bei N₂ = 3 der kollineare Fall (p*, q₁, q₂ auf einer Geraden) ausgeschlossen, für E* = diag₃ (Satz 14, beide Lagen von q₃) und für J₂ ⊕ J₁ (Satz 15).
- Im nichtkollinearen Fall bleiben entartete Zweige offen (§4.2).
- Teil 0 und §1.2 habe ich nachgerechnet, Satz 14 nur teilweise, Satz 15 und §4 nicht gelesen. Satz 14 ist eine lange Fallanalyse mit Schnittvielfachheiten. Vor einer Übernahme sollte er unabhängig gelesen werden.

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
- §2.1 (Ausschluss von c₁M̃₁ + c₂M̃₂ ≡ 0) und §2.2 (Teilerklassifikation und Schranken je Faktor, besonders die Unterfälle (a) und (b) für Geraden durch q₁ und q₂).
- §2.3 im Fall d = 4 mit den Tangenten- und Vielfachheitsargumenten bei q₃ ∈ P₁.
- Die Zuordnung L·R ↔ L(A)²h_R aus `-3.md` §0.2.

## Nicht gelesen

§3 (Satz 15, J₂ ⊕ J₁), §4 (nichtkollinearer Fall, Satz 16 und Restzweige) und §5.

## Skript

`python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-4-pruefung.py`: Exitcode 0. Die SHA-256 `b27de7635afa838522fde95a5170ae6fb9d38e902a5d20a279a7dd5ea627985f` stimmt mit dem PR überein. Das Skript nutzt nur die Standardbibliothek (math, random, time), ohne Datei- oder Netzzugriffe. Im Arbeitsprotokoll, das Justus weitergegeben hat, stehen Aufzählungsskripte über Teilertypen. In der Prosa sind sie durch die analytische Grundungleichung ersetzt. Das Prüfskript dient laut Text nur der Verifikation einzelner Identitäten.

## Formales

Zwei neue Dateien, die Markdown-Datei mit Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Titel ohne Zahlen und Urteil.
