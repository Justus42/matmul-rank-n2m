Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-forschungsanalyse-m9-11.md`

Forschungsanalyse von ChatGPT zu m = 9, 10, 11, von Justus im Chat beauftragt und als Datei übergeben. Abgelegt unverändert (SHA-256 beginnt mit `3ee7e229a3901652`), Lesestand der Analyse `b8df149`. Gelesen ganz, nachgerechnet nur die Arithmetik in §3.1 und der Schluss in §4.1 im Kopf, kein Programm.

## Ergebnis

**übernommen (Quelle)** —
1. **Strategieregel:** gemeinsame Relations- und Defekträume klassifizieren statt Zahlentypen aufzählen; Vorbild ist der Z7-Ausschluss bei A₁₀.
2. **Spektralbudget für die ganze A-Familie (§3):** u_Ω = m − 1 − dim D, Σδ_β = 2m − u_Ω, m_β ≥ 3δ_β, Schlupf 3u_Ω − 2m − 2. Für A₁₁ mit u_Ω = 8 ist der Schlupf null. Die Übertragung auf Charakteristik 2 und die von C29 §2.4 sind reine Prosa.
3. **Zwei Filter (§4):** Eigenwertbudget Σ_β max(0, 2δ_β + ε_β − u_Ω) ≤ 2 dim D und ein Produktrangfilter für gesättigte Klassen.
4. **Vorschläge:** A-TRANSFER, A9-Q, A9-S, A11-SAT, BC-G, A10-Z, mit Modellen und einer Aufwandsverteilung.

## Nachgeprüft

**hergeleitet (Prosa)** —
- §3.1: Mit 4m − 2 Y-Stellen folgt der Schlupf 4m − 2 − 3(2m − u_Ω) = 3u_Ω − 2m − 2. Die Tabellenzeilen stimmen. Für A₉ gibt das die bekannten Werte Σδ = 11 und Schlupf 1.
- §4.1: Für x ∈ D ∩ E_β ist (x, βx) Eigenvektor der Begleitmatrix zum Eigenwert β und liegt in D ⊕ D. Eigenvektoren zu verschiedenen Eigenwerten sind unabhängig, also Σe_β ≤ 2 dim D. Das trägt nach dieser Kurzprüfung. Die Ungleichung m_β − δ_β ≤ u_Ω + e_β habe ich nicht nachgeprüft.

## Einordnung

**hergeleitet (Prosa)** —
- **A9-Q ist überholt.** Den Ort dim C₄ ≤ 6 hat Claude Code schon untersucht (`char2-allgemein/claude/claudecode-c4-blocksysteme.md`, PR #712, auf dem Lesestand der Analyse vorhanden): Gegenbeispiel über GF(4) mit reinen Blockbedingungen, mit vollen Geradendaten gleich dem Ziel. Die Analyse zitiert nur die Zufallssysteme aus der Opus-Gegenlesung. Kein Auftrag dazu.
- **A9-S ist der stärkste Punkt.** Auch ein Ausschluss des Profils 10 × (1,3) + 1 × (1,4) schließt A₉ nicht, solange die anderen Verteilungen der Korangsumme offen sind. Beauftragt als `char2-allgemein/claude/auftrag-chatgpt-a9-profile.md`. Für A₉ hängt der Auftrag nicht an der Übertragung in §3, weil u_Ω = 7 und dim D = 1 schon in den A₉-Texten stehen.
- **A-TRANSFER** ist sinnvoll, bevor A₁₁ mit u_Ω = 8 angegangen wird. Gegenlesung durch ein Nicht-ChatGPT-Modell, nach A9-S.
- **A11-SAT, BC-G, A10-Z** zurückgestellt: Sie bauen auf Ungeprüftem auf oder liegen weiter vom Ziel R(⟨3,2,9⟩) = 45. Die Aufwandsverteilung passt nicht zur Kapazität dieser Woche.

**offen** — §3 und §4 sind ungeprüft. Keine Gegenlesung beauftragt.
