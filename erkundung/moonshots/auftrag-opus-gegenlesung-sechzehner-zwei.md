Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung des zweiten Sechzehner-Anlaufs (Astra)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-sechzehner-zwei`. Lies `CLAUDE.md`.

## Lage

`erkundung/moonshots/astra-sechzehner-zwei.md` (GPT-6.2 Astra) ist nicht gegengelesen; der Ordner mit dem Prüfer liegt daneben. Der Begleitchat hat den Prüfer nachlaufen lassen. Behauptet wird:
- Ein Zeuge mit m = 176, r = 879, g = 0 erfüllt Lemma S, hat positive Ersparnis und sogar f(U) ≤ 2 dim U − 1 für jedes U ≠ 0. An ihm scheitern V1′, V1 und V2. Damit ist auch der Vorschlag „V1′ mit Lemma-S-Zusatz“ aus deiner Gegenlesung `opus-gegenlesung-starre-astra.md` (Teil 2) widerlegt.
- §5: 6n₀ > 2m − k ⇒ u ≥ 2, a + g ≥ 3.
- §6: Unter V1 gilt bei k = 1, g = 0, h* ≤ 1, a ≤ 2 die Schranke b ≤ a + h* − 1. Bei g = 0, θ ≥ 2, a ≤ 1 bleibt nur θ = 2, u = a = 1. Das kommt nur bei C₁₂ und 15.9 mit k_H = m in Betracht.

Davon hängt ab, ob und wie der Weg zum Sechzehner-Satz über die Gruppenpaarung weitergeht.

## Teil 1: Urteil (zuerst und vollständig)

- **(a)** §1: dim V = 2m − k und die Zielidentität N(x) = Σ x_i p_i⊗v_i mit x_i = ⟨C_i, N(x)⟩.
- **(b)** §§2–4: Ist der Zeuge ein gültiges binäres Verfahren mit unabhängigen Produkten, mit den genannten Werten (dim V = 351, θ = 8, |Ω| = 197, g = 0)? Erfüllt er Lemma S und f(U) ≤ 2 dim U − 1 wirklich? Scheitern V1′, V1 und V2 genau in der vermuteten Form?
- **(c)** §5: die Schritte 1 bis 3, besonders Schritt 1 (Spann) und die Schranke über die Matrix-Vektor-Multiplikation in Schritt 3.
- **(d)** §6: b ≤ a + h* − 1, die Binarität von Kos bei Gleichheit, die Identität a = d_Ω + q und die Einordnung in die Profile (E₁₁, 14.7, C₁₂, 15.9).
- **(e)** Kodierung, als Stichprobe: Prüft `check.py` das, was der Bericht behauptet? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Zum Beispiel: Welche Zusatzannahme, die bei kleinem m (bis 15) gilt und am Zeugen verletzt ist, könnte den Weg retten? Lohnt die Gruppenpaarung noch, oder ist ein anderer Zugang zum Sechzehner-Satz aussichtsreicher? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/moonshots/opus-gegenlesung-sechzehner-zwei.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
