Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu den beiden Bestandsaufnahmen der Werkzeuge

- `bestandsaufnahme-werkzeuge-chatgpt.md`: ChatGPT, von Justus übergeben, unverändert abgelegt (SHA-256 beginnt mit `071a4f29c8a5b082`), Lesestand `91ffe0e`; fünf Kandidaten, 40 Dateien.
- `bestandsaufnahme-werkzeuge-claudecode.md` (Pull Request 835): Claude Code, SHA-256 beginnt mit `0674373c5461c1c5`; sechzehn Kandidaten, Stichwortsuche über ganz `erkundung/`, Ordner `archiv/`, `behauptungen/`, `fable-char2/`, `defektklassifikation/` und ältere `s*`-Ordner nicht durchsucht.

Gelesen: beide Tabellen und die Abschnitte zu den besten Kandidaten. Keine Rechnungen.

## Vergleich

**übernommen (Quelle)** —
- **Überschneidung:** die globale Kopplung GK1/GK5/GK8 und die Rechteckregel BL5 aus `steigung-150-31/quadratisch/` (ChatGPT Rang 1 bis 3, Claude Code Rang 14), die Rückkehrkette KJ/H2/RET (ChatGPT Rang 4 und 5, Claude Code Rang 3 mit DK1 und RET-v). Ziel jeweils B₁₀, B₁₁, C₁₁, E₁₁ bzw. A₁₀, A₁₁.
- **Nur ChatGPT:** BL4/BL5 gezielt für C₁₁ (g = 1 kein Hindernis); KJ als Kontrollfilter der A₁₀-Präsentation.
- **Nur Claude Code:**
  - Eigenwertbudget, Produktrangfilter und Filter E für A₁₀, A₁₁ (Rang 1);
  - Markierungskapazität und Kosten der Ausnahmegeraden für die Zweige mit dim D = 0 (A₁₀ mit u_Ω = 9, A₁₁ mit u_Ω = 10; Rang 2), dieselbe Art Übertragung wie die beiden Funde vom 09.12.2026;
  - **für A₉, ρ = 3, r ≤ 6:** das Restvektor-Schema der Mischrelation (MR3, MR5, MR6) an der Paarauswertung x = β aus ZA7 statt an einer gemeinsamen Defektwurzel (Rang 8) und die Deckungsschranken (Rang 9);
  - für K₀: Klassifikation kürzester Zerlegungen von T = ⟨2,2,2⟩ − tr ⊗ tr ⊗ I₂ (Rang 16).
- **ChatGPT findet für A₉, r ≤ 6, und für K₀ nichts Neues** und sagt das ausdrücklich.

## Einordnung

**hergeleitet (Prosa)** —
- Claude Code findet mehr und näher am aktiven Ziel, vor allem dank Volltextsuche über das ganze Repo; ChatGPT ist an der 40-Dateien-Grenze tiefer bei den Werkzeugen aus `steigung-150-31/quadratisch/`, die Claude Code nur am Rand führt.
- **Für m = 9** ist Claude Codes Rang 8 der einzige Kandidat. Vorfrage aus Rang 9: Gibt es bei r ≤ 6 überhaupt eine Defekt-Einheitsrelation? R ist dreidimensional und injektiv in F^{t+e} mit t + e = 10 − r ≥ 4; eine Relation mit genau einem aktiven äußeren Koeffizienten ist nicht mehr automatisch da.
- **Für m = 10, 11** sind Claude Codes Rang 1 und 2 und ChatGPTs Rang 1 bis 3 die Kandidaten. Sie liegen weiter vom aktiven Ziel R(⟨3,2,9⟩) = 45.

**offen** — Anwendung von MR an x = β bei r ≤ 6; Existenz von Einheitsrelationen bei r ≤ 6.
