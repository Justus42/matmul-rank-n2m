Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `forschungsstrategie-steigung-5.md` und `chatgpt-moonshot-hasse-paarraum.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: beide Dateien ganz.

## Strategiesynthese

**übernommen (Quelle)** — Die Steigung 4,9 heißt x/m ≥ 1/2, also ungefähr das Doppelte des Überschusses von 354/73. Weitere einzelne LP-Schnitte reichen dafür nicht. Hinreichendes Fernziel ist eine Kappe ℓ ≤ m + c·Δ_A mit 1 ≤ c < 21/20. Fünf Moonshots, nach Priorität:

- **M1:** Sättigungsstabilität
- **M2:** gemeinsame A-/B-Defektstarrheit
- **M3:** defektstabile Operatorstarrheit (Störung des Büschels für Δ_A > 0)
- **M4:** Syzygien für δ_T
- **M5:** amortisierter Blockabbau

Nicht weiter verfolgen: Umgewichtung, χ, lokale Hesse-Ausschlüsse ohne T und N, SAT am Kern 24 und Grenzrangmethoden als Hauptweg.

**hergeleitet (Prosa)** — Nachgerechnet:

- §4: Aus Δ_A ≤ 4x und der Kappe folgt 5m − r ≤ 4(c − 1)(5r − 24m), also r/m ≥ 5 − 4(c − 1)/(1 + 20(c − 1)). Für c = 7/6 ergibt das 63/13, für c = 21/20 genau 4,9. Das stimmt.
- Der Satz Δ_A ≤ 4x stützt sich auf u ≤ g + d_Ω + q, q ≤ g + d und d_Ω ≤ d. Diese Zeilen habe ich nicht neu geprüft.
- Die Hüllkurventabelle in §3.2 habe ich nicht nachgerechnet.

**offen** — Zwei Stellen sind veraltet:

- Am Lesestand der Synthese galt 354/73 als nicht formalisiert. Inzwischen steht der Satz als Erkundung in Lean (`paket-354-73`, PR #955).
- In §3.4 steht die Kompressionszeile „5k − 1“ als Muster aus HK-Messungen. Eine allgemeine Aussage ist das nicht.

## Moonshot 1: Hasse-Paarraum (ChatGPT)

**übernommen (Quelle)** — Neu ist der Hasse-Graph (HG): w + S = G(f) für alle globalen und gerichteten Brent-Paare, mit einem F-linearen Quotientenoperator G aus der zweiten Hasse-Ableitung der unskalierten Syzygie, charakteristikfrei. Daraus folgen der kleinere Paarraum D̃ ≤ D_S − (u − u_S), die Zeilen H1 und H2 und die Ableitungshülle (6).

H1 verletzt den N0+-Primalpunkt. Das LP bleibt mit H1 und H2 aber exakt bei 354/73: Das Optimum weicht auf ein anderes Profil aus. Auch eine hypothetische Zeile H3? gäbe nur 878/181. Ehrliches Urteil der Antwort selbst: Eine weitere lokale Optimierung der Paarraumzeile ist nicht prioritär.

**hergeleitet (Prosa)** — Nachgerechnet: H1 hat am neuen Primalpunkt (m = 73) Gleichheit, 90 = 84 − 48 + 54. Die Herleitung von (HG) habe ich nur auf Plausibilität gelesen. Die F-Linearität von G über λ′Df ∈ S_raw ist schlüssig.

Der Befund bestätigt die Synthese: Der Weg über einzelne lokale Zeilen ist am Ende. Ein Steigungsgewinn braucht eine globale Kopplung.

**offen** — Gegenlesung von (HG), (5) und (6). Die Frage aus §6 der Antwort: Erzwingt die Ableitungshülle zusammen mit T7 und der Liftidentität eine skalierende Starrheit?
