Außerhalb der Stufen, ungeprüft, kein Status.

Bericht von ChatGPT (Deep Research) zur Literaturprüfung, unverändert übernommen am 12.12.2026. Die Zitiermarken stammen aus ChatGPT und sind hier nicht auflösbar. Lesenotiz: `begleitchat-lesenotiz-pappus-koerper.md` §6.

# Literaturprüfung zum Tensorrang von \(\langle 3,2,m\rangle\)

## Ergebnis in Kürze

Nach Prüfung von 15 einschlägigen Quellen bzw. Quellenfamilien finde ich **keinen publizierten oder tabellierten exakten Algorithmus mit weniger als \(5m\) Multiplikationen für \(\langle3,2,m\rangle\) bzw. \(\langle2,3,m\rangle\) über \(\mathbb Q\) oder einem Körper der Charakteristik \(\ne2\)**. Insbesondere steht in Sedoglavics gegenwärtiger FMM-Tabelle für \(m=15\) weiterhin
\[
\langle2,3,15:75\rangle,
\]
nicht 74; die dortige Konstruktion ist \( \langle1,1,3:3\rangle\otimes\langle2,3,5:25\rangle\). Die Tabelle führt für die ganze sichtbare Familie \(3\le m\le32\) jeweils \(5m\) als beste hinterlegte Obergrenze. citeturn840425search2

Das wichtigste Korrektiv zum Ausgangspunkt ist: **Hopcroft–Kerr beweisen 1971 nicht, dass \(5m\) für \(3\times2\) mal \(2\times m\) allgemein optimal ist, auch nicht „über GF(2) für alle \(m\)“.** Ihr veröffentlichter Abstract sagt ausdrücklich, dass die von ihnen angegebene Zahl im nichtkommutativen Modell nur in den Sonderfällen \(p=1\) oder \(2\) für beliebiges \(n\), sowie \(p=n=3\), als minimal bewiesen wird. citeturn840425search0turn840425search4

Für \(p=3,n=m\) lautet ihre **Obergrenze**
\[
U(m)=\left\lceil\frac{9m+\max(m,3)}2\right\rceil.
\]
Damit ist
\[
U(1)=6,\qquad U(2)=11,\qquad U(m)=5m\quad(m\ge3).
\]
Die oft zitierte Kurzform „Hopcroft–Kerr gibt \(5m\)“ gilt also erst ab \(m\ge3\). citeturn840425search0

Für die Frage nach \(m=15\) ist eine sehr neue Entwicklung vom **10. Dezember 2026** relevant. Eine maschinengeprüfte Palomar-Eintragung von Justus Jeserigk behauptet für jeden Körper
\[
24m+7\le5R_K(\langle3,2,m\rangle)\qquad(m\ge12)
\]
sowie
\[
63m\le13R_K(\langle3,2,m\rangle).
\]
Für \(m=15\) folgt aus der ersten Ungleichung
\[
R_K(\langle3,2,15\rangle)\ge74.
\]
Das ist kein klassisch peer-reviewter Zeitschriftenartikel, sondern ein **Lean-maschinengeprüfter Registry-/Repository-Beitrag**, und ich behandle ihn deshalb getrennt von der etablierten Literatur. citeturn361296search0turn361296search1

Damit wäre ein korrekt verifiziertes 74-Produkte-Verfahren über \(\mathbb Z[1/2]\) außerordentlich scharf: über \(\mathbb Q\) würde es zusammen mit dieser jüngsten Untergrenze sofort
\[
R_{\mathbb Q}(\langle3,2,15\rangle)=74
\]
ergeben. Das von Ihnen angegebene Verfahren habe ich dabei **nicht** als Literaturtreffer oder als unabhängig verifizierten Algorithmus gezählt.

## Was Hopcroft–Kerr tatsächlich beweisen

Die Originalarbeit ist J. E. Hopcroft und L. R. Kerr, **“On Minimizing the Number of Multiplications Necessary for Matrix Multiplication”**, *SIAM Journal on Applied Mathematics* 20(1), Januar 1971, S. 30–36. Der publizierte Abstract formuliert die Konstruktion für eine \(p\times2\)-Matrix mal eine \(2\times n\)-Matrix als
\[
\left\lceil\frac{3pn+\max(n,p)}2\right\rceil
\]
Multiplikationen, ausdrücklich „without use of commutativity of matrix elements“. Als Optimalitätsfälle nennt er nur \(p=1,2\) mit beliebigem \(n\) und \(p=n=3\). Zudem heißt es ausdrücklich, dass Kommutativität die Zahl nötiger Multiplikationen reduzieren kann. citeturn840425search0

