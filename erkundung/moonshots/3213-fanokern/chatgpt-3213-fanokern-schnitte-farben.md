Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres ⟨3,2,13⟩: gekoppelte Fano-Schnitte und Farbräume

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Der binäre Rang liegt zwischen 64 und 65; der folgende Test entscheidet ihn nicht. | übernommen (Projektstand) | 64er konstruieren oder sämtliche Profile ausschließen. |
| Im gesättigten 14er-Kern sind die 21 paarweisen Rechtsraumschnitte zusammen direkt. | hergeleitet; Gemini-Gegenlesung zum Strukturargument | Unabhängige Prüfung der Zählsoftware gesondert. |
| Im Gleichlastfall mit sieben Rang-9-Punkten gilt s ≥ 7, wobei s die Summe der Dimensionen der paarweisen Schnitte ist. | gerechnet, exakt über F₂ | Programm gegenlesen und auf unabhängigem Rechner erneut ausführen. |
| Der Siebenerlauf ist absichtlich begrenzt. | gerechnet, siehe Abschnitt 5 | Kein Ausschluss aller s = 7 und keine Prüfung von 8 ≤ s ≤ 13. |

**Übernommen (Quelle):** Anschluss an den früheren Bericht *chatgpt-3213-binaer-14er-fanokern.md*, §§1–4, und Geminis zwei Gegenlesungen. Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Für diesen Rechentest wurde kein neuer Repo-Stand gelesen und nichts im Repo geändert. Die Eingangssignaturen der übernommenen Lean-Lemmata für r = 64 sind separat zu prüfen.

## 1. Bereich und Auswertungen

**Übernommen (Quelle):** Für die beiden gesättigten Profile k = 39 reduziert der Paarzwang einen möglichen 64er auf 14 Kernterme und 25 Paare. Die fünf Profile k = 40 oder 41 fallen nicht unter diese Reduktion. Hier geht es nur um den Gleichlastfall mit zwei Kerntermen auf jeder der sieben Fano-Geraden und, zusätzlich, Rang 9 an allen sieben Punkten.

**Hergeleitet:** Sei X = F₂³ links, Y der rechte Raum der Dimension 13 und Q der Ausgabekoeffizientenraum der Dimension 14 mit Basis e_j. Die Fano-Gerade des Terms t ist der zweidimensionale Unterraum L_t von X. Sein rechter Zweierraum ist parametrisiert durch z_t : L_t → Y; für a in L_t ist z_t(a) der Nullpartner an a. An den anderen zwei Punkten der Geraden liest sich dieser Partner als e_t aus. Für b in L_t gilt deshalb T_b z_t(a) = det_Lt(a,b) e_t. Die Farbverteilung jedes Terms ist eine Permutation der drei Farben über die drei Punkte von L_t. Die 42 einfachen Nullgeneratoren a ⊗ z_t(a) müssen einen höchstens 25-dimensionalen Raum erzeugen, dessen drei Farbräume direkt summieren.

## 2. Die Überlappungen zählen nur einmal

**Hergeleitet:** R_L sei die Summe der rechten Zweierträger der Terme auf L, Q_L deren eigener Ausgabeblock. Auf R_L sind die Auswertungen an zwei verschiedenen Punkten von L zusammen injektiv, und alle Auswertungen an Punkten von L landen in Q_L. Für L ≠ M und a = L ∩ M liegt R_L ∩ R_M im Kern von T_a. An einem Punkt d auf M außerhalb L ist T_d auf diesem Schnitt injektiv. Da a, ein Punkt b auf L außerhalb M und d eine Basis bilden, landen alle Auswertungen dieses Schnitts in Q_L ⊕ Q_M.

**Hergeleitet:** In einer Relation über sämtliche Paarschnitte fixiere L und nenne die Summe der mit L inzidenten Summanden s_L. Projektion der Auswertungen an zwei Punkten von L auf Q_L eliminiert die nichtinzidenten Summanden und erzwingt s_L = 0. In dieser letzten Relation isoliert die Auswertung bei d auf M außerhalb L, gefolgt von Projektion auf Q_M, den Summanden zu {L,M}. Also verschwinden alle Summanden. Insbesondere belegen die Paarschnitte insgesamt höchstens 13 Dimensionen und auf einer festen Geraden höchstens dim R_L = 2 n_L.

