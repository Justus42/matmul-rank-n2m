Außerhalb der Stufen, ungeprüft, kein Status.

# T8 — Richtungs- und Kollapsfilter bei ℓ = 13, e = 2

**Gerechnet, kein Treffer.** GF(7), GF(11), GF(13), insgesamt 81.000 geometrische Ziehungen in vier fest begrenzten Läufen je Feld. 11.142 vollständig belegte Geometrie-/Richtungsmuster im ersten Teil, kein Filterbesteher. In der zusätzlichen konstruktiven Suche aus zulässigen Richtungsklassen: 118 Rangmuster, 4.330 geprüfte Klassenmasken, 1.394 zulässige Klassenmasken, aber kein einziges Exact Cover der Gleichheitskomponenten. In jedem der 118 Muster hat mindestens eine Komponente keine zulässige Klasse. Die globale x-Rechnung wird bei keinem neuen Kandidaten aufgerufen. Kein neues Tensorverfahren, kein Ausschluss für die ganze Klasse.

## 1. Lesestand

Repo [Justus42/matmul-rank-n2m, Commit 3c6806edfe74b9be3a11409d3fcbcb447f3e8a01](https://github.com/Justus42/matmul-rank-n2m/commit/3c6806edfe74b9be3a11409d3fcbcb447f3e8a01), ausschließlich gelesen.

Unter `erkundung/steigung-fuenf/pappus/`:

| Datei | Gelesene Abschnitte / Rolle | Git-Blob-SHA |
|---|---|---|
| `claude/fable-eine-relation.md` | §§2,3,5,6,7 (T8), ergänzend §§1,4 | `577855fb567334b390b6c4f87b0652ac8b575c08` |
| `chatgpt-t6-t7-eine-relation.md` | Richtungsdaten, T6/T7 | `29447bd9a79237d71951f06166b448ec881a5681` |
| `chatgpt-gegenlesung-eine-relation.md` | §3, reparierte Paarformel | `e1a6f9d22ec8b26523f5d7eed5cb17eac0058eef` |
| `chatgpt-g2-erweitert.md` | Methode, Rangmuster, Geometrien und bisherige Ergebnisse | `b6df6a9a5ce28d51b72a6ce9148e38e170986827` |

Die lokal verfügbaren Fassungen der beiden eigenen Berichte wurden per Git-Blob-SHA mit dem angegebenen Commit abgeglichen. Die lokale Suchsoftware der früheren Läufe (`old_search.py`, `search.py`, `partitions.py`, `check.py`) sowie eine eingefrorene Population früherer Geometriezeugen sind Hilfseingaben; nicht behauptet wird, dass jeder lokale Seed im Repo liegt. Die Seeds und Skripte sind vollständig mitgeliefert. Referenzformat der Kern-JSONs und Kopf des Tensor-JSONs `3x2x13-r64-gf7-g2-small.json` gelesen. Keine Änderung im Repo, kein Lift, kein Lean, keine Suche bei ℓ=12.

## 2. Ziel und Filter

Im Regime 𝔐 mit e=2 und σ_f=0 gilt D=ℓ+3=16, D̃=32 bei B1, rank N=14, m=12, Soll-W=23, Soll-U=36, r=6m−ℓ=59. Die globale x-Rechnung wäre 39 minus Rang des Schlupfformgleichungssystems bzw. bei diesen Sollparametern 36−dim U.

Termindizes ab 0; farbige Punkte werden nach Farbe und normierter Koordinate unterschieden. Jede Spalte ist nichtnull. Richtungen sind normierte Vertreter von P¹(GF(p)), einschließlich (0,1). Rang-eins-Punkte werden als Gleichheitsbedingungen an Termrichtungen vorgegeben; Punkte vom Rang zwei brauchen mindestens vier Terme und mindestens zwei geometrische Geraden. Volle lokale Paarunabhängigkeit: höchstens zwei Terme pro Punktpaar, bei zwei Terme verschiedene Richtungen. Damit ist der Verlust für T=∅ null.

Für jede Richtung α mit Klasse T werden k=|T|, p_α=Zahl der farbigen Punkte, die T treffen, und b_α=2(p_α−k)−3 berechnet. Geprüft werden:

1. Mindestens drei Richtungen (vier werden in den gewichtszuerst-Läufen bevorzugt).
2. Klassenlemma und H für den Richtungsschnitt: p_α≥max(p_min(k),k+2). Für k=1,…,8 wurde die Fable-Tabelle 3,5,6,6,8,8,9,10 benutzt; für k>8 die stärkere hier hinreichende Schranke k+2. Der Eintrag p_min(8)=10 ist als reine Paarzählung nicht zwingend (auf 3+3+3 Punkten sind acht lineare Tripel möglich), aber k+2=10 ist ohnehin notwendig, daher keine zusätzliche Einschränkung für H-zulässige Zielblöcke.
3. Straffheit: b=1 und T trifft alle Rang-2-Punkte ⇒ k≤5.
4. Kein reines 3×3-Netz mit neun farbigen Punkten und neun verschiedenen Tripeln. Der erste Layout-Lauf benutzt zusätzlich n≥10; ein eigener Nachlauf lässt n=9 außerhalb reiner Netze zu. n≤8 ist bei ℓ=13, D=16 und Gradbudgets unmöglich: bei acht Punkten müssten alle Rang 2 haben; die drei Farbenzahlen enthalten dann ein Paar mit Produkt ≤6, das Paarlemma ergibt ℓ≤12. Bei weniger Punkten ist D=16 unerreichbar.
5. Kollapsverlust ≤ b für jede Richtung; bei überlappenden lokalen Räumen keine bloße Dimensionsaddition.
6. Nach den Richtungsfiltern: exakter B1-Test rank(a_t⊗η_t am Punkt)=2 rank(a_t am Punkt), vollständiges H über 8192 Schnitte, tatsächlicher Gewichtsraum e=2, tatsächliche Fächer und rechter Termrang 2. Erst danach wird x gerechnet.

### Reparierte Paarformel und exakte Summe

Für Γ außerhalb des Schnittes, zwei farbige Punkte c,d, gemeinsamer Geradenvektor η normiert, und A_Γ mit Spalten a_t, ist der lokale Koeffizientenraum

`{λ ∈ K^Γ : A_Γ λ ∈ V_c^T ∩ V_d^T}`.

Seine Dimension ist exakt |Γ|−rank A_Γ + dim(im A_Γ ∩ V_c^T ∩ V_d^T). Das erste Glied ist bei abhängigen Spalten zwingend mitzunehmen. `exact_loss` in `filters.py` berechnet die Nullräume direkt mittels der beiden Schnittannihilatoren; keine Unabhängigkeitsannahme in dieser Formel. Die globale Paarunabhängigkeit wird als notwendige Zielbedingung schon bei T=∅ geprüft; bei Verletzung wird der Kandidat nicht als möglicher Vollblock weiterbehandelt. Der gesonderte Kontrolllauf belegt die Reparatur auch am alten abhängigen Paar {3,12}: rank=1, |Γ|=2, reparierte Dimension=1 (Basis (6,1) modulo 7), unreparierte Formel=0.

Bei unabhängigen zwei Spalten nach einem Richtungsschnitt ist die lokale Dimension 1, wenn beide Punkte α tragen, sonst 0. Für ein Doppeltripel erzeugen diese Paarformen den gesamten lokalen Tripelraum mit Dimension max(0,j−1). Die Summe wird durch modularen Rang bestimmt; dadurch gibt es bei Überschneidungen keine Doppelzählung. Der schnelle Vorfilter benutzt zunächst eine sichere Untergrenze aus termdisjunkten Stücken. Falls ein vollständiger Kandidat diese Untergrenze besteht, prüft `exact_loss` die Rangsumme sämtlicher Paar-/Tripelstücke vor x. Kein vollständiger Zielkandidat erreichte diese zweite Stufe in den ersten drei geometrischen Modi.

In der direkt konstruktiven Klassenmaskensuche lässt sich die exakte Summe bereits ohne die numerischen übrigen Richtungen berechnen: Wähle β mit ker β=α. Auf dem Komplement T sind alle β(a_t)≠0. Für ein unabhängiges Paar t,u mit beiden Punkten in der Schnittpunktmenge ist eine Form proportional zu (β(a_u),−β(a_t)) an c, mit umgekehrten Vorzeichen an d. Nach Skalierung der drei Koordinaten jedes Terms v mit β(a_v) wird daraus bis auf gemeinsamen Skalar der Vierer-Vektor (+1,−1,−1,+1). Der Rang sämtlicher solcher Vektoren über GF(p) ist also exakt der Kollapsverlust für die betreffende Klassenmaske. Bei einem Doppeltripel erzeugen die drei Paarformen dessen zweidimensionalen Differenzraum. Dies gilt auch bei überlappenden Paarträgern; der Rang, nicht die Summe ihrer Einzelränge, ist entscheidend. Es wird keine globale Schlupfformdimension s und kein x dafür benötigt.

## 3. Geometrische Hauptsuche: Budget und Erzeugung

Feste Seeds und Ziehungsbudgets vor dem jeweiligen Hauptlauf; Abbruchoption beim ersten x=0. Die Modi sind nicht isomorphiefrei.

- **Layout (10.000 pro Feld):** L9, zusätzliche additive/multiplikative Netze und gezielte Umgruppierungen aus den alten Geometriezeugen; n≥10. Rangmuster mit Σ rank=16; lokale Mindestgrade, Zweigeraden- und Punktpaarbedingungen vorab. Vereinigung aller Gleichheitskomponenten an Rang-1-Punkten und Ungleichheitsgraph aus Paar- und lokalen Punktbedingungen. Enumeriert (bis 2.000 Blätter je Rangmuster) alle kanonischen Partitionen der Komponenten in Richtungsklassen, statt die Koeffizienten unabhängig neu zu ziehen. Erst ein zulässiges Klassenlayout würde bis zwölf verschiedene numerische Richtungsbelegungen auslösen. Keine dieser Belegungen wurde benötigt.
- **Covers (6.000 pro Feld):** Richtungen zuerst (bevorzugt drei bis sechs, insbesondere vier; Dirichlet-2-Mischung statt absichtlich dominanter Richtung). Geradenziehungen aus L9, Dreiecksnetzen, additiven Netzen, dualen Gittern, dualen Geradenbüscheln und perturbiertem L9; 8–13 verschiedene Geraden angestrebt, höchstens zwei Terme pro gezogener geometrischer Gerade, dort verschiedene Richtungen. Konstruiert ausschließlich B1-zulässige lokale Punktgruppen und daraus Exact Covers der Terme pro Farbe. Bis 150 Covers und 3000 Knoten je Farbe, bis 100 kompatible Farbtripel pro Ziehung. Prüft dann Klassenbedingungen vor Blockrechnung.
- **Nine (5.000 pro Feld):** identische Layout-Methode mit neuer Saat und Mindestpunktzahl 9 statt 10; reine Neun-Punkte-Netze bleiben ausgeschlossen.
- **Admissible (6.000 pro Feld):** Rangmuster und Gleichheits-/Ungleichheitskomponenten wie oben. Für jede nichtleere Maske der Komponenten werden die Klassenbedingungen (einschließlich der exakten Rangsumme der lokalen Kollapsräume) *vor* Erzeugung eines vollständigen Richtungsbelegung geprüft. Eine Maske darf keinen Ungleichheitskonflikt enthalten, keinen Rang-2-Punkt ganz monochrom machen, muss das Klassenbudget und die Straffheitsbedingung erfüllen und den Kollapsrang decken. Nur diese zulässigen Klassenmasken dürfen bei einem Exact Cover der Komponenten verwendet werden. Mindestens drei Klassen, höchstens p+1. Das ist der konstruktive T8-Lauf mit sämtlichen Richtungsbedingungen bereits beim Erzeugen der Belegung. Budget je Rangmuster maximal 10.000 Cover-Knoten bzw. 2.000 Blätter; im tatsächlichen Lauf kein einziger Rekursionsabstieg. Aus den resultierenden Covers würden dann numerische Vertreter gezogen und B1, H und die restlichen Blockbedingungen geprüft. Keine alte x=1-Belegung ungefiltert wiederverwendet.

## 4. Gemessene Hauptstatistik

### 4.1 Die drei ersten Modi

`Vollständig` bezeichnet die Zahl der zur Klassenprüfung vorgelegten vollständigen Inzidenz-/Richtungsbelegungen; im Layout sind das kanonische Richtungslabels, noch keine numerischen Feldrichtungen. Eine Ziehung kann mehrere Belegungen liefern. Die drei Ausschlusszahlen sind **erste** Ablehnungsgründe in der programmierten Reihenfolge, keine marginalen Häufigkeiten (ein Kandidat kann mehrere Bedingungen verletzen). Die Reihenfolge innerhalb der Richtungen ist die Reihenfolge ihrer ersten Inzidenz im Eingabearray. B1 wurde bei Covers bereits beim Gruppenerzeugen geprüft, in Layout wäre es nach dem Richtungsfilter geprüft worden.

| GF(p) | Modus | Ziehungen | Vollständig | Klassenbudget/p_min | Straffheit | Kollaps (disjunkte Untergrenze) | Alle Filter |
|---:|---|---:|---:|---:|---:|---:|---:|
| 7 | Layout | 10.000 | 1.844 | 465 | 920 | 459 | 0 |
| 11 | Layout | 10.000 | 2.840 | 760 | 1.432 | 648 | 0 |
| 13 | Layout | 10.000 | 1.574 | 640 | 853 | 81 | 0 |
| 7 | Covers | 6.000 | 33 | 0 | 33 | 0 | 0 |
| 11 | Covers | 6.000 | 2 | 0 | 2 | 0 | 0 |
| 13 | Covers | 6.000 | 31 | 0 | 31 | 0 | 0 |
| 7 | Nine | 5.000 | 2.703 | 283 | 700 | 1.720 | 0 |
| 11 | Nine | 5.000 | 1.482 | 386 | 745 | 351 | 0 |
| 13 | Nine | 5.000 | 633 | 219 | 333 | 81 | 0 |
| **Summe** | | **63.000** | **11.142** | **2.753** | **5.049** | **3.340** | **0** |

Am häufigsten scheitert unter diesen vollständig erzeugten Belegungen als erster Grund die Straffheitsbedingung (45,31 %), gefolgt vom Kollapsverlust (29,98 %) und dem Klassenbudget/p_min (24,71 %). Kandidaten, die gar kein zulässiges Rangmuster bzw. keine kompatiblen Punktpartitionen erzeugen, sind nicht in diesem Nenner enthalten. Die rein geometrischen, Paar- und Rank-1-Komponenten-Filter greifen schon vorher. In Layout und Nine zusammen 1.104 geometrische Vorfiltererfolge und 284 Rank-1-Komponentenmuster; in Covers gab es bei 14.610 Ziehungen wenigstens einen lokalen Farbcover.

### 4.2 Der konstruktive Klassenmaskenlauf

| GF(p) | Ziehungen | Rankmuster | Klassenmasken | zulässig | Exact-Cover-Knoten | vollständige Belegungen |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 6.000 | 34 | 1.222 | 388 | 34 | 0 |
| 11 | 6.000 | 42 | 1.814 | 552 | 42 | 0 |
| 13 | 6.000 | 42 | 1.294 | 454 | 42 | 0 |
| **Summe** | **18.000** | **118** | **4.330** | **1.394** | **118** | **0** |

Ausschlüsse auf Ebene einzelner Klassenmasken: 2.432 Ungleichheitskonflikte, 284 Klassenbudget/p_min, 193 Straffheit, 27 exakter Kollapsrang; 1.394 zulässige. Bei jeder Wurzel des Exact-Cover-Baums wird zuerst die Komponente mit den wenigsten zulässigen Klassenmasken gewählt. Der Baum hat in jedem der 118 Fälle nur die Wurzel; die gewählte Komponente ist in keiner zulässigen Klasse enthalten. Somit ist **für jedes dieser konkreten Rangmuster** keine Richtungsbelegung möglich, die die verwendeten notwendigen Bedingungen erfüllt. Das ist stärker als eine zufällige Richtungsstichprobe auf denselben Geometrien. Die vorherige Schranke an Zahl der Rankmuster-/Geometrieziehungen bleibt bestehen.

Die drei folgenden Blockaden wurden in einer deterministischen Wiederholung der ursprünglichen Saaten mit zusätzlicher Ausgabe gespeichert (keine weiteren Suchziehungen in der Hauptstatistik). Das JSON enthält tatsächliche Feldkoordinaten, die Rank-1-Punkte, Komponenten und sämtliche zulässigen Masken; es ist **kein Kern-JSON mit vollständig belegten Gewichten**.

| Datei | Trial | Komponentengrößen (in gespeicherter Reihenfolge) | nicht überdeckbare Komponente (Terme ab 0) |
|---|---:|---|---|
| `obstruction-7.json` | 111 | 1,1,2,8,1 | {0,2,5,6,7,8,11,12} |
| `obstruction-11.json` | 336 | 7,1,1,1,1,2 | {0,1,5,7,8,9,11} |
| `obstruction-13.json` | 162 | 1,2,8,1,1 | {2,4,5,6,7,8,10,12} |

Für GF(7) z.B. sind die zulässigen Klassenmasken in Komponentenindizes 0–4 (Bitmasken in Dezimaldarstellung) 1,2,3,4,5,6,7,16,18,20,22; keine davon enthält das Bit 3, also die achtelementige Komponente. Die übrigen beiden Dateien haben dieselbe Art von überprüfbarer Obstruktion. `admissible-replay-*.txt` enthält unveränderte Rohausgaben. Die vollständigen Zähler des Replays stimmen mit dem Hauptlauf überein.

**Gesamtergebnis Zielbreite:** 81.000 geometrische Ziehungen; 11.142 vollständig erzeugte Belegungen aus den ersten Modi, keine weiteren vollständigen Belegungen aus dem Exact-Cover-Modus. Kein Filterbesteher; **(x,σ) nicht gemessen**, insbesondere nicht etwa ein neuer Nachweis x≥1. Alle vorgelegten Rankmuster sind auf D=16 und vorgesehenes e=2, also σ_f=0, ausgelegt. Ohne Prüfung der tatsächlichen e-/Fächer- und Blockränge wäre es falsch, den abgewiesenen Kandidaten ein gemessenes (x,σ) zuzuschreiben.

## 5. Kurze kombinatorische Probe ohne Körperkoordinaten

Die Zählbedingungen allein sind nicht widersprüchlich: etwa 10 farbige Punkte mit vier Rang-1- und sechs Rang-2-Punkten ergeben D=16, und die 39 Inzidenzen übersteigen die Mindestzahl 32 um sieben. Per Farbe ist die Rangsummenverteilung nur (4,6,6) oder (5,5,6) bis auf Permutation möglich, weil jede Farbe 13 Terme zählt und Grad≥2rank gilt. Das ist noch keine gemeinsame Erfüllbarkeit der Richtungsfilter.

**Separater kombinatorischer Generator `pattern.cpp`**, festes Budget 30.000 Ziehungen, Seed 88121. Keine Koordinaten oder Kollinearitätsprüfung: zieht Rank-1-/Rank-2-Punktgruppen mit Größen ≥2rank aus den beiden Rangsummenprofilen, jeweils disjunkte Partitionen der 13 Terme pro Farbe; verbietet schon beim Zusammenbau Schnittgröße >2 sowie Schnittgröße 2 mit Rang-1-Punkt. Je farbiger Cover-Rekursion maximal 150 Knoten. Dann vereinigt er Rank-1-Gruppen, erzwingt die Paarungleichheiten und zählt bis 1.000 kanonische Richtungsklassenbelegungen je Muster auf (mindestens drei Klassen, bis zu 13 verschiedene endliche Richtungen über GF(13)). Prüft Klassenbudget, Straffheit, Rang der gesamten lokalen Kollapsvektoren; H wäre anschließend vollständig geprüft worden. Reine Neun-Punkte-Netze ausgeschlossen.

| Abstrakte Ziehungen | Drei vollständige Punktpartitionen | gültige Rankmuster/Richtungsbelegungen zur Filterprüfung | Klassenbudget/p_min | Straffheit | Kollapsrang | alle Richtungsfilter |
|---:|---:|---:|---:|---:|---:|---:|
| 30.000 | 3.139 | 12.752 | 1.591 | 4.127 | 7.034 | **0** |

In dieser absichtlich koordinatenfreien Stichprobe scheitert am häufigsten der Kollapsrang (55,16 % als erster Ausschlussgrund). Dies ist kein Beweis der kombinatorischen Unmöglichkeit: Rankmusterwahl, Rekursionscaps und Richtungslabels beschränken die Abdeckung; es werden keine sämtlichen Isomorphieklassen aufgezählt. Es wurde jedoch **kein kombinatorischer Zeuge für die gemeinsame Erfüllbarkeit** gefunden, selbst ohne die geometrischen Einbettungs- und B1-Anforderungen. Die Frage bleibt offen.

Weitere kleine technische Vorproben (nicht in der geometrischen oder C++-Hauptstatistik): `abstract.py`, 30.000 ungezielte Richtung-vor-Partition-Ziehungen, keine vollständigen drei Partitionen; `abstract_exact.py`, 3.000 Ziehungen, fünf vollständige, zwei schon am disjunkten Kollapsfilter verworfen, drei bestehen den disjunkten Filter und H, scheitern aber alle am exakten Rang der überlappenden lokalen Räume. Die zwischenzeitliche Annahme, diese drei seien vollständige kombinatorische Richtungszeugen, war daher falsch; der Endbefund korrigiert sie. `latin.py`: alle 560 13-Zell-Teilmengen des zyklischen und alle 560 des Klein-Viergruppen-Quadrats der Ordnung 4, sowie je 10.000 Teilmengen zyklischer Quadrate der Ordnungen 5 und 6; keine Belegung erfüllt bereits das zugrunde gelegte Rank-1-/Rank-2-Layout. Dies sind ergänzende begrenzte Negativkontrollen, keine allgemeine Klassifikation.

## 6. Kontrollkerne und JSON-Lieferung

`control.py` verwendet die neue Filterroutine an bekannten, im Repo liegenden Kernen. Ihre bereits bekannten x-Werte werden als Eingabe wiedergegeben, nicht neu gerechnet. Die drei 13er aus `chatgpt-g2-erweitert.md` werden wie erwartet bei der straffen dominanten Richtung ausgeschieden; der zugehörige lokale Verlust ist 2 bei Budget 1. Der alte 13er GF(7) besitzt das abhängige Paar {3,12} und wird bereits bei T=∅ verworfen; dort liefert die reparierte Paarformel die oben angegebene Dimension 1. Die Positivkontrolle ℓ=14, mit Breitenabhängigkeit k≤ℓ−8=6, besteht sämtliche Richtungsfilter, insbesondere die exakte Kollapsrangmessung.

| Kontrolle | bekannter x | Ergebnis des neuen Filters | kritische Richtung / Budgets |
|---|---:|---|---|
| erweitert GF(7), ℓ=13 | 1 | Straffheit | (0,1), k=8,p=10,b=1,L=2 |
| erweitert GF(11), ℓ=13 | 1 | Straffheit | (0,1), k=8,p=10,b=1,L=2 |
| erweitert GF(13), ℓ=13 | 1 | Straffheit | (1,0), k=8,p=10,b=1,L=2 |
| unter-14 GF(7), ℓ=13 | 1 | Paarunabhängigkeit | {3,12}, |Γ|=2, rank=1 |
| Positivkontrolle GF(7), ℓ=14 | 0 | bestanden | (1,1): b=3,L=0; (1,2): b=1,L=1; (1,3): b=5,L=5; (1,5): b=3,L=2 |

Die drei besten **alten** 13er-JSONs im exakt verlangten Schlüsselschema und die beiden zusätzlichen Kontrollen liegen unter `controls/`. Die ersten drei und die Positivkontrolle wurden mit den Blob-SHAs des angeforderten Commits abgeglichen; der alte 13er GF(7) stammt aus der bereits fixierten T6-Lesung. Sie dienen nur als Referenz, nicht als neue Treffer. Da kein einziger neuer Zielkandidat die harten Filter passiert hat, gibt es keinen neuen ranggemessenen „besten Kern“ und kein neues Tensorzertifikat. An ihrer Stelle die drei Obstruktions-JSONs des konstruktiven Laufs, ausdrücklich in einem Diagnoseformat ohne x. Es wäre irreführend, einen ungeprüften Gewichtsvektor oder x=1 zu erfinden.

## 7. Abbruch, Grenzen, Reproduktion

Abbruch nach den gewählten endlichen Budgets. Keine globale x-Rechnung für neue verworfene Kandidaten, keine Brent-Prüfung eines neuen Verfahrens (kein Treffer), kein Lift, keine Lean-Arbeit und keine Änderung des Repos. Die Zeitwerte in den Rohausgaben sind Laufzeiten der jeweiligen Teilprozesse; nicht als Gesamtlaufzeit zu addieren (mehrere Läufe parallel).

Nicht ausgeschöpft: sämtliche 13-Term-Inzidenztypen, beliebige Geradenanordnungen und Feldpunkte, alle farbigen Punktpartitionen, sämtliche abstrakten Rankmuster, höhere Rekursionsbudgets, nicht fächererzeugte Klassen außerhalb 𝔐 und zusätzliche lokale Codes N_c≠M|_c. Das Paarlemma schließt für einen Punktpaarfächer mehr als zwei Terme aus, nicht notwendigerweise mehr als zwei Terme auf einer geometrischen Geraden mit unterschiedlichen gefärbten Tripeln; Covers benutzt hier bewusst die stärkere Stichprobenbeschränkung „höchstens zwei Terme je gezogene geometrische Gerade“. Layout ist ebenfalls nicht vollständig bezüglich mehrfach umgruppierter Geometrien. Die Mindestpunktzahl, Seeds, Richtungsverteilung, Caps und das zusätzliche kombinatorische Testverfahren sind eigene Suchentscheidungen. Die verwendeten Bedingungen Fables werden als Vorfilter des Zielregimes angewandt; ihre allgemeine mathematische Gültigkeit wird hier nicht neu bewiesen.

Reproduktionspaket: Python 3, NumPy, Numba, C++17; `run.sh` (alle Hauptläufe und Kontrollen), `guided.py`, `filters.py`, `pattern.cpp`, Hilfsskripte, eingefrorene Seedpopulation, Referenzkerne und unveränderte abschließende stdout-Logs. Der unabhängige `control.py` verwendet zusätzlich den skalaren Nullraumprüfer aus T6/T7. Die ursprüngliche Layout-Mindestpunktzahl 10 wird über `MINPOINTS=10` eingestellt. Die neun-Punkte- und Admissible-Läufe setzen 9. Die technischen Vorproben sind separat beschrieben und reproduzierbar. Keine nachträgliche Veränderung der ausgegebenen Zähler; die Zusatz-Trace-Wiederholung der Admissible-Läufe hat dieselben Zähler.

**Schlussbefund:** T8 filtert die gesamte geprüfte 13er-Stichprobe aus, noch bevor eine globale Rangrechnung notwendig wird. Für die 118 konstruktiv behandelten Rangmuster scheitert bereits die Überdeckung der Gleichheitskomponenten durch zulässige Klassen. Eine allgemein zwingende Schranke ℓ≥14 für e=2 ist damit weiterhin nicht bewiesen.