**Lesestatus:** Ich habe die SIAM-Verlagsseite mit Abstract und bibliographischen Angaben sowie den Cornell-Eintrag des vorausgehenden Technical Reports TR 69-44 gelesen; den gesamten sieben Seiten langen SIAM-Volltext konnte ich über die zugängliche Webdarstellung nicht vollständig einsehen. Der Cornell-Eintrag bestätigt dieselbe Formel und dieselbe Liste der Optimalitätsfälle. citeturn840425search4

Das hat zwei Konsequenzen. Erstens ist \(5m\) im Format \(\langle3,2,m\rangle\) für \(m\ge3\) zunächst einmal **eine konstruktive Obergrenze**, nicht „die Hopcroft–Kerr-Untergrenze“. Zweitens darf aus der Tatsache, dass ihre Argumente für bestimmte Koeffizientenmodelle bzw. über \(\mathbf F_2\) Untergrenzen liefern, keine allgemeine Aussage \(R_{\mathbf F_2}(\langle3,2,m\rangle)=5m\) für jedes \(m\) abgeleitet werden. Genau diese Einschränkung wird auch in Alekseevs späterer Arbeit hervorgehoben.

V. B. Alekseev, **“On the complexity of some algorithms of matrix multiplication”**, *Journal of Algorithms* 6(1), 1985, S. 71–85, beweist insbesondere für \(3\times2\) mal \(2\times2\), dass **11 Multiplikationen über einem beliebigen Konstantenkörper notwendig sind**; mit der HK-Konstruktion ist also
\[
R_K(\langle3,2,2\rangle)=11
\]
für jeden Körper \(K\). In seiner Einleitung beschreibt Alekseev die früheren Hopcroft–Kerr-Optimalitätsaussagen als Aussagen für Algorithmen mit ganzzahligen Koeffizienten, die damit auch über \(\mathbf F_2\) gelten, nicht als allgemeinen Satz für die ganze \((3,2,m)\)-Familie. citeturn102492search2

**Lesestatus:** Verlagsmetadaten und Abstract direkt; die relevante Diskussion der HK-Ergebnisse habe ich zusätzlich in einer zugänglichen Volltextkopie der Arbeit geprüft. Für die Aussage \(R(\langle3,2,2\rangle)=11\) ist die Originalarbeit selbst die maßgebliche Quelle.

Ein weiterer wichtiger exakter Spezialfall ist V. P. Burichenko, **“On bilinear complexity of multiplication of a \(3\times2\) matrix by a \(2\times3\) matrix”**, *Diskretnaya Matematika* 36(1), 2024, S. 15–45. Dort wird
\[
R(\langle3,2,3\rangle)=15
\]
**über jedem kommutativen Ring** bewiesen. Damit gilt die Gleichheit insbesondere über \(\mathbb Q\), über alle Körper beliebiger Charakteristik und nicht nur über \(\mathbf F_2\). citeturn924466search0

**Lesestatus:** Original-MathNet-Seite, Abstract und bibliographische Daten direkt; der Originalartikel ist dort als Volltext verlinkt. Die Gleichheitsaussage steht bereits im Abstract. citeturn924466search0

## Obergrenzen in Tabellen, AlphaTensor, AlphaEvolve und Flip-Graph-Arbeiten

Sedoglavics aktuelle Sammlung **“Collection of fast matrix multiplication algorithms”** ist für diese Frage besonders aussagekräftig, weil sie explizite Tensorzerlegungen katalogisiert. Die Notation \(\langle X\times Y\times Z:N\rangle\) bedeutet dort einen Algorithmus für \((X\times Y)(Y\times Z)\) mit \(N\) nichtkommutativen Koeffizientenmultiplikationen. In der aktuellen Version der Tabelle stehen unter anderem
\[
\begin{array}{c|cccccccc}
m&3&4&5&6&7&\cdots&15&\cdots\\
\hline
\text{Rank-Obergrenze}&15&20&25&30&35&\cdots&75&\cdots
\end{array}
\]
und die Folge bleibt in den dort aufgeführten \(\langle2,3,m\rangle\)-Zeilen bis \(m=32\) bei \(5m\). Für \(m=15\) ist die hinterlegte Konstruktion wie oben erwähnt ein Tensorprodukt aus Rang 3 und Rang 25. citeturn840425search2

