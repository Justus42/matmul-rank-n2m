Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturprüfung: 123 Produkte bei m = 25 und 89 Produkte bei m = 18

**Datum des Recherchelaufs:** 12. Dezember 2026.  
**Wiederherstellungsvermerk:** Diese Datei ist eine Rekonstruktion aus dem gespeicherten Deep-Research-Aktivitätsbericht, seinen Quellen/Suchauszügen und der Fortschrittsanzeige. Der ursprüngliche Markdown-Dateiinhalt ist nicht verfügbar: Der gespeicherte Abschluss enthält lediglich den Link auf die ursprüngliche Datei. Die folgende Fassung ist daher weder ein wortgetreuer Export noch ein Ersatz für eine vollständige Gegenprüfung der Primärquellen. Die Quellen wurden bei dieser Dateiwiederherstellung nicht erneut vollständig gelesen.

## 1. Auftrag und Reichweite

Gesucht sind externe veröffentlichte exakte bilineare Verfahren bzw. Rangobergrenzen für jede Permutation von ⟨3,2,m⟩:

- m = 25 mit höchstens 123 Produkten über irgendeinem Körper;
- eine obere Steigung strikt unter 64/13 für die Familie;
- m = 18 mit höchstens 89 Produkten über F₂.

Keine eigenen Rechnungen, keine algorithmische Suche, keine Änderung des Repositorys. Der Recherchelauf war auf die genannten Kataloge, Arbeiten und eine kurze Zitationssuche begrenzt; eine erschöpfende Prioritätsprüfung ist nicht belegt.

Repository: [Justus42/matmul-rank-n2m](https://github.com/Justus42/matmul-rank-n2m), [PR #1030](https://github.com/Justus42/matmul-rank-n2m/pull/1030). Die [Vorarbeit chatgpt-literaturpruefung-unter-5m.md](https://raw.githubusercontent.com/Justus42/matmul-rank-n2m/main/erkundung/steigung-fuenf/pappus/chatgpt-literaturpruefung-unter-5m.md) ist im Rechercheprotokoll als aufgerufene Quelle mit 176 Zeilen verzeichnet. Der exakte Commit nach dem Merge und der vollständige Inhalt der Vorarbeit lassen sich aus dem gespeicherten Abschluss nicht verifizieren.

## 2. Ergebnis (begrenzt auf die dokumentierten Befunde)

| Ziel | Befund | Beleg / Einschränkung |
|---|---|---|
| ⟨3,2,25⟩ mit ≤123 Produkten | Nicht gefunden in den als abgeschlossen dokumentierten Katalog- und Suchprüfungen. | Sedoglavic: dokumentierter Vergleichswert 125; Flip-Graph- und AlphaTensor-Suchbereiche siehe unten. |
| Obere Steigung <64/13 | Nicht gefunden in den dokumentierten einschlägigen Befunden. | Keine vollständige Prüfung aller Größen und aller generischen Konstruktionen nachweisbar. |
| ⟨3,2,18⟩ mit ≤89 Produkten über F₂ | Nicht gefunden in den als abgeschlossen dokumentierten Prüfungen. | Sedoglavic: Vergleichswert 90; direkte Suchbereiche der automatisierten Methoden sind begrenzt. |

Die Fortschrittsanzeige führt Sedoglavic, Flip-Graph-Literatur und AlphaTensor/AlphaEvolve als abgeschlossen. Der Gesamtlauf ist beendet; die Zitationssuche war zuletzt als in Arbeit, die abschließende Zusammenfassung als ausstehend markiert. Es wird deshalb kein vollständiger negativer Literaturbefund für sämtliche angeforderten Quellen behauptet.

## 3. Quellen und abgedeckte Formate

### 3.1 Alexandre Sedoglavic: Collection of fast matrix multiplication algorithms

- [Hauptkatalog](https://fmm.univ-lille.fr/) und [Katalogübersicht bis 32](https://fmm.univ-lille.fr/algo_32.html).
- [⟨2,3,18⟩](https://fmm.univ-lille.fr/2x3x18.html): 90 Produkte, auch im gespeicherten Suchauszug explizit ausgewiesen.
- [⟨2,3,25⟩](https://fmm.univ-lille.fr/2x3x25.html): 125 Produkte laut Abschlussvermerk des Katalog-Prüfschritts. Der gespeicherte Seitenabruf weist 26 Zeilen aus; der vollständige Seiteninhalt liegt in dieser Rekonstruktion nicht vor.
- Weitere dokumentierte Beispiele: [⟨2,3,5⟩: 25](https://fmm.univ-lille.fr/2x3x5.html), [⟨2,3,24⟩: 120](https://fmm.univ-lille.fr/2x3x24.html); die Übersichtsauszüge nennen auch m = 14, 15, 16, 17 mit 70, 75, 80, 85 Produkten.

**Abdeckung:** der Katalog ist rechteckig und umfasst insbesondere beide Zielgrößen direkt in der permutierten Schreibweise. Die genannten Zeilen sind Katalogobergrenzen, keine Optimalitätsbeweise. Die Körpergültigkeit der einzelnen Datensätze wurde bei der Wiederherstellung nicht geprüft. Die globale Steigungsfrage ist nicht allein durch zwei Katalogzeilen entschieden.

### 3.2 Flip-Graph-Verfahren

- Manuel Kauers, Jakob Moosbauer, *Flip Graphs for Matrix Multiplication*, ISSAC 2023, [arXiv:2212.01175](https://arxiv.org/abs/2212.01175), [DOI 10.1145/3597066.3597120](https://doi.org/10.1145/3597066.3597120), [Code und Schemata](https://github.com/jakobmoosbauer/flips). Dokumentierte Beispiele: (4,4,5), (5,5,5), siehe auch [Artefaktbeschreibung](https://iar.center/artifacts/flip-graphs-matrix-multiplication).
- Yamato Arai, Yuma Ichikawa, Koji Hukushima, *Adaptive Flip Graph Algorithm for Matrix Multiplication*, [arXiv:2312.16960](https://arxiv.org/abs/2312.16960).
- *Exploring the Meta Flip Graph for Matrix Multiplication*, [arXiv:2510.19787](https://arxiv.org/abs/2510.19787), im Rechercheprotokoll als aufgerufene Quelle verzeichnet.

**Abdeckung:** der Abschlussvermerk des Flip-Graph-Prüfschritts nennt kleine Formate, überwiegend Dimensionen bis 8 und in rekombinierten Fällen bis 12. Dies ist nur ein zusammenfassender Vermerk, keine einzeln belegte Dimensionsgrenze für jede dieser Arbeiten. Die vollständigen Tabellen, Feldangaben und exakten Maximalformate jeder Arbeit lassen sich aus dem erhaltenen Abschluss nicht rekonstruieren. Laut Prüfschritt wurden keine Verfahren für die beiden Zielwerte gefunden. Eine vollständige Durchsicht aller Repository-Dateien ist nicht nachweisbar.

### 3.3 AlphaTensor und AlphaEvolve

- A. Fawzi et al., *Discovering faster matrix multiplication algorithms with reinforcement learning*, Nature 610 (2022), [DOI 10.1038/s41586-022-05172-4](https://doi.org/10.1038/s41586-022-05172-4), [Originalrepository](https://github.com/google-deepmind/alphatensor). Der gespeicherte Textauszug von S. 50 nennt den direkten Suchbereich n,m,p ≤ 5. Der gespeicherte Auszug von PDF-Seite 16 nennt Verbesserungen für n,m,p ≤ 12 einschließlich rekombinierter Verfahren ([PDF](https://www.nature.com/articles/s41586-022-05172-4.pdf)). Die Zielgrößen 18 und 25 liegen außerhalb dieser dokumentierten Tabellenbereiche. Die Aussage beschränkt sich auf die berichteten direkten bzw. rekombinierten Ergebnisse und nicht alle theoretisch möglichen Kombinationen.
- A. Novikov et al., *AlphaEvolve: A coding agent for scientific and algorithmic discovery* (2025), [arXiv:2506.13131](https://arxiv.org/abs/2506.13131), [Ergebnisrepository](https://github.com/google-deepmind/alphaevolve_results), [Code](https://github.com/google-deepmind/alphaevolve). Der Abschlussvermerk nennt für ⟨2,3,m⟩ einen dokumentierten Bereich bis m = 10. Die genaue Tabellenzeile bzw. der vollständige Familienbereich ist in der Rekonstruktion nicht gesichert. Laut Prüfschritt kein Treffer für 123 bzw. 89 Produkte.

**Lesestatus:** Diese Angaben beruhen auf den gespeicherten Auszügen und Abschlussvermerken; die vollständigen Faktorisierungsarchive wurden bei dieser Wiederherstellung nicht selbst eingelesen oder verifiziert.

### 3.4 Weitere rechteckige Kataloge und ältere Arbeiten

- A. V. Smirnov, *The bilinear complexity and practical algorithms for matrix multiplication* (2013), [Math-Net](https://www.mathnet.ru/php/archive.phtml?jrnid=zvmmf&option_lang=eng&paperid=9955&wshow=paper), [DOI](https://doi.org/10.1134/S0965542513120129). Bibliografischer Treffer; die vollständigen Formatlisten sind im gespeicherten Abschluss nicht nachweisbar. Keine negative Aussage über sämtliche Smirnov-Verfahren.
- *A research-grade catalog of fast matrix multiplication algorithms with frontier-closure search*, [arXiv:2606.13408](https://arxiv.org/abs/2606.13408), [MMC-Repository](https://github.com/solven-eu/matmulcatalog), [SMALL_MATMUL_CATALOG](https://github.com/solven-eu/matmulcatalog/blob/master/paper/theory/SMALL_MATMUL_CATALOG.md), [RANK_KNOWLEDGE](https://github.com/solven-eu/matmulcatalog/blob/master/paper/theory/RANK_KNOWLEDGE.md). Die Recherche umfasste ausdrücklich Suchanfragen nach den beiden Zielformaten. Der gespeicherte Textauszug der [konstruktiven Hopcroft–Kerr-Studie](https://github.com/solven-eu/matmulcatalog/tree/master/research/hopcroft-kerr-2np) betrifft die allgemeinere Familie ⟨2,p,n⟩; ein Auszug der Übersicht berichtet 465 ganzzahlige Schemata. Ein gespeicherter [Artikelauszug](https://academ.us/article/2606.13408/) nennt die klassische obere Hopcroft–Kerr-Schranke. Es liegt aber kein nachprüfbarer vollständiger Tabellenabzug der MMC-Zielgrößen im Abschluss vor. Deshalb bleibt eine definitive Auskunft über alle MMC-Datensätze offen.
- Perminov/FastMatrixMultiplication wurde als weiterer Suchgegenstand im Protokoll erfasst; kein gesicherter vollständiger Formatbereich und kein eigener verifizierter Treffer im erhaltenen Abschluss.

### 3.5 Hopcroft–Kerr und Zitationsumfeld

- J. E. Hopcroft, L. R. Kerr, *On Minimizing the Number of Multiplications Necessary for Matrix Multiplication*, SIAM Journal on Applied Mathematics (1971), [DOI 10.1137/0120004](https://doi.org/10.1137/0120004), [Cornell-Archiv](https://hdl.handle.net/1813/5902). Allgemeine Familie ⟨2,p,n⟩; der oben genannte MMC-Artikelauszug schreibt den Autoren die obere Schranke ⌈(3pn + max(p,n))/2⌉ zu. Dies ist eine sekundär belegte Wiedergabe; der genaue Originalwortlaut ist hier nicht eigenständig bestätigt.
- V. P. Burichenko, *On bilinear complexity of multiplication of a 3×2 matrix by a 2×3 matrix*, [Math-Net, 2024](https://www.mathnet.ru/php/archive.phtml?jrnid=dm&option_lang=eng&paperid=1804&wshow=paper), [englische Veröffentlichung, 2026](https://doi.org/10.1515/dma-2026-0015). Direkt betrachtetes Format ⟨3,2,3⟩ laut Titel; kein Beleg für die Zielgrößen im gespeicherten Treffer. Volltext hier nicht vollständig gelesen.
- *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393); *A lower bound for ⟨3,2,m⟩ matrix multiplication*, [arXiv:2609.22054](https://arxiv.org/abs/2609.22054). Treffer betreffen nach Titel allgemeine Untergrenzen, nicht unmittelbar die gesuchten oberen Schranken. Keine vollständige Prüfung aller darin zitierten Konstruktionen nachweisbar.
- Lluis Eriksson, *Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3,2,m⟩*, [AIRR, 10.12.2026](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/). Der gespeicherte Abstract-/Textauszug nennt eine Lean-Konstruktion der klassischen oberen Schranke 5m und Grundbausteine m ∈ {2,3,4,5}, daneben Untergrenzen. Diese Quelle ist unmittelbar formatrelevant. Ein Verfahren mit den gesuchten Produktzahlen oder eine entsprechende streng bessere obere Steigung ist in diesen Auszügen nicht gefunden; keine vollständige Primärtextprüfung behauptet.
- Projektnahe Treffer: [Mathfell](https://mathfell.com/problems/tensor-rank-of-small-matrix-multiplication), [Palomar 2026-12-10-000009](https://delphi.science/r/palomar/PALOMAR-2026-12-10-000009). Sie betreffen die eigene Projektlinie und sind kein unabhängiger Prioritätsnachweis. Die im Auftrag genannten Projektresultate selbst sind nicht Gegenstand der externen Prioritätssuche.

## 4. Schluss und Abbruch

In den dokumentierten abgeschlossenen Prüfschritten wurde kein die beiden Produktzahlen erreichendes oder unterbietendes externes Verfahren gefunden. Eine obere Steigung unter 64/13 wurde in den erhaltenen einschlägigen Befunden ebenfalls nicht gefunden. Diese Formulierung ist auf den dokumentierten Suchumfang beschränkt. Besonders die vollständigen MMC-Tabellen, die genaue Abdeckung einzelner Flip-Graph-Folgearbeiten und der Abschluss der Hopcroft–Kerr-Zitationssuche bleiben in der erhaltenen Dokumentation offen. Keine Neuheits- oder Prioritätsbehauptung.

Der ursprüngliche Deep-Research-Lauf ist beendet. Die Wiederherstellung führt keine zusätzliche Literaturrecherche und keine Rechnung durch. Kein Push, kein PR, keine Repo-Änderung im Rahmen dieser Wiederherstellung.
