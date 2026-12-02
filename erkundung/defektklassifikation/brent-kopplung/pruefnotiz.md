# Prüfnotiz zur Brent-Kopplung und zu (E2)

Außerhalb der Stufen, ungeprüft, kein Status, keine Prüfung nach Abschnitt 5. Geschrieben vom Begleitchat (Claude, außerhalb des Projekts) am 02.12.2026.

## Dateien in diesem Ordner

| Datei | Herkunft | Inhalt |
|---|---|---|
| `gemini-analyse-g0.pdf` | Gemini-App | Analyse zu §5 von `../buendel.md` (g = 0): Faserkerne, Koszul-Raum, abstraktes Gegenmodell für m = 12, r = 59, n = 4, e = 1, h_* = 1 |
| `chatgpt-brent-e2.md` | ChatGPT | Brent-Kopplung (N1) bis (N3), Satz (E2), Charakteristik 2, Einordnung des Gegenmodells, Lauf über 𝔽₁₀₁ (das Skript liegt hier nicht bei) |
| `gemini-audit-e2.md` | Gemini-App | Audit dazu; Δ-Schranke, Charakteristik 2, Defekt-E0 und Defekt-E2 für g = 1 |
| `chatgpt-antwort-1.md`, `chatgpt-antwort-2.md` | ChatGPT | Antworten auf das Audit; Signaturen-Abgleich, Idee mit der Abflachung des Tensors |

## Vom Chat nachgesehen

- Den Beweis von (E2) (`chatgpt-brent-e2.md`, §§4 bis 6) von Hand nachgerechnet: (N3) mit Minuszeichen aus (D2), (N1), Symmetrieschritt, 2Θ(j) = 0 ⇒ j = 0 ⇒ `e0_triple`. Keine Stelle gefunden, an der ein Schritt nicht folgt.
- Gegen Lean-Signaturen auf `main` (37a7d87) gehalten: `e0_triple` (`R328E0.lean`, Z. 254, private) braucht nur `Scaled` und |Y| = 2·dim K′; `f0N` ist D_N; `R328.d2` liefert `Fl ∈ Dsp` und `Gmap (Fl) = cLam·(piN h + b₀h)`; `brent_groups_gen` liefert (B1) bis (B3); `decomp_gen` liefert Θ = c₁j₁ + c₂j₂ und die Injektivität von Θ auf J³₀. Keiner verlangt (SN2) oder (FB).
- Einordnung: Von den vier Kerntupeln mit g = d = 0 schließt (E2) nur (0,0,1,1,4,0) bei m = 12 aus, und nur in Charakteristik ≠ 2. Offen bleiben n = 3 bei m = 12 sowie n = 3 und n = 4 bei m = 13.

## Beobachtung des Chats (Prosa, nicht geprüft)

(E2) braucht vermutlich weder d = 0 noch (FE). Für j ∈ J³₀ liegt (Σᵢ aᵢπ(jᵢ) − Θ(j), Σᵢ bᵢπ(jᵢ)) nach (B2), (B3) direkt in D, weil auf Y cᵢ = 0 und Θ(j) = 0. Bei D = 0 (äquivalent |Y| = 2·dim K′) folgt (N1) daraus ohne den Umweg über W_Y. Das Bild der quadratischen Auswertung liegt in J·P₁. Vermutete Fassung: `Scaled`, |Y| = 2·dim K′, 2 ≠ 0 ⇒ 6·dim D_N ≤ dim(J·P₁).

Zur Abflachung (`chatgpt-antwort-2.md`): rk(I − RL) = p folgt allein aus LR = I und N = Σ rk Aₜ = 6m + p; das ist eine Umformung von (D1). Inhalt hätte nur die Blockstruktur der Orthogonalitätsbedingungen.

## Nicht nachgesehen

Defekt-E0 und Defekt-E2 für g = 1 samt Fallunterscheidung mit `pencil` (`gemini-audit-e2.md`, Schritt 4.3 und 4.4), die Δ-Schranke, alles zu Charakteristik 2, Geminis Gegenmodell im Einzelnen, die Herleitung der Abflachung. Kein Skript ausgeführt, die Aufzählung nicht erneut gerechnet.
