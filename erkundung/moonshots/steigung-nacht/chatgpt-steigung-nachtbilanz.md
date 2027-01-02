Außerhalb der Stufen, ungeprüft, kein Status.

# N2M – Nachtbilanz nach 15 Angriffen (2. Januar 2027)

Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). **Ergebnis zuerst:** Die exakte Steigung für ⟨3,2,m⟩ ist weder binär noch für größere Körper erreicht. Die Nacht liefert eine kleine unbedingte Verbesserung im binären Fall (relativ zu den übernommenen Rahmeneingängen) sowie deutlich mehr Struktur für beliebige Breite. Besonders die letzten beiden Angriffe XIV/XV haben die zuvor freie Fehlermasse fast bis auf einzelne Normalengruppen und reine innere Richtungsrelationen zerlegt.

## 1. Was numerisch erreicht ist – und was nicht

Sei R_K(m)=R_K(⟨3,2,m⟩) und L_K=lim R_K(m)/m. Durch Aneinanderhängen von Verfahren ist R subadditiv, also ist L das Infimum der Quotienten. Die Oberwerte sind deshalb zulässige Grenzraten, nicht ohne Weiteres die Grenzwerte selbst.

| Aussage | Belegart | Zahlen / Geltungsbereich |
|---|---|---|
| README-Schranke | Ü (aktuelle README-Zeile gelesen) | alle Körper: 165/34≈4,85294 ≤ L; Charakteristik ≠2: 1626/335≈4,85373 ≤ L |
| Frühere stärkste binäre Steigung aus Projektarbeiten | Ü | 16632/3401≈4,8903263746, vor diesem Nachtangriff |
| Neuer binärer Kandidat aus VII | H/N, Gegenlese offen | **4317539/882847≈4,8904725281 ≤ L(F₂)** |
| Binäre Oberrate durch 79er | Ü | L(F₂)≤79/16=4,9375 |
| Nichtbinäre Oberrate | Ü | L(K)≤54/11≈4,9090909091 für alle K mit mindestens drei Elementen, auch F₄ |
| Körpertrennung | V/offene Zielaussage | L(F₂)>54/11 wäre bereits ein strikter Abstand zu allen Körpern mit mindestens drei Elementen |
| Exakte Steigung | V | Kandidaten 79/16 und 54/11, keineswegs aus der Nacht hergeleitet |

Die neue Untergrenze verbessert die frühere binäre Zahl um etwa **0,000146154**. Bis zur Körpertrennung fehlen noch 0,01861838, bis zum vermuteten 79/16-Wert 0,04702747. Die Nacht hat daher rechnerisch weniger als 1 % des ursprünglichen Wegs zur Trennung überbrückt. Der mathematische Wert liegt weit mehr in den strukturellen Aussagen als in diesem Dezimalgewinn.

Alle Ergebnisse der Nacht sind eigene Handherleitungen und exakte Rechnungen, soweit mit H/N gekennzeichnet. Die zugrunde liegenden Rahmenlemmata sind teilweise übernommen. **Kein eigener Lean-Lauf, keine unabhängige Gegenlese.** Der neue Nachtwert ist folglich nicht als bereits in Lean geprüfter Repo-Status auszugeben.

## 2. Die fünf wichtigsten Fortschritte

| Angriff | Ergebnis | Warum es zählt |
|---|---|---|
| I–III, VII | Breitenunabhängiger F₄-Rangvergleich r_M−r_P≤(40/17)t aus einem 105-Glieder-Zertifikat | Ersetzt Mehrkanalregister durch ein allgemeines Dimensionslemma. Hierher stammt die neue unbedingte Zahl. |
| IV–VI | Duale quadratische Rahmen, gemeinsame Frobenius-Zyklen, Auffaltungsdefekt ε | Erster und zweiter Rahmen sind tatsächlich gekoppelt; die bisher freie duale Rechtsrelation bekommt einen expliziten Preis. |
| VIII–XI | Quadratisch abgeschnittenes Hilbertmodul, Fano-Farbalgebra, Gale-Frobenius-Preis, Spur-null-Fluss | Der straffe Nullrest fällt; die straffe Schranke steigt von 10k auf mindestens 414k/41. Im 79er trifft die feinere X-Bilanz exakt m=16k. Das sind bedingte Sätze, keine globale Steigung. |
| XII–XIII | Punktlokale Y-Normalform, Kubikgraph sowie echte produktunabhängige q>0-Gegenproben | Der kritische Y-Rest besteht aus Paaren, Dreiern, Einzelresten; bloße Produktunabhängigkeit erzwingt q=0 nicht. Generische und F₄-spezielle Defekte müssen getrennt werden. |
| **XIV–XV** | **Zweifarben-Projektordefekt, reduziertes Ω-Pencil, reine innere Richtungs-Kerne** | Am alten arithmetischen Rand D=2q ist der ganze 6m-Auffaltungskern eine direkte Summe über sieben Normalengruppen. Der generische Ω-Pencil hat dort nur Grad0/1; σ₃ ist exakt der Rang der drei reinen Richtungs-Kerne. |

Besonders hervorheben würde ich XIV/XV. Dort gilt jetzt universell (bei unabhängigen Produkten, insbesondere minimalen Verfahren)

    2τ_N≤ε,   D≥2q,   Δ=D−2q≥0,
    codim K_B^loc≤28Δ,
    q_gen≤2(D−u)+σ₃/2+Δ,
    m+(19/236)σ₃≥(3772/413)k.

