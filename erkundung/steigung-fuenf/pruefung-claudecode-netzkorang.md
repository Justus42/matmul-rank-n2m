Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-netzkorang.md` (Pull Request 807)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-netzkorang.md`, mit Skript `claudecode-netzkorang.py`. SHA-256 des Berichts beginnt mit `62ad5fda80a95982`. Gelesen: Ergebnis, §1, Einordnung und offene Punkte, dazu die Zusammenfassung im Chat. Das Skript hat der Chat in einem Abzug des PR-Stands neu ausgeführt (`python3 -I -B claudecode-netzkorang.py all`, etwa 2 s); die Rohausgabe stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. **Netzkorang ν:** HK4, HK5 und alle dreißig Sechserkerne ν = 1; det D(x) ≡ 0 bei ℓ = m in allen Fällen, bei HK auch über ℚ. Kern 24: ν = 5 (entschieden über P²(F₃₂)); die vier Kopien ohne angebautes Paar ν = 4. Sprungorte liegen auf den Ebenen ν_t = 0.
2. **Produktrelationen (Astra (1)):** HK4, HK5 ohne Relation. Jeder Sechserkern genau eine, Σ_u A_u B_u = 0 über alle sechs Blöcke; rang [D₊L | D₋L] = 2 und T^rel = T₆ über F₄. Kern 24: vier Relationen, T^rel = gemessener Schnitt der Dimension 8.
3. Schritt 3 entfällt (Bedingung ν = 0 bei HK5 nicht erfüllt).

## Einordnung

**hergeleitet (Prosa)** —
- **ν fällt als Φ weg:** ν ist bei HK nicht null. (M₀) aus Fable §6 ist damit falsch formuliert; ν trennt die Sechserkerne nicht von HK.
- **Ein Muster bleibt:** ν ist additiv, jeder gemessene unzerlegbare Baustein mit ℓ = m hat ν = 1, und das angebaute Paar (ℓ − m = 1) erhöht ν um genau 1. Ob ν − (Zahl der Bausteine) ≥ ℓ − m gilt, ist eine Vermutung aus einem einzigen Datenpunkt. Die „Zahl der Bausteine“ ist zudem nicht kanonisch definiert. Kein Auftrag daraus ohne zweiten Datenpunkt.
- **Astras Erklärung von T₆ ist bestätigt:** Der Schnitt kommt aus der Produktrelation Σ A_u B_u = 0, nicht aus ℓ − m. Der Schnitttest (P1) misst also eine Relationseigenschaft der Bausteine; damit ist die Frage aus der Lesenotiz zu den Sechserkernen („warum alle denselben Schnitt“) beantwortet, soweit Astras Prosa trägt.
- Offen und unerklärt: warum det D(x) bei allen exakten Kernen mit ℓ = m identisch verschwindet.

**offen** — Grund für det D ≡ 0 bei ℓ = m; ob eine Größe wie ν − ν₀ trägt; Gegenlesung von Astra §1 durch ein Nicht-OpenAI-Modell.