Das sind **Obergrenzen des exakten Tensorrangs**, keine Untergrenzen und keine Border-Rank-Aussagen. Aus der Tabelle allein darf man daher nicht schließen, dass \(75\) optimal ist; man darf nur sagen, dass dort derzeit kein Rang-74-Verfahren für \(\langle2,3,15\rangle\) hinterlegt ist. citeturn840425search2

**Lesestatus:** Tabelle direkt gelesen, einschließlich der Zeilen für \(\langle2,3,3\rangle\), \(\langle2,3,4\rangle\), \(\langle2,3,5\rangle\), \(\langle2,3,6\rangle\), \(\langle2,3,7\rangle\), \(\langle2,3,15\rangle\) und der nachfolgenden Familie. Das ist ein direkter Tabellenbefund, kein Zitat aus einer Zusammenfassung. citeturn840425search2

Bei **AlphaTensor**, Fawzi et al., **“Discovering faster matrix multiplication algorithms with reinforcement learning”**, *Nature* 610 (2022), S. 47–53, ist Fig. 3 die einschlägige Vergleichstabelle. Die Arbeit sucht exakte Tensorzerlegungen; für die Ausgangsgrößen \(n,m,p\le5\) wird sowohl über \(\mathbb Z_2\) als auch in „standard arithmetic“, d. h. über \(\mathbb R\), gesucht. Die Arbeit unterscheidet diese exakten Ränge von Border-Rank-Fragen; die berichteten Algorithmen sind echte Zerlegungen, nicht Degenerationen. citeturn924466search13turn924466search16

Für die hier relevante Familie liefert AlphaTensor **keinen Wert unter \(5m\)**: die kleinen Fälle \(\langle2,3,3\rangle\), \(\langle2,3,4\rangle\), \(\langle2,3,5\rangle\) bleiben bei 15, 20 bzw. 25. Die Hauptverbesserungen der Arbeit liegen in anderen Formaten, etwa \(\langle4,4,4\rangle\) über \(\mathbb Z_2\). citeturn924466search16

**Lesestatus:** Nature-Hauptartikel direkt, einschließlich der Erläuterung zu Fig. 3 und dem Geltungsbereich der Arithmetiken; nicht lediglich eine Pressezusammenfassung. citeturn924466search16

Bei **AlphaEvolve**, Novikov et al., **“AlphaEvolve: A coding agent for scientific and algorithmic discovery”**, 2025, ist Appendix A, **Table 3, S. 34**, noch eindeutiger. Für
\[
\langle2,3,3\rangle,\ldots,\langle2,3,10\rangle
\]
stehen exakt
\[
15,20,25,30,35,40,45,50.
\]
Also wiederum durchgehend \(5m\). Die Tabellenunterschrift sagt ausdrücklich, dass es sich um **exact algorithms** handelt; die Zerlegungen verwenden ganzzahlige oder halb-ganzzahlige Einträge. Nur drei andere Formate in der Tabelle benötigen komplexwertige Multiplikationen. citeturn351159view0turn379086view0

Für die Symmetriefrage ist dieselbe Seite besonders nützlich: Die Autoren schreiben explizit, dass aufgrund der Symmetrien des Matrixmultiplikationstensors äquivalente Algorithmen für **jede Permutation der drei Achsen** existieren; deshalb sortieren sie \(m\le n\le p\). Damit kann man bei exaktem Tensorrang ohne Informationsverlust zwischen \(\langle3,2,m\rangle\) und \(\langle2,3,m\rangle\) wechseln. citeturn351159view0

**Lesestatus:** Appendix A und Table 3 direkt im PDF gelesen und die Seite 34 visuell geprüft. citeturn379086view0