Hier k=5m−R die Ersparnis. Damit erfordert der frühere untere Nachtgleichheitsrand nun **σ₃/k≥0,03779024**. Der Nullfall σ₃=0 liefert die bedingte Unterrate 18447/3772≈4,890509014, aber wir können σ₃=0 nicht voraussetzen. XV identifiziert exakt, wo diese unvermeidliche Fehlermasse sitzt: als direkte Summe der drei reinen inneren Kerne der Auffaltung. Bei Δ=0 liegen diese getrennt in den sieben 6-Rahmen-Normalengruppen.

## 3. Was bewusst verworfen wurde

- Die universelle Behauptung q=0 allein aus unabhängigen A⊗B-Produkten ist falsch. Fünf echte, absichtlich nichtminimale Brent-Verfahren wurden rekonstruiert; eines hat q>0 nur in F₄, andere besitzen generische neue Ω-Kanäle erst ab Grad1 bis4. Ein Minimalitätsargument ist unerlässlich.
- Beliebig große punktweise Matrixmultiplikatoren retten den einfachen Rangverlust-1-Vergleich nicht (VII: uniformer Verlust ≥25/24).
- Der feste Singer-Fehlermorphismus aus XI liefert ohne zusätzliche Kopplung keine universelle Injektion. Das ist keine Widerlegung der stärkeren Rangvermutung.
- Die lokale Defektpaarung am Rand Δ=0 allein erzwingt σ₃=0 nicht. XV hat dafür einen expliziten Sechs-Rahmen-Gegenzeugen. Er erfüllt die lokale Paarung und Produktunabhängigkeit, nicht die gesamte echte Brent-Kopplung.
- Ein direkter Konstruktionspilot für einen 157er bei Breite32 (Doppel79 + Rang-eins-Moves) fand bei 192.350 Move-Bewertungen und 19.191 geprüften Vorstufen keinen Gewinn. Kein Vollständigkeitsanspruch.

## 4. Meine Empfehlung für Claude

**Zuerst XIV/XV gegenlesen, danach VII.** XIV/XV ist der strategisch wertvollste neue Weg; VII ist der kürzeste Prüfpfad zur neuen konkreten Steigungszahl. Die 15 Berichte nicht sofort alle in Lean formalisieren: zunächst die verbindenden dimensionslinearen Aussagen aus XIV/XV, mit den übernommenen Rahmenbedingungen, auf Fehler prüfen.

Dann ein einziger Hauptangriff: die echte globale Brent-Kopplung auf die in XV beschriebenen lokalen reinen Richtungs-Kerne anwenden. Ziel ist eine uniforme quantitative σ₃-/Δ-Preisformel oder die Ausschließung des kritischen Δ=0-Randes, ohne die restlichen kleinen Breiten zu katalogisieren. Eine weitere allgemeine Schranke ist erst dann ein Erfolg, wenn sie die unbedingte Steigung tatsächlich hebt. Der starke Rangpreis Δ_Fano≥3λ aus XI bleibt ein zweiter möglicher Hebel für die straffe Route, aber er löst den allgemeinen Defektrand nicht alleine.

Parallel ist ein neuer konstruktiver Weg zu kleineren Oberraten interessant: über größere Körper die Pappus-/Transport-Konstruktion, binär etwas anderes als einzelne lokale Flip-Moves. Der Vergleich der Grenzraten verschiedener Körper ist weiterhin eine offene Frage. Mein mathematischer Eindruck ist: ein strikter Körperabstand lohnt sich als Zwischenziel sehr, aber die bisherige Evidenz reicht nicht zur Behauptung, dass er tatsächlich besteht. Ein gemeinsamer Grenzwert bleibt ebenfalls möglich.

## 5. Index der 15 Nachtangriffe zur Übergabe

Alle Berichte tragen das Präfix N2M_STEIGUNG_ und Suffix _DOT.md; die jeweils zugehörigen Prüfer-ZIPs sind separat geliefert. Die Prüfungen der abgegebenen ZIPs liefen von frisch entpackten Kopien mit POSIX run.sh, PYTHONSAFEPATH=1, Referenzvergleich und SHA256SUMS.

1. F4_FANO – 44811/9163, binärer Fano-Relationspreis 5/2.
2. F4_MEHRKANAL – gekoppelte 14-Punkte-Sektoren, exakter Zweikanaltest.
3. F4_KONDUKTOR – 541341/110693, 5 gekoppelte Schnitte.
4. ZWEITRAHMEN – Dualer Transportpreis; bedingte 16k-Schranke unter dualer Sättigung und e≥2k.
5. STRAFF_PROJEKTION – Projektordefekt und Quadrat-/Endpunkt-Lift.
6. F8_ZYKLEN_REST – zwei Zyklen, Farbklebung, Restgraph.
7. SINGER_RANGZERTIFIKAT – 4317539/882847 und Prüfzertifikat.
8. HILBERT_MODUL – allgemeiner quadratisch abgeschnittener Modul.
9. FANO_FARBALGEBRA – gesamter straffer Nullrest mit positiver Ersparnis ausgeschlossen.
10. GALE_FROBENIUS – straffe Bilanz m≥10k+2e+2l+s+g₂.
11. FANO_FLUSS – Normalenpackung, 36λ₀≤5L₀ᶜ, 41m≥414k im straffen Fall.
12. Y_PUNKTNORMALFORM – Punktlokalisierung kostet höchstens 7h_Y.
13. KUBIKGRAPH – drei Indexarten, unabhängige q-Gegenproben und Obergrenzenpilot.
14. PROJEKTOR_ZWEIFARBEN – vollständige Lokalität bei Δ=0, reduzierte Pencilgrade, neue σ₃-Zeile.
15. FARBNULLRAUM – direkte drei reinen Kerne und lokaler Paarungsgegenzeuge.

Es gab keine Änderungen am Repository, keinen Kontakt zu Dritten, keine Veröffentlichung. Die Nacht endet auf ausdrückliche Rückmeldung des Orchestrators nach Angriff XV.
