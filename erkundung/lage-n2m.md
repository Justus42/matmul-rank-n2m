Außerhalb der Stufen, ungeprüft, kein Status.

**Veraltet (Stand 06.12.2026).** Den aktuellen Stand je Strang enthält `erkundung/LANDKARTE.md`.

# Lagebild ⟨3,2,m⟩ außerhalb der Stufen (Stand 06.12.2026, 12 Uhr)

Diese Datei wird bei Bedarf überschrieben, nicht fortgeschrieben. Sie gibt den Stand der Erkundung wieder und setzt keinen Status. Geprüft nach Abschnitt 5 ist nur, was in `STATUS.md` so steht, zuletzt B-038: R(⟨3,2,8⟩) = 40 über jedem Körper. Ziel ist R(⟨3,2,m⟩) = 5m, also Yang + 1 (24m + 7 ≤ 5R), für m = 9, 10, 11 genau 5m.

## Stand nach m

| m | Charakteristik ≠ 2 | Charakteristik 2 | Fundstelle |
|---|---|---|---|
| 9 | Yang + 1 in Lean (Pakete bis 11) | Fall B in Lean ausgeschlossen; **Fall A = A₉ offen** | `steigung-150-31/lean/`, `fable-char2/`, `char2-allgemein/` |
| 10 | **offen:** A₁₀ (reduziert auf u_Ω ∈ {8, 9}, `chatgpt-a10-ungerade.md`, von Fable gegengelesen; regulärer Dreipunkt-Pilot leer, `chatgpt-a10-pilot.md`, von Fable gegengelesen; volle Überdeckung grob 10⁵ bis 10⁶ Zahlentypen) | **offen:** A₁₀, B₁₀; C₁₀ in Prosa ausgeschlossen | `char2-allgemein/chatgpt-restprofile-9-11.md` |
| 11 | **offen:** A₁₁, E₁₁ | **offen:** A₁₁, E₁₁, B₁₁, C₁₁; D₁₁, F₁₁ in Prosa ausgeschlossen | ebenda |
| 12–15 | Yang + 1 in Lean | Yang + 1 in Lean | Pakete 12, 15 |
| 16 | Yang + 1 in Lean über jedem Körper (Pakete 16, PR #531, #564, #575, #588), ohne `sorry` | ebenso | `paket-16/`, Aussagen von Antigravity abgeglichen (PR #594) |
| ≥ 17 | Yang + 1 in Lean | Yang + 1 in Lean | Pakete 12, 14 |

Steigungen: 198/41 und 150/31 in Lean über jedem Körper; 606/125 nur bei 2 ≠ 0; 150m + 9 ≤ 31R für m ≥ 10 in Prosa. Neu: 402/83 ≈ 4,8434 über jedem Körper, in Lean ohne `sorry` (Paket 17, PR #559), Prosa von Claude Code mit Gegenlesung durch ChatGPT; ohne R43 in Charakteristik 2 auch 1806/373 in Prosa. Neu in Prosa: 1647/340 ≈ 4,8441 über jedem Körper aus einem linearen Schnitt im Paarraum 𝒟_S (`quadratisch/chatgpt-ecke-deltaA-vier.md`, von Antigravity gegengelesen: trägt; in Lean über jedem Körper, PR #593, von ChatGPT abgeglichen; Umgewichtung gibt 591/122 in Prosa; Grenzanalyse: mit allen bekannten Zeilen nicht mehr, `quadratisch/chatgpt-grenzanalyse-steigung.md`). Rangschranke (9) für 39/8 bei 2 ≠ 0 weiter offen; bedingt auf Strata 73/15 (d_Ω = 1) und 243/50 (d_Ω = o(m)) nach Antigravity (PR #555, nicht gegengelesen).

## Offene Fälle im Einzelnen

- **A-Familie** (3,0,0,0,m−8,3,0), m = 9, 10, 11:
  - Exaktes Blocksystem ohne Ausgabevektoren (`chatgpt-a-familie-9-11.md` §3).
  - Rangtest u_Ω ≤ m − 1 (Astra).
  - Für A₉ in Charakteristik 2: vollständige Inzidenz ausgeschlossen, notwendig u_Ω ≤ 7 (Astra; von Antigravity gegengelesen, ein Satz zur reduziblen Kubik fehlt noch).
  - Brücke (38) zu A₉ nur bei δ_H = 0; aus der Y-Struktur allein folgt das nicht.
  - Kern des Problems: die nichtinzidente Kopplung.
  - A₉, u_Ω = 7, nach ρ = dim⟨k,Tk,Nk⟩ (`chatgpt-a9-uomega7-defektgerade.md`, von Claude Code gegengelesen, PR #544): in Prosa ausgeschlossen sind ρ = 1 mit einer defekten Geraden oder nur Ausnahmegeraden, ρ = 2 ohne reguläre defekte Gerade oder mit kollinearem K, ρ = 3 mit kollinearem K. Offen: ρ = 1 mit t ≥ 2 und regulärer defekter Gerade, ρ = 2 und ρ = 3 mit nicht kollinearem K.
  - Folgearbeiten ohne neuen Abschluss (`chatgpt-a9-rho1-rho2.md`, `openrouter/astra-a9-rho3.md`, PR #548; nicht gegengelesen): ρ = 1 höchstens sieben reguläre defekte Geraden, t ≤ 9; ρ = 2 d_K ≥ 6; ρ = 3 Quartiktest R_Φ ≤ 6, |K| ≥ 6, über GF(8) alle Neunpunkt-Systeme ausgeschlossen. Alle drei offenen Zweige laufen auf ein gekoppeltes Interpolationsproblem hinaus.
  - Fable (`claude/fable-a9-interpolation.md`), von ChatGPT gegengelesen und verschärft (`claude/chatgpt-gegenlesung-fable-a9.md`): für alle ρ zugleich Rang der zehn Ω-Rahmen ≤ 5, globaler Tensor Υ, Σ_β δ_β = 11 und m_β ≥ 3δ_β, also höchstens zwölf verschiedene Eigenwerte. Kein Zweig geschlossen.
- **E₁₁**: Δ_A ≤ 1 in Prosa ausgeschlossen (`chatgpt-e11-deltaA-eins-gram.md`), von Antigravity gegengelesen (PR #539, Lesenotiz `pruefung-gegenlesung-e11-astra.md`); offen ist Δ_A ≥ 2.
- **E₁₁, Δ_A = 2** (Charakteristik 2): 6 von 66 Hilfstupeln in Prosa ausgeschlossen, 60 offen (`chatgpt-b10-b11-deltaA-zwei-gram.md` §7).
- **B₁₀, B₁₁** (nur Charakteristik 2): Δ_A = 2 in Prosa ausgeschlossen (`chatgpt-b10-b11-deltaA-zwei-gram.md`, von Claude Code gegengelesen, PR #544), offen ist Δ_A ≥ 3; bei Δ_A = 3 scheitert die Sättigung an u = 1.
- **C₁₁** (nur Charakteristik 2, Δ_A ≥ 3): nicht weiter bearbeitet.

## Werkzeuge, die sich bewährt haben

- Lineares Kernlemma, Diagonalkern (dim ≤ 1 in Charakteristik 2), Annullatorverbot, Faserverbot.
- Split-Flattening-Überschuss Δ_A = g + u + d_Ω + q mit Gram-Form: Paarraum der Dimension 2u + ℓ₀ = Δ_A, trägt bei kleinem Überschuss (E₁₁ bei 1, B₁₀ und B₁₁ bei 2).
- Für A₉ nicht weiterführend: Sättigung allein (erfüllt auch Hopcroft–Kerr), Substitution m = 9 → 8 (redundant zur Normalform), Schnittzahlweg, lokale Suche.

## Lesenotizen

Jede Ablage hat eine Lesenotiz `pruefung-*.md` im selben Ordner. Sie hält fest, was der Begleitchat nachgerechnet hat und was nicht.
