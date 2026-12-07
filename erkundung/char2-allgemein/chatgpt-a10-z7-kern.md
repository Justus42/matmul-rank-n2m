Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — vollständiger Z7-Kernausschluss und K₀-Zweig

**hergeleitet (Prosa)** — Ergebnis: Der verstärkte Kern K(n) mit dem unten präzisierten kombinatorischen Z7-Filter ist für n=11,12,13,14 leer. Es genügt eine vollständige Enumeration einer erheblich größeren Obermenge: Man vergisst sämtliche Steigungswerte, sämtliche inaktiven Inzidenzen und sogar die meisten K4-Restriktionen und klassifiziert nur die möglichen Träger eines zweidimensionalen Relationsraums. Die verbliebenen lokalen h-Gleichheiten einschließlich freiwilliger Gleichheiten werden in dieser Obermenge vollständig erfasst. Nach dem zusätzlichen Rangbudget bleibt kein Träger übrig. Damit entfällt die Notwendigkeit, die wesentlich größere Liste der vollständigen Steigungsblätter zu erzeugen. Das ist ein Ausschluss aller Blätter durch eine Projektion auf ein leeres notwendiges Modell, keine Klassifikation oder Zählung der vollständigen Blätter von K(n).

**hergeleitet (Prosa)** — Unabhängig davon sind die drei früher offenen Doppelgeradenfälle für K(13) ohne Z7 vollständig leer. Eine neue Quotientenzählung liefert ferner K₀=0 für n=13,14. Sie liefert sogar einen Ausschluss des einzigen nach einem korrigierten Überschussbudget noch möglichen K₀≠0-Nachbarn mit n=15. Somit ist die gesamte reguläre Dreipunkt-Familie ohne Rohgeraden durch P_* in den beiden betrachteten Defekthaushalten leer, unter den übernommenen Eingängen. Keine Aussage über größere Träger, Sonderpunkte, Rohgeraden durch P_* oder den gesamten A₁₀-Zweig.

## 0. Quellen, Rahmen, Abhängigkeiten

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Nur Auftragsdatei und die drei darin erlaubten Quellen gelesen, keine Repo-Änderung, kein Lean. Die Abrufe erfolgten nach Pfad auf `main`; die folgenden Identifikatoren sind Blob-SHAs, kein behaupteter gemeinsamer Commit-SHA.

| Kürzel | Datei (unter `erkundung/char2-allgemein/`) | Blob-SHA |
|---|---|---|
| Auftrag | [auftrag-chatgpt-a10-z7-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/auftrag-chatgpt-a10-z7-kern.md) | `f3edad075ca6172788511ac0a8e6fbd633b59e9c` |
| K | [chatgpt-a10-dreipunkt-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md), ganz | `980364f21effe09167b27ea58e00edaee17da473` |
| F | [claude/fable-gegenlesung-a10-pilot.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md), §§6–7 | `74a4c6ca7375a924b19f6c8043b8f1d796755b92` |
| U | [chatgpt-a10-ungerade.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), §§2–3 | `e0714ccc05e7097d8700db7cd1e0c80eb884828a` |

**übernommen (Quelle)** — Ein Rahmen: A₁₀, SC/FE, 2 ≠ 0. Elf Ω-Stellen, dim V=19, reguläre Y-Blöcke X_P der Dimension d_P∈{1,2}, n₂=19−n. In der betrachteten Dreipunkt-Familie liegen alle drei markierten Punkte einer Stelle auf ihrer Rohgeraden, alle Stellen sind rein und die drei Wurzelwerte verschieden. Die markierenden Richtungen spannen jeden Block. Θ-Klassen unabhängig, Koszulrang neun. Kein P_* unter den regulären Y-Punkten und keine Rohgerade durch P_*. Z7, Lemma D, Z6 werden gemäß Auftrag aus K übernommen, nicht nochmals als Gegenlesung ausgegeben. Ebenso die lokale Eigenraumzerlegung, G1a/G1b/G2/G3, Z1/Z2/Z5, die lineare Abhängigkeit der Θ-Klasse auf einer festen Rohgeraden von h und der Ausschluss K(10) aus K und F. U (7),(9) liefert den gemeinsamen Relationsraum der Dimension mindestens zwei in beiden Haushalten (u_Ω,dim D)=(9,0),(8,1). U (17) liefert m_β≤13; der Ausschluss unten braucht diese Spektralschranke nicht.

## 1. Kombinatorische Form von Z7

### 1.1 Gemeinsamer Raum, nicht unabhängige lokale Relationen

**übernommen (Quelle)** — Aus K §1.7/F (Z7) gilt für einen gemeinsamen Koeffizientenraum W der Dimension mindestens zwei

\[
 \sum_{\omega:\,P\in T_\omega}\mu_\omega\,c_{P,\omega}\,\zeta(P,h_\omega)=0
 \quad(\mu\in W),\qquad c_{P,\omega}\ne0.
\]

**hergeleitet (Prosa)** — Wähle einen zweidimensionalen Unterraum W₂⊆W. Für jede Stelle definiere das Funktional f_w:W₂→F, f_w(μ)=μ_w. Aktiv heißt f_w≠0. Schreibe A für die Menge der aktiven Stellen, M=|A| und [f_w] für ihre projektive Funktionalklasse. Mindestens zwei solcher Klassen müssen verschieden sein, weil die Koordinatenfunktionale W₂ trennen und W₂ Dimension zwei hat. An jedem Punkt wird die Z7-Gleichung auf jede gemeinsame Eigengruppe projiziert. Der Nichtnullfaktor c_{P,w} ändert weder eine h-Richtung noch die projektive Klasse von f_w. Das ist die richtige diskrete Sicht: eine **gemeinsame** Partition der aktiven Stellen nach [f_w], zusätzlich zur globalen h-Partition. Sie darf nicht von Punkt zu Punkt neu gewählt werden.

**hergeleitet (Prosa)** — Nach K3 hat jede h-Klasse bei K₀=0 höchstens zwei Stellen, nicht beide auf derselben Rohgeraden. Ist eine h-Klasse zweielementig, können ihre Stellen höchstens einen markierten Punkt gemeinsam haben. Das ist auch dann richtig, wenn eine der beiden Stellen zu einer doppelten Rohgerade gehört: ihre zwei verschiedenen Rohgeraden haben Vereinigungen mit Schnittgröße höchstens eins.

### 1.2 Vollständige lokale Rang-/Parallelitätsregeln

**hergeleitet (Prosa)** — Betrachte eine lokale Eigengruppe g und ihre aktiven Stellen I_g. Eine Gruppe der Dimension eins hat nur eine h-Richtung. Eine Skalargruppe der Dimension zwei enthält, über alle ihre Stellen, wenigstens zwei h-Richtungen. Verschiedene projektive h-Richtungen in einem solchen Zweierblock sind paarweise unabhängig; diese Aussage folgt aus dem injektiven Lift am regulären Punkt.

| Anzahl aktiver Stellen in g | Notwendige Regel |
|---:|---|
| 0 | Kein lokaler Z7-Test. |
| 1 | Unmöglich. |
| 2 | Genau eine h-Richtung, und die beiden f-Funktionale proportional. |
| 3 | Nur Skalargruppe möglich; alle drei h verschieden, alle drei f proportional. |
| 4 | Nur Skalargruppe möglich; entweder alle f proportional, oder die komplementäre Paarregel (C) unten. |

**hergeleitet (Prosa)** — Für zwei aktive Stellen ist die Relation nur zwischen proportionalen h möglich; bei Nichtnullkoeffizienten gilt dann c₁f₁+c₂f₂=0 nach geeigneter Normierung. Bei drei aktiven Stellen kann die h-Matrix Rang eins wegen der Klassengrenze nicht haben. Bei Rang zwei und einer doppelten h-Richtung wird die dritte, unabhängige Richtung durch Projektion erzwungen null, Widerspruch. Bei drei verschiedenen h hat die Matrix einen eindimensionalen Kern; die Spalten-/Koordinatenfunktionale der Projektion von W₂ auf diese drei Stellen sind deshalb sämtlich proportional.

**hergeleitet (Prosa)** — Für vier aktive Stellen hat die lokale h-Matrix B (mit den Nichtnullfaktoren c) Rang zwei. Die Einschränkung W₂→F⁴ hat Rang eins oder zwei. Bei Rang eins sind alle vier f proportional. Bei Rang zwei ist ihr Bild genau ker B. Sei F eine 2×4-Matrix, deren Spalten die Funktionale f_w in einer Basis von W₂ darstellen; dann B Fᵗ=0 und rk B=rk F=2. Für {i,j,k,l}={1,2,3,4} gilt

\[
 \boxed{[f_i]=[f_j]\quad\Longleftrightarrow\quad[h_k]=[h_l].}\tag{C}
\]

**hergeleitet (Prosa)** — Herleitung von (C): Die Projektion ker B→F² auf die Koordinaten i,j ist nicht injektiv genau dann, wenn es einen Nichtnullvektor in ker B gibt, der nur auf k,l getragen ist. Das ist äquivalent zur Abhängigkeit der Spalten B_k,B_l. Weil ker B Dimension zwei hat, ist Nichtinjektivität genau der Rangabfall der beiden Funktionale f_i,f_j. Nichtnullskalare in B spielen dabei keine Rolle. Dies ist die Komplementarität der 2×2-Minoren, ohne Vorzeichenannahme. Insbesondere: vier verschiedene h erzwingen im Rang-zwei-Fall vier verschiedene f; eine h-Paarung erzwingt die gegenüberliegende f-Paarung; zwei h-Paarungen erzwingen genau die zwei komplementären f-Paarungen. Eine reine 3+1-Verteilung der f-Klassen in einem gemischten Viererblock ist unmöglich.

