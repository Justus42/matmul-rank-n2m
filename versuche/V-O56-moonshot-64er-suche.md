Außerhalb der Stufen, ungeprüft, kein Status.

# V-O56: Suche nach einem binären 64er für ⟨3,2,13⟩ von der Konstruktionsseite

- **Ziel (übernommen aus dem Auftrag `erkundung/moonshots/3213-fanokern/auftrag-opus56-moonshot-64er-suche.md`):** einen binären 64er für ⟨3,2,13⟩ bauen oder Teile des Rests durch vollständige Suche leeren. Bericht und Programme: `erkundung/moonshots/3213-fanokern/opus56-moonshot-64er-suche.md` und der gleichnamige Ordner.

## 1. Lokale Suche über Produktlisten fester Länge

- **Idee:** 64 Rang-eins-Produkte A_t ⊗ B_t frei verändern (Bit kippen, Term ersetzen, Faktor eines anderen Terms addieren). Die Ausgaben werden linear eliminiert. Bewertet wird der Fehler e = 3m − (rank X − rank Z), also die Zahl der nicht erreichten Ausgabedimensionen. Die Annahme folgt dem Metropolis-Kriterium.
- **Woran es scheiterte (gerechnet, `ls.c`):** Schon die Positivkontrolle misslingt. Bei m = 3 und r = 15 bleibt der Fehler nach 20 s bei 6, bei m = 2 und r = 10 bei 2 (dort ist 10 ohnehin zu kurz). Die Landschaft ist für Einzelbitzüge zu grob.
- **Was man daraus lernt:** Ohne starke Struktur führt eine Suche durch ungültige Produktlisten nicht einmal zu den Hopcroft–Kerr-Längen. Ich habe sie nicht auf m = 13 angewandt.

## 2. Flip-Graph auf Länge 65 als Quelle neuer Produktspanne

- **Idee:** Die Ankünfte des Flip-Graphen auf Länge 65 sammeln und jeden neuen Produktspann vollständig auf 64er testen.
- **Woran es scheiterte (gerechnet, `fgdump.c`, `spantest.py`):** In zwei 15-s-Läufen von HK 4+4+5 aus gab es 39 bzw. 43 Ankünfte. Sie lagen alle im selben Spann (N = 69, NK = 4, kein 64er). Plusübergänge und Reduktionen führen dorthin zurück.
- **Was man daraus lernt:** Das bestätigt V-M13 §2 von der anderen Seite. Neue Spanne muss man direkt erzeugen, etwa als verdrehte Blocksummen oder als Schnitte.

## 3. Wanderung über reine Spanne durch einen zusätzlichen reinen Vektor

- **Idee:** R65 + (Paarprodukt eines reinen Pfadvektors) ist ein reiner 66er. Alle 65er darin aufzählen, jeden auf 64 testen und zum neuen 65er weiterziehen.
- **Woran es scheiterte (gerechnet, `purewalk.py`):** In den Stichproben an HK 4+4+5 enthielt der 66er nur den Ausgangsspann als 65er. Es gab keinen Übergang, also auch keine Wanderung. Einschränkung: Diese Proben liefen mit einem fehlerhaften reinen Produkt für die Farben 0 und 1. Nur die Proben in Farbe 2 sind verwertbar. Nach der Korrektur habe ich sie nicht wiederholt.
- **Was man daraus lernt:** HK-Spanne wirken auch unter diesem Schritt isoliert. Der systematischere Ersatz ist der Kodimension-2-Test in verdrehten Blocksummen (Abschnitt 4).

## 4. Vollständige Kodimension-2-Suche in verdrehten 66er-Summen (θ = 2)

- **Idee:** Ein reiner 66er entsteht als verdrehte Summe aus optimalen Blöcken und einem (5k+1)-Block, also einem optimalen Block plus einem reinen Produkt. Man sucht darin alle 64er in Kodimension 2, entweder direkt (`twist2c.c`) oder zweistufig: erst alle 65er mit `twistc`, dann jeden in Kodimension 2 mit `hyp … codim2`.
- **Woran es scheiterte (gerechnet):** Die direkte Suche braucht für drei bis vier Blöcke mehr als 120 s je Kombination. Bei der zweistufigen Suche hat schon eine einzige Kombination [3,3,3,4] 1,6 bzw. 8,3 Millionen verdrehte 65er, und ein Kodimension-2-Test kostet etwa 10 s. Ich habe beides abgebrochen. Es blieb eine Stichprobe (Bericht §5).
- **Was man daraus lernt:** Ohne Reduktion nach den Stabilisatoren der Blöcke (Bahnen statt Verdrehungstupel) ist θ = 2 in dieser Form nicht vollständig zu rechnen. Die Kodimension-1-Suche (θ = 1) ist dagegen billig, weil |Act| ≤ NK + 1 die Funktionale stark beschränkt.

- **Runde und Datum:** opus56-moonshot-64er-suche, 21.12.2026.