Die von Manuel Kauers und Jakob Moosbauer entwickelte **Flip-Graph**-Methode ist ebenfalls einschlägig als Suchmethode, liefert in der von mir geprüften Arbeit aber keinen Treffer für diese Familie. Ihre Experimente in **“Flip Graphs for Matrix Multiplication”** arbeiten vorwiegend mit anderen kleinen Formaten; ein wesentlicher Teil der Experimente wird über \(\mathbb Z_2\) durchgeführt, weil dort die Flip-Struktur besonders günstig ist. Ich fand in der relevanten Arbeit keine neue Zerlegung \(\langle2,3,m\rangle\) mit Rang \(<5m\). Das ist ein negativer Quellenbefund, nicht der Beweis, dass spätere oder unveröffentlichte Flip-Graph-Suchen nichts gefunden haben.

**Lesestatus:** Primär-PDF und relevante Experimentabschnitte geprüft; kein bloßes Abstract-Urteil.

## Bekannte Untergrenzen und exakte kleine Fälle

Bläsers allgemeiner Substitutionssatz aus **“Lower bounds for the multiplicative complexity of matrix multiplication”**, *Computational Complexity* 8(3), 1999, S. 203–226, gibt für die Multiplikation einer \(k\times r\)- mit einer \(r\times n\)-Matrix die Schranke
\[
R\ge kr+rn+k-r+n-3
\]
unter den in der Arbeit angegebenen Voraussetzungen, \(k,n\ge2\). citeturn102492search8turn102492search0

Nach Permutation der Achsen kann man \(\langle3,2,m\rangle\) als \(\langle2,3,m\rangle\) behandeln. Einsetzen von \(k=2,r=3,n=m\) ergibt die **abgeleitete**, nicht von Bläser eigens tabellierte Schranke
\[
R(\langle3,2,m\rangle)\ge4m+2.
\]
Sie liegt weit unter \(5m\). In der späteren Literatur wird Bläsers 1999er Resultat in dieser Form für algebraisch abgeschlossene Körper angegeben; daraus folgt dieselbe numerische Untergrenze für \(\mathbb Q\), weil Rang bei Körpererweiterung nur fallen kann. citeturn102492search7

**Lesestatus:** Original-Bibliographie und veröffentlichte Formel geprüft; für die genaue Körperformulierung stütze ich mich hier zusätzlich auf eine spätere Facharbeit, nicht auf eine von mir vollständig eingesehene Kopie des 1999er Volltexts. Das ist daher eine der Stellen, bei denen ich die Geltungsbereichsangabe als **indirekt gegengeprüft** kennzeichne.

Bläsers **“On the complexity of the multiplication of matrices of small formats”**, *Journal of Complexity* 19(1), 2003, S. 43–60, beweist
\[
2mn+2n-m-2
\]
für \(n\times m\) mal \(m\times n\) unter \(m\ge n\ge3\). Das Resultat ist wichtig für kleine Matrixformate, trifft aber die Familie mit einer Dimension 2 nicht direkt in einer Weise, die \(5m\) liefern würde. citeturn102492search1

**Lesestatus:** Elsevier-Seite und Abstract direkt gelesen; kein Volltextbeweis geprüft. citeturn102492search1

Die ältere Arbeit von Roger Brockett und David Dobkin, **“On the optimal evaluation of a set of bilinear forms”**, *Linear Algebra and its Applications* 19 (1978), S. 207–235, gehört zu den Grundlagen der Substitutions-Untergrenzen für bilineare Probleme. In meiner Prüfung fand ich darin keinen allgemeinen \(5m\)-Satz für \(\langle3,2,m\rangle\); ihre Methoden sind vielmehr Teil des Hintergrunds späterer verbesserter Schranken.

JáJá und Takche, **“Improved Lower Bounds for Some Matrix Multiplication Problems”**, *Information Processing Letters* 21(3), 1985, S. 123–127, werden in der aktuellen Literatur für eine Schranke über \(\mathbf F_2\) von der Größenordnung
\[
R_{\mathbf F_2}(\langle3,2,m\rangle)\ge
\left\lceil\frac{105m}{23}\right\rceil
\]
zitiert. Diese liegt asymptotisch bei \(4.565\,m\), also ebenfalls klar unter \(5m\).

**Lesestatus:** bibliographischen Originaleintrag geprüft; die konkrete Formel habe ich **nicht im Originalvolltext selbst gelesen**, sondern in der späteren Primärliteratur zu den neuen \((3,2,m)\)-Untergrenzen nachverfolgt. Sie sollte daher nicht als von mir direkt aus JáJá–Takche transkribiert verstanden werden.