**hergeleitet (Prosa)** — Das vorherige Peeling folgt sofort: Sind in einer Gruppe höchstens so viele verschiedene aktive h-Richtungen wie ihre Dimension, ist jede allein besetzte Richtung zu eliminieren. Wiederholen bis zum Fixpunkt. Die Tabelle und (C) sind stärker, da selbst ein nichtleerer Fixpunkt wegen der globalen f-Gleichheiten und f-Ungleichheiten ausgeschlossen sein kann. Sie erfassen die vollständigen lokalen Null-/Parallelitätsinformationen für Gruppen der Größe höchstens vier aus einem zweidimensionalen Relationsraum. Im Viererfall Rang eins besteht bei höchstens zwei Stellen je h-Klasse kein lokales Hindernis durch eine allein unabhängige Richtung; über einer hinreichend großen Körpererweiterung enthält der lokale Kern einen voll getragenen Vektor. Die Regeln behaupten aber keine Existenz einer gemeinsamen Realisierung der h, der f oder der tatsächlichen c. Kreuzverhältnisse und die tatsächlichen Interpolationsfaktoren sind nicht in diesem Parallelitätsmodell enthalten. Keine Behauptung logischer Maximalität unter allen denkbaren diskreten Folgerungen von Z7; die hier vollständig ausgewerteten Rang-/Parallelitätsbedingungen genügen bereits zur Leere.

### 1.3 Untere Schranke für den aktiven Träger (auch mit Doppelgerade)

**hergeleitet (Prosa)** — Lemma T1. Jede einzelne nichttriviale Z7-Relation hat mindestens sechs Stellen im Träger. Betrachte ihren Träger I. Eine nur aus den beiden Stellen derselben doppelten Rohgeraden bestehende Relation ist unmöglich: ihre h sind unabhängig, und an jedem markierten Punkt würde eine nichtnullige Richtung entweder allein oder mit einer unabhängigen Richtung stehen. Ebenso ist eine einzelne Stelle unmöglich. Nach Lemma D gibt es somit im Träger eine Stelle w auf einer Rohgeraden, die keine weitere Stelle des Trägers auf derselben Rohgeraden hat. An jedem ihrer drei Punkten muss ihre Eigengruppe mindestens zwei aktive Stellen haben. Ist es genau eine zweite, muss diese dasselbe h tragen; ein solches Treffen ist wegen K3 und der Schnittregel an höchstens einem Punkt möglich. Die übrigen mindestens zwei Punkte brauchen je mindestens zwei weitere Stellen. Alle diese anderen Stellen sind verschieden, da w mit jeder Stelle auf einer anderen Rohgeraden höchstens einen markierten Punkt teilt. Also |I|≥1+1+2+2=6 (ohne Zweiertreffen sogar ≥7). Der Beweis gilt für eine konkrete Relation, deren Nichtnullträger nicht mit A übereinstimmen muss.

**hergeleitet (Prosa)** — Lemma T2. Für jede projektive f-Klasse C⊆A gilt |C|≤M−6: Wähle einen Nichtnullvektor μ im Kern des zugehörigen Funktionals auf W₂. Sein Nichtnullträger besteht genau aus A\C, da verschiedene projektive Funktionale in Dimension zwei verschiedene Kerngeraden haben. T1 liefert die Schranke. Insbesondere M≥7.

**hergeleitet (Prosa)** — Lemma T3. Tatsächlich M≥9. Bei M=7 wären alle f-Klassen einelementig. Die lokalen Regeln lassen dann nur Vierergruppen zu. Eine Stelle, die keine zweite aktive Stelle auf ihrer Rohgeraden hat, träfe an ihren drei Punkten neun verschiedene andere aktive Stellen, Widerspruch. Bei M=8 sind f-Klassen höchstens zweielementig. Dreiergruppen fallen weg; jede aktive Stelle hat mindestens zwei Vierergruppen und höchstens eine Zweiergruppe. Jede der mindestens sechs Stellen, die keine zweite aktive Stelle auf derselben Rohgeraden haben, hat genau zwei Vierergruppen (drei würden neun andere Stellen erfordern). Sind beide Doppelstellen aktiv, können diese je zwei oder drei Vierergruppen haben; sonst gilt die vorige Aussage für alle Stellen. Die Gesamtzahl der Viererinzidenzen liegt somit zwischen 16 und 18 und ist durch vier teilbar. Sie ist 16. Es gibt genau vier Vierergruppen, jede Stelle belegt genau zwei davon. Die möglichen Zweiermengen von vier Gruppen sind sechs; höchstens ein Muster darf wegen der einzigen möglichen Doppelgerade zweimal auftreten. Dies erlaubt höchstens sieben Stellen, Widerspruch zu M=8. Hier werden verschiedene Vierergruppen als verschiedene Punkte gezählt, da sie Skalareigenräume von Dimension zwei sind.

### 1.4 Aktiver Kern ohne Steigungen und ohne inaktive Inzidenzen

**hergeleitet (Prosa)** — Nenne eine lokale Gruppe **hoch**, wenn sie drei oder vier aktive Stellen trägt. Hohe Gruppen sind genau bestimmte Skalarzweierblöcke; eine hohe Gruppe ist daher mit ihrem Punkt identisch. Jede aktive Stelle hat mindestens zwei hohe Inzidenzen: sonst hätte sie zwei Zweiertreffen mit derselben h-Partnerstelle, was unmöglich ist. Bezeichne H=Zahl hoher Gruppen und p=Zahl lokaler Gruppen mit genau zwei aktiven Stellen (Paarorte). Dann

\[
 9\le M\le11,\quad 5\le H\le S\le19-n\le8\quad(n\ge11),
 \qquad 0\le p\le\min(\lfloor M/2\rfloor,19-2H).
 \tag{T4}
\]

**hergeleitet (Prosa)** — Die Schranke H≥5 folgt aus 4H≥2M≥18. Paarorte sind paarweise disjunkte h-Paarungen von Stellen und haben aktiven Richtungsrang eins. Sie liegen nicht an hohen Punkten. Die Summe der Dimensionen aller Gruppen außerhalb der H hohen Punkte ist 19−2H; damit p≤19−2H (auch wenn zwei Paarorte an einem Nichtskalarpunkt liegen). Jede aktive Stelle mit genau zwei hohen Inzidenzen hat genau einen Paarort; beide Partnerstellen haben deshalb genau zwei hohe Inzidenzen, und ihre Mengen hoher Punkte sind disjunkt. Ihre Rohgeraden sind verschieden, da h gleich ist. Aktive Stellen mit drei hohen Inzidenzen können freiwillig miteinander h-gepaart sein, dürfen aber nicht mit bereits gepaarten Stellen erneut identifiziert werden. Eine freiwillige Paarung einer sonst ungepaarten aktiven Stelle mit einer inaktiven Stelle beeinflusst keine Gleichheit zwischen aktiven h und darf bei der Projektion vergessen werden.

**hergeleitet (Prosa)** — Sei a=3M−2p die Zahl hoher Inzidenzen. Jede hohe Gruppe hat drei oder vier aktive Stellen, also 3H≤a≤4H. Bis auf Punktumbenennung ist das hohe Gradprofil dadurch fest: 4H−a Dreiergruppen und a−3H Vierergruppen. Jeder aktive w wird durch seine 2- oder 3-elementige Menge hoher Punkte beschrieben. Verschiedene Rohgeraden teilen höchstens einen davon. Sind beide Stellen einer Doppelgerade aktiv, haben sie genau dieselben hohen Punkte: ein hoher Punkt ist ein voller Zweierblock, und nach K1/Z2 werden solche Punkte auf derselben Rohgeraden von beiden Stellen markiert. Ist nur eine Doppelstelle aktiv, darf sie im projizierten Modell als einfach behandelt werden. Also sind alle Muster einfach, bis auf höchstens ein explizit doppelt besetztes 2- oder 3-Muster. Ein Paar verschiedener hoher Punkte wird in höchstens einer Rohgruppe gebraucht. Das reduziert die Suche auf kleine Teilpackungen von Paaren und Dreiermengen, nicht auf ganze Y-Inzidenzblätter.

**hergeleitet (Prosa)** — Zusätzlich gilt ein entscheidendes Rangbudget, das auch ganz ohne geometrische h-Koordinaten aus den Gruppenregeln folgt:

\[
 \boxed{19\le 2H+p+3(11-M).}\tag{T5}
\]

**hergeleitet (Prosa)** — Die aktiven Stellen tragen insgesamt höchstens 2H+p Dimensionen zu den lokalen Spannräumen bei: höchstens zwei an einer hohen Gruppe, genau eine an einem Paarort, null sonst. Jede inaktive Stelle kann an jedem ihrer drei Punkten den Rang der entsprechenden Eigengruppe um höchstens eins erhöhen. Insgesamt müssen alle lokalen Gruppen ihre Dimensionen (Summe 19) erreichen. Das liefert (T5). Rein kombinatorisch ist der Rangzuwachs je neuer Klasse ebenfalls höchstens eins; in einem Skalarblock sind zwei verschiedene h-Richtungen unabhängig. Dieses Budget ist stärker als eine bloße Zählung der hohen Inzidenzen und wird vor der Enumeration ausgewertet.

## 2. Vollständiger Ausschluss durch Enumeration der aktiven Obermenge

