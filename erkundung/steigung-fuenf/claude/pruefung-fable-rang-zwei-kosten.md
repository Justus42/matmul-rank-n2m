Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-rang-zwei-kosten.md`

Antwort von Fable (`claude-fable-5-2`, Denkstufe high) über die Bridge, Batch `claude:msgbatch_018es78iuHcdGZQoCLq3SckD`, Auftrag `auftrag-fable-rang-zwei-kosten.md`, Stand `cf1d1cd`. Abgelegt von der Bridge mit Kopf, SHA-256 beginnt mit `a38ae8201e190eb7`. Eingabe 120.496, Ausgabe 106.388 Tokens (davon Denken 96.729), vollständig (`end_turn`), geschätzt ~2,61 US-$. Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Umformung:** r ≥ 5m ⇔ ℓ ≤ m + Δ_A ⇔ ρ₁ + Δ_A ≥ 4m mit ρ₁ = r − ℓ, der Zahl der Rang-eins-Terme. Über 63/13 hinaus führt eine Kappe ℓ ≤ m + cΔ_A erst bei c < 7/6.
2. **Kandidat K₀ (Konik-Rahmen-Satz):** Bei Δ_A = 0 ist ein Verfahren genau ein exakter Blockkern plus ein biorthogonaler Produktrahmen (i) bis (iii) auf K² ⊗ X, X = S^⊥, dessen Zeilen an eine in y quadratische Schar W_y gebunden sind. Behauptung: Ein solcher Rahmen erzwingt dim X ≥ 2m, also ℓ ≤ m. Allgemein Kandidat K: ρ₁ + Δ_A ≥ 4m.
3. **(KR):** Für jeden y-Punkt gilt X = X_y ⊕ G_y mit W_y ⊆ X_y. Diese Bedingung hängt von der Gruppierung nach y ab und ist keine Funktion der Summenräume. Das ist die nichtlineare Struktur, die dem linearen Projektortest aus V-C1 fehlt.
4. **Hindernis (§3):** Aus vier gedrehten Kopien des F₂-Kerns m = ℓ = 6 (dim W₀ = 11) plus einem angebauten Rang-zwei-Paar entsteht ein exakter Blockkern mit m = 24, ℓ = 25, durch direkte Summen ℓ = 25m/24. Die reduzierte Aussage „Blockgleichungen ⇒ ℓ ≤ m“ ist damit in Charakteristik 2 falsch, mit linearer Lücke. Bei Δ_A ≥ 1 erlauben die linearen Tests sogar c = 2.
5. **Fehlende Bedingung:** die gleichzeitige Biorthogonalität des Rang-eins-Teils, also (ii) + (iii) beziehungsweise (KR). **Schärfster offener Test:** Trägt der Kern m = 24, ℓ = 25 einen Konik-Rahmen? Wenn ja, wäre das ein Verfahren der Länge 119 < 120 für ⟨3,2,24⟩ über F₂.
6. **Lemma 4.1:** Jeder m-Minor des Ω-Netzes [C_t x] ist durch ∏ν_t teilbar. Bei ℓ > m hat das Netz beschränkten Rang; im Fall deg b = 0 gelingt ein Abbau, sonst nicht.

## Einordnung

**hergeleitet (Prosa)** —
- **Der wichtigste Befund ist das Hindernis in Punkt 4.** Es zeigt, dass jeder Beweis für Steigung 5 die Biorthogonalität des Rang-eins-Teils benutzen muss, und es liefert einen konkreten, rechenbaren Test. Gestützt ist es auf einen übernommenen Kern aus `erkundung/abflachung-bloecke/allgemein/`; die Konstruktion (3.1), (3.2) ist nicht nachgerechnet.
- **Der Test in Punkt 5 ist eine Rechnung, keine Prosa:** Kern bauen, Exaktheit prüfen, dann den Zeilentest über die Kronecker-Form von Λ_y und (KR) bzw. den Biorthogonalitätsfilter aus V-C1. Scheitert der Kern, ist das der erste Beleg, dass (KR) eine in m lineare Lücke schließt. Trägt er einen Rahmen, wäre das ein Gegenbeispiel zur Hopcroft–Kerr-Vermutung über F₂ bei m = 24 (bekannte untere Schranke dort ⌈63·24/13⌉ = 117).
- **Kein Beweisweg:** Teilfrage 2 schließt nicht (§4).
- **Gegenlesung durch ein Nicht-Claude-Modell nötig,** vor allem für (1.3) bis (1.5) und (3.1), (3.2).

**offen** — Kandidat K₀; der Test am Kern m = 24, ℓ = 25; ein Kern mit dim W₀ < 2ℓ in Charakteristik ≠ 2.
