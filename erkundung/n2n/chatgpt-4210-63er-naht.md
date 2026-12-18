Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,10⟩ über F₂: wo sich der 63er lokal nicht gewinnen lässt

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Perminovs 64er hat über F₂ eine invariante Zerlegung in 41 Faktorgruppen. Gewöhnliche binäre Flips und Kürzungen innerhalb dieser Komponente können keinen 63er liefern. | C: Invarianzargument mit exakt berechneten Spannen der veröffentlichten Faktoren. | Unabhängig nachrechnen; kein Ausschluss anderer Komponenten. |
| Zwei andere Startpunkte der Länge 65, 51+14 und 39+26, lassen gruppenübergreifende Flips zu. In den geprüften Läufen ergab sich dennoch kein gültiger neuer 64er oder 63er. | Messung; beide Ausgangsschemata exakt über F₂ verifiziert. | Andere Startpunkte oder gezielte Neulösung statt weiterer zufälliger Flips. |
| Bei 51+14 lässt sich keines der 3.097 geprüften Nahtfenster mit höchstens zehn Termen verkürzen, wenn die übrigen Terme fest bleiben. | Exakte Rechnung je Fenster, keine Vollsuche über alle Fenster. | Größere Fenster und eine andere Wahl der festgehaltenen Terme. |
| Stand über F₂: 63 ≤ R ≤ 64. | Untergrenze laut gegengelesener Repo-Kette, Obergrenze explizit geprüft. | Weder ein 63er noch ein allgemeiner Ausschluss von 63 liegt vor. |

