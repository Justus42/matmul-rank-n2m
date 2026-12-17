Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Gemini Deep Research: Herkunft der Methoden hinter „plus zwei überall“

Gemini Deep Research bekommt einen einzigen Prompt (unten). Justus lädt das Ergebnis hoch, der Begleitchat legt es unter `erkundung/literatur/gemini-dr-methodenherkunft.md` bzw. `.pdf` ab.

## Prompt

```
Bitte recherchiere gründlich und berichte auf Deutsch.

Thema: Untere Schranken für den Tensorrang (bilineare Komplexität) der rechteckigen Matrixmultiplikation ⟨n,p,m⟩ (n×p mal p×m) über beliebigen Körpern, auch endlichen und Charakteristik 2.

Ein KI-gestütztes Projekt (github.com/Justus42/matmul-rank-n2m, öffentlich, Ordner erkundung/format-npm/) beansprucht in unbegutachteter Prosa, teils von zwei KI-Modellen gegengelesen: R(⟨n,p,m⟩) ≥ (n+p)m + n für p = 3 und großes m sowie für einige weitere Formate, z. B. R(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 5, R(⟨6,3,m⟩) ≥ 9m + 6 für m ≥ 6, R(⟨4,3,m⟩) ≥ 7m + 4 für m ≥ 13. Eine Literaturwache fand keine frühere Arbeit mit diesen Werten. Ich will jetzt wissen, ob die METHODEN schon bekannt sind, nicht nur die Zahlen.

Die Beweise benutzen diese Bausteine. Bitte suche für jeden nach Vorläufern in der Literatur (Tensorrang, bilineare Komplexität, algebraische Komplexität, auch Codierungstheorie und Inzidenzgeometrie):

1. Normalform einer hypothetischen Zerlegung über einem rein transzendenten Erweiterungskörper F = K(z_1,…,z_a): man setzt eine "generische innere Zeile" p = (1, z) ein und betrachtet die linken Auswertungsvektoren A_x als Elemente von F^r; Quotienten q_x = A_x / A_{x0} wirken koordinatenweise (Hadamard-/Schur-Produkt) auf den Raum B der rechten Auswertungen; Dimensionszählung von 𝒜·B ("Punktschnitt").
2. Dualraum- bzw. Annullator-Argumente: der Raum der Ausgabeformen, deren Koordinatenvektor unter allen q_x stabil ist; Blockzerlegung nach dem Stabilisator (Bezug zu Kneser-artigen Sätzen für Produkte von Unterräumen, Mirandola–Zémor, "critical pairs").
3. "Mehrschnitt": dieselbe hypothetische Zerlegung wird an mehreren inneren Zeilen p_1, p_2, … ausgewertet, die alle eine gemeinsame rechte Richtung v annullieren, und ein Spur-1-Schnitt (p_0·v = 1) wird über einen Kernvektor je Produkt in diese Schnitte zurückgeschoben.
4. "Quadratischer Preis": die Produkte q_h·q_{h'}·B_η für h, h' in einem Teilraum H sind linear unabhängig (Dimension C(dim H + 1, 2)), bewiesen über Ableitungen nach den Transzendenten z_i; Sonderbehandlung in Charakteristik 2.
5. Koordinatenverkürzung: man nullt b − 2d Koordinaten aus einem Pool von Vektoren und zählt, wie viele unabhängige Produkte in den verbleibenden Raum passen müssen (Substitutionsmethode?).

Bitte prüfe insbesondere:
- Markus Bläser 1999 (Computational Complexity 8) und 2003 (J. Complexity 19): Welche dieser Bausteine kommen dort vor?
- Jason Yang, arXiv:2609.14393 (Tensorrang von ⟨n,2,m⟩), und M. Drake Stapleton, Zenodo 24732045 (2026): Methode im Vergleich.
- Peng–Wu, "All-field lower bounds for three small matrix multiplication tensors" (Dezember 2026, Repo zxcipo753/all-field-matmul-lower-bounds): "Konduktoren" und "Symmetrisierer".
- A. A. Nazarov 2023 (Moscow University Computational Mathematics and Cybernetics 47(4), 218–231): Formel und Methode, falls zugänglich.
- Ältere Literatur: Hopcroft–Kerr 1971, Alekseyev, Ja'Ja', Grigoriev, Bshouty, Shpilka; Landsberg und Ottaviani (Randrang, nur zur Abgrenzung); Schur-Produkte von Codes (Randriambololona, Cascudo, Mirandola–Zémor).

Für jeden Baustein: Gibt es ihn schon? Wo genau (Quelle mit Link, Satz/Abschnitt)? Gleich, ähnlich oder nur entfernt verwandt? Hast du das Original gelesen oder nur ein Abstract/Zitat?

Zum Schluss: eine Tabelle Baustein × Fundstelle × Ähnlichkeit, und eine Einschätzung, ob die Kombination neu erscheint. Ein Nichtfund ist kein Neuheitsnachweis; sag das, wo es zutrifft. Erfinde keine Fundstellen.
```