**hergeleitet (Prosa)** — Anhang A enthält das vollständige entscheidende Programm `active-final.cpp`. Es prüft sämtliche (H,M,p,D_a), H=5,…,8, M=9,…,11, mit D_a=0 oder 1 (Zahl doppelt besetzter aktiver Rohgruppen), (T4), 3H≤3M−2p≤4H und (T5). Es prüft die lokalen Regeln aus §1.2, ohne Wurzelpaarwerte, ohne K4 außer der aus Lemma D übernommenen Beschränkung auf eine Doppelgerade, ohne m_β und ohne die inaktiven Inzidenzen. Die Zahlen M,p sind innerhalb des Programms `M,P`, D_a ist `D` (nicht der geometrische Defektraum D). H ist die Zahl hoher Gruppen, nicht die Gesamtzahl skalarer Blöcke.

**hergeleitet (Prosa)** — Vollständigkeit der Mustererzeugung: Für eine aktive Doppelgruppe wird ihre gemeinsame hohe 2- oder 3-Menge zuerst fixiert, die Gradbelegung um zwei erhöht und sämtliche von ihr verwendeten Paare gesperrt. Es genügt, je Gradtyp und Doppelmitgliedschaft bis auf Umnummerierung einen Vertreter zu behalten. Danach bearbeitet `rec` die hohen Punkte in aufsteigender Nummer. `pick` fügt genau die noch fehlenden einfachen Muster mit kleinstem Punkt p hinzu, mit einem oder zwei größeren Punkten. Es prüft freie Paare, Gradgrenzen und die streng aufsteigende Maskenreihenfolge für festes p. Die Restgradschranken sind notwendig: Jeder noch zu belegende Punkt braucht je fehlender Inzidenz mindestens einen anderen noch nicht ausgeschöpften Nachbarn mit freiem Paar; jede verbleibende Stelle liefert zwei oder drei Inzidenzen. Damit kommt jedes zulässige Muster vor. Die Symmetriereduktion `canon` verwirft Muster, deren Multimenge einfacher Masken unter einer Transposition gleichgradiger Punkte (unter Stabilisierung des Doppelmasken-Musters) lexikographisch kleiner wird. Es genügt, dass das globale Minimum jeder Bahn alle Einzeltests besteht; eine exakte Kanonisierung oder exakte Bahnanzahl wird nicht behauptet. Die Prüfzähler sind daher keine Zahl nichtisomorpher Typen.

**hergeleitet (Prosa)** — Vollständigkeit der h- und f-Suche: `req` paart alle Stellen mit genau zwei hohen Inzidenzen, und nur diese, vollständig auf alle möglichen disjunkten Partner mit verschiedener Rohgruppe und disjunkten hohen Punktmengen. `opt` durchläuft alle Matchings der übrigen aktiven Stellen (einschließlich der Wahl, eine Stelle nicht zu paaren). Eine h-Paarung innerhalb einer hohen Dreiergruppe wird ausgeschlossen; dies folgt aus §1.2. Die h-Partnerstellen auf derselben Rohgeraden sind ebenfalls ausgeschlossen. Nicht berücksichtigte K4-Verbote und h-Gleichheiten mit inaktiven Stellen vergrößern nur die Obermenge oder ändern ihre Projektion nicht. Damit sind insbesondere **alle freiwilligen zusätzlichen h-Gleichheiten eines vollständigen Blattes** abgedeckt, nicht nur erzwungene Klassen.

**hergeleitet (Prosa)** — Für die f-Klassen benutzt das Programm eine DSU. An Paarorten und hohen Dreiergruppen werden alle f gleichgesetzt. Bei jeder hohen Vierergruppe verzweigt `dirs` in den Rang-eins-Fall (alle vier gleich) und den Rang-zwei-Fall (für jedes der sechs Paare Gleichheit oder Ungleichheit genau nach (C)). Ungleichheiten werden gesammelt und bei jedem Rekursionsknoten kontrolliert. Eine DSU-Komponente für alle aktiven Stellen wäre unzulässig; im Blatt müssen mindestens zwei verbleiben. Weitere freiwillige f-Gleichheiten braucht man hier nicht zu enumerieren: Sie können eine schon zusammengefallene Klasse nicht auftrennen und keine verletzte Ungleichheit reparieren. Sind die minimal erzwungenen Klassen konsistent und mindestens zwei vorhanden, wäre das Muster ein Überlebender der Relaxation (keine Realisierung); man könnte über einem hinreichend großen Körper verschiedene projektive Klassen wählen. Der Ausschluss stützt sich nur auf notwendige Gleichheiten/Ungleichheiten, ist damit unabhängig von der Körpergröße.

**hergeleitet (Prosa)** — Das Programm beendet alle ausgegebenen Teilfälle mit `complete` oder `rank-budget`, keinen mit `TIME LIMIT`, und in jedem durchlaufenen Teilfall gilt `survivors=0`. Die Zeilen `rank-budget` sind direkte Anwendungen von T5 vor Erzeugung. Alle acht Aufrufe, getrennt nach H und aktiver Rohmultiplizität, hatten ein internes 25-Sekunden-Limit. Die vollständige Rohausgabe steht im Anhang. Der Code ist ganzzahlig; keine Gleitkomma- oder Primkörperstichprobe. Die bloßen Musterzahlen sind für die Folgerung nicht ausschlaggebend; entscheidend sind Vollständigkeit der Projektion und der leere Rest.

| n | n₂ | zulässige H | einfache Rohgeraden | eine Doppelgerade | K(n)+Z7 |
|---:|---:|---|---|---|---|
| 11 | 8 | 5–8 | leer | leer | leer |
| 12 | 7 | 5–7 | leer | leer | leer |
| 13 | 6 | 5–6 | leer | leer | leer |
| 14 | 5 | 5 | leer | leer | leer |

**hergeleitet (Prosa)** — Warum dies wirklich alle Steigungsblätter ausschließt: Gäbe es ein K(n)-Blatt mit zulässiger vollständiger h-Partition und einem gemeinsamen W₂, ergäbe dessen aktiver Träger eine der oben vollständig durchlaufenen Musterklassen. Die tatsächliche h-Partition induziert eines der Matchings, und die tatsächlichen f-Klassen bestehen die entsprechende Verzweigung in `dirs`. T1–T5 gelten für dieses Blatt. Es müsste also wenigstens einen Überlebenden geben. Der Widerspruch erfolgt bereits vor sämtlichen Gleichheitszuordnungen der Wurzelwerte. Es gibt folglich kein vollständiges Blatt, dessen Inzidenzen/Wurzelpaare/h-Klassen/Restträger an eine geometrische Prüfung weiterzugeben wären. **Abweichung vom wörtlichen Suchweg des Auftrags:** keine Ausgabe oder Zählung aller K(n)-Inzidenz-/Steigungsblätter; stattdessen eine vollständig enumerierte notwendige Projektion, die alle diese Blätter gleichzeitig ausschließt. Die alternativen, während der Erkundung versuchten vollständigen Skalar-Rohmusterläufe sind durch diesen stärkeren entscheidenden Lauf ersetzt; ihre Zwischenstände tragen keine Schlussfolgerung.

## 3. Die drei offenen Teilfälle K(13) ohne Z7

**hergeleitet (Prosa)** — Für die gesondert verlangte K(13)-Frage ohne Z7 ist die vorige Leere nicht verwendbar. Anhang B enthält deshalb eine eigenständige Skalar-zuerst-Enumeration `double2.cpp`. Bei n=13 gibt es sechs Zweierblöcke; nach K5 sind davon S=5 oder 6 skalar. Sei A_s die gesamte skalare Inzidenzzahl. Es gibt 19−2S eindimensionale Eigengruppen an den übrigen Punkten; jede davon hat eine oder zwei Stellen. Die Zahl q der dort erzwungenen h-Paarungen ist exakt

\[
 q=(33-A_s)-(19-2S)=14+2S-A_s,
 \qquad 0\le q\le5.
\]

**hergeleitet (Prosa)** — Zuerst werden die S Skalarpunkte durch ihre sortierten Grade 2,3,4 und die Rohgruppen durch ihre Teilmengen dieser S Punkte beschrieben. Die Doppelgruppe hat auf Skalarpunkten gemeinsame Inzidenzen, ihre Zahl ist c bei S=6 und c oder c−1 bei S=5. Für einfache Rohgruppen werden sämtliche Mengen der Größe 2 oder 3 ohne wiederverwendetes Punktpaar durch `gen` gewählt; die fehlenden Grade werden durch genau die nötigen singleton-Mengen aufgefüllt, alle restlichen einfachen Rohgruppen haben leere Skalarmenge. Somit sind auch mehrere einfache Rohgruppen mit derselben singleton- oder leeren Skalarmenge enthalten. `canon` reduziert wie in Anhang A nur durch zulässige Punktumbenennung, keine nicht gerechtfertigte Identifikation unterschiedlicher vollständiger Blätter. Die Skalar-Wurzelpaare werden mit beiden Bijektionen je Gleichheit und einer DSU für die 33 Steigungsslots festgelegt. Zwei gleiche Slots innerhalb einer Stelle verwerfen den Zweig.

