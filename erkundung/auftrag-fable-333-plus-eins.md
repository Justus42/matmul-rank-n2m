Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: R(⟨3,3,m⟩) ≥ 6m + 2 über jedem Körper, für große m?

Öffentliches Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies die genannten Dateien direkt dort. Ändere nichts im Repo.

## Warum

Für ein Lean-Paket mit Yang + 1 und Stapleton + 1 ist der Entwurf `erkundung/stufe17-protokollentwurf.md`. Es sagt für jedes Format ⟨a,b,c⟩ mit a ≤ b ≤ c und **b ≥ 4** über jedem Körper:

R ≥ (a+b)c + b − 2, und für a ≥ 3 eins mehr.

Die Formate mit mittlerer Dimension 3 fehlen. ⟨2,3,m⟩ ist unsere Hauptlinie ⟨3,2,m⟩, dafür gibt es eigene Sätze. Es bleibt **⟨3,3,m⟩**, und dort wäre das Gegenstück 6m + 2. Bekannt sind:
- **Stapletons Satz A:** 6m + 1 über jedem Körper.
- **Unser Satz F**, nur über endlichen Körpern: Steigung über 6, über 𝔽₂ ab m = 117 stärker als 6m + 1. Quelle: `erkundung/chatgpt-dimension-drei-gesamtbericht.md`, gegengelesen.

Über unendlichen Körpern fehlt alles über 6m + 1.

**Achtung:** Bei m = 3 hieße 6m + 2 schon R(⟨3,3,3⟩) ≥ 20. Das ist offen; die beste allgemeine Schranke ist 19 (Bläser 2003). Gesucht ist deshalb „ab einem m₀“, wie bei B-040, wo Yang + 1 für ⟨3,2,m⟩ erst ab m = 12 gilt. Ein m₀ im Hunderterbereich wäre kein Makel.

## Was es schon gibt

- **Erkundung „innere Dimension 3“:** `erkundung/fable-innere-dimension-drei.md` (deine eigene, #1234), dazu die Lesenotiz `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`. Dort: die Ungleichung (H), die Zeilenraumbarriere (Z), e ≥ 1 charakteristikfrei, erster offener Ort m = 3 bei Länge 19 (`erkundung/chatgpt-dimension-drei-h.md`). Der Strang ruhte nach einer Abbruchregel; Justus nimmt ihn jetzt wieder auf.
- **Stapleton + 1 für n ≥ 4:** `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`. Lehrreich ist, warum der Beweis n ≥ 4 braucht und an welcher Stelle er bei n = 3 bricht.
- **Neue Werkzeuge seit #1234:**
  - (KD) und (K-DG), linearer Kneser auf der Dualseite: `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1;
  - die Hilbertfunktion auf der Primärseite (MAC-K, VOS-W, K∞): deine Datei `erkundung/radar/fable-schur-stabilitaet.md`;
  - Astras Rechtecklemma: `erkundung/n2n/codex-astra-werkzeug-s0.md` §2;
  - Werkzeugregister `erkundung/werkzeugregister.md`, Abschnitte A und B.

## Was ich mir wünsche

Den Weg wählst du selbst. Hilfreich wäre:
- eine Diagnose, warum S1 bei n = 3 bricht, und ob eines der neuen Werkzeuge die Bruchstelle überbrückt;
- wenn möglich ein Beweisentwurf für R(⟨3,3,m⟩) ≥ 6m + 2 ab einem ausdrücklichen m₀, über jedem Körper. Ein Teilergebnis zählt auch, zum Beispiel nur für Charakteristik ≠ 2 oder nur unter einer benannten Zusatzannahme;
- sonst ein begründetes Urteil, was fehlt, und der kleinste Fall, an dem es hängt. Gibt es ein lokales Modell, das 6m + 1 erreicht und alle Bedingungen erfüllt?
- deine Einschätzung, ob ein Lean-Beweis des Ergebnisses im Rahmen des vorhandenen Pakets (`erkundung/format-npm/lean/paket-stapleton/`) realistisch wäre.

Kennzeichne Aussagen als hergeleitet, übernommen, vermutet oder offen.

## Form

Liefere deinen Bericht als Markdown-Datei zum Herunterladen, Name `fable-333-plus-eins.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
