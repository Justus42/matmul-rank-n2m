# Prüfnotiz zur quadratischen Relationsanalyse (339/70, 606/125)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5. Begleitchat (Claude, außerhalb des Projekts), 02.12.2026. Alle Steigungen nur bei 2 ≠ 0, im generischen bewegten Rahmen.

## Dateien

| Datei | Herkunft | Inhalt |
|---|---|---|
| `chatgpt-1-339-70.md` | ChatGPT | Q8–Q16: Zielraum dim HP₂ ≤ n + 5v, Q13, Steigung 339/70; Zerlegung Q14 von 𝒦₂(H); Test 5s ≤ 6g + 7d für Astras (A) |
| `chatgpt-2-606-125.md` | ChatGPT | Q17–Q26: Injektivität über den Fehler auf Y, Q21, Steigung 606/125; Verfeinerungen; bedingt 313/64 aus Astras (A) |
| `chatgpt-3-ausrichtung.md` | ChatGPT | Q27 mit Ausrichtungsdefekt ζ und Verlust θ (bedingt), fester Minorenraum R8/R9 |
| `gemini-1-plan.md` bis `gemini-5-kronecker.md` | Gemini-App | Charakteristik 2: Hasse-Ableitung (C4)–(C6), μ_λ nicht ohne τ beschränkbar, ω_λ als Zahl nichtkonstanter Kronecker-Blöcke; in `gemini-4` Teil I ein Audit von Q3–Q6, HP₂ und 339/70 |
| `gemini-6-ideen.md` | Gemini-App | Acht ungeprüfte Methodentransfers |

## Vom Chat nachgerechnet (Lesen, kein Lauf)

- dim HP₁ ≤ n + 2v und dim HP₂ ≤ n + 5v (charakteristikfrei).
- Q2 (Σ aᵢ𝒜ᵢ(M) − u(j) = 2Θ(j) auf Ω über die Symmetrie), Q17 (Injektivität von M ↦ (𝒜(M), u(j)|_Y), über K′ ∩ Z = 0 und zeilenweise Θ-Injektivität), Q18 (auf H_e ist 𝒜ᵢ(M) = u₁(M_{i1}) + u₂(M_{i2}) auf Ω), Q19 (dim(E_λ ∩ U) = ε_λ − ν_λ exakt), Q20 (Koszul-Fehler −u₁, −u₂, a₂u₁ − a₁u₂ ausmultipliziert; Rang auf Y je ≤ ν_λ über den generischen Rang; Rest ≤ h_*).
- Arithmetik: 5s ≤ 12g + 24d + h_* − 2ν_λ, Q21, 606m ≤ 125r; ebenso 339m ≤ 70r; bedingt aus (A) mit Q26 x ≥ 29m/64, also 313/64.
- Kein Fehler gefunden. Gemini hat Q3–Q6, HP₂ und 339/70 unabhängig nachgerechnet (`gemini-4`, Teil I).

## Nicht nachgesehen

Q14 und damit Q22, Q23, Q25, Q26 im Einzelnen; alles in `chatgpt-3-ausrichtung.md` (Q27 ist bedingt, mit +24θ_λ auf der rechten Seite; v = 0 ⇒ n = 0; R6, R8, R9); Geminis Teile zu Charakteristik 2 im Einzelnen; Neuheit.

## Stand

Unbedingter Kandidat: 606m ≤ 125r bei 2 ≠ 0. Er braucht L6 und L7 nicht, sondern L3a, L3b, L4 mit PAIR, L5, dim E_e ≤ 2r_e, Q17, Q18, Q20 und dim HP₂ ≤ n + 5v. Charakteristik 2: lokale Mittel ausgeschöpft (`gemini-5`), Messprotokoll über 𝔽_{2^16} vorgeschlagen.
