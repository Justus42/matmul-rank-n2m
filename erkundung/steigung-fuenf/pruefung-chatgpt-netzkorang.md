Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-netzkorang.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-netzkorang.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `e4139f313c9c5642`), Lesestand `e92480f`. Gelesen ganz. Den Gegenkern hat der Chat nachgerechnet (`pruefung-chatgpt-netzkorang.py`, `python3 -I`, unter einer Sekunde): Blockgleichungen erfüllt und Rang D(e₁+e₂+e₃) = 3 über F₃ mit λ = 1 und über F₄ mit λ = ω; Gegenprobe λ = 1 über F₄ (also λ = −1) gibt Rang 2.

## Ergebnis

**übernommen (Quelle)** —
1. **Gegenkern:** Ein unzerlegbarer exakter Blockkern mit m = ℓ = 3 aus den drei Koordinatenebenen hat ν = 0 über jedem Körper mit einem λ ∉ {0, −1}, auch in Charakteristik 2 (λ ∈ F₄ ∖ F₂).
2. Also ist „ℓ = m ⇒ ν ≥ 1“ aus den Blockgleichungen allein falsch, ebenso ν = c + (ℓ − m) und ν ≥ 1 + (ℓ − m) für unzerlegbare Kerne. ν ≥ 1 bei ℓ > m bleibt unberührt.
3. Teilfrage 2 nach Abbruchregel nicht begonnen. Fehlend wäre eine Zusatzeigenschaft H der gemessenen Kerne, die det D ≡ 0 erzwingt.

## Einordnung

**hergeleitet (Prosa)** —
- Zusammen mit `claudecode-netzkorang-daten.md` (ν hängt von der Wahl der C_t ab; Kerne aus S3-Kopien haben ν = c trotz ℓ > m) ist der Netzkorang als Größe für K₀ erledigt.
- Ob der Gegenkern einen Konik-Rahmen trägt, ist offen; nur dann wäre er für die Steigung relevant.

**offen** — Eigenschaft H; Rahmen am Gegenkern.