**hergeleitet (Prosa)** — Ist S=5, folgt in `twopoint` die vollständige Wahl der Stellemenge am einzigen Nichtskalar-Zweierpunkt (zwei bis vier Stellen) und ihrer ungeordneten Zerlegung in zwei nichtleere Eigengruppen von Größe höchstens zwei. Bei Mitwirkung der Doppelgruppe müssen beide Doppelstellen markiert sein. Beide Gleichheitszuordnungen je Zweiergruppe werden geprüft, und die beiden Gruppen müssen verschiedene Wurzelpaare haben. Die nötigen h-Paarungen dürfen keine Stelle mehrfach und nie zwei Stellen derselben Rohgruppe benutzen. Für S=6 entfällt dieser Schritt. Danach erzeugt `ones` die Einerpunkte: wähle den kleinsten noch nicht vollständig zugeordneten Stellenindex und verbinde seinen nächsten freien Slot entweder mit einem freien Slot einer anderen noch ungepaarten Stelle oder mit einem eigenen neuen Punkt. Genau q (abzüglich der schon am Nichtskalarpunkt benutzten) disjunkte Paarungen und genau 13 Punkte werden verlangt. Das erzeugt jede Einerpunktpartition bis auf Umnummerierung: An einem Einerpunkt sind höchstens zwei Stellen, und die Reihenfolge der freien Slotnummern einer Stelle ist zunächst beliebig. Für jede gewünschte Zuordnung kann man die freien Slots in der Reihenfolge ihrer späteren Belegung nummerieren; alle möglichen Wurzelpaarorientierungen an den zuvor belegten Skalarpunkten werden durchlaufen. Deshalb ist die Wahl des jeweils kleinsten freien Slots kein zusätzlicher geometrischer Filter.

**hergeleitet (Prosa)** — Die Rohgruppen-Schnittmatrix `meet` verlangt bei jedem neuen Punkt, dass verschiedene Rohgruppen nur einmal aufeinandertreffen. Die Doppelgruppe muss genau k der neun anderen Stellen treffen; ein Überschreiten wird früh abgeschnitten. Eine h-Paarung zweier einfacher Rohgruppen darf keine dritte doppelte Rohgruppe treffen, weder schon beim Setzen noch durch spätere Inzidenzen. `geo` prüft diesen monotonen K4-Filter. Eine Skalargruppe mit zwei Stellen muss am Ende zwei h-Klassen haben. Freiwillige h-Gleichheiten sind für den Ausschluss von K(n) ohne Z7 nicht nötig: Man kann sie vergessen und alle nicht erzwungenen Klassen trennen; dadurch wird keine Wurzelgleichheit zerstört und keine der Klassenregeln verschärft. Ebenso kann man zusätzliche freiwillige globale Steigungsgleichheiten vergessen, da erzwungene Gleichheiten vollständig erfasst und verbotene Gleichheiten monoton geprüft werden. Der m_β≤13-Filter wird nicht benutzt. Es handelt sich also gegebenenfalls um eine Obermenge, deren Leere genügt.

**hergeleitet (Prosa)** — Die sechs Aufrufe, je (c,k) und S, hatten ein internes 15-Sekunden-Limit. Jeder ausgewiesene Gradprofilzweig endet mit `empty`, keiner mit `TIME LIMIT`, kein `LEAF`. Vollständige Rohausgabe in Anhang B. Die bei K §3.3 noch offenen drei Teilfälle sind damit geschlossen innerhalb des dortigen notwendigen Kerns, unabhängig von Z7.

| (c,k) | S=5 | S=6 | K(13) ohne Z7 |
|---|---|---|---|
| (2,3) | vollständig leer | vollständig leer | leer |
| (3,2) | vollständig leer | vollständig leer | leer |
| (3,3) | vollständig leer | vollständig leer | leer |

## 4. K₀ bei n=13 und n=14 — neue Quotientenzählung

### 4.1 Die unteren 15 Punkte

**übernommen (Quelle)** — K §2.2 (Zusatz zu (g)): K₀={h:κ·h=0 als Kubik}. Bei regulären Punkten und Koszulrang neun kann dim K₀ höchstens eins sein. Bei dim K₀=2 lägen alle h in K₀ (weil ker κ(P)=K₀), also Koszulrang höchstens sechs; dim K₀=3 widerspricht schon der Regularität. Ist K₀=Fh₀ eindimensional, gibt es höchstens drei Stellen mit h∈K₀: ihre Θ-Klassen hängen bei festem h₀ linear von den drei Koordinaten der Normalen ab. Die beiden nicht durch P_* laufenden Rohgeraden pro Nichtkern-h folgen aus der Kubikfaktorisierung (G1b); κ(P_*)=0. Eine feste Rohgerade hat höchstens zwei Stellen und ihre h sind unabhängig, weil der lineare Θ-Lift auf U_L bei einem regulären markierten Punkt höchstens zweidimensional ist. Diese Eingänge werden nicht aus weiteren Dateien neu hergeleitet.

**hergeleitet (Prosa)** — Nehme dim K₀=1 an, und setze Q=F³/K₀, dim Q=2. Für h∉K₀ heißt die projektive Richtung [h̄] in Q die Faser seiner Rohgeraden. Sie ist auf einer Rohgeraden eindeutig: Wähle irgendeinen regulären markierten Punkt P dieser Geraden. Das von κ(P) induzierte Nichtnullfunktional auf Q hat eindimensionalen Kern, in dem alle Nichtnullbilder h̄ der Stellen dieser Geraden liegen. Derselbe Schluss gilt, wenn der Punkt auf der Geraden liegt, ohne für jede ihrer Stellen markiert zu sein.

**hergeleitet (Prosa)** — Eine Faser kann höchstens zwei verschiedene Rohgeraden außerhalb P_* enthalten. Denn für verschiedene h mit proportionalen Nichtnullbildern sind die Kubiken κ·h proportional und nicht null. Jede zugehörige Rohgerade ist ein linearer Faktor dieser einen Kubik. Drei verschiedene lineare Faktoren würden den ganzen Grad drei ausschöpfen; weil die Kubik bei P_* verschwindet, müsste wenigstens eine der drei Geraden durch P_* laufen. Zwei verschiedene Fasern können keinen gemeinsamen regulären Punkt haben: Das Nichtnullfunktional κ(P) auf Q kann nicht zwei verschiedene projektive Richtungen annihilieren.

**hergeleitet (Prosa)** — Der Koszulrang neun bedeutet, dass die elf Tensoren n_w⊗h_w den ganzen neun-dimensionalen Raum F³⊗F³ aufspannen (n_w Rohgeradennormale, Nichtnullskalierung unerheblich). Nach Quotient nach F³⊗K₀ spannen die Bilder n_w⊗h̄_w den sechsdimensionalen Raum F³⊗Q. Für eine gegebene Rohgerade mit Nichtkern-h sind alle diese Bilder proportional, denn sowohl die Normale als auch die Faser sind fest. Daher braucht man mindestens sechs verschiedene Rohgeraden mit Nichtkern-h. Sei L deren Anzahl und f die Anzahl ihrer Fasern. Es gilt L≥6 und f≥⌈L/2⌉≥3.

**hergeleitet (Prosa)** — Wähle auf jeder dieser L Geraden eine Stelle mit Nichtkern-h und ihre drei markierten regulären Punkte. Innerhalb einer Faser gibt es eine oder zwei Geraden: eine benötigt drei Punkte, zwei benötigen mindestens fünf, da verschiedene Geraden höchstens einen Punkt gemeinsam haben. Verschiedene Fasern haben disjunkte reguläre Punktmengen. Es folgt

\[
 \boxed{ n\ge 3f+2(L-f)=2L+f\ge15.}\tag{Q1}
\]

**hergeleitet (Prosa)** — Damit ist K₀=0 für n=13,14 hergeleitet, ohne das Sieben-Vollblock-Argument G1a zu verbessern. Die Klassengrenze, das Matching, Z5, Z6 und Lemma D stehen im betrachteten Chart nun auch bei n=13,14 zur Verfügung.

### 4.2 Welche Regeln fallen bei dim K₀=1 weg? Korrigiertes Budget

**hergeleitet (Prosa)** — Falls man den Quotientenfall allgemeiner betrachtet, gelten K1 (Gradgrenzen, Paar-Eindeutigkeit, gemeinsame markierte volle Punkte auf derselben Doppelgeraden), die lokale Eigenraumzerlegung von K2 und die Wurzelpaarregeln weiter. Die Beschränkung auf höchstens zwei Mitglieder einer eindimensionalen Eigengruppe in K2/K3 gilt dagegen nur für Nichtkern-h. Die einzige Kernklasse kann bis zu drei Stellen enthalten; an einem regulären Einerblock bleibt wegen e≤2 die Grenze zwei, an einer Eigengeraden eines Nichtskalar-Zweierblocks ist eine Dreiergruppe möglich. Das globale Matching kann durch zwei oder drei verschiedene Paarorte einer Kernklasse ersetzt werden; eine Kernstelle kann mehrfach gepaart sein. Das Überschussbudget Z5/K5 in seiner bisherigen Form, die Doppellinienfilter K4/Z6 und die daraus folgende Lemma-D-Reduktion dürfen nicht unverändert angenommen werden. Insbesondere folgt die Z6-Schranke drei für einen doppelten U_L-Kern nicht aus der alten Konikbüschelrechnung: die Einschränkung h↦κ·h hat auf U_L den nichttrivialen Kern K₀. Z7 selbst bleibt in Vektorform gültig, aber die Unterstützungsschranken T1–T5 und die Parallelitäts-Tabelle in der obigen Form hängen an der Klassengrenze zwei; sie wurden nicht auf Dreierkernklassen übertragen.

**hergeleitet (Prosa)** — Man kann diesen größeren Quotientenfall trotzdem rein durch Zählung ausschließen. Sei j die Zahl Stellen mit h∈K₀, also 0≤j≤3. Die Summe der Überschüsse e_g−1 aller eindimensionalen Gruppen ist höchstens