**Hergeleitet:** Dieselbe Argumentation funktioniert für eine Auswahl Γ von Geraden: Die auf Q_Γ projizierte Gesamtauswertung verschwindet auf der direkten Summe aller Schnitte mit beiden Enden außerhalb Γ. Ihr Rang plus die Dimension dieser Schnitte ist höchstens 13. Bei einem Rang-10-Punkt im Gleichlastfall liegen drei Zweiergruppen in einem Dreierraum. Ihre drei eindimensionalen Paarschnitte sind direkt und jeweils monochromatisch, da die Projektion auf jeden Farbraum beide beteiligten Zweiergruppen erhält. Jede Farbe kommt unter den sechs Termen am Punkt gerade oft vor. Drei solche Punkte auf einer Geraden wären schon sechs Schnittdimensionen in R_L mit Dimension vier. Vier Rang-10-Punkte müssten deshalb das Komplement einer Geraden bilden und insgesamt zwölf Schnittdimensionen verbrauchen, während die komplementäre Gerade vier weitere verlangt.

**Übernommen (Quelle):** In den vorigen Chat-Schritten reduzierte dieser und der punktweise Schnittfilter die Lastmuster von 18 auf 14 auf 9 und die Rangprofile von 1.700 auf 928 auf 798. Das beiliegende Programm enthält den eigenständigen Farb- und Vektortest für das reine Rang-9-Gleichlastprofil, **nicht** die ältere 18→9-Abzählung. Gemini prüfte die zugehörigen Strukturargumente, nicht diese ältere Abzählung per Programm.

## 3. Vollständigkeit des lokalen Filters

**Hergeleitet:** An jedem Punkt stammen sechs Nullpartner aus drei Zweiergruppen Z_i, alle im vierdimensionalen Kern von T_a. Die Einbettung f ↦ a ⊗ f und die Direktheit der Farbräume machen den lokalen Relationsraum farbstabil. Pro Farbe c schreibe x_ic für die Zahl der zugehörigen Generatoren der i-ten Gruppe; diese sind innerhalb der Gruppe unabhängig. Paarrelationen von Dimension e_ij,c leben in den paarweisen Schnitten. Nach Abzug ihrer direkten Summe gibt es g_c unabhängige Dreifachrelationen. Deren Projektion in jede Gruppe modulo der Paarschnitte ist injektiv: Bei einem Bild im Paarschnitt lässt sich diese Gruppe mit Paarrelationen beseitigen; die verbleibende Relation wäre wieder eine Paarrelation. Daher bleiben nichtnegative b_ic mit
x_ic = ∑_{j≠i} e_ij,c + g_c + b_ic.
Die gesamte Relationsdimension ist ∑_(i<j,c)e_ij,c + ∑_c g_c ≥ 2. Das Programm minimiert die Summe der e_ij,c unter diesen lokalen Bedingungen, für jedes der drei Farbmengenpaare; mit einer Permutation je Kernterm überprüft es diese Minima gemeinsam auf der Fano-Ebene. Es quotiert nach GL₃(F₂) und globaler Farbpermutation. Ein Minimum ist nur eine untere Schranke für das tatsächliche s am Punkt.

**Hergeleitet:** Die nächste Stufe listet nicht nur abstrakte Dimensionen, sondern alle tatsächlichen farbstabilen Unterräume in F₂⁶ der Dimension max(2,e), wobei e die Zahl der lokalen Paarrelationen ist. Dieser Test ist vollständig als notwendige Bedingung: Aus einem realen Modell kann man seine gesamten e Paarrelationen nehmen und sie, falls e < 2, farbstabil bis Dimension zwei ergänzen. Dreifachschnitte sind null, auf jede Zweiergruppe treffen die Relationen trivial, und wegen der direkten Paarschnitte ist e ≤ 3. Die Summe der gewählten e und derjenige Anteil, der jeder einzelnen Fano-Geraden zugerechnet wird, dürfen 6 bzw. 4 nicht überschreiten.

## 4. Globale lineare Rechnungen

**Hergeleitet:** Verwende den formalen 28-dimensionalen Ausgangsraum S₀ = ⊕_t L_t für die rechten Partner. Wähle je L_t eine nichtverschwindende Linearform n_t auf X, die auf L_t verschwindet, und eine Fortsetzung J_t(a) der Determinante det_Lt(a, ·) zu X*. Für Ausgabekoordinate j schreiben die vorgeschriebenen inversen Auswertungen jede zulässige globale Abbildung in der Form
B_j(z_t(a)) = δ_jt J_t(a) + n_t α_jt(a)
mit unbekannten α_jt ∈ L_t*. Jede lokale Relation ergibt drei lineare Gleichungen mit 28 binären Unbekannten pro j. Die linke Matrix ist für alle 14 Koordinaten dieselbe; die rechte Seite wird als 14-Bit-Wort mitgeführt. Ein Widerspruch in nur einer Koordinate verwirft den Zweig.

