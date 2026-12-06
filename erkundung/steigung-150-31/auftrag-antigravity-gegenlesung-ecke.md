Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung des linearen Schnitts (N1) und der Steigung 1647/340

Modell: **Gemini 4 Neon, Reasoning hoch.** Gegenlesung einer ChatGPT-Prosa durch eine andere Modellfamilie. Ergebnisdatei `erkundung/steigung-150-31/quadratisch/antigravity-gegenlesung-ecke.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`, vor allem §4 und §5. ChatGPT leitet dort einen neuen linearen Schnitt her:
- (N0): 2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν
- (N1): 2s + B + 3R ≤ 3g + 4u_S + 3d_Ω + 3q + 3ν

Mit der bestehenden Kette folgt daraus 1647m ≤ 340R_K(⟨3,2,m⟩) über jedem Körper.

## Kontrollpunkte

1. **K2 (§4):** Identität (4), insbesondere die Vorzeichen; Folgerung (5).
2. **Paarraum 𝒟_S (§5.1):**
   - (7): dim 𝓜 = D_S − a″_S, a″_S ≥ R, U + b₀U_S ⊆ 𝓜, c_iℬ ⊆ 𝓜.
   - (8): D_S ≤ g + u_S + d_Ω + q.
   - Prüfe besonders, dass die ersten Fehler, gerichtet und global, im bewegten Rahmen in S liegen. Das ist der Eingang aus `chatgpt-gegenlesung-r43.md` §0. Ohne ihn bleibt nach ChatGPT nur 155/32.
3. **Gemischte Koszul-Identität (§5.2):**
   - (10) und (11);
   - die Hebekosten (13): codim V₂ ≤ ζ + ν. Dafür werden zwei unabhängige gute Richtungen mit derselben Y-Rangschranke ν gebraucht. Ist das gerechtfertigt?
   - (14) mit Vorzeichen;
   - die Inklusion (15) und die Dimension (16).
4. **Lift und Rangkosten (§5.3):**
   - (17) aus der Liftidentität;
   - (18), dabei dim(c₁²W + c₁c₂W) = 2s;
   - (19) und daraus (N0), (N1).
5. **Viererschicht und Zertifikat (§5.4, §5.5):** (21), (22) und das ganzzahlige Zertifikat (23). Lass das Skript aus Anhang A laufen. Rohausgabe beilegen; Abweichungen nur bei den dualen Multiplikatoren sind zu erwarten, weil das Dual nicht eindeutig ist.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §1, §4, §5
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §0 bis §2
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0 und §3
- Bei Bedarf `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md` §3.2 und Anhang A.2

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur oder trägt nicht. Bei „trägt nicht“: die genaue Stelle und, wenn möglich, ein Gegenbeispiel oder eine reparierte Fassung mit der dann erreichten Steigung.
- Eigene Skripte mit Rohausgabe im Anhang.