\[
 \binom{j}{2}+\left\lfloor\frac{11-j}{2}\right\rfloor\le7.
 \tag{Q2}
\]

**hergeleitet (Prosa)** — Für die Kernklasse: Eine Gruppe der Größe r trägt r−1≤binom(r,2) bei. Jedes ungeordnete Paar Kernstellen kann in höchstens einer solchen Gruppe vorkommen, da die beiden Stellen nicht auf derselben Rohgeraden liegen dürfen und zwei verschiedene Rohgeraden höchstens einen Punkt teilen. Für Nichtkernklassen gelten höchstens zwei Stellen, also maximal floor((11−j)/2) Paarungen. Keine eindimensionale Gruppe mischt Kern- und Nichtkern-h. Jeder Skalarzweierblock trägt Überschuss höchstens zwei. Daher 33−19=14≤2S+7; S≥4 und n≤15. Zusammen mit Q1 ist n=15, n₂=4 und S=4 zwingend. Für j≤2 wäre der rechte Ausdruck in Q2 sogar höchstens fünf, dann 14≤8+5 unmöglich. Also j=3 und acht Stellen haben Nichtkern-h.

### 4.3 Ausschluss auch von n=15 bei dim K₀=1

**hergeleitet (Prosa)** — Bei n=15 muss Gleichheit in Q1 herrschen: L=6, f=3, genau zwei Nichtkern-Geraden je Faser. Die drei markierten Punkte je ausgewählter Geraden und der gemeinsame markierte Schnittpunkt je Faser ergeben genau 5 Punkte pro Faser; alle 15 Y-Punkte sind in diesen drei disjunkten Fünfermengen. Acht Nichtkern-Stellen auf sechs Rohgeraden mit höchstens zwei Stellen pro Rohgerade erfordern zwei verschiedene Rohgeraden mit je zwei Nichtkern-Stellen.

**hergeleitet (Prosa)** — Auf jeder der sechs Rohgeraden liegen unter den 15 Y-Punkten genau die drei ausgewählten Punkte: keine Punkte aus einer anderen Faser (sonst würde κ(P) zwei verschiedene Richtungen in Q annihilieren); auf der anderen Geraden derselben Faser kann nur ihr bereits mitgezählter gemeinsamer Schnittpunkt liegen. Also müssen auf jeder der beiden doppelten Nichtkern-Geraden beide Stellen dieselben drei Punkte markieren. Ihre h-Richtungen sind unabhängig (Θ-Unabhängigkeit auf einer festen Rohgeraden). Folglich sind alle drei markierten Punkte Zweierblöcke: ein Einerblock kann nicht beide Richtungen tragen. Zwei solche Geraden benötigen mindestens 3+3−1=5 verschiedene Zweierblöcke. Es gibt bei n=15 aber nur vier. Widerspruch. Dieser Ausschluss benutzt weder Z6 noch Lemma D im K₀≠0-Fall und kein Z7.

**hergeleitet (Prosa)** — Schluss für Aufgabe 4: K₀≠0 ist im gesamten regulären Dreipunktchart ohne P_*-Rohgeraden ausgeschlossen, nicht lediglich für n=13,14. Dieser Zusatz über n=15 ist neu und sollte besonders gegengelesen werden (Eingänge: Koszulrang neun, kubische Faktorisierung, Θ-Lift auf fester Rohgerade, reguläre Inzidenzen und lokale Spannbedingung).

## 5. Bilanz und Gegenlesepunkte

| Gegenstand | Ergebnis | Tragender Eingang |
|---|---|---|
| Aufgabe 1 | lokale Tabelle, (C), T1–T5 | Z7 + K1–K3, Lemma D, Spannbedingung |
| Aufgabe 2 | K(11),…,K(14) + Z7 vollständig leer | vollständige aktive Obermengen-Enumeration, T5 |
| Aufgabe 3 | drei alte K(13)-Doppelzweige ohne Z7 leer | Skalar-zuerst-Enumeration, K1–K5 und Lemma D |
| Aufgabe 4 | K₀=0; sogar n=15 bei dim K₀=1 unmöglich | Q1–Q2, Θ/Koszulrang, reguläre Fasern |
| Aufgabe 5 | reguläre Dreipunkt-Familie ohne P_*-Rohgeraden leer | K(10) aus K/F; n=11,…,14 neu; K₀≠0 neu |

**hergeleitet (Prosa)** — Die Pilotpartition n=10 ist als Quellenbefund bereits leer. Bei K₀=0 gibt K5 n≤14, und die Markierungs-/Dimensionszahlen geben n≥10. Alle n=11,…,14 sind mit Z7 ausgeschlossen, unabhängig davon, ob u_Ω=9 oder 8. Q1–Q2 erledigen K₀≠0 in dieser regulären Familie. Die Entscheidung setzt voraus, dass die übernommenen Z7-, Z6-, Lemma-D- und Θ/Koszul-Eingänge tragen, wie im Auftrag vorgegeben. Der algebraische Teil §4 ist von der Rechnerleere logisch getrennt. Kein neuer Rangabschluss für m=10 und kein Übergang auf nichtreguläre oder größere Träger.

**offen** — Unabhängige Gegenlesung der neuen Argumente und ein unabhängiger Nachlauf der beiden Programme fehlen. Besonders prüfen: (i) die Rang-zwei-Komplementregel und die Mindestgröße neun auch mit einer aktiven Doppelgruppe; (ii) das aktive Rangbudget T5 und die vollständige Projektion der freiwilligen h-Paare; (iii) die Vollständigkeit der Punktrekursion und die Symmetriereduktion; (iv) in Anhang B die freie Slotnummerierung bei nachgelagerter Einerpunktbildung; (v) die Quotientenfaserzählung und der Gleichheitsfall n=15. Keine offenen Zeitlimit-Teilfälle in den beiden entscheidenden Läufen. Die Gesamtzahl der ursprünglichen vollständigen Steigungsblätter ist ausdrücklich nicht ermittelt worden.

## Anhang A — vollständiger entscheidender Z7-Lauf

**hergeleitet (Prosa)** — Vollständiges C++17-Skript `active-final.cpp`. Übersetzen: `g++ -O3 -std=c++17 active-final.cpp -o active-final`. Die acht Aufrufe sind unten in der Reihenfolge ihrer zusammengefassten Rohausgabe angegeben.