**Hergeleitet:** Konsistenz reicht nicht. Die gestapelte Auswertungsmatrix muss Rang höchstens 13 und die sieben einzelnen Punktauswertungen müssen Rang 9 haben. Seien W die Zeilen der speziellen Lösung und U der Zeilenraum aller möglichen Änderungsrichtungen. Der Bildrang von W modulo U ist eine untere Schranke für jede Vervollständigung. Bei null oder einer homogenen Unbekannten pro Koordinate werden alle verbleibenden Möglichkeiten geprüft; wenn der Bildrang modulo U bereits 13 ist, müssen zusätzlich sämtliche Relationen der Zeilen im Quotienten auch ohne Quotient gelten. Das liefert lineare Gleichungen für die 14 verbliebenen binären Wahlbits und beschleunigt die vollständige Prüfung. Danach wird bei einer verbleibenden konkreten Matrix die Dimension der Nullgeneratoren und die direkte Summe der Farben geprüft.

**Hergeleitet:** Für die letzten 66 linearen Systeme bei s ≤ 6 gibt es je drei homogene Variablen pro Koordinate. Nach Quotient durch die lokalen Relationen hat S₀ dort Dimension 15; die 42 Nullgeneratoren spannen einen Raum E der Dimension 28 in X ⊗ S. Ein Modell in Y benötigt eine Zweiebene H im Kern der gesamten Auswertung. Für eine mögliche Richtung x in H muss die lineare Zusatzforderung B_j(x)=0 für alle j erfüllbar sein. Bei 64 Systemen gibt es keine solche von null verschiedene Richtung. In den letzten zwei Systemen (10.786 bzw. 10.784 einzeln zulässige Richtungen) müsste für eine zulässige Ebene H gelten:
dim(E + X ⊗ H) − dim E ≤ 3.
Denn dim(X ⊗ H)=6 und der Quotient von E muss Dimension ≤25 haben. Die Rechnung prüft den Rang der sechs Generatoren modulo E. Kein Paar erfüllt die Bedingung. Die Optimierung nach Bildräumen überspringt nur Paare, deren beide dreidimensionale Bilder modulo E verschieden sind; deren Summe hat dann sicher Dimension ≥4.

**Gerechnet:** Die vollständige Enumeration für s ≤ 6 besucht 1.658 Farbklassen, davon 19, 178 und 1.461 mit lokalen Minima 4, 5 und 6 (vor Symmetrie: 9.891, 161.448 und 1.394.442). Die linearen und dimensionsbezogenen Tests lassen keinen Kern übrig. Das ist eine vollständige Rechnung **innerhalb** dieses einen Unterfalls, keine numerische Stichprobe und kein allgemeiner 64er-Ausschluss.

## 5. Abbruchmarke und Reproduktion

**Gerechnet:** Für sieben Schnittdimensionen wurde als fester Abbruch die erste Stichprobe von **128 Symmetrieklassen mit lokalem Minimum genau 7** gewählt. Der Rangfilter verwarf 120 dieser Klassen; 8 ließen nach dem Filter noch mindestens einen Zweig zu. Die erste offene Klasse hat lokale Schnittzahlen (0,2,1,1,1,1,1); ihre erste überlebende lineare Fortsetzung hat drei homogene Variablen je Koordinate und einen Auswertungsrang von mindestens 11. Die Rohdaten der ersten Fortsetzung stehen in der Programmausgabe. Das ist kein Kernzertifikat: Der volle Dimensions- und Farbtest der acht Überlebenden und die übrigen Kombinationsklassen bei s=7 (einschließlich Klassen mit kleinerem lokalen Minimum und tatsächlichem s=7) wurden im Siebenerlauf nicht abgearbeitet. Der Lauf über s≤6 und der begrenzte Siebenerlauf wurden mit der beiliegenden Node-Datei erneut ausgeführt und reproduzierten die Zahlen.

**Gerechnet:** Beilage: fanokern-check.js (Node.js, keine Abhängigkeiten). Aufruf für den vollständigen Nachtest: `node fanokern-check.js 6`. Der absichtlich begrenzte Lauf ist `node fanokern-check.js 7`. Das Programm gibt die Zählungen und die Diagnostik aus und prüft beim vollständigen Lauf die erwarteten Eckzahlen. Die Symmetriereduktion betrifft nur die kombinatorische Enumeration, nicht die anschließenden F₂-Gleichungen.

**Offen:** Einen vollständigen Nachweis R_F₂(⟨3,2,13⟩)=65 gäbe es erst nach Ausschluss auch der anderen Last- und Rangprofile sowie der fünf ungesättigten Profile. Die nächste methodische Frage ist, ob der Paarzwang dort nach Abtrennung weniger Ausnahmeprodukte erhalten bleibt; er darf nicht vorausgesetzt werden.

