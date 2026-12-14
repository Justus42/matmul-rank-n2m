Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Gesamtfassung und Literaturwache zu ⟨4,2,5⟩ (14.12.2026)

Gelesen wurden zwei ChatGPT-Dateien, beide auf dem Lesestand `3d590175` (Kopf von `main` nach #1138):

- `erkundung/chatgpt-425-geschlossene-beweisfassung.md`: eine zusammenhängende Beweisfassung von R_K(⟨4,2,5⟩) ≥ 32 über jedem Körper. Sie fasst Sternprofile, Dreierkette, Fables Sätze Z, A, B, C und die drei Gegenlesungen zusammen und arbeitet L1 und L2 ein.
- `erkundung/chatgpt-425-literaturwache-2026-12-14.md`: Recherche zur Priorität und zu Charakteristik 2.

## Gesamtfassung

**hergeleitet (Prosa) — Nachgerechnet.** Die Aufzählung in §3 stimmt. Aus (1) h ≤ l+3, (S) 2h ≥ 3ρ+l+2δ, l ≤ 6 und ρ ≥ 3 folgt 3ρ+2δ ≤ l+6 ≤ 12. Bei ρ = 3 und δ = 0 bleiben die Fenster ⌈(9+l)/2⌉ ≤ h ≤ l+3, also {6}, {7}, {7,8}, {8,9} für l = 3 bis 6. Bei δ = 1 bleiben nur (5,8) und (6,9). Bei ρ = 4 bleibt nur (6,9,0). Das sind die neun Profile der Sternprofildatei, wie in der Opus-Prüfung (#1137). Die Fallbilanz in §8 deckt jedes Profil und jeden Wert von dim D ab.

**übernommen (Quelle) — L1.** Der Basispunkt x₀ wird in §2 von Anfang an generisch gewählt. Begründet wird das über die irreduzible Inzidenz der Paare (x₀, P₂). In C2 wird der Basispunkt außerhalb von X′ neu gewählt. Das ist zulässig, weil Satz C nur basispunktfreie Voraussetzungen benutzt (l = dim P − 5 und dim D = dim 𝔐(X)).

**übernommen (Quelle) — L2.** In B2 ersetzt ein Zählargument den Verweis auf Bertini. Die Geraden, die an einem glatten Punkt der Fläche tangential sind, bilden eine Familie der Dimension höchstens 3; alle Geraden in ℙ³ bilden eine Familie der Dimension 4. Eine generische Gerade schneidet die reduzierte Fläche daher transversal, und die Zahl der Schnittpunkte ist der Grad. Nach B1 ist der Grad 1, die Fläche ist also eine Ebene. Separabilität wird nicht benutzt. Das Argument ist das einzige wirklich neue Stück der Fassung und die naheliegende Stelle für eine Gegenlesung.

**offen — Prüfgrenze.** Die Fassung stützt sich auf Yangs Satz 2 und Gleichung (1) und auf Standardsätze (Dimensionssatz, Koszul-Komplex, Grad einer Fläche). Nicht formalisiert. Autor ist ChatGPT; eine Gegenlesung durch ein anderes Modell steht aus.

## Literaturwache

**übernommen (Quelle) — Priorität.** Kein früherer Beweis von R ≥ 32 für das Format gefunden. Der beste veröffentlichte Wert ist 31 (Yang v3, über jedem Körper). Leaps in Bounds führt 31 als Untergrenze und 32 als geprüfte Konstruktion, über ℂ. Lille führt das 32er-Verfahren ohne Untergrenze.

**übernommen (Quelle) — Charakteristik 2.** Kauers–Moosbauer (Flip Graphs, 2022) führen für (2,4,5) über „any“ den Rang 33. Damit ist die Obergrenze 33 in Charakteristik 2 belegt, die frühere Angabe „Katalog 34“ (LOG, 494. Teil) ist überholt. Ein 32er-Verfahren in Charakteristik 2 wurde nicht gefunden. Trägt die neue Untergrenze, gilt in Charakteristik 2 also 32 ≤ R ≤ 33.

**übernommen (Quelle) — Grenzrang.** Dumitriu et al. (arXiv:2610.13905, Anhang B) geben eine Näherungszerlegung mit 31 Produkten, also Grenzrang ≤ 31 über ℂ. Trägt die neue Untergrenze, sind Rang und Grenzrang für dieses Format verschieden. Bei jeder Darstellung muss deshalb klar „Tensorrang“ stehen, nie „Grenzrang“.

**übernommen (Quelle) — Zitate des Repos.** Eriksson (AIRR, 10.12.2026, nicht begutachtet) zitiert das Repo für die Familie ⟨3,2,m⟩.

## Einschätzung des Begleitchats

**offen.** Die Kette ist jetzt in einer Datei lesbar und hat keine bekannte Lücke mehr. Vor einer Meldung nach außen fehlen eine Gegenlesung der Gesamtfassung durch ein Nicht-ChatGPT-Modell (Schwerpunkt B2 und die Neuwahl in C2) und die Entscheidung von Justus über die Form (Preprint, Register). Kein Status.