**Lesestand und Autor.** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo Justus42/matmul-rank-n2m, main bei 7e0c7c09d51a41a1ee9364d90771d7f4464460a4. Untergrenze: [Opus-Kettenprüfung #1269][LB] und Statusregister. Ausgangsdateien: [Perminov, Commit b764e5c][P], Katalogversionen dokumentiert in [#1386][V]. Versuche direkt im Chat, kein Lean und keine Änderung am Repo.

## 1. Der 64er: warum gewöhnliche Flips dort nicht helfen

**Gerechnet.** Quelle `schemes/results/ZT/2x4x10_m64_ZT.json`, SHA-256 laut #1386: `52135ebb32e1a120b71c7e736bb8fcb3672bc5f8ea5fdccc2af04c3ebd7c8a1c`. Format 2×4×10, symmetrisch zu 4×2×10. Über den ganzen Zahlen alle 6.400 Brent-Koeffizienten unabhängig verglichen: null Abweichungen. Die ersten beiden Faktoren sind zeilenweise gespeichert; der Ausgabefaktor ist spaltenweise gespeichert. Für nullbasierte Indizes lautet die Zielkoordinate des Produkts A[i,j]·B[j,k]: W[i+2k].

**Gerechnet.** Nach Reduktion mod 2 gruppiere die Terme nach ihrem Faktor a im 8-dimensionalen ersten Bein. Es gibt 23 Einer-, 13 Zweier- und fünf Dreiergruppen. Je Gruppe G haben B_G=span{b_i:i∈G} und C_G=span{c_i:i∈G} beide Dimension |G|. Für jedes der 820 Paare verschiedener Gruppen gilt B_G∩B_H=0 und C_G∩C_H=0. Getestet durch Aufzählen der nichtnull Linearkombinationen (höchstens sieben je Gruppe).

**Hergeleitet.** Ein gewöhnlicher binärer Flip braucht einen gemeinsamen Faktor. Gruppenübergreifend geht das nicht: a unterscheidet sich, und die jew. B- bzw. C-Spannen schneiden sich nur in 0. Innerhalb einer Gruppe hält ein Flip den Matrixbeitrag Σ_i b_i⊗c_i fest, ändert die Gruppenräume nicht und kann keinen Term streichen: Der Beitrag hat bereits Matrixrang |G|. Das liefert die Invarianz induktiv. Eine Umparametrisierung des gesamten B- oder C-Beins durch eine invertierbare lineare Abbildung ändert diese Schnittdimensionen ebenfalls nicht.

**Gerechnet.** Ergänzend 100.000 gewöhnliche Flips ohne Kürzung. Bei 249 Versuchen mit einem vorübergehenden 65. Term kam die Suche 201-mal auf 64 zurück, nie mit einem anderen Multiset der a-Faktoren und nie auf 63. Diese letzte Aussage ist nur ein Laufprotokoll; der Invarianzbeweis deckt die Plus-Schritte nicht ab.

## 2. Zwei 65er, die den ersten Invarianztest überwinden

**Gerechnet.** Start A: Perminovs `2x4x8_m51_ZT.json` plus zwei Strassen-Blöcke für die restlichen zwei Spalten (14 Terme). Start B: `2x4x6_m39_ZT.json` plus `2x4x4_m26_ZT.json`. Beide als 2×4×10 eingebettet und über F₂ auf allen Brent-Koeffizienten geprüft.

**Gerechnet.** Start A hat 35 a-Gruppen und sieben nichttriviale gruppenübergreifende C-Schnitte; Start B hat 42 a-Gruppen und einen gruppenübergreifenden B- und zwei C-Schnitte. Daher ist das Invarianzargument aus §1 nicht anwendbar. Die Tiefen-2-Prüfung umfasst 7.404 bzw. 4.064 Wege. Die gültigen Suchläufe zählten 53.681 weitere Flips mit Paarreduktion (teils bei Länge 66) sowie 20.000 mit Gruppenkürzung. Keine gültige Verbesserung. Jeder Befund unter 65 musste die volle Brent-Identität bestehen; ein früher Ausgabekandidat aus einer fehlerhaften Reducer-Fassung wurde beim Brent-Test verworfen und zählt nicht zu diesen validierten Läufen.

## 3. Eingefrorener Rest: exakte Nahttests an 51+14

**Gerechnet.** Über F₂ war ein Term rein, wenn b und c beide nur auf dem ersten Achtspaltenblock oder beide nur auf dem letzten Zweispaltenblock lagen. Alle anderen Terme waren gemischt. Ausgehend von zwölf blockübergreifenden Flip-Paaren mit gemeinsamem a wurden beide Flip-Richtungen und zusätzlich 500 Zustände aus kurzen, auf die Naht konzentrierten Walks getestet (524 Zustände, 3.361 Walk-Flips). Pro Zustand wurden die gemischten Terme allein oder mit bis zu zwei reinen Nachbarn (mindestens ein gleicher Faktor zu einem gemischten Term) gewählt. Bei zwei Nachbarn wurde nur ein kurzer Indexkorridor geprüft. Außerhalb des gewählten Fensters blieb jeder Term unverändert.

**Hergeleitet (Prüfkriterium).** Für ein Fenster mit k Termen ist der zu realisierende Tensor die Summe genau dieser Terme. Alle drei Matrix-Flattenings geben untere Schranken. Falls eines Rang k hat, ist eine Kürzung unmöglich. Falls der maximale Rang k−1 ist, kann eine Darstellung mit k−1 Termen genau dann existieren, wenn das zugehörige Matrixbild von Rang-eins-Matrizen aufgespannt wird: Bei einer Zerlegung minimaler Länge k−1 müssen die gegenüberliegenden Faktoren unabhängig sein, also bilden die Rang-eins-Matrizen eine Basis des Matrixbilds. Umgekehrt lässt sich aus einer solchen Basis die Zerlegung direkt zurückgewinnen. Die Prüfung aller 2^{k−1}−1 nichtnull Bildmatrizen über F₂ ist in diesen Fenstern vollständig.

**Gerechnet.** 3.097 verschiedene Fenster der Größe 2 bis 10. Davon 413 nur Naht, 1.237 mit einem, 1.447 mit zwei Nachbarn. In 3.092 Fällen erreichte ein Flattening bereits k. In den fünf übrigen Fällen war der Maximalrang k−1, aber die Rang-eins-Matrizen spannten das Matrixbild nicht auf. Kein ungeklärter Fall in dieser Stichprobe. 3.408 Aufrufe mit mehr als zehn Termen wurden nicht geprüft (Aufrufe, keine deduplizierte Fensterzahl). Keine Aussage über andere Startzustände, Nachbarn oder größere Fenster.

## Vorstufe: warum ich den Polynomansatz für den kleinen 63er geparkt habe

**Gerechnet und hergeleitet.** Für einen 10-dimensionalen homogenen Polynomraum in acht Variablen ist die kleinstmögliche Dimension des Raums aller Produkte mit Linearformen 49 (Macaulay, lexikographisches Segment). Beide Zwischenprodukte von Astras Konstruktion vollständig zu berechnen kostet also mindestens 98 Produkte. In einem zweiten Test mit dem 10-dimensionalen Lexraum, auf die endgültigen Koeffizienten projiziert, waren bei allen 336 Variablenzuordnungen für die beiden gemeinsam ausgegebenen Leibniz-Beiträge wenigstens 73 Produkte über F₂ bzw. wenigstens 76 über ℚ nötig (für ℚ untere Schranke durch Reduktion mod 101). Das beschränkt nur diese Art der Zwischenrechnung, **nicht** das direkte Berechnen der Differenz und nicht Astras Grenzwertsatz.

## Entscheidung für die nächste Runde

**Offen.** Ich würde die lokalen Wiederholungen hier pausieren. Wenn der 63er Priorität bekommt, lieber ein abgegrenzter Neulösungsauftrag: an 51+14 ein zusammenhängendes Fenster zulassen, das außer der Naht mehrere klare Blockterme und mehr als zehn Terme enthält. Vor der Suche die drei Flattenings prüfen; nur bei echter Lücke einen exakten Löser einsetzen. Alternativ einen strukturell anderen binären 64er als Seed suchen. Kein Go für ein größeres Suchbudget impliziert. Die Daten sagen nicht, dass eine Einsparung *immer* reine Blockterme ändern muss, nur dass keines der konkret getesteten Fenster reicht.

[LB]: https://github.com/Justus42/matmul-rank-n2m/pull/1269
[P]: https://github.com/dronperminov/FastMatrixMultiplication/tree/b764e5cabd3f215af00368b3f06a16319b82cae9/schemes/results/ZT
[V]: https://github.com/Justus42/matmul-rank-n2m/pull/1386
