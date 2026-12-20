# V-FB: Bewertete Flip-Wahl statt Zufall im Flip-Graphen

Außerhalb der Stufen, ungeprüft, kein Status.

- Ziel: Erkundung zu ⟨3,2,10⟩ über F₂ (binärer 49er). Kein Stufenziel. Auftrag `erkundung/a10-a12/auftrag-opus-flip-bewertung.md`.
- Idee: Im Flip-Graphen werden K Kandidaten-Flips gezogen. Gewählt wird nach einem billigen Maß Φ über Termpaare, mit Wahrscheinlichkeit proportional zu exp(β·ΔΦ). Es gab drei Maße:
  - die Reduktions-Vorausschau, also der Zwei-Term-Brent-Rest vom Rang 1;
  - die Nähe zur Reduktion über den Hamming-Abstand;
  - die Zahl der Paare mit gemeinsamem Faktor.

  Vergleich mit der Zufallssuche aus `erkundung/flipgraph/flipgraph.c` bei gleichem Zeitbudget an bekannten Zielen über GF(2): m = 4, 5, 6 vom Standardverfahren aus; ⟨3,2,10⟩ von 52 auf 50; ⟨3,2,16⟩ von 81 auf den binären 79er; ⟨3,2,16⟩ von HK-80 auf 79.
- Woran es scheiterte: Keine Bewertung trifft öfter oder schneller als der Zufall (Tabellen in `erkundung/a10-a12/opus-flip-bewertung.md`, §2).
  - Bei m = 5 trifft der Zufall 8/8 mit Median 5,4 s. Die beste Bewertung trifft 7/8 mit 15,8 s.
  - Bei den mittleren Zielen hat der Zufall 3 von 16 Treffern, die Bewertungen 1, 0 und 1 von 16.
  - HK-80 → 79 bei m = 16 erreicht keine Variante.

  Die Kandidatenwahl kostet den Faktor 2,5–3,5 an Durchsatz. Pro Flip ist der Gewinn höchstens schwach (m = 6, p ≈ 0,19). Eine gierige Wahl macht jeden Plus-Zug sofort rückgängig.
- Was man daraus lernt:
  - Billige Paarmaße lenken den Flip-Graphen nicht besser als der Zufall.
  - Wer bewerten will, muss die Rückkehr nach Plus-Zügen verhindern, etwa mit Tabu, oder ein Maß verwenden, das über Paare hinausgeht.
  - Ein Lauf auf 49 lohnt mit diesem Werkzeug nicht. Die Positivkontrolle „eine Stufe unter HK von HK aus“ scheitert auch über F₂ (m = 16).
- Runde und Datum: außerhalb der Stufen, 20.12.2026.