```cpp
#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=vector<int>;using Q=array<int,4>;
int H,M,D,A,P,goal[8],deg[8],msk[11],rid[11],at[8],mt[11],bidx[8][8];
int pc(int m){return __builtin_popcount((unsigned)m);} int bit(int m){return __builtin_ctz((unsigned)m);} V elems(int m){V v;while(m){int p=bit(m);m^=1<<p;v.push_back(p);}return v;}
struct DS{int p[11];DS(){iota(p,p+11,0);}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int a,int b){p[root(a)]=root(b);}};
vector<Q> quad;vector<pair<int,int>> ne;vector<pair<int,int>> R;vector<array<int,256>> swaps;
U calls,patterns,canons,pairs,htests,survivors;bool halt=false;chrono::steady_clock::time_point deadline;
bool mult(DS const&d){for(int w=1;w<M;w++)if(d.root(w)!=d.root(0))return true;return false;}
bool inequalities(DS const&d){for(auto [a,b]:ne)if(d.root(a)==d.root(b))return false;return true;}
bool dirs(int i,DS d){if(!mult(d)||!inequalities(d))return false;if(i==(int)quad.size())return true;auto q=quad[i];DS p=d;for(int j=1;j<4;j++)p.join(q[0],q[j]);if(dirs(i+1,p))return true;int old=ne.size();for(int j=0;j<4;j++)for(int k=j+1;k<4;k++){int a=-1,b=-1;for(int t=0;t<4;t++)if(t!=j&&t!=k){if(a<0)a=q[t];else b=q[t];}if(mt[a]==b)d.join(q[j],q[k]);else ne.emplace_back(q[j],q[k]);}bool ans=dirs(i+1,d);ne.resize(old);return ans;}
bool opt(int avail,DS d){if(!avail){++htests;ne.clear();return dirs(0,d);}int a=bit(avail);avail^=1<<a;if(opt(avail,d))return true;for(int b:elems(avail))if(rid[a]!=rid[b]){bool ok=true;for(int p:elems(msk[a]&msk[b]))if(goal[p]==3)ok=false;if(!ok)continue;mt[a]=b;mt[b]=a;if(opt(avail^(1<<b),d))return true;mt[a]=mt[b]=-1;}return false;}
bool req(int avail,DS d){if(!mult(d))return false;if(!avail){++pairs;int optmask=0;for(int w=0;w<M;w++)if(mt[w]<0)optmask|=1<<w;return opt(optmask,d);}int a=bit(avail);avail^=1<<a;for(int b:elems(avail))if(rid[a]!=rid[b]&&!(msk[a]&msk[b])){mt[a]=b;mt[b]=a;DS e=d;e.join(a,b);if(req(avail^(1<<b),e))return true;mt[a]=mt[b]=-1;}return false;}
int swapped(int m,int a,int b){if(((m>>a)^(m>>b))&1)m^=(1<<a)|(1<<b);return m;}
void makeswaps(int dm){swaps.clear();for(int a=0;a<H;a++)for(int b=a+1;b<H;b++)if(goal[a]==goal[b]&&((dm>>a)&1)==((dm>>b)&1)){array<int,256> z;for(int m=0;m<(1<<H);m++)z[m]=swapped(m,a,b);swaps.push_back(z);}}
bool canon(){int cnt[256]={};int first=D?1:0;for(int i=first;i<(int)R.size();i++)++cnt[R[i].first];for(auto const&z:swaps){int hi=-1,delta=0;for(int i=first;i<(int)R.size();i++){int m=R[i].first,t=z[m];if(cnt[m]==cnt[t])continue;int j=max(m,t);if(j>hi){hi=j;delta=cnt[z[j]]-cnt[j];}}if(delta<0)return false;}return true;}
void check(){++patterns;int w=0;fill(at,at+H,0);for(int i=0;i<(int)R.size();i++)for(int j=0;j<R[i].second;j++){msk[w]=R[i].first;rid[w]=i;for(int p:elems(msk[w]))at[p]|=1<<w;++w;}assert(w==M);DS d;quad.clear();for(int p=0;p<H;p++){V v=elems(at[p]);assert((int)v.size()==goal[p]);if(v.size()==3){d.join(v[0],v[1]);d.join(v[0],v[2]);}else quad.push_back({v[0],v[1],v[2],v[3]});}if(!mult(d)||!canon())return;++canons;fill(mt,mt+M,-1);int avail=0;for(int w=0;w<M;w++)if(pc(msk[w])==2)avail|=1<<w;assert(pc(avail)==2*P);if(req(avail,d)){++survivors;if(survivors<=3){cout<<"SURVIVOR masks=";for(auto [m,k]:R)cout<<m<<"x"<<k<<",";cout<<" hmate=";for(int w=0;w<M;w++)cout<<mt[w]<<",";cout<<"\n"<<flush;}}}
U edge(int a,int b){return 1ULL<<bidx[a][b];} U edges(int m){U x=0;V v=elems(m);for(int a:v)for(int b:v)if(a<b)x|=edge(a,b);return x;}
void rec(int p,int rem,U used);
void pick(int p,int rem,U used,int left,int minmask){if(halt)return;if(!left){rec(p+1,rem,used);return;}if(rem<left)return;int vmask=0;for(int q=p+1;q<H;q++)if(deg[q]<goal[q]&&!(used&edge(p,q)))vmask|=1<<q;if(pc(vmask)<left)return;for(int a:elems(vmask)){int mask=(1<<p)|(1<<a);if(mask>=minmask){U e=edge(p,a);++deg[p];++deg[a];R.push_back({mask,1});pick(p,rem-1,used|e,left-1,mask+1);R.pop_back();--deg[p];--deg[a];if(halt)return;}for(int b:elems(vmask))if(b>a&&!(used&edge(a,b))){int mask=(1<<p)|(1<<a)|(1<<b);if(mask<minmask)continue;U e=edge(p,a)|edge(p,b)|edge(a,b);++deg[p];++deg[a];++deg[b];R.push_back({mask,1});pick(p,rem-1,used|e,left-1,mask+1);R.pop_back();--deg[p];--deg[a];--deg[b];if(halt)return;}}}
void rec(int p,int rem,U used){if(halt)return;if((++calls&16383)==0&&chrono::steady_clock::now()>=deadline){halt=true;return;}if(p==H){if(!rem)check();return;}int deficit=0;for(int a=p;a<H;a++){int need=goal[a]-deg[a],free=0;for(int b=p;b<H;b++)if(a!=b&&deg[b]<goal[b]&&!(used&edge(a,b)))++free;if(need<0||need>free)return;deficit+=need;}if(deficit<2*rem||deficit>3*rem)return;pick(p,rem,used,goal[p]-deg[p],0);}
int main(int argc,char**argv){H=atoi(argv[1]);D=atoi(argv[2]);deadline=chrono::steady_clock::now()+chrono::seconds(atoi(argv[3]));int ix=0;for(int a=0;a<H;a++)for(int b=a+1;b<H;b++)bidx[a][b]=bidx[b][a]=ix++;for(M=9;M<=11;M++)for(P=0;P<=min(M/2,19-2*H);P++){A=3*M-2*P;if(A<3*H||A>4*H)continue;if(2*H+P+3*(11-M)<19){cout<<"H="<<H<<" D="<<D<<" M="<<M<<" P="<<P<<" result=rank-budget\n";continue;}for(int p=0;p<H;p++)goal[p]=p<4*H-A?3:4;patterns=canons=pairs=htests=survivors=calls=0;fill(deg,deg+H,0);if(!D){R.clear();makeswaps(0);rec(0,M,0);}else for(int dm=0;dm<(1<<H);dm++)if(pc(dm)>=2&&pc(dm)<=3){bool ok=true;for(int a=0;a<H;a++)for(int b=a+1;b<H;b++)if(goal[a]==goal[b]&&swapped(dm,a,b)<dm)ok=false;if(!ok)continue;makeswaps(dm);fill(deg,deg+H,0);for(int p:elems(dm))deg[p]+=2;R={{dm,2}};rec(0,M-2,edges(dm));if(halt)break;}cout<<"H="<<H<<" D="<<D<<" M="<<M<<" P="<<P<<" goal=";for(int p=0;p<H;p++)cout<<goal[p];cout<<" patterns="<<patterns<<" canonical="<<canons<<" pairings="<<pairs<<" htests="<<htests<<" survivors="<<survivors<<" result="<<(halt?"TIME LIMIT":"complete")<<"\n"<<flush;if(halt)return 0;}}
```