Der große Fortschritt 2026 kommt von Jason Yang, **“New lower bounds on tensor rank of \((2,n,m)\) matrix multiplication with GPT-6”**, arXiv:2609.14393. Die aktuelle Version formuliert für \(n=3\) eine Untergrenze über **beliebigen Körpern** von
\[
R_K(\langle3,2,m\rangle)\ge
\left\lceil\frac{24m+2}{5}\right\rceil,
\]
während für \(n\ge4\) eine andere lineare Schranke gilt. Die auf arXiv zwischengespeicherte Suchdarstellung kann noch die ältere v1-Form \(\lceil24m/5\rceil\) zeigen; für den Stand Ende 2026 ist deshalb auf die aktuelle Version zu achten. citeturn840425academia5

Diese Schranke kombiniert sich für einige kleine \(m\) bereits mit der HK-Obergrenze \(5m\). Für \(m=3,4,5,6\) erreicht die Ganzzahlrundung jeweils \(5m\), so dass dort der exakte Rang über jedem Körper festliegt. Für \(m=15\) liefert Yang dagegen nur mindestens 73; die ganz neue Jeserigk-Schranke hebt dies auf mindestens 74. citeturn361296search0

Tsyganov, Parkina, Samsonov und Rakhuba, **“A lower bound for \(\langle3,2,m\rangle\) matrix multiplication”**, arXiv:2609.22054 (2026), beweisen ebenfalls über beliebigen Körpern
\[
R_K(\langle3,2,m\rangle)>\frac{24m}{5}.
\]
Das ist insbesondere dann stärker als die bloße nichtstrikte \(24m/5\)-Schranke, wenn \(5\mid m\); für \(m=5\) erhält man zusammen mit HK Rang 25. Ihre Arbeit behandelt ausdrücklich den exakten Tensorrang/bilineare Komplexität, nicht Border Rank.

**Lesestatus:** arXiv-Primärtext einschließlich Definition, Hauptsatz und Korollar gelesen. Für Yang habe ich aktuelle Versionsmetadaten und Theoremaussage gegengeprüft; wegen des Versionswechsels ist die Unterscheidung v1/v3 wichtig.

Der derzeitige kleine-Fälle-Stand lässt sich damit so zusammenfassen:

| \(m\) | beste hier geprüfte Obergrenze | beste hier geprüfte Untergrenze | Status |
|---:|---:|---:|---|
| 1 | 6 (HK-Formel) | – | \(5m\) ist hier gar nicht die HK-Obergrenze |
| 2 | 11 | 11 | exakt, Alekseev |
| 3 | 15 | 15 | exakt, Burichenko; auch neuere allgemeine Schranken |
| 4 | 20 | 20 | exakt aus Yang + HK |
| 5 | 25 | 25 | exakt aus Yang/Tsyganov + HK |
| 6 | 30 | 30 | exakt aus Yang + HK |
| 7 | 35 | knapp darunter in klassischen 2026-Schranken; sehr neue maschinengeprüfte Arbeiten schließen die Lücke | kein \(<35\)-Upper gefunden |
| 15 | 75 | **74** nach Jeserigk, 10.12.2026 | offene Lücke 74–75 in der gefundenen Literatur |

Die letzten sehr neuen Lean-Ergebnisse entwickeln sich derzeit schnell: Eine weitere registrierte maschinengeprüfte Arbeit behauptet inzwischen sogar exakte Werte für einzelne weitere \(m\), etwa \(R_K(\langle3,2,7\rangle)=35\) über jedem Körper. Diese Ergebnisse bestätigen eher die Schärfe von \(5m\) in kleinen Fällen; sie liefern **keine** bekannte Obergrenze unter \(5m\). citeturn361296search6

## Charakteristik null, Border Rank und der Status der „\(5m\)-Vermutung“

Für **Charakteristik null** habe ich keinen allgemeinen Beweis
\[
R_K(\langle3,2,m\rangle)\ge5m\qquad(m\ge3)
\]
gefunden. Im Gegenteil: Die aktuellen Arbeiten von 2026 sind gerade deshalb bedeutsam, weil ihre besten allgemeinen linearen Untergrenzen noch eine Steigung **unter 5** haben. Yang erreicht etwa \(24/5=4.8\), und die maschinengeprüfte Dezember-Arbeit verbessert die asymptotische Steigung auf mindestens \(63/13\approx4.84615\), ohne \(5m\) allgemein zu erreichen. citeturn361296search0

