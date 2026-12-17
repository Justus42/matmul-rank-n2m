Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz des Begleitchats: Gemini Deep Research zur Herkunft der Methoden hinter „plus zwei überall“

Gegenstand: `gemini-dr-methodenherkunft.pdf` (Gemini Deep Research, 15 Seiten, Auftrag `auftrag-gemini-dr-methodenherkunft.md`). Justus hat die Datei hochgeladen. Die Fundstellen habe ich nicht selbst aufgerufen.

## Was Gemini findet

**übernommen (Quelle)**, nach Baustein:

| Baustein | Vorläufer laut Gemini | Ähnlichkeit laut Gemini |
|---|---|---|
| 1 Normalform über K(z), Quotienten q_x, Punktschnitt | Shitov 2026, Yang 2026 (Lemma 6–8), Tsyganov–Parkina–Samsonov–Rakhuba 2026 (K(t), Lemma 1), Randriambololona 2015 (Schur-Produkte) | sehr ähnlich; neu ist nur, z symbolisch stehen zu lassen, um danach zu differenzieren |
| 2 Dualraum, Stabilisator, Blockzerlegung | Mirandola–Zémor 2015 (Satz 3.3, Lemma 2.7), Bachoc–Serra–Zémor 2018 (Korollar 14: H(X) = H(X*)), Couvreur–Márquez-Corbella–Pellikaan (Konduktor Cond(A,B) = (A∗B^⊥)^⊥) | als abstraktes Werkzeug gleich; in der gelesenen Tensorrang-Literatur nicht angewandt |
| 3 Mehrschnitt | Shitov/Yang: g(x) ∈ ker W bei p = 2 | Keim bei p = 2; für p ≥ 3 kein Vorläufer gefunden |
| 4 quadratischer Preis über Ableitungen nach z_i | Cascudo–Cramer–Mirandola–Zémor 2015 (Schur-Quadrat zufälliger Codes erreicht C(k+1,2)); Wronski und Hasse–Schmidt | nur entfernt verwandt; kein Fund im Tensorrang-Kontext |
| 5 Koordinatenverkürzung | Substitutionsmethode (Hopcroft–Kerr, Bläser, Shpilka, Landsberg) und Code-Verkürzung (Wieschebrink, Couvreur et al.) | gleich |

Geminis Gesamturteil: Die Kombination erscheint neu, vor allem die Bausteine 3 (p ≥ 3) und 4. Ein Nichtfund ist kein Neuheitsnachweis.

## Lücken, die der Begleitchat zum Teil schließen kann

- **Stapleton, Zenodo 24732045.** Gemini konnte das Papier nicht abrufen. Der Begleitchat hat es am 15.12. gelesen (`begleitchat-pruefung-stapleton-24732045.md`): Strong Normalization und Lemma 8 (Baustein 1, wie Yang), die alternierende Augmentation und die Lemmata 11 und 13. Kneser-Blöcke, ein Mehrschnitt, ein quadratischer Preis oder eine Koordinatenverkürzung kommen in den vier Seiten und den drei Lean-Dateien nicht vor (hergeleitet, Lesung). Unsere Normalform S1 baut ausdrücklich auf Stapleton auf; das steht schon in den Dateinamen.
- **Peng–Wu, „All-field lower bounds for three small matrix multiplication tensors“.** Gemini fand das All-Field-Papier nicht, nur die binäre Arbeit. Das Projekt hat aber schon „gekoppelte Konduktoren nach Peng–Wu“ benutzt (`n2n/chatgpt-4210-rest6-kopplung.md`), und die Literaturwache zu 8m + 4 nennt Peng–Wu bei (4,3,4) und (4,4,4). **offen:** Ob Peng–Wus Konduktoren dasselbe sind wie (KD)/(BLOCK) aus Baustein 2, ist ungeklärt. Für eine Einreichung muss das ein direkter Abgleich am Papier klären.
- **Bläser 1999 und 2003.** Gemini kannte nur Abstracts und Sekundärdarstellungen. Danach steckt dort nur Baustein 5. **offen** bis zur Lektüre im Volltext.

## Einschätzung

**hergeleitet (Prosa)** — Es gibt keinen Fund, der ein Ergebnis vorwegnimmt. Für eine spätere Darstellung sind zwei Zuordnungen nützlich. Erstens ist der Baustein 2 im Kern die lineare Kneser-Theorie der Codierungstheorie (Mirandola–Zémor, Bachoc–Serra–Zémor) und sollte so zitiert werden. Zweitens ist Baustein 5 die Substitutionsmethode in der Sprache der Code-Verkürzung. Eigenständig wirken der Mehrschnitt bei p ≥ 3 und der quadratische Preis.

Geminis Warnung zu Baustein 4 in Charakteristik 2 ist allgemein gehalten: Gewöhnliche Ableitungen töten Quadrate. Dazu gibt es schon drei Belege: Neon hat (Q) mit (A) auch in Charakteristik 2 gegengelesen (#1514), der Prüfstand (#1520) hat die Quadrikeninjektivität über GF(2²⁰) bis dim H = n nachgerechnet, und (Q) wird dort über die Sonderbehandlung in S2 geführt. Ein neuer Prüfauftrag folgt daraus nicht.

Für die Einreichung bleibt eine Literaturwache durch ChatGPT mit direktem Abgleich an Peng–Wu (All-Field) und, wenn möglich, an Bläser im Volltext.
