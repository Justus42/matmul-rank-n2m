Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Moonshot M2, gemeinsame A-/B-Defektstarrheit (erster Schritt)

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Keine Repo-Änderung, kein Lean. Kleine Rechnungen sind erlaubt, mit Code und unveränderter Ausgabe.

## Lesebasis

- `erkundung/steigung-fuenf/forschungsstrategie-steigung-5.md`: §2 (Hürde), §3.2 (Split-Bilanz r + ℓ = 6m + Δ_A), §4 (Zielkappe) und §5, M2.
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`: Rahmen, Split-Abflachung, und §5 „Was gescheitert ist“.
- `erkundung/steigung-fuenf/chatgpt-rang-zwei-spalten.md` mit `pruefung-chatgpt-rang-zwei-spalten.md`: die Kosten der Rang-zwei-B-Spalten.
- `erkundung/steigung-fuenf/claudecode-kern-24-f4.md` mit Lesenotiz: Kern 24 über F₄, Δ_B ≥ 6 ohne Widerspruch.
- `erkundung/steigung-fuenf/pruefung-strategie-und-hasse-paarraum.md`: Der lokale Zeilenweg ist erschöpft.

## Lage

**übernommen (Quelle)** — A-seitige Analysen verschieben Defekt auf die B-Seite, statt ihn auszuschließen. Mit n_ij = Zahl der Summanden mit rk A_t = i und rk B_t = j gilt ℓ_A = n₂₁ + n₂₂, ℓ_B = n₁₂ + n₂₂ und ℓ_A − Δ_A = ℓ_B − Δ_B = 6m − r. Beide Seiten haben also dieselbe Überschussgröße 6m − r.

## Ein Ziel

**Stelle eine gemeinsame Normalform beider Split-Abflachungen auf und suche einen einzigen Kreuzraum, der A- und B-Fehler zugleich erfasst und dessen Dimension nicht doppelt belastet werden kann.**

Teilfrage 1: Normalform. Welche Rahmenwahl (bewegter Rahmen, Scherung) macht beide Abflachungen gleichzeitig zugänglich? Welche Größen aus der A-Buchhaltung (g, d, d_Ω, q, u, u_S, D_S …) haben ein B-Gegenstück, und wo unterscheiden sich die Dimensionen (A ist 3×2, B ist 2×m)? Halte dich kurz, höchstens eine Seite.

Teilfrage 2: Kreuzraum. Benenne einen konkreten Raum, gebildet aus den Termen vom Typ n₂₂ oder aus den Fehlerräumen beider Seiten, und eine Ungleichung, in der Δ_A und Δ_B nicht unabhängig voneinander klein und groß sein können. Ideal ist eine Zeile der Form Δ_A + Δ_B ≥ c·(5m − r) oder ein Gegenstück zur Kappe ℓ_A ≤ m + c·Δ_A mit einem B-Term. Prüfe die Zeile an HK3 bis HK8 aus `verfahren/` auf Verträglichkeit.

## Form

- Deutsch, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“, „gerechnet (Programm)“ oder „offen“. Keine Statuswörter.
- Am Ende eine Zeile: Welche Steigung ergäbe die Kreuzzeile mit der bestehenden Buchhaltung, gerechnet oder abgeschätzt?

**Abbruchregel:** Entsteht nur eine untere Schranke für Δ_B ohne Rückwirkung auf A oder r, ist das eine Wiederholung des Kern-24-Problems. Dann sag das klar und hör auf. Höchstens zwei Teilfragen.