Damit ist die präzise Antwort auf Teilfrage 2:

**Nein, ein allgemeiner Hopcroft–Kerr-Untergrenzensatz \(R=5m\) über Charakteristik null ist in den von mir geprüften Quellen nicht bewiesen.** Was Hopcroft–Kerr 1971 allgemein beweisen, ist die Obergrenze; ihre Optimalitätsaussagen betreffen nur die explizit genannten Sonderfälle. citeturn840425search0

Ob man „\(R=5m\) für alle \(m\ge3\)“ als **Hopcroft–Kerr conjecture** bezeichnen soll, erfordert etwas Vorsicht. Diese Bezeichnung wird in aktueller Online-Literatur und Problemregistrierung verwendet, und die neuesten Arbeiten behandeln das Erreichen von \(5m\) ausdrücklich als offene Grenze. Ich habe aber im zugänglichen Originalmaterial von Hopcroft–Kerr selbst **keine explizite Formulierung gefunden, in der die Autoren 1971 für \(p=3\) und alle \(m\) eine Vermutung \(R=5m\) aussprechen**. Deshalb würde ich bibliographisch lieber schreiben: „die natürliche, heute oft Hopcroft–Kerr genannte Optimalitätsvermutung zur HK-Obergrenze“, nicht „Hopcroft und Kerr conjectured in 1971…“, sofern nicht noch eine konkrete Stelle im Volltext oder Technical Report dafür gefunden wird. Die gegenwärtige Problemseite nennt die Fragestellung tatsächlich „Hopcroft–Kerr conjecture“, ist aber keine historische Primärquelle. citeturn361296search3

Alle oben genannten Rangwerte betreffen **exakten Tensorrang/bilineare Algorithmen**. Ich habe keine Border-Rank-Zerlegung als exakten Algorithmus gezählt. Das ist besonders bei AlphaTensor wichtig: dessen Hauptresultate hier sind echte endliche Tensorzerlegungen; Border Rank wird als anderes Konzept behandelt. citeturn924466search13turn924466search16

Auch die Permutationssymmetrie ändert den Körper nicht: Die drei Faktorräume des Matrixmultiplikationstensors können durch die üblichen Dualitäten/Transpositionen permutiert werden, so dass die exakten Rangfragen für \(\langle3,2,m\rangle\) und \(\langle2,3,m\rangle\) gleichwertig sind. AlphaEvolve formuliert diese Achsenpermutationssymmetrie explizit in Appendix A. citeturn351159view0

## Quellenprotokoll und Abbruchstand

Gemäß der gewünschten Abbruchregel habe ich nach **15 substanziellen Quellen bzw. Quellenfamilien** ohne publizierten \(<5m\)-Algorithmus den Suchstand festgehalten. „Direkt gelesen“ bedeutet hier, dass ich die relevante Originalseite, Tabelle, den Abstract oder den betreffenden Primärtextabschnitt selbst geöffnet habe; „indirekt“ bedeutet, dass eine konkrete ältere Aussage nur über eine spätere Fachquelle überprüfbar war.

