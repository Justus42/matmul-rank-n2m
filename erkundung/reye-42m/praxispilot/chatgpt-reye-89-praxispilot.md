Außerhalb der Stufen, ungeprüft, kein Status.

# Reye-89: Praxispilot über F₅[x] abgeschlossen

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Reye-89 und die Kachelung aus zwei AlphaEvolve-45ern sind über F₅ korrekt. | gerechnet: je 12.544 Brent-Koeffizienten, null Abweichungen | keiner für die Pilotkorrektheit |
| Nach identischer Greedy-Wiederverwendung: 89 vs. 90 Produkte, 1.174 vs. 300 Additionen, 533 vs. 0 nichttriviale Skalierungen. | gerechnet | keine Aussage über minimale Additionszahlen |
| Kein gemessener Crossover bis Grad 511; am oberen Ende Reye rund 12 % langsamer. | gerechnet: zwei CPU-Piloten | kein FLINT- oder Produktionsbenchmark |
| Praxis-Optimierung dieses einzelnen Schemas parken. | Entscheidung | Reye nur als theoretischen Konstruktionsstrang weiterführen |

**übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand des Piloten: [ae8d46feab3b80fe171a34149635131e03a61995](https://github.com/Justus42/matmul-rank-n2m/tree/ae8d46feab3b80fe171a34149635131e03a61995). Getestet wurde die [eigene Reye-Datei über F₅](https://github.com/Justus42/matmul-rank-n2m/blob/ae8d46feab3b80fe171a34149635131e03a61995/erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/reye_4x2x14_r89_gf5.json), nicht die rationale Datei modulo 5. Der [Lille-45er](https://fmm.univ-lille.fr/2x4x7.html) wird transponiert und zweimal über disjunkte Spalten benutzt, wie in der [Lille-Tabelle](https://fmm.univ-lille.fr/algo_32.html) für Rang 90 angegeben.

| lineare Abbildung | Reye: Additionen / ±2 | Lille: Additionen / ±2 |
|---|---:|---:|
| linker Eingang | 50 / 0 | 36 / 0 |
| rechter Eingang | 273 / 165 | 80 / 0 |
| Ausgabe | 851 / 368 | 184 / 0 |
| Summe | 1.174 / 533 | 300 / 0 |

**gerechnet.** Zeiten mit derselben C-Koeffizientenroutine für Polynome, dieselbe Optimierung der linearen Schichten, rotierende Reihenfolge, je Median von neun Wiederholungen. Bei Grad 511: 2.019,5 gegen 1.807,9 µs und 1.940,7 gegen 1.725,9 µs. Die vier C-Varianten wurden überdies bei jedem getesteten Grad gegen das klassische Produkt geprüft. Die verfügbaren Messungen berühren weder Konditionierung über ℝ noch die bestmögliche Schaltung. Die Vermutung „dichte ausgeschriebene Inverse“ ist **keine** bewiesene Ursachenanalyse.

**offen.** Nur theoretisch weiter: Suchen, ob der Reye-Anbau \(m\mapsto m+3\) eine tatsächlich wiederverwendbare Korrektur-Schnittstelle besitzt. Die bisherigen drei Werte 70, 89, 108 kosten je Stufe 19 Produkte und erhöhen damit den Überschuss über \(6m\) jeweils um eins. Kein Rang- oder Laufzeitstatus. Das separat gelieferte ZIP enthält Quellen, Prüfer und Rohzeiten; diese Notiz verändert das Repo nicht.


## Nachrechnung (Begleitchat)

**gerechnet.** Am 19.12. lief `pilot.py` aus dem ZIP (abgelegt in diesem Ordner, ohne die 89er-Kopie: ihre Terme stimmen mit der Repo-Datei bei ae8d46f überein, nur die Metadaten unterscheiden sich). Die Brent-Prüfung beider Schemata ist bestanden. Die Zählungen nach Greedy stimmen: Reye 50 + 273 + 851 = 1174 Additionen und 165 + 368 = 533 Skalierungen, die 90er-Kachelung 36 + 80 + 184 = 300 Additionen. Die Zeitmessungen sind nicht wiederholt.
