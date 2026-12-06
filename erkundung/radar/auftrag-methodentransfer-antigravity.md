Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Methodentransfer aus neueren Arbeiten auf unsere Restfälle

Modell: **Gemini 4 Neon**, Reasoning: **hoch**. Nur lesen und berichten; keine Kommentare, Issues oder Pull Requests in fremden Repos.

## Unsere offenen Restfälle (Stand `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, Abschlusstabelle)

- **A-Familie** (3,0,0,0,m−8,3,0), m = 9, 10, 11: d = s = 0, n = 3, U = 0, C = K′ ⊕ F^Ω, Diagonalkern höchstens eindimensional in Charakteristik 2; m = 9 nur in Charakteristik 2 offen (Fables Fall A, `erkundung/fable-char2/fable-char2-fallA-antwort.md`).
- **E₁₁** (4,0,1,0,0,4,0), jede Charakteristik.
- **B₁₀, B₁₁, C₁₁** in Charakteristik 2.

Lies dazu die Abschlusstabelle und §2, §5, §6 von `chatgpt-restprofile-9-11.md`, und `chatgpt-c16.md` §1 (Sättigung) als Beispiel unseres eigenen Gleichheitsarguments.

## Quellen (nur diese; Quelltext bevorzugt: LaTeX, Lean)

1. Yang, Zhao et al., „A Structural Proof of the Lower Bound 21 for 3×3 Matrix Multiplication over F₂“, arXiv:2609.18722 (laut Autoren in Lean formalisiert): Kette Rangprofil → Gleichheit in der Subadditivität → direkte Summe → annullierende Idempotente → Widerspruch.
2. Wu–Peng, arXiv:2612.00461: Doppelzählung disjunkter Träger, Gleichheit in zwei Substitutionen gemeinsam ausgewertet.
3. Tomar, Lean-zertifizierte Untergrenzen für ⟨3,3,3⟩ und ⟨3,3,4⟩ über 𝔽₂ (Repo laut den Arbeiten öffentlich): Struktur der Zertifikate und Punkt-Quotienten.
4. OpenAI, „The matrix multiplication exponent is nine fourths“ (Quelltext unter `github.com/openai/math`, Ordner `preprints/`): nur prüfen, ob ein Teilschritt den exakten Rang kleiner Formate betrifft; sonst kurz verwerfen.

## Fragen

1. Je Quelle: Welche **Teilschritte** (nicht der Hauptsatz) sind über beliebigen Körpern gültig und ohne Annahme an das Format? Welche hängen an 𝔽₂, an Asymptotik oder an Border Rank (dann kurz verwerfen, mit Grund)?
2. Je brauchbarem Teilschritt: **Auf welchen unserer Restfälle** passt er, **an welcher Stelle** unserer Argumentation (Gleichung oder Abschnitt in `chatgpt-restprofile-9-11.md`), und was wäre der **erste prüfbare Schritt** (eine Aussage, die man nachrechnen oder in Lean formulieren kann)?
3. Besonders: Erzwingt die Sättigung in der A-Familie (C = K′ ⊕ F^Ω, Diagonalkern, L ∈ {17, 18}) eine direkte Summe mit Projektoren, deren Zusatzidentitäten mit den Brent-Gleichungen unvereinbar sein könnten (Analogie zu Quelle 1)? Nur skizzieren, nicht beweisen.

## Form und Lieferung

- Bericht `erkundung/radar/methodentransfer-antigravity.md`, Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; jeder Absatz mit der Marke „übernommen (Quelle)“ (mit Link, Abschnitt oder Datei und Zeile), „hergeleitet (Prosa)“ oder „offen“; nie „bewiesen“ oder „gelöst“.
- Am Ende eine Tabelle: Quelle | Teilschritt | passt auf | Stelle bei uns | erster prüfbarer Schritt | Einschätzung (hoch/mittel/gering).
- Ein Zweig, ein Pull Request an `main`. Falls kein Push möglich: Bericht als Datei an Justus.