```sh
for h in 5 6 7 8; do
  for d in 0 1; do
    ./active-final "$h" "$d" 25 > "final-$h-$d.log" &
  done
done
wait
cat final-*.log
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe der acht Aufrufe (in Dateinamensreihenfolge).

```text
H=5 D=0 M=9 P=4 goal=34444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=5 D=0 M=10 P=5 result=rank-budget
H=5 D=1 M=9 P=4 goal=34444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=5 D=1 M=10 P=5 result=rank-budget
H=6 D=0 M=9 P=2 goal=344444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=9 P=3 goal=333444 patterns=6 canonical=1 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=9 P=4 goal=333334 patterns=180 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=10 P=3 result=rank-budget
H=6 D=0 M=10 P=4 goal=334444 patterns=30 canonical=2 pairings=12 htests=20 survivors=0 result=complete
H=6 D=0 M=10 P=5 goal=333344 patterns=31 canonical=3 pairings=0 htests=0 survivors=0 result=complete
H=6 D=0 M=11 P=5 result=rank-budget
H=6 D=1 M=9 P=2 goal=344444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=1 M=9 P=3 goal=333444 patterns=70 canonical=9 pairings=10 htests=30 survivors=0 result=complete
H=6 D=1 M=9 P=4 goal=333334 patterns=90 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=6 D=1 M=10 P=3 result=rank-budget
H=6 D=1 M=10 P=4 goal=334444 patterns=39 canonical=9 pairings=54 htests=78 survivors=0 result=complete
H=6 D=1 M=10 P=5 goal=333344 patterns=56 canonical=7 pairings=0 htests=0 survivors=0 result=complete
H=6 D=1 M=11 P=5 result=rank-budget
H=7 D=0 M=9 P=0 goal=3444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=9 P=1 goal=3334444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=9 P=2 goal=3333344 patterns=480 canonical=5 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=9 P=3 goal=3333333 patterns=23940 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=10 P=1 result=rank-budget
H=7 D=0 M=10 P=2 goal=3344444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=10 P=3 goal=3333444 patterns=2424 canonical=33 pairings=16 htests=84 survivors=0 result=complete
H=7 D=0 M=10 P=4 goal=3333334 patterns=14670 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=0 M=11 P=3 result=rank-budget
H=7 D=0 M=11 P=4 result=rank-budget
H=7 D=0 M=11 P=5 goal=3333344 patterns=4590 canonical=34 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=0 goal=3444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=1 goal=3334444 patterns=18 canonical=1 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=2 goal=3333344 patterns=1008 canonical=13 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=9 P=3 goal=3333333 patterns=624 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=10 P=1 result=rank-budget
H=7 D=1 M=10 P=2 goal=3344444 patterns=78 canonical=7 pairings=6 htests=294 survivors=0 result=complete
H=7 D=1 M=10 P=3 goal=3333444 patterns=3822 canonical=150 pairings=180 htests=1316 survivors=0 result=complete
H=7 D=1 M=10 P=4 goal=3333334 patterns=3552 canonical=1 pairings=0 htests=0 survivors=0 result=complete
H=7 D=1 M=11 P=3 result=rank-budget
H=7 D=1 M=11 P=4 result=rank-budget
H=7 D=1 M=11 P=5 goal=3333344 patterns=4592 canonical=87 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=9 P=0 goal=33333444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=9 P=1 goal=33333334 patterns=13860 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=10 P=0 goal=33444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=10 P=1 goal=33334444 patterns=72 canonical=1 pairings=1 htests=178 survivors=0 result=complete
H=8 D=0 M=10 P=2 goal=33333344 patterns=114120 canonical=151 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=10 P=3 goal=33333333 patterns=1619520 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=0 M=11 P=1 result=rank-budget
H=8 D=0 M=11 P=2 result=rank-budget
H=8 D=0 M=11 P=3 goal=33333444 patterns=464280 canonical=1326 pairings=558 htests=6758 survivors=0 result=complete
H=8 D=1 M=9 P=0 goal=33333444 patterns=120 canonical=1 pairings=1 htests=366 survivors=0 result=complete
H=8 D=1 M=9 P=1 goal=33333334 patterns=1290 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=10 P=0 goal=33444444 patterns=0 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=10 P=1 goal=33334444 patterns=1746 canonical=50 pairings=26 htests=6980 survivors=0 result=complete
H=8 D=1 M=10 P=2 goal=33333344 patterns=56466 canonical=103 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=10 P=3 goal=33333333 patterns=26730 canonical=0 pairings=0 htests=0 survivors=0 result=complete
H=8 D=1 M=11 P=1 result=rank-budget
H=8 D=1 M=11 P=2 result=rank-budget
H=8 D=1 M=11 P=3 goal=33333444 patterns=254640 canonical=2506 pairings=3466 htests=53340 survivors=0 result=complete
```

## Anhang B — vollständiger Lauf der alten Doppelgeradenfälle ohne Z7

**hergeleitet (Prosa)** — Vollständiges C++17-Skript `double2.cpp`. Übersetzen: `g++ -O3 -std=c++17 double2.cpp -o double2`.

```cpp
#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=vector<int>;using B=array<int,2>;const int N=11;
int S,C,K,goal[6],deg[6],mask[N],rid[N],slot[N][3],mt[N],meet[10][10],kneed;bool hit=false,halt=false;U patterns=0,canonicalpatterns=0,localnodes=0,fullnodes=0;chrono::steady_clock::time_point deadline;vector<pair<int,int>> R;vector<int> large,at[6];vector<U> em;vector<array<int,64>> swaps;
int pc(int m){return __builtin_popcount((unsigned)m);}V elems(int m){V v;while(m){int p=__builtin_ctz((unsigned)m);v.push_back(p);m^=1<<p;}return v;}
struct DS{array<int,33> p;DS(){iota(p.begin(),p.end(),0);}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int a,int b){p[root(a)]=root(b);}};
B pp(int w,int j){B x;int a=0;for(int k=0;k<3;k++)if(k!=j)x[a++]=3*w+k;return x;}
bool equal(DS const&d,B a,B b){int x=d.root(a[0]),y=d.root(a[1]),z=d.root(b[0]),t=d.root(b[1]);return (x==z&&y==t)||(x==t&&y==z);}
B neq1,neq2;bool hasneq=false;
bool good(DS const&d){for(int w=0;w<N;w++)for(int j=0;j<3;j++)for(int k=0;k<j;k++)if(d.root(3*w+j)==d.root(3*w+k))return false;return !hasneq||!equal(d,neq1,neq2);}
int swapped(int m,int a,int b){if(((m>>a)^(m>>b))&1)m^=(1<<a)|(1<<b);return m;}
void makeswaps(int dm){swaps.clear();for(int a=0;a<S;a++)for(int b=a+1;b<S;b++)if(goal[a]==goal[b]&&((dm>>a)&1)==((dm>>b)&1)){array<int,64> z;for(int m=0;m<(1<<S);m++)z[m]=swapped(m,a,b);swaps.push_back(z);}}
bool canon(){int cnt[64]={};for(int i=1;i<(int)R.size();i++)++cnt[R[i].first];for(auto const&z:swaps){int hi=-1,delta=0;for(int i=1;i<(int)R.size();i++){int m=R[i].first,t=z[m];if(cnt[m]==cnt[t])continue;int j=max(m,t);if(j>hi){hi=j;delta=cnt[z[j]]-cnt[j];}}if(delta<0)return false;}return true;}
bool timecheck(){if(chrono::steady_clock::now()>=deadline)halt=true;return halt;}
int touches(){int k=0;for(int r=1;r<10;r++)k+=meet[0][r];return k;}
bool geo(){if(touches()>K)return false;for(int w=0;w<N;w++)if(mt[w]>=0&&rid[w]!=0&&rid[mt[w]]!=0&&(meet[0][rid[w]]||meet[0][rid[mt[w]]]))return false;return true;}
bool addpoint(V const&ws,vector<B>&edges){int m=0;for(int w:ws)m|=1<<rid[w];V rs=elems(m);for(int a:rs)for(int b:rs)if(a<b&&meet[a][b])return false;for(int a:rs)for(int b:rs)if(a<b){meet[a][b]=meet[b][a]=1;edges.push_back({a,b});}return true;}
void undo(vector<B>const&es){for(auto [a,b]:es)meet[a][b]=meet[b][a]=0;}
bool pairOK(int a,int b){return rid[a]!=rid[b]&&mt[a]<0&&mt[b]<0;}
int freepos(int w){for(int j=0;j<3;j++)if(slot[w][j]<0)return j;return -1;}
void print(DS const&d){cout<<"LEAF S="<<S<<" c="<<C<<" k="<<K<<"\n";for(int w=0;w<N;w++){cout<<w<<" L"<<rid[w]<<":";for(int j=0;j<3;j++)cout<<" "<<slot[w][j]<<":"<<d.root(3*w+j);cout<<" mate="<<mt[w]<<"\n";}}
bool ones(DS d,int left,int p){++fullnodes;if((fullnodes&16383)==0&&timecheck())return false;int a=-1,avail=0;for(int w=0;w<N;w++)if(freepos(w)>=0){if(a<0)a=w;if(mt[w]<0)++avail;}if(2*left>avail)return false;if(a<0){if(left||p!=13||touches()!=K)return false;for(int z=0;z<S;z++)if(at[z].size()==2&&mt[at[z][0]]==at[z][1])return false;print(d);return true;}int j=freepos(a);slot[a][j]=p;if(left&&mt[a]<0)for(int b=a+1;b<N;b++)if(freepos(b)>=0&&pairOK(a,b)){int k=freepos(b);vector<B> ed;if(!addpoint({a,b},ed))continue;slot[b][k]=p;mt[a]=b;mt[b]=a;if(geo()){B x=pp(a,j),y=pp(b,k);for(int f=0;f<2;f++){DS e=d;e.join(x[0],y[f]);e.join(x[1],y[1-f]);if(good(e)&&ones(e,left-1,p+1))return true;if(halt)break;}}mt[a]=mt[b]=-1;slot[b][k]=-1;undo(ed);if(halt)break;}if(!halt&&ones(d,left,p+1))return true;slot[a][j]=-1;return false;}
// add the sole nonscalar two-point (if S=5) with two eigen-groups.
bool twopoint(DS d){if(S==6)return ones(d,kneed,S);int c0=pc(R[0].first);int cand=0;for(int w=0;w<N;w++)if(freepos(w)>=0)cand|=1<<w;for(int m=cand;m;m=(m-1)&cand){int e=pc(m);if(e<2||e>4)continue;int dc=pc(m&3);if(dc!=0&&dc!=2)continue;if(c0+(dc==2)!=C)continue;V ws=elems(m);vector<B> ed;if(!addpoint(ws,ed))continue;int js[11];for(int w:ws){js[w]=freepos(w);slot[w][js[w]]=S;}for(int sub=m;sub;sub=(sub-1)&m){if(!(sub&(m&-m))||sub==m||pc(sub)>2||pc(m^sub)>2)continue;V a=elems(sub),b=elems(m^sub);if(a.size()==2&&!pairOK(a[0],a[1]))continue;if(b.size()==2&&!pairOK(b[0],b[1]))continue;int count=e-2;if(count>kneed)continue;for(V g:{a,b})if(g.size()==2){mt[g[0]]=g[1];mt[g[1]]=g[0];}if(geo()){hasneq=true;neq1=pp(a[0],js[a[0]]);neq2=pp(b[0],js[b[0]]);for(int f=0;f<(a.size()==2?2:1);f++)for(int g=0;g<(b.size()==2?2:1);g++){DS z=d;if(a.size()==2){B x=neq1,y=pp(a[1],js[a[1]]);z.join(x[0],y[f]);z.join(x[1],y[1-f]);}if(b.size()==2){B x=neq2,y=pp(b[1],js[b[1]]);z.join(x[0],y[g]);z.join(x[1],y[1-g]);}if(good(z)&&ones(z,kneed-count,S+1))return true;if(halt)break;}hasneq=false;}for(V g:{a,b})if(g.size()==2)mt[g[0]]=mt[g[1]]=-1;if(halt)break;}for(int w:ws)slot[w][js[w]]=-1;undo(ed);if(halt)return false;}return false;}
bool local(DS d,int i,int j){++localnodes;if((localnodes&16383)==0&&timecheck())return false;if(i==S)return twopoint(d);if(j==(int)at[i].size())return local(d,i+1,1);int w=at[i][0],v=at[i][j],a=0,b=0;while(slot[w][a]!=i)++a;while(slot[v][b]!=i)++b;B x=pp(w,a),y=pp(v,b);for(int f=0;f<2;f++){DS z=d;z.join(x[0],y[f]);z.join(x[1],y[1-f]);if(good(z)&&local(z,i,j+1))return true;if(halt)return false;}return false;}
void check(){++patterns;if(!canon())return;++canonicalpatterns;memset(meet,0,sizeof(meet));for(int i=0;i<10;i++)for(int j=0;j<i;j++)if(R[i].first&R[j].first)meet[i][j]=meet[j][i]=1;if(touches()>K)return;int w=0;for(int p=0;p<S;p++)at[p].clear();fill(mt,mt+N,-1);hasneq=false;for(int i=0;i<10;i++)for(int k=0;k<R[i].second;k++,w++){rid[w]=i;mask[w]=R[i].first;int j=0;for(int p:elems(mask[w])){slot[w][j++]=p;at[p].push_back(w);}while(j<3)slot[w][j++]=-1;}assert(w==N);hit=local(DS{},0,1);}
void gen(int i,int rem,U used){if(hit||halt)return;int deficit=0;for(int p=0;p<S;p++)deficit+=goal[p]-deg[p];if(deficit>3*rem)return;if(deficit<=rem){int old=R.size();for(int p=0;p<S;p++)for(int j=deg[p];j<goal[p];j++)R.push_back({1<<p,1});for(int j=deficit;j<rem;j++)R.push_back({0,1});check();R.resize(old);if(hit||halt)return;}if(!rem||deficit<2)return;for(int j=i;j<(int)large.size();j++){int m=large[j];if(used&em[j])continue;bool ok=true;for(int p:elems(m))if(deg[p]>=goal[p])ok=false;if(!ok)continue;for(int p:elems(m))++deg[p];R.push_back({m,1});gen(j+1,rem-1,used|em[j]);R.pop_back();for(int p:elems(m))--deg[p];if(hit||halt)return;}}
U edges(int m){U z=0;int b=0;for(int p=0;p<S;p++)for(int q=p+1;q<S;q++,b++)if((m>>p&1)&&(m>>q&1))z|=1ULL<<b;return z;}
void profile(int i,int last){if(hit||halt)return;if(i==S){int A=accumulate(goal,goal+S,0);kneed=14+2*S-A;if(kneed<0||kneed>5)return;patterns=canonicalpatterns=localnodes=fullnodes=0;for(int m=0;m<(1<<S);m++)if(pc(m)<=3&&(pc(m)==C||(S==5&&pc(m)==C-1))){bool dm=true;for(int a=0;a<S;a++)for(int b=a+1;b<S;b++)if(goal[a]==goal[b]&&swapped(m,a,b)<m)dm=false;if(!dm)continue;makeswaps(m);fill(deg,deg+S,0);for(int p:elems(m))deg[p]+=2;R={{m,2}};gen(0,N-2,edges(m));if(hit||halt||timecheck())break;}cout<<"c="<<C<<" k="<<K<<" S="<<S<<" goal=";for(int p=0;p<S;p++)cout<<goal[p];cout<<" patterns="<<patterns<<" canonical="<<canonicalpatterns<<" localnodes="<<localnodes<<" fullnodes="<<fullnodes<<" result="<<(hit?"leaf":halt?"TIME LIMIT":"empty")<<"\n"<<flush;return;}for(int g=last;g<=4;g++){goal[i]=g;profile(i+1,g);if(hit||halt)return;}}
int main(int argc,char**argv){C=atoi(argv[1]);K=atoi(argv[2]);S=atoi(argv[3]);deadline=chrono::steady_clock::now()+chrono::seconds(atoi(argv[4]));for(int m=0;m<(1<<S);m++)if(pc(m)>=2&&pc(m)<=3){large.push_back(m);em.push_back(edges(m));}profile(0,2);}
```

```sh
for x in "2 3" "3 2" "3 3"; do
  set -- $x
  for s in 5 6; do
    ./double2 "$1" "$2" "$s" 15 > "d2-$1-$2-$s.log" &
  done
