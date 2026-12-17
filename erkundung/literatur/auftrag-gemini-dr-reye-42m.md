Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Gemini Deep Research: Literaturwache ⟨4,2,14⟩ ≤ 89 und Reye-Kerne

Gemini Deep Research bekommt einen einzigen Prompt (unten). Justus lädt das Ergebnis hoch, der Begleitchat legt es unter `erkundung/literatur/gemini-dr-reye-42m.md` bzw. `.pdf` ab.

Das ist eine Wache für die laufende Forschung. Vor einer Einreichung folgt eine eigene Literaturwache durch ChatGPT (Entscheidung von Justus).

## Prompt

```
Bitte recherchiere gründlich und berichte auf Deutsch.

Thema: Obere Schranken (explizite Verfahren) für den Tensorrang der rechteckigen Matrixmultiplikation ⟨4,2,m⟩, also 4×2 mal 2×m, und ihre Permutationen ⟨2,4,m⟩, ⟨4,m,2⟩, ⟨2,m,4⟩, ⟨m,4,2⟩, ⟨m,2,4⟩ (alle haben denselben Rang).

Ein KI-gestütztes Projekt (github.com/Justus42/matmul-rank-n2m, öffentlich, Ordner erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/) hat ein ausgeschriebenes Verfahren für ⟨4,2,14⟩ mit 89 Produkten über ℚ, gültig in jeder Charakteristik ≠ 2, 3. Der Katalog von Lille (fmm.univ-lille.fr) nennt nach Angabe des Projekts 90. Asymptotisch ergäbe das für ⟨4,2,m⟩ die Steigung 89/14 ≈ 6,357 statt 70/11 ≈ 6,364. Zum Vergleich: Hopcroft–Kerr (1971) geben ⌈(3·4·m + max(4,m))/2⌉, bei m = 14 also 91.

Die Konstruktion: Für ⟨n,2,m⟩ wählt man ℓ "Kernterme" auf Geraden einer Konfiguration im projektiven Raum Pⁿ⁻¹, hier die Reye-Konfiguration (12 Punkte, 16 Geraden in P³), mit Gewichten und drei Farben (drei Rahmen der inneren 2×2-Algebra). Ist ein Defekt null, entsteht ein Verfahren mit 2nm − ℓ Produkten: ℓ Kernprodukte und je zwei Produkte für die übrigen Rang-1-Matrizen einer Basis von K^{n×m}. Die Katalogverfahren ⟨4,2,5⟩ mit 32, ⟨4,2,8⟩ mit 51 und ⟨4,2,11⟩ mit 70 sollen genau diese Form haben. Für n = 3 ist das Gegenstück das Pappus-Netz in der Ebene.

Bitte prüfe:

1. Ist ein Verfahren für ⟨4,2,14⟩ (oder eine Permutation) mit höchstens 89 Produkten irgendwo bekannt, über irgendeinem Körper? Quellen: der Lille-Katalog (fmm.univ-lille.fr, Sedoglavic), das GitHub-Repo von Perminov (FMM-Sammlung), AlphaTensor (2022), AlphaEvolve (2025) und Nachfolger, Flip-Graph-Arbeiten (Kauers, Moosbauer, Wood, Arai–Ichikawa–Hukushima und andere), Heule, Deza et al., arXiv 2025–2026, auch Dezember 2026.
2. Gibt es für ⟨4,2,m⟩ bei anderen m Werte unter dem Lille-Katalog, oder eine Steigung unter 70/11? Gibt es eine Familie mit r ≤ 6,5·m − c·m für ein c > 0?
3. Ist die Methode bekannt: Verfahren für ⟨n,2,m⟩ aus Inzidenzstrukturen (Konfigurationen von Punkten und Geraden, Reye-Konfiguration, Pappus-Konfiguration, Desargues) oder aus "Kerntermen plus Rang-1-Ergänzung"? Bezüge zu Hopcroft–Kerr, Alekseyev, Bläser, Chiantini–Landsberg und ähnlichen.
4. Werden die Katalogverfahren ⟨4,2,5⟩ = 32, ⟨4,2,8⟩ = 51, ⟨4,2,11⟩ = 70 irgendwo strukturell erklärt (Herkunft, Symmetrie, Geometrie)?

Für jede Fundstelle: Link, genaue Stelle, welcher Körper, und ob du das Original gelesen hast oder nur ein Abstract, eine Tabelle oder ein Zitat. Zum Schluss eine Tabelle Frage × Fundstelle × Ergebnis und eine kurze Einschätzung. Ein Nichtfund ist kein Neuheitsnachweis; sag das, wo es zutrifft. Erfinde keine Fundstellen und keine Katalogwerte.
```