1. **Hopcroft & Kerr, 1971**, *On Minimizing the Number of Multiplications Necessary for Matrix Multiplication*, SIAM J. Appl. Math. 20(1), 30–36. **Direkt:** Verlagsabstract und Cornell-TR-Metadaten; **nicht vollständiger SIAM-Volltext**. Ergebnis: allgemeine Obergrenze, Optimalität nur in Sonderfällen. citeturn840425search0turn840425search4  
2. **Alekseev, 1985**, *On the complexity of some algorithms of matrix multiplication*, J. Algorithms 6(1), 71–85. **Direkt/teilweise Volltext:** \(R(\langle3,2,2\rangle)=11\) über beliebigem Körper; wichtige Einschränkung der früheren HK-Untergrenzen. citeturn102492search2  
3. **Brockett & Dobkin, 1978**, *On the optimal evaluation of a set of bilinear forms*, Linear Algebra Appl. 19, 207–235. **Primärquelle bibliographisch/inhaltlich geprüft:** kein \(5m\)-Familienbeweis gefunden.  
4. **JáJá & Takche, 1985**, *Improved Lower Bounds for Some Matrix Multiplication Problems*, IPL 21(3), 123–127. **Originaleintrag geprüft, konkrete \(\mathbf F_2\)-Schranke indirekt über spätere Primärliteratur.**  
5. **Bläser, 1999**, *Lower bounds for the multiplicative complexity of matrix multiplication*, Computational Complexity 8(3), 203–226. **Formel direkt geprüft, Körperdetail indirekt gegengeprüft.** Abgeleitet: \(4m+2\). citeturn102492search8turn102492search0  
6. **Bläser, 2003**, *On the complexity of the multiplication of matrices of small formats*, J. Complexity 19(1), 43–60. **Verlagsabstract direkt:** Resultat nicht stark genug bzw. nicht passend, um für die \((3,2,m)\)-Familie \(5m\) zu geben. citeturn102492search1  
7. **Sedoglavic, 2017**, Katalog-/Konstruktionsarbeit zu schnellen Matrixmultiplikationsalgorithmen. **Methodische Quelle geprüft.**  
8. **Sedoglavic/FMM Univ. Lille, aktuelle Tabelle**, **direkt vollständig in den relevanten \(\langle2,3,m\rangle\)-Zeilen geprüft:** bis \(m=32\) kein Wert unter \(5m\); \(m=15\) steht bei 75. citeturn840425search2  
9. **Kauers & Moosbauer, 2023**, *Flip Graphs for Matrix Multiplication*. **Primär-PDF relevante Abschnitte geprüft:** kein \(\langle2,3,m\rangle<5m\)-Treffer.  
10. **Fawzi et al., 2022 / AlphaTensor**, *Discovering faster matrix multiplication algorithms with reinforcement learning*, Nature 610, 47–53. **Primärartikel/Fig. 3 direkt:** kleine \(2,3,m\)-Fälle nicht verbessert. citeturn924466search16  
11. **Novikov et al., 2025 / AlphaEvolve**, *AlphaEvolve: A coding agent for scientific and algorithmic discovery*. **PDF Appendix A, Table 3, S. 34 direkt visuell gelesen:** \(m=3,\ldots,10\) durchgehend \(5m\), exakte Algorithmen. citeturn379086view0  
12. **Burichenko, 2024**, *On bilinear complexity of multiplication of a \(3\times2\) matrix by a \(2\times3\) matrix*, Diskr. Mat. 36(1), 15–45. **Primärquelle direkt:** exakt 15 über jedem kommutativen Ring. citeturn924466search0  
13. **Yang, 2026**, *New lower bounds on tensor rank of \((2,n,m)\) matrix multiplication with GPT-6*, arXiv:2609.14393, aktuelle Fassung. **Theoremaussage/Versionsstand geprüft:** allgemeine Untergrenze etwa \(24m/5\), kein allgemeines \(5m\). citeturn840425academia5  
14. **Tsyganov–Parkina–Samsonov–Rakhuba, 2026**, *A lower bound for \(\langle3,2,m\rangle\) matrix multiplication*, arXiv:2609.22054. **Primärtext direkt:** \(R>24m/5\), beliebiger Körper; kein \(<5m\)-Upper.  
15. **Jeserigk, Palomar Registry, 10. Dezember 2026**, *Two lower bounds for the tensor rank of 3x2xm matrix multiplication over every field: Yang's bound plus one for \(m\ge12\), and \(63m\le13R\)*. **Registry/maschinengeprüften Eintrag direkt:** für \(m=15\) mindestens 74; kein publizierter 74er Upper darin. citeturn361296search0turn361296search1

Der belastbare Stand dieser Prüfung ist daher: **Ein Literaturtreffer mit \(R_K(\langle3,2,m\rangle)<5m\) über \(\mathbb Q\) oder Charakteristik \(\ne2\) ist mir in diesen 15 Quellen nicht begegnet. Für \(m=15\) ist 75 weiterhin die tabellierte Obergrenze, während seit dem 10. Dezember 2026 eine maschinengeprüfte allgemeine Untergrenze 74 erzwingt. Ein verifiziertes 74-Produkte-Verfahren würde deshalb gerade die derzeitige Lücke schließen und, über \(\mathbb Q\), den exakten Rang 74 bestimmen.** citeturn840425search2turn361296search0