Außerhalb der Stufen, ungeprüft, kein Status.

# Abgleich der vorgeschlagenen n2m-Untergrenze mit bekannten Obergrenzen (14.12.2026)

**Ergebnis:** Im abgefragten Lille-Katalog und den zusätzlich eingesehenen Quellen kein Gegenzeuge. Alle 78 kanonischen Formate ⟨2,n,m⟩ mit 5 ≤ n ≤ m ≤ 16 sind in der Tabelle enthalten. Die Differenz ist U − B, wobei B = (n+2)m+n−2 die vorgeschlagene Untergrenze und U die kleinste in dieser Recherche gefundene publizierte bzw. katalogisierte Obergrenze ist. Sie ist keine Aussage über den exakten Rang. Eine negative Differenz würde den universellen Vorschlag widerlegen. Die Abbruchregel wurde nicht ausgelöst.

**Lesart:** Sortierte Formate decken sämtliche Permutationen ab. Die Körperangabe ist ein belegter (gegebenenfalls konservativer) Gültigkeitsbereich des angegebenen Verfahrens, nicht die Behauptung, außerhalb dieses Bereichs könne kein gleich langes Verfahren existieren. Ganzzahlige exakte Tensoridentitäten gelten über jedem Körper. Für alle Formate steht zusätzlich die universelle HK71-Schranke ceil((3nm+m)/2) zur Verfügung. KW25 gibt für die rational gelifteten Verfahren zugleich Gültigkeit in Charakteristik 2 an; die Nenner sind ungerade. Rang, nicht Grenzrang. Kein eigener Beweis, keine Suche nach Zerlegungen, keine Repo-Änderung. Nur tabellarische Übernahme und arithmetischer Abgleich.

**Quellen und Abruf (alle 14.12.2026):**

- [Lille / Alexandre Sedoglavic: vollständige Tabelle bis 32](https://fmm.univ-lille.fr/algo_32.html), Einträge für ⟨2,n,m⟩; Hauptquelle für alle 78 Zeilen. Spalte Konstruktion und Rang übernommen; die in Lille mit C oder S bezeichnete Stabilisatorgruppe ist keine Körperangabe.
- HK71: Hopcroft–Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, SIAM J. Appl. Math. 20 (1971), 30–36; [Bibliographie und Zertifikat bei Leaps](https://leapsinbounds.org/constants/matmul-rank-2-5-5/). Ganzzahlige Konstruktion, alle Körper. 
- AE25: Novikov et al., [AlphaEvolve, arXiv:2506.13131v1, Anhang A, Tabelle 3](https://arxiv.org/html/2506.13131v1), insbesondere ⟨2,5,6⟩: 47. [AIproofs, ganzzahliges Zertifikat](https://aiproofs.org/collections/alphaevolve/); [Leaps, 47er-Zertifikat](https://leapsinbounds.org/constants/matmul-rank-2-5-6/). Für die zusammengesetzte 79er-Schranke bei ⟨2,5,10⟩ wird die 32er-Konstruktion für ⟨2,4,5⟩ nur mit dem aus AE25 allgemein gesicherten Nennerbereich (char ≠ 2) angesetzt; keine Überprüfung der konkreten Koeffizienten hier. 
- KM23: Kauers–Moosbauer, [Some new non-commutative matrix multiplication algorithms of size (n,m,6), arXiv:2306.00882](https://arxiv.org/abs/2306.00882), 56 bei ⟨2,6,6⟩ ganzzahlig; [Zertifikatsnachweis](https://leapsinbounds.org/constants/matmul-rank-2-6-6/).
- KW25: Kauers–Wood, [Exploring the Meta Flip Graph for Matrix Multiplication, arXiv:2510.19787v1, §6](https://arxiv.org/html/2510.19787v1#S6). Die Arbeit nennt die Ränge 55, 63, 66, 75, 76 für 257, 258, 267, 268, 277. Laut Text am Ende von §6 ist 267 ganzzahlig; 257 und 277 liegen in Z[1/3], 258 in Z[1/3,1/5,1/7], 268 in Z[1/3,1/5,1/11]. Die Körperbeschränkungen zusammengesetzter Zeilen übernehmen die Vereinigung der Nennerprimzahlen ihrer Faktoren.
- [Leaps in Bounds](https://leapsinbounds.org/constants/): der Katalog definiert seine Matrixmultiplikationskonstanten über C und ist für diese Frage keine vollständige Abdeckung aller 78 Formate; die Seiten 255, 256, 266 stimmen mit Lille überein. 
- Arai–Ichikawa–Hukushima, [Adaptive Flip Graph Algorithm for Matrix Multiplication, arXiv:2312.16960](https://arxiv.org/abs/2312.16960), 2023/24: die hervorgehobenen Verbesserungen betreffen 455 und 555, nicht die Zielmenge. Kauers–Moosbauer, [Flip Graphs, arXiv:2212.01175](https://arxiv.org/abs/2212.01175), und Moosbauer–Poole, [Flip Graphs with Symmetry](https://wrap.warwick.ac.uk/id/eprint/191589/), liefern in den eingesehenen Angaben keinen kleineren Zielwert.
- Perminov, [Fast Matrix Multiplication via Ternary Meta Flip Graphs, arXiv:2511.20317v1](https://arxiv.org/html/2511.20317v1), Tabellen 1–3 und Anhang: insbesondere 259:72 ganzzahlig, kein kleinerer Zielwert in den eingesehenen Tabellen; [Fast Matrix Multiplication in Small Formats, arXiv:2603.02398v1](https://arxiv.org/html/2603.02398v1), und [Meta Flip Graph meets Serendipitous Product, arXiv:2606.02480](https://arxiv.org/abs/2606.02480). Die letzte Arbeit war im HTML-Volltext nicht erreichbar; die aktuellen Lille-Einträge und ergänzenden Webtreffer wurden herangezogen. [Lacelle-Katalog / arXiv:2606.13408](https://arxiv.org/abs/2606.13408) sowie [Witteveen-Importhinweise](https://github.com/solven-eu/matmulcatalog/blob/master/REFERENCES.md) liefern in den eingesehenen Angaben keine niedrigere Schranke für die Zielmenge. Keine Vollständigkeitsgarantie bezüglich aller externen binären Datenbanken oder unveröffentlichter Verfahren. Insbesondere wurden nicht alle Faktor-Dateien unabhängig geprüft.

| Format ⟨2,n,m⟩ | Vorschlag B | Beste gefundene Obergrenze U | U−B | Belegter Körperbereich | Quelle / Konstruktion | Abruf |
|---|---:|---:|---:|---|---|---|
| ⟨2,5,5⟩ | 38 | 40 | +2 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,5,6⟩ | 45 | 47 | +2 | alle K | [AE25](https://arxiv.org/abs/2506.13131); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,5,7⟩ | 52 | 55 | +3 | char ∉ {3} | [KW25, §6](https://arxiv.org/html/2510.19787v1#S6); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,5,8⟩ | 59 | 63 | +4 | char ∉ {3,5,7} | [KW25, §6](https://arxiv.org/html/2510.19787v1#S6); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,5,9⟩ | 66 | 72 | +6 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,5,10⟩ | 73 | 79 | +6 | char ∉ {2} (konservativ) | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,4,5⟩:32 + ⟨2,5,6⟩:47 | 14.12.2026 |
| ⟨2,5,11⟩ | 80 | 87 | +7 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,6⟩:47 + ⟨2,5,5⟩:40 | 14.12.2026 |
| ⟨2,5,12⟩ | 87 | 94 | +7 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,6⟩:47 + ⟨2,5,6⟩:47 | 14.12.2026 |
| ⟨2,5,13⟩ | 94 | 102 | +8 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,6⟩:47 + ⟨2,5,7⟩:55 | 14.12.2026 |
| ⟨2,5,14⟩ | 101 | 110 | +9 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,7⟩:55 + ⟨2,5,7⟩:55 | 14.12.2026 |
| ⟨2,5,15⟩ | 108 | 118 | +10 | char ∉ {3,5,7} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,7⟩:55 + ⟨2,5,8⟩:63 | 14.12.2026 |
| ⟨2,5,16⟩ | 115 | 126 | +11 | char ∉ {3,5,7} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,8⟩:63 + ⟨2,5,8⟩:63 | 14.12.2026 |
| ⟨2,6,6⟩ | 52 | 56 | +4 | alle K | [KM23](https://arxiv.org/abs/2306.00882); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,6,7⟩ | 60 | 66 | +6 | alle K | [KW25, §6](https://arxiv.org/html/2510.19787v1#S6); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,6,8⟩ | 68 | 75 | +7 | char ∉ {3,5,11} | [KW25, §6](https://arxiv.org/html/2510.19787v1#S6); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,6,9⟩ | 76 | 86 | +10 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,6,10⟩ | 84 | 94 | +10 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,6⟩:47 + ⟨2,5,6⟩:47 | 14.12.2026 |
| ⟨2,6,11⟩ | 92 | 103 | +11 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,6⟩:47 + ⟨2,6,6⟩:56 | 14.12.2026 |
| ⟨2,6,12⟩ | 100 | 112 | +12 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,6,6⟩:56 + ⟨2,6,6⟩:56 | 14.12.2026 |
| ⟨2,6,13⟩ | 108 | 122 | +14 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,6,6⟩:56 + ⟨2,6,7⟩:66 | 14.12.2026 |
| ⟨2,6,14⟩ | 116 | 131 | +15 | char ∉ {3,5,11} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,6,6⟩:56 + ⟨2,6,8⟩:75 | 14.12.2026 |
| ⟨2,6,15⟩ | 124 | 141 | +17 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,6⟩:47 + ⟨2,5,6⟩:47 + ⟨2,5,6⟩:47 | 14.12.2026 |
| ⟨2,6,16⟩ | 132 | 150 | +18 | char ∉ {3,5,11} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,6,8⟩:75 + ⟨2,6,8⟩:75 | 14.12.2026 |
| ⟨2,7,7⟩ | 68 | 76 | +8 | char ∉ {3} | [KW25, §6](https://arxiv.org/html/2510.19787v1#S6); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,7,8⟩ | 77 | 88 | +11 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,7,9⟩ | 86 | 99 | +13 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,7,10⟩ | 95 | 110 | +15 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,7,11⟩ | 104 | 121 | +17 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,7,12⟩ | 113 | 131 | +18 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,5,7⟩:55 + ⟨2,7,7⟩:76 | 14.12.2026 |
| ⟨2,7,13⟩ | 122 | 142 | +20 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,6,7⟩:66 + ⟨2,7,7⟩:76 | 14.12.2026 |
| ⟨2,7,14⟩ | 131 | 152 | +21 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,7,7⟩:76 + ⟨2,7,7⟩:76 | 14.12.2026 |
| ⟨2,7,15⟩ | 140 | 164 | +24 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,7,7⟩:76 + ⟨2,7,8⟩:88 | 14.12.2026 |
| ⟨2,7,16⟩ | 149 | 175 | +26 | char ∉ {3} | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,7,7⟩:76 + ⟨2,7,9⟩:99 | 14.12.2026 |
| ⟨2,8,8⟩ | 86 | 100 | +14 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,9⟩ | 96 | 113 | +17 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,10⟩ | 106 | 125 | +19 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,11⟩ | 116 | 138 | +22 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,12⟩ | 126 | 150 | +24 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,13⟩ | 136 | 163 | +27 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,14⟩ | 146 | 175 | +29 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,8,15⟩ | 156 | 188 | +32 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,7,8⟩:88 + ⟨2,8,8⟩:100 | 14.12.2026 |
| ⟨2,8,16⟩ | 166 | 200 | +34 | alle K | [Lille](https://fmm.univ-lille.fr/algo_32.html): ⟨2,8,8⟩:100 + ⟨2,8,8⟩:100 | 14.12.2026 |
| ⟨2,9,9⟩ | 106 | 126 | +20 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,10⟩ | 117 | 140 | +23 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,11⟩ | 128 | 154 | +26 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,12⟩ | 139 | 168 | +29 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,13⟩ | 150 | 182 | +32 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,14⟩ | 161 | 196 | +35 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,15⟩ | 172 | 210 | +38 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,9,16⟩ | 183 | 224 | +41 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,10⟩ | 128 | 155 | +27 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,11⟩ | 140 | 171 | +31 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,12⟩ | 152 | 186 | +34 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,13⟩ | 164 | 202 | +38 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,14⟩ | 176 | 217 | +41 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,15⟩ | 188 | 233 | +45 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,10,16⟩ | 200 | 248 | +48 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,11,11⟩ | 152 | 187 | +35 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,11,12⟩ | 165 | 204 | +39 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,11,13⟩ | 178 | 221 | +43 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,11,14⟩ | 191 | 238 | +47 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,11,15⟩ | 204 | 255 | +51 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,11,16⟩ | 217 | 272 | +55 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,12,12⟩ | 178 | 222 | +44 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,12,13⟩ | 192 | 241 | +49 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,12,14⟩ | 206 | 259 | +53 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,12,15⟩ | 220 | 278 | +58 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,12,16⟩ | 234 | 296 | +62 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,13,13⟩ | 206 | 260 | +54 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,13,14⟩ | 221 | 280 | +59 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,13,15⟩ | 236 | 300 | +64 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,13,16⟩ | 251 | 320 | +69 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,14,14⟩ | 236 | 301 | +65 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,14,15⟩ | 252 | 323 | +71 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,14,16⟩ | 268 | 344 | +76 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,15,15⟩ | 268 | 345 | +77 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,15,16⟩ | 285 | 368 | +83 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |
| ⟨2,16,16⟩ | 302 | 392 | +90 | alle K | [HK71](https://leapsinbounds.org/constants/matmul-rank-2-5-5/); [Lille](https://fmm.univ-lille.fr/algo_32.html) | 14.12.2026 |

**Zusammenfassung:** 78/78 nichtnegative Differenzen, alle strikt positiv. Kleinster Abstand: +2 bei ⟨2,5,5⟩, ⟨2,5,6⟩. Die nächstliegenden Fälle sind damit keine Gegenbeispiele. Diese Recherche verifiziert nicht den Beweisvorschlag.
