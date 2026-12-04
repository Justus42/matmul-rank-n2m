Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 446 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, Fortsetzung)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2.md` und `antigravity-char2-r0-sieben-2-pruefung.py` (Antigravity, Gemini 4 Neon, high, Prompt vom Chat). Stand des PR wie am 04.12.2026 abgerufen. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In Teil 1 (§2) kein Fehler gefunden. Die Lücke in Satz 5 bei N₂ = 3 aus `pruefung-char2-r0-sieben.md` ist nach meiner Rechnung geschlossen. Damit gelten Satz 5 (dim ker T = 1), Korollar 5a, Korollar 5b und §7 der Vorgängerdatei laut Text für alle N₂ ∈ {1,2,3,4}. Teil 2 (§§3–5, Sätze 8–10) habe ich nicht gelesen. Laut Text bleibt der Restzweig über allgemeinen Körpern der Charakteristik 2 offen, nur enger gefasst (§6.1).

## Nachgerechnet (Teil 1)

- §2.2, Schritt 1: Es ist S₁₂ ⊆ Z(E₁) \ {p₂*}, und nach Hilfssatz 0c gilt |Z(E₁)| ≤ 3. Also |S₁₂| ≤ 2.
- Schritt 3, |S₁₂| = 1: Der Auswertungsrang ist höchstens 1 + 1 + 2 = 4 < 5.
- Schritt 3, |S₁₂| = 2, der Z′-Trick. Er trägt unabhängig davon, ob q₁ und q₂ 1- oder 2-dimensionale Fasern sind. Damit deckt er die Lücke ab (p₃ 2-dimensional, q 1-dimensional), ebenso N₂ = 4.
  - p₁*, q₁, q₂ sind nicht kollinear, und die drei Eigenwerte von E₂ sind verschieden. Sonst wäre E₂ auf einer invarianten Ebene skalar und hätte eine affine Eigengerade. Das widerspricht |Z(E₂)| ≤ 3. Die Gerade ist nicht die Ferngerade, weil die drei Punkte affin sind.
  - Das Kreuzprodukt Q′ = P′ × diag(0,1,λ)P′ = ((λ+1)X′Y′, λY′Z′, X′Z′) in Charakteristik 2.
  - q₁ und q₂ sind Eigenvektoren von E₁′. Deshalb ist die erste Zeile von (P′, E₁′P′, E₂′P′) gleich (Z′, μZ′, 0), also gilt Z′ | C′.
  - Bei Z′ = 0 bleibt f₀′(0,X′,Y′)(λ+1)²X′²Y′² = 0. Wegen λ ≠ 1 folgt Z′ | f₀′. Das hängt nicht vom Vertreter modulo R ab, weil R den Term Z′²h₀′ hat. Φ′ ist modulo R wohldefiniert, denn Φ′(R) = (P′·Q′)² = 0.
  - Auf W_{q₁} gibt R|_{W_{q₁}} = 0 die Gleichung h₁′|_{W_{q₁}} = 0. Mit f₀′(e₁) = 0 bleibt nur der h₂′-Anteil, also dim ev_{q₁}(K) ≤ 1. Für q₂ gilt dasselbe symmetrisch.
  - Zusammen: höchstens 1 + 1 + 1 + 1 = 4 < 5 ≤ dim K.
- Satz 7, Ausschluss des Rang-eins-Typs: Bei E* + λI = uvᵀ ist ker vᵀ eine Ebene von Eigenvektoren. Ist v kein Vielfaches von e₀, entsteht eine affine Eigengerade im Widerspruch zu Hilfssatz 0c. Ist v = c·e₀, ergibt sich w* = c²(u₀²h₀ + u₁²h₁₁ + u₂²h₂₂) ∈ H_Y im Widerspruch zu Hilfssatz 0a.

## Nur gelesen, nicht nachgerechnet

- In Satz 7 die Isomorphie W_even/⟨w*⟩ ≅ I₃*, also dass der Kern von E ↦ det(P, EP, E*P) modulo F̄·I genau eindimensional ist. Ebenso die Angaben gcd = 1, dim I₂* = 3 und dim I₃* = 7 für die drei Normalformen. Für die Lücke wird nur gcd(Q₀,Q₁,Q₂) = 1 gebraucht.
- Die Schritte 1 und 2 von Satz 5 und die Schranken bei p₁* und p₂*. Sie stammen aus der Vorgängerdatei, die ich schon gelesen hatte.
- **Teil 2 (§§3–5, Sätze 8–10) und §6 habe ich nicht gelesen**, außer dem Überblick und der Restfrage §6.1.

## Skript

`python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2-pruefung.py`: Exitcode 0, Laufzeit 1,2 s. Die SHA-256 `e018a8dcaf7c73ee260b8d5e9184e42175eab8b05fb8d87d333f78700ad76589` stimmt mit dem PR überein. Das Skript nutzt nur die Standardbibliothek (random, time, collections) und greift weder auf Dateien noch auf das Netz zu. Laut Text dienen die Läufe nur der Orientierung.

## Formales

Der PR enthält zwei neue Dateien, die Markdown-Datei mit Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Der Titel „Erkundung: Charakteristik zwei, Restzweig, Fortsetzung“ enthält keine Ziffern und kein Urteil. Im PR-Text steht „Vollständige Schließung der Lücke“. Das ist ein Urteil in eigener Sache, gehört aber zur Beschreibung, nicht zum Titel.
