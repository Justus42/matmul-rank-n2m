Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-paartest-sechserkerne.md` (Pull Request 796)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-paartest-sechserkerne.md`, mit Skript `claudecode-paartest-sechserkerne.py`. SHA-256 des Berichts beginnt mit `a86fce817c1b7aca`. Gelesen: Zusammenfassung im Chat. Das Skript hat der Chat vollständig neu ausgeführt (`python3 -B`, etwa 20 s); die Kernzahlen stimmen: alle dreißig Sechserkerne mit Schnitt (2, 2, 2) über F₄, F₁₆, F₆₄; HK5 mit Schnitt 0 über F₄ und F₁₆; Kern 24 mit Schnitt 8 über F₄ und F₁₆; je Spaltengruppe die gedrehte Kopie des Sechserkern-Schnitts.

## Ergebnis

**übernommen (Quelle)** —
1. **Sechserkern 0:** Der Schnitt der Paarsummen hat über allen Paaren von P¹(F₄), P¹(F₁₆) und P¹(F₆₄) Dimension 2, jeweils derselbe, schon über F₂ definierte Raum T₆. Am Kern 24 ist der Schnitt der Dimension 8 genau die Summe der vier gedrehten Kopien von T₆; der angebaute Block trägt nichts bei.
2. **Alle dreißig Sechserkerne:** dim W₀ = 11, Schnitt 2 über F₄, F₁₆, F₆₄ (über den drei F₂-Punkten 3). Keiner hat Schnitt 0.
3. **Kontrollen:** HK4 und HK5 haben Schnitt 0 über F₄ und F₁₆.
4. **Zusatz:** Am Kern 24 bleibt der Schnitt über allen Paaren von P¹(F₁₆) bei 8.

## Einordnung

**hergeleitet (Prosa)** —
- **Wichtige Klarstellung:** Der Ausschluss am Kern 24 kommt nicht daher, dass dort ℓ > m ist, sondern daher, dass schon die Sechserkerne (ℓ = m = 6) den Schnitttest nicht bestehen. Keiner der dreißig F₂-Sechserkerne trägt über F₄, F₁₆ oder F₆₄ einen Rahmen mit lauter Rang-eins-B_s. Der Test sieht also eine Eigenschaft dieser Kernfamilie, nicht den Überschuss ℓ − m.
- **Folge für K₀:** Der Schnitt J_Y misst nicht ℓ − m. Ein Beweis von K₀ über diesen Weg müsste zeigen, dass jeder Kern mit ℓ > m einen Schnitt hat, der mit ℓ − m wächst. Dafür gibt es bisher keinen Ansatz. HK-Kerne (Schnitt 0) und Sechserkerne (Schnitt 2) haben beide ℓ = m.
- **Offene Frage mit Wert:** Warum haben alle F₂-Sechserkerne denselben Schnitt der Dimension 2? Eine strukturelle Erklärung von T₆ könnte zeigen, welche Bauart von Kernen der Test ausschließt.

**offen** — Struktur von T₆; Kerne 24 aus den übrigen 29 Sechserkernen (vermutlich ebenfalls Schnitt 8).