done
wait
cat d2-*.log
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe.

```text
c=2 k=3 S=5 goal=34444 patterns=207 canonical=62 localnodes=10355 fullnodes=8922 result=empty
c=2 k=3 S=5 goal=44444 patterns=33 canonical=5 localnodes=0 fullnodes=0 result=empty
c=2 k=3 S=6 goal=234444 patterns=2447 canonical=697 localnodes=44299 fullnodes=1247 result=empty
c=2 k=3 S=6 goal=244444 patterns=393 canonical=44 localnodes=0 fullnodes=0 result=empty
c=2 k=3 S=6 goal=333444 patterns=5184 canonical=681 localnodes=211295 fullnodes=5604 result=empty
c=2 k=3 S=6 goal=334444 patterns=1214 canonical=211 localnodes=11738 fullnodes=83 result=empty
c=2 k=3 S=6 goal=344444 patterns=126 canonical=16 localnodes=0 fullnodes=0 result=empty
c=2 k=3 S=6 goal=444444 patterns=0 canonical=0 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=5 goal=34444 patterns=344 canonical=104 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=5 goal=44444 patterns=77 canonical=14 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=234444 patterns=2675 canonical=630 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=244444 patterns=794 canonical=100 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=333444 patterns=4946 canonical=776 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=334444 patterns=2256 canonical=373 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=344444 patterns=689 canonical=85 localnodes=0 fullnodes=0 result=empty
c=3 k=2 S=6 goal=444444 patterns=111 canonical=7 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=5 goal=34444 patterns=344 canonical=104 localnodes=4943 fullnodes=0 result=empty
c=3 k=3 S=5 goal=44444 patterns=77 canonical=14 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=234444 patterns=2675 canonical=630 localnodes=4936 fullnodes=232 result=empty
c=3 k=3 S=6 goal=244444 patterns=794 canonical=100 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=333444 patterns=4946 canonical=776 localnodes=7463 fullnodes=800 result=empty
c=3 k=3 S=6 goal=334444 patterns=2256 canonical=373 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=344444 patterns=689 canonical=85 localnodes=0 fullnodes=0 result=empty
c=3 k=3 S=6 goal=444444 patterns=111 canonical=7 localnodes=0 fullnodes=0 result=empty
```

## Eigenständige Schlussformulierung des Kernsatzes mit Relationsfilter

**hergeleitet (Prosa)** — Endliches Problem ohne Projektnotation: Gegeben seien elf indizierte Dreiermengen auf n Punkten mit Gewichten d∈{1,2}, deren Gewichtssumme 19 ist, 11≤n≤14. Jeder Punkt vom Gewicht d ist in mindestens d und höchstens 2d Dreiermengen enthalten. Die Dreiermengen sind zu Rohgruppen der Größe eins oder zwei zusammengefasst, höchstens eine Rohgruppe ist doppelt; Vereinigungen verschiedener Rohgruppen schneiden sich in höchstens einem Punkt. An einer doppelten Rohgruppe markieren beide Mengen dieselben Zweierpunkte und disjunkte Einerpunkte. Die elf Stellen haben eine globale Klassenpartition H, Klassen der Größe höchstens zwei und keine Klasse zweimal auf derselben Rohgruppe. Am Einerpunkt bilden die markierenden Stellen eine einzige Gruppe der Dimension eins. Am Zweierpunkt bilden sie entweder eine Gruppe der Dimension zwei oder zwei Gruppen der Dimension eins. In jeder eindimensionalen Gruppe sind alle Stellen derselben H-Klasse; jede zweidimensionale Gruppe enthält mindestens zwei H-Klassen. Der gewöhnliche Farbenkern legt an jeder Stelle drei verschiedene Farben an ihre drei Punkte; die ungeordneten Paare der jeweils anderen zwei Farben stimmen innerhalb einer Gruppe überein und unterscheiden sich zwischen den zwei eindimensionalen Gruppen eines Zweierpunkts. Zusätzliche Einschränkungen an Doppelgeraden, Farbenmultiplizitäten usw. sind für den folgenden Ausschluss nicht nötig.

**hergeleitet (Prosa)** — Zusatzbedingung: Es soll eine nichtleere aktive Teilmenge A der elf Stellen und eine Partition ihrer Mitglieder in mindestens zwei F-Klassen geben, die aus einem gemeinsamen zweidimensionalen Koeffizientenraum stammen könnte. Konkret gelten folgende rein diskrete Regeln: Eine lokale Gruppe hat entweder keine oder mindestens zwei aktive Stellen. Bei genau zwei aktiven Stellen sind ihre H- und ihre F-Klassen gleich; bei genau drei aktiven Stellen sind die drei H-Klassen verschieden und die drei F-Klassen gleich; bei genau vier aktiven Stellen sind entweder alle F-Klassen gleich oder für jedes der sechs Paare gilt: die F-Klassen des Paars sind genau dann gleich, wenn die H-Klassen des komplementären Paars gleich sind. Für jede F-Klasse C muss die Teilmenge A\C, wenn man sie als einzelnen Relationsträger betrachtet, an jeder lokalen Gruppe wiederum entweder keine oder mindestens zwei Stellen haben; bei genau zwei Stellen müssen ihre H-Klassen gleich sein, bei drei Stellen verschieden. Insbesondere muss |A\C|≥6 gelten. Der letzte zahlenmäßige Schluss folgt aus der Drei-Inzidenzen-Regel, der Schnittregel und der Beschränkung auf eine Doppelgruppe, wie in T1 gezeigt.

**hergeleitet (Prosa)** — Aussage: Dieses endliche System ist leer, sogar nach Weglassen sämtlicher Farben und Wurzelpaargleichheiten. Herleitung: Der aktive Träger hat M≥9 Stellen (T1–T3). Jede aktive Stelle trifft zwei oder drei hohe Gruppen mit drei oder vier aktiven Stellen; die anderen Treffen sind paarweise disjunkte H-Paarungen an Paarorten. Für H hohe Gruppen und p Paarorte gelten 5≤H≤8, 0≤p≤min(floor(M/2),19−2H), 3H≤3M−2p≤4H und 19≤2H+p+3(11−M). Die hohen 2-/3-Mengen haben paarweise höchstens einen gemeinsamen Punkt bis auf höchstens eine ausdrücklich doppelt belegte Menge. Alle Gradprofile, alle diese Inzidenzmuster, alle erforderlichen und freiwilligen H-Paarungen zwischen aktiven Stellen sowie alle Rang-eins-/Rang-zwei-Entscheidungen der Vierergruppen werden in Anhang A vollständig durchlaufen. Die übrigen Inzidenzen werden vergessen, also nur Bedingungen gelockert. Kein Profil hat einen aktiven Restträger. Das ist eine endliche, ganzzahlige Aussage; die geometrische Anwendung braucht zusätzlich, dass die so formulierten lokalen Bedingungen tatsächlich aus ihrem gemeinsamen Relationsraum und den Spann-/Klasseneingängen folgen.

