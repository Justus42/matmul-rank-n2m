Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Zertifikat für ⟨3,2,25⟩ mit 123 Produkten aus dem Kern F27

**Repo:** github.com/Justus42/matmul-rank-n2m, nur lesend. Den Commit nennt die Nachricht von Justus. Alle Pfade liegen unter `erkundung/steigung-fuenf/pappus/`.

## Lage

Fable hat einen Kern mit e = 4 und ℓ = 27 vorgeschlagen (`claude/fable-e4.md`, §5, „F27“). Der Begleitchat hat ihn mit eigenem Code gebaut (`begleitchat-f27-bau.py`) und nachgerechnet:

- über GF(11), mit Koordinatenbasen und mit drei Zufallsbasen: rank N = 29, m = 25, dim W = 48, dim U = 75, also x = 0;
- D = 33, σ_f = 0 und B1 an allen zwölf Punkten;
- Mindestabstand 8 bzw. 14, kein Rang-3-Schnitt mit x > 0, Stabilisator eindimensional.

Nach dem Bilanzrahmen ergäbe das ein Verfahren für ⟨3,2,25⟩ mit r = 6m − ℓ = 123 Produkten. Das wäre eins unter der bisherigen Schranke 124 (5m − ⌊m/13⌋) und eine Steigung 123/25 < 64/13. Bisher ist es nur ein Kern. Ein Verfahren liegt erst vor, wenn alle Brent-Identitäten gelten.

## Ziel (nur dieses)

Baue aus dem Kern `begleitchat-f27-kern-gf11.json` ein explizites Verfahren für ⟨3,2,25⟩ mit 123 Produkten über GF(11). Gehe dabei so vor wie beim 64er und bei G2 (`chatgpt-g2-klein.md`, `chatgpt-pappus-g2.md`). Prüfe alle Brent-Identitäten exakt.

1. Rechne zuerst x des Kerns mit deinem eigenen Code nach (rank N, dim W, dim U). Ergibt sich x ≠ 0, brich hier ab und nenne den ersten abweichenden Wert.
2. Konstruiere die Zerlegung und prüfe sie. Liefere sie als JSON im Format von `3x2x13-r64-gf11-g2-small.json`, Dateiname `3x2x25-r123-gf11-f27.json`. Gib die Typen der Terme an (wie 50 × (1,1), 14 × (2,2) beim 64er) und Δ_A, Δ_B.

**Abbruchregel:** Schließt der Schritt vom Kern zum Verfahren nicht, liefere den Zwischenstand. Nenne genau die Gleichung oder Bedingung, die scheitert, und welche Annahme des Bilanzrahmens dort verletzt ist. Suche keine anderen Kerne, mache keinen Lift über ℚ oder andere Körper und kein Lean.

## Lieferung

Ein Bericht `chatgpt-f27-zertifikat.md`; erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; Absätze markiert als „gerechnet (Programm)“, „hergeleitet (Prosa)“ oder „offen“, nie „bewiesen“. Dazu das JSON und die Prüfskripte als ZIP. Kein Push, kein PR.

## Dateien

1. `claude/fable-e4.md` (Fables Bauplan, besonders §1 und §5)
2. `begleitchat-f27-kern-gf11.json` (Kern, Koordinatenbasen)
3. `begleitchat-f27-kern-gf11-zufall.json` (derselbe Kern mit Zufallsbasen)
4. `begleitchat-f27-bau.py`
5. `chatgpt-g2-klein.md` und `chatgpt-pappus-g2.md` (Weg vom Kern zum Verfahren beim 64er und bei G2)
6. `3x2x13-r64-gf11-g2-small.json` (Format)
