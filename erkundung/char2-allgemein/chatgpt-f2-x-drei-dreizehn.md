Außerhalb der Stufen, ungeprüft, kein Status.

# Teil XIII – gemeinsame Brent-Normalen, unsichtbare Bits und der hyperplanare Rest

| Satz / Ergebnis | Voraussetzungen | Geltungsbereich | Belegart und offene Teile |
|---|---|---|---|
| **Br13:** gemeinsamer oberer Ausgangsspann aus unterstützten Gruppenslots und Inaktiven | G11, S12, OST, injektiv | beliebige Breite dieser Architektur | H; N: 58 Budgetzeilen, acht ganze Formen; jeweils zwei fehlende Normalrichtungen schon am Baumursprung |
| J13: gemeinsame dreifarbige Punktbudgets und Brent-Unterstützung einer Slotoption | E8, S12, Br13 | injektiv, gemeinsame Unterräume und affine Parameter | H/N: Form 220, sieben Zeilen, fällt ebenfalls am Ursprung |
| C13: farbübergreifender verbrauchter Ausgangsrang | Q/OST, direkte reine Farben, wirkliche sichtbare Referenzrechte | beliebige Gruppenbudgets | H/N; am 79er exakt saturiert |
| K13: gemeinsamer **linearer** Aktivkern mit unsichtbaren Referenzbits | N12, S12, OST/Q | beliebig viele lokale Blöcke, kleine Labelzahl | H/N; stärker als M12.2, auch auf beliebigen Teilmengen |
| **212, 224, 234 fallen vollständig** | Eingänge XI/XII, drei konkrete G11-Karten; J13, C13, K13, Br13 | je eine Budgetzeile, g=0, 6 aktive Ω | N; 251/252/248 Knoten ohne Deckel, kein vollständiger Koeffizientenzeuge |
| **21 → 9 Formen, 142 → 74 Budgetzeilen** | XI und XII noch nicht fremd gegengelesen | gleicher H6-Zweig, keine neuen Profile | N; alle Formen mit dim J=2 fallen; Rest nur dim J=4 |
| Vollständiger H6-Ausschluss | fehlt | m=14,15 | V; kein neuer exakter Rangwert |

**Urteil.** Zwölf der 21 Formen fallen, darunter alle drei vom Auftrag ausdrücklich genannten Einzelzeilen 212, 224, 234. Der wesentliche Gewinn ist aber nicht die Zahl der erledigten Karten: **Alle verbleibenden Formen haben denselben geometrischen Typ eines Rechtsbildes, nämlich eine Hyperebene mit Rang-eins-Normale.** Der gesamte Typ mit dreikanaliger Normalenrichtung (dim J=2) ist aus dem geerbten Rest entfernt. Von 142 Budgetzeilen fallen 68; darunter sämtliche vier noch gedeckelten Zeilen aus XII. Neun Formen mit 74 Zeilen bleiben. Keine dieser 74 wurde als negativ ausgegeben. Kein vollständiger Koeffizientenzeuge gefunden.

Lesestand: [415580e977be8ed37b884d5f33d602183c907335](https://github.com/Justus42/matmul-rank-n2m/commit/415580e977be8ed37b884d5f33d602183c907335), erster main-Commit mit [Auftrag XIII](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-dreizehn.md), laut Pfadhistorie. Nur gelesen, keine Änderung am Repo. H/N/Ü/V = hergeleitet/nachgerechnet/übernommen/vermutet. Kein Lean-Lauf.

## 0. Eingänge und Abgrenzung

[Ü] Rahmen wie XII: A=F₂³, C=F₂⁵, U⊂A⊗C, dim U=14, π:X→U injektiv, β=25, dim V=27, 17 Ω, zwei Y, ρ′=0, κ₀=10 oder 11, (dΩ,qΩ)=(1,1). M_P={v:P⊗v∈U}, J=∩_P M_P. (IH_m) wie in XII, E8, PR⁺, CQ8, B10/GL10, T11/G11, Q, OST Satz 1′, OBU Lemma B, N12/S12/M12/Br12. R₂(14) ist kein Eingang. Die Einschränkung k₂=0 folgt aus den übernommenen Ausschlüssen von XII, nicht aus XIII allein. Insbesondere hängen alle Folgerungen für m=14,15 an XI/XII, die noch nicht fremd gegengelesen sind.

[N/Ü] [Teil XII](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf.md) und [XI](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf.md) gelesen. XII stimmt bytegleich mit meiner Lieferung überein; XI unterscheidet sich nur um die vom Begleitchat ergänzte Kopfzeile. Die SHA256-Liste des Prüfers XII, seine Karten-SHA256-Liste und die Resttabelle wurden aus dem obigen Commit bezogen und mit den lokalen Ausgaben von XII verglichen. Alle 142 hier verwendeten Kartendateien stimmen mit den dortigen Hashes überein. Das ist eine exakte Eingangsübernahme, keine neue Vollständigkeitsbehauptung über die älteren Profilreduktionen.

[Ü] Sei H_{cP} das gesuchte wirkliche Bild der reinen Gruppe, F_{cP}(u) der erzwungene Teilraum bei einem gemeinsamen affinen Parameterpunkt u. Es gilt F_{cP}(u)⊆H_{cP}⊆M_P, Σ_P dim H_{cP}=β_c; die rechten Summationslücken sind g_c. E8 fordert am einzelnen Punkt direkte drei Farbgruppen und ∩_P Σ_c H_{cP}=0. Alle 142 Karten haben dieselben zwei Parameterfamilien (vier Y-Verschiebungen und eine ν je aktivem Schlüssel), nicht 21 unabhängige Karten; die Erzeuger, Relationsträger μ und aktiven Blockvektoren sind affine Funktionen dieser Parameter.

[Ü] Die Korrekturkreuze E_a(u) (a=1,…,ne) sind Vektoren in T=A⊗U⊂A⊗A⊗C. Der reine Teil B^E ist die direkte Summe der Bilder P⊗P⊗H_{cP}, Rang 25. Ein möglicher inaktiver Rahmen (p,q,v), p,q verschieden und nichtnull, hat Kreuzausgabe q⊗p⊗v und verlangt

    v ∈ H_{0p} ∩ H_{1q} ∩ H_{2,p+q}.                     (I13)

Alle korrigierten Ω zusammen mit B^E sollen T erzeugen, die ne Aktiven unabhängig modulo B^E; nach Festlegung der ganzen H und u genügt der exakte Rangtest Br12 für die Ergänzung um Inaktive.

## 1. Br13 – der obere gemeinsame Ausgangsspann vor Festlegung der Budgets

### 1.1 Satz

[H] Sei L ein noch nicht vollständig festgelegtes gemeinsames affines Gleichungssystem für die Parameter. Eine Menge von Slotoptionen O_{cP} heiße zulässig als Obermenge, wenn für jede mögliche tatsächliche Ergänzung unter L ihre Option (H_{cP}, μ_{cP}) in O_{cP} liegt. Definiere die Vereinigungsmenge V_{cP}=⋃_{(H,μ)∈O_{cP}} H (nicht als linearer Raum voraussetzen). Dann sind notwendig:

    B^E ⊆ B_max = span{ P⊗P⊗v : v∈V_{cP} },
    I(H) ⊆ I_max = {q⊗p⊗v : v∈V_{0p}∩V_{1q}∩V_{2,p+q}},
    D = B_max + span I_max ⊆ T.

Für die aktiven E_a schreibe nach Reduktion modulo L im Quotienten T/D

    Ē_a(u) = e_{a0} + Σ_j u_j e_{aj}.

Seien r_f der Rang dieser ne vektorwertigen affinen Funktionen (als Vektoren im Funktionenraum) und r_v der Rang sämtlicher e_{aj} im Zielquotienten. Dann gilt

    dim D + min(r_f,r_v) ≥ dim T.                         (Br13.1)

Herleitung: Jede tatsächliche Ergänzung hat sämtliche reinen und inaktiven Kreuzwerte in D. Ihre aktiven Bilder entstehen durch *eine* gemeinsame lineare Auswertungsabbildung des Funktionenraums. Der Rang der Bilder ist ≤r_f und ≤r_v. OST verlangt, dass diese Bilder T/D aufspannen. Die analoge Anwendung mit dem bereits erzwungenen reinen Teil B_F anstelle D liefert die notwendige untere Schranke ne für den Rang der ne aktiven Funktionen modulo B_F. Sie benötigt k₂=0 und die aus OST/Br12 übernommene Unabhängigkeit der aktiven korrigierten Kreuze.

[H] Besonders einfach ist Br13.1, wenn schon dim(D+span aller Koeffizienten von E_a)<dim T. Dann gibt es eine feste Normale λ, die alle überhaupt noch möglichen reinen und inaktiven Vektoren und **jede** aktive affine Koeffizientenrichtung annihiliert, aber auf T nichtnull ist. Das ist ein einziges lineares Zertifikat, ohne Test einzelner u und ohne Wahl einer inaktiven Basis.

### 1.2 Woher die obere Optionsmenge kommt

[Ü/H] Wie S12 in XII: Jede Option H⊆M_P wird mit F_{cP}(u)⊆H über affine Annullatorgleichungen gekoppelt. Die symbolischen Erzeuger aller übrigen Slots werden unter diesen Gleichungen reduziert; nur bereits konstante Kombinationen gelten als erzwungene Vektoren. Die E8-Punktpreise, rechten Rangpreise und β-Grenzen werden auf diesen unteren Räumen angewandt. Für σ_c=2β_c−3g_c+3t_c+j_c−17 berechnet man die lokal notwendigen S12-Ranggrenzen modulo P,μ und der H-kompatiblen Inaktiven. Alle individuell möglichen Inaktiven werden als obere Menge zugelassen, nicht als gleichzeitig realisierbar ausgegeben. Eine Option, die schon unter dieser Lockerung mehr als σ_c Kodimension verliert, kann nicht Bestandteil einer wirklichen Ergänzung sein. Alle 374 Unterräume von F₂⁵ werden hierbei erfasst; kein neues Profilregister und keine m-abhängige Faktoraufzählung. Der eigentliche Br13-Test verwendet danach die **Schnittmengen dreier Vereinigungsmengen** aus I13, nicht den Spann dieser Vereinigungen (der wäre eine schwächere, ebenfalls notwendige Lockerung).

### 1.3 Ergebnis am Baumursprung

[N] Der einfache Modus 4 von `xiii.cpp` (nur Br13 zusätzlich zum XII-Optionsaufbau) entscheidet ohne Verzweigung sämtliche Zeilen der Formen 106, 117, 119, 121, 156, 164, 168 und 174. Insgesamt 58 Zeilen:

| dim D | dim(D + alle aktiven Koeffizienten) | Zielrang | Zeilen |
|---:|---:|---:|---:|
|36|40|42|4|
|37|40|42|54|

Die alte Zulassung aller M_P liefert in allen 58 Zeilen Rang 42; also entsteht die fehlende Normalrichtung gerade durch die gemeinsame Slotunterstützung, nicht schon aus dem ursprünglichen Koeffizientenraum. `ref/basic.txt` enthält für jede Zeile die 21 Vereinigungsmasken und eine Basis des Annullators (fünf Richtungen; drei annihilieren bereits T). `summary13.py` rekonstruiert unabhängig aus den Masken alle reinen, inaktiven und aktiven Koeffizientenvektoren, wiederholt die Ränge und kontrolliert die fünf Normalen und deren Schnitt mit T^⊥. Zwei echte Normalrichtungen fehlen. Sämtliche verwendeten Kreuzvektoren liegen tatsächlich in T (zusätzliche unabhängige Kontrolle für alle 142 Karten in `probes13.py`).

[N] `independent13.py` baut für die Zeilen 106_2_0 und 174_3_0 die obere Optionsmenge vollständig neu auf (Python-Unterraumlisten, eigene Gauß-Elimination der affinen Funktionskoeffizienten, monotone E8- und Rechtsprüfung, unabhängiger symbolischer Rang). Kein Aufruf der C++-Optionen. Es ergeben sich in beiden Fällen exakt die ausgegebenen 21 Masken und dim D=37, dim voller Koeffizientenspann=40. Eine konkrete nichttriviale Normalzahl in 45-Bit-Konvention ist 1100589564930 für 106_2_0 bzw. 142807669826 für 174_3_0. Die Konvention entspricht drei hintereinandergelegten A⊗C-Scheiben mit je 15 Bits. Diese beiden Rechnungen lassen sich unabhängig vom Baum ausführen.

## 2. J13 – drei Farben müssen sich am selben Punkt Platz teilen

[H] Sei für jeden P die Liste aller Dimensionstripel (a_0,a_1,a_2) gegeben, für die aus den drei lokalen Optionsmengen H_c der entsprechenden Dimension gewählt werden können mit

    H_0 ∩ H_1=0,   (H_0+H_1)∩H_2=0.

Verknüpfe die sieben Listen durch Faltung nach den drei Dimensionssummen. Das Tripel (β_0,β_1,β_2) muss im Ergebnis liegen. Dieser Test ignoriert die gegenseitige affine Unverträglichkeit der über verschiedene Punkte rekonstruierten Optionen und den globalen Nullschnitt, ist also eine notwendige Lockerung. Gegenüber dem XII-DP pro Farbe wird die direkte Belegung **am selben Punkt** berücksichtigt. Der Test bleibt gültig nach Fixierung von beliebigen Slotoptionen.

[H] Eine stärkere supportbasierte Version benutzt Präfix- und Suffix-DP und lässt nur die lokalen Tripel zu, die zu (β_0,β_1,β_2) ergänzt werden können. Eine einzelne Option H darf entfernt werden, wenn sie bei keinem solchen Tripel ein direktes Tripel mit den übrigen beiden Farblisten bildet. Diese Verschärfung wird im explorativen Modus 512 benutzt, nicht für die 68 erforderlichen Zeilenabschlüsse.

[H] Zweite Kopplung, **Brent-Arc**: Wähle eine noch mögliche Option H an Slot (c,P). Am selben P sind bei den zwei anderen Farben nun nur Optionen H′ mit H′∩H=0 zulässig (der Dreifachschnitt kann zusätzlich verlangt werden; hier absichtlich nicht). An den anderen Punkten bleibt jeweils die gesamte Optionsvereinigung zugelassen. Berechne unter diesen Bedingungen den oberen Ausgangsspann aus reinen Vektoren, inaktiven Dreierzugehörigkeiten und *allen* affinen Koeffizienten der Aktiven. Ist sein Rang kleiner als dim T, fällt H. Für diese Prüfung darf man alle nicht an P inzidenten Generatoren vorab in einen gemeinsamen Raum aufnehmen. Das ist genau die monotone Br13-Normalenbedingung unter der Annahme H. Es gibt keine Schlussfolgerung aus der Anzahl erfolgloser Einzeloptionen: nur das vollständige Leeren einer Liste, die Unmöglichkeit einer Dimensionssumme oder ein neuer oberer Ausgangsrang unter dem Zielwert verwerfen den Knoten. Drei Runden reichen für die hier gebrauchte Verschärfung; ein Abbruch der Propagation schränkt höchstens den Ausschluss ein.

[N] Form 220 (sieben Budgetzeilen) fällt am Ursprung. Die Zeilen 220_2_0, 220_5_0, 220_7_0 scheitern schon an der dreifarbigen Dimensionsfaltung; alle vier übrigen erst mit der Brent-Unterstützung. Damit fallen alle neun Formen mit dim J=2 einschließlich sämtlicher vier in XII noch gedeckelten Zeilen (119_19_0 und die drei genannten). Der Ursprungsscan `mode=31` endet bei 65 von 142 Zeilen nach genau einem Knoten negativ; die anderen 77 Zeilen werden nicht negativ klassifiziert.

## 3. C13 – die verbrauchte Ausgangsdimension der anderen Farben

[H] Schreibe W_c=Σ_P P⊗H_{cP} als Rechtssummenspann in U und Ŵ_c=W_c+span der sichtbaren Y-Rechte in Farbe c. Die unprojizierte Version gilt ebenso auf X. Mit w_c=β_c−g_c und dim Ŵ_c=w_c+t_c liefert Q den bekannten Schlupf σ_c. Seien B_c die reinen Farbgruppen in E=A⊗U und B_{≠c} deren direkte Summe über die beiden anderen Farben.

Die 17 gemeinsamen korrigierten Kreuze werden im Ausgangsquotienten modulo B^E aus A⊗Ŵ_c und höchstens j_c unsichtbaren Referenzkreuzwerten erzeugt (genau die Klassenargumentation von Q/OST). Da B_c⊆A⊗Ŵ_c, folgt

    dim T ≤ 3 dim Ŵ_c + dim B_{≠c} − dim(B_{≠c}∩(A⊗Ŵ_c)) + j_c.

Somit:

    dim(B_{≠c}∩(A⊗Ŵ_c)) ≤ σ_c.                     (C13)

Im Teilmodell dim T=42, Σβ=25, also genau σ_c=2β_c−3g_c+3t_c+j_c−17. Allgemein wird 17 durch dim T−Σβ ersetzt. Für eine Teilbelegung verwende sichere untere Räume B′_{≠c}⊆B_{≠c}, W′⊆Ŵ_c (bereits erzwungene Gruppen und konstante sichtbare Referenzrechte). Die linke Seite auf diesen Teilräumen ist eine untere Schranke für den wirklichen Verbrauch. `crossprice` berechnet sie als dim B′_{≠c} minus dem Rang der Projektion auf A⊗(U/W′). Reine ausgewählte Vektoren sind nach E8/ρ′=0 direkt, weshalb ihre Anzahl als Dimension eingesetzt werden darf. Das ist der farbübergreifende Preis, den die getrennte lokale S12-Rechnung nicht erfasst.

[N] Positive Gegenprobe am **tatsächlichen** 79er in Breite 16: keine Y-Referenzen im dort betrachteten Quotienten, 31 reine und 17 Kreuzrichtungen, voller Ausgangsrang 48. Die drei Verluste von C13 sind (5,5,1), exakt ihre Schlupfwerte. Die Rechnung geschieht in den physischen Rechten F₂¹⁶, nicht durch Übertragung der H6-Budgetzahlen auf den 79er. Der Prüfer rekonstruiert alle 192 Brent-Koeffizienten wie XII. C13 ist also keine zusätzliche zufällige Verschärfung eines speziellen Rests.

## 4. K13 – von Hall-Masken zu gemeinsamen linearen Aktivkernen

### 4.1 Unsichtbare Bits und beliebige Teilmengen

[H] In Farbe c und an einem gewählten Slot H,μ sei nach N12/S12 der lokale Zielraum (A/⟨P⟩)⊗(H/⟨μ⟩). Quotientiere weiter nach I_H, dem Spann aller in dieser Option einzeln möglichen Inaktivbeiträge. Setze d_H=2(dim H−[μ≠0])−dim I_H. Die ne aktiven Spalten haben dort gemeinsame affine Vektorfunktionen e_a. Schreibe A_H für die Menge der Spaltenindizes, deren Funktion modulo I_H und L nicht identisch null ist.

Zusätzlich zu den Slots dürfen die j_c unsichtbaren Koordinaten der 17-dimensionalen Klassenabbildung **nicht** vergessen werden. Ihr Beitrag für die aktiven Spalten ist die feste Matrix T_c mit Spalte a = auf unsichtbare Y-Bits eingeschränktes Label l_a. Alle inaktiven Spalten haben dort null. Für eine beliebige Teilmenge S von Slots und M=⋃_{H∈S} A_H ist daher notwendig

    Σ_{H∈S} d_H + j_c ≤ |M| + rank(T_c|_{a∉M}) + σ_c.   (K13.1)

Begründung: In der direkten Summe der betrachteten lokalen Quotienten und unsichtbaren Koordinaten bildet die Klasse der 17 Kreuze einen Raum mit Kodimension höchstens σ_c (Q und surjektive Projektion). Alle Inaktiven sind null, Aktive außerhalb M nur in den unsichtbaren Koordinaten sichtbar; die restlichen |M| Spalten können höchstens |M| zum Rang beitragen. Insbesondere kostet ein unsichtbares Bit bei vollständig aktiver Maske eine Kapazität, auch wenn es keinen einzelnen Punktblock berührt.

Für eine vorgegebene aktive Indexmaske M summiere nur diejenigen lokalen d_H mit A_H⊆M. Die rechte Seite von K13.1 mit M ist dann ebenfalls eine notwendige Obergrenze, da die übrigen Aktiven höchstens über T_c wirken. Faltung nach exakter Farbsumme β_c prüft diese Teilmengenform ohne Aufzählung aller Optionskombinationen. Der Modus 32 benutzt diese Variante; Modus 2 ist die ältere Teilmengenform ohne unsichtbare Bits.

### 4.2 Nicht nur Unterstützung, sondern lineare Abhängigkeiten

[H] In jedem Slot berechne statt A_H den Unterraum

    K_H = { z∈F₂^ne : Σ_a z_a e_a(u) ≡ 0 mod I_H und L }.

Die Gleichheit ist eine Identität vektorwertiger affiner Funktionen im lokalen Quotienten, keine Aussage über nur einen getesteten Parameterpunkt. Bei einer tatsächlichen gemeinsamen Auswertung ist K_H deshalb in deren linearem Spaltenkern enthalten. Verschiedene Optionen dürfen verschiedene affine L_H benutzen: die tatsächliche Auswertung muss in **allen** liegen. Aus K_H folgt für jede Menge S gewählter Slots die stärkere notwendige Ungleichung

    Σ_{H∈S} d_H + j_c
        ≤ ne − dim(ker T_c ∩ ⋂_{H∈S} K_H) + σ_c.          (K13.2)

Das ist schlicht der gemeinsame Rang der aktiven Abbildung auf die direkte Summe der lokalen Quotienten und der unsichtbaren Koordinaten: Der angegebene Schnitt liegt in ihrem Kern. Die Teilmengen-Maskenbedingung ist die grobe Version, die nur die nicht markierten Koordinatenrichtungen in K_H kennt. K13.2 schließt auch einen **nichtkoordinatenförmigen** gemeinsamen Kern ein, etwa zwei identische aktive Spalten, die trotz voller Markierung nur eine Richtung beitragen.

[H] Kleiner exakter DP: Initialzustand (0,ker T_c,0). Beim nächsten Slot und Option H,μ addiere dim H zur Farbsumme, schneide den Kern mit K_H und addiere d_H zum Preis. Zu jeder Kombination aus Dimensionssumme und Kern wird nur der kleinste Preis gespeichert. Bei exakter β_c muss K13.2 für mindestens einen Zustand gelten. Der Bitset-Kern hat höchstens 2^ne Bits (hier ne=6/7); der Prüfer bestimmt ihn durch Provenienz der linearen Elimination der affinen Funktionen. Optionaler Prefix/Suffix-Support entfernt jede Option, die sich mit keinem Zustandsduo zu einem zulässigen Gesamtzustand ergänzen lässt. Die so gebildeten DP-Kombinationen können sich in u oder in anderen Farben widersprechen: Das ist bewusst eine obere Kandidatenmenge. Ein DP-Deckel von 30.000 Zuständen bedeutet ausschließlich Weglassen des betreffenden Filters, nicht einen Ausschluss. Der resultierende Test steht in Modus 64/128.

[N] Gegenproben:
- Am wirklichen 79er vier verschiedene Markierungen je sechs seiner wirklichen 17 Kreuze als Aktive. Auf allen 128 Teilmengen der sieben Slots, in allen drei Farben, insgesamt 1536 Kontrollen, trägt die exakte Kern-Rangungleichung und ihre Maskenlockerung (mit j_c=0). C13 und alle Brent-Koeffizienten separat wie §3.
- Zwei gleiche aktive Spalten in einem zweidimensionalen Zielquotienten können beide markiert sein. Die absichtlich falsche Ersetzung des linearen Ranges durch die Zahl markierter Spalten liefert 2 statt 1 und lässt einen falschen Zielrang 2 passieren. K13.2 verwirft ihn.
- Zwei aktive Spalten, zwei lokale Defizitdimensionen und eine weitere unsichtbare Koordinate: die absichtlich weggelassene unsichtbare Koordinate erlaubt 2≤2, die richtige gemeinsame Rangforderung ist 3≤2. Damit ist das zusätzliche Bit in K13.1/2 nicht bloß eine Notationskorrektur.
- In den 58 wirklichen Wurzel-Normalzertifikaten würde die absichtlich zu weite Zulassung aller M_P den Ausgangsrang 42 erreichen (vgl. §1.3).

## 5. Die drei Einzelzeilen: vollständiger gemeinsamer Slotbaum

[Ü/H] Die Baumarchitektur ist dieselbe wie XII, jetzt mit den Filtern Br13, C13, J13 und K13. Für eine teilweise belegte Karte werden die O_{cP} als notwendige Obermengen aus dem gemeinsamen affinen L erzeugt. Eine Option wird gewählt, indem ihre Annullatorbedingungen und der genaue μ-Wert in L aufgenommen werden. Alle wirklichen Ergänzungen bestimmen einen Ast; der Prüfer benutzt keine Unabhängigkeitsannahme über verschiedene Farben. Bei einer Deckelung wird der Knoten als offen gehalten. Die Endstufe für vollständig gewählte H bestimmt den freien affinen Parameterraum, bei ≤15 freien Bits wertet sie alle Punkte aus, fordert reale β,g und reine Sättigung, alle aktiven Pfade und Br12, und rekonstruiert im Positivfall eine greedy Basis aus Inaktiven. Größere affine Blätter werden ausdrücklich nicht negativ klassifiziert. Diese Endstufe war in den drei geschlossenen Zeilen nicht nötig: sämtliche Äste scheiterten schon vorher an notwendigen Bedingungen.

[H] Zur Symmetrie: GL(J) mit Identität auf einer gewählten Ergänzung in C und mit Fixierung von ε₁,ε₂ erhält U, M_P sowie alle gemeinsamen Parameterbedingungen. Wende sie auf **sämtliche** Koeffizienten gleichzeitig an. Nach Festlegung einer Option verwendet der Baum nur den Stabilisator dieses Unterraumes und seines μ-Wertes. Eine (H,μ)-Bahn hat einen vollständigen Repräsentanten; jeder tatsächliche Zeuge könnte zu diesem transformiert werden, und jede nachfolgende notwendige Rangbedingung müsste auch für den transformierten Zeugen gelten. Eine schwächere Propagation, die nur einige Optionen einer Bahn streicht, ist ebenfalls sicher: echte Zeugen und alle ihre Bilder bleiben in der Optionsmenge. Keine Symmetrie dreier unabhängiger Farben.

[N] Unabhängige Kontrolle `gauge13.py`: Für jede der drei Einzelkarten werden alle 1344 tatsächlich verwendeten Automorphismen neu erzeugt. In einem 2635-dimensionalen Koordinatenwort (alle Y-/aktiven Rechte, symbolische Gruppenerzeuger, μ, lokale Kreuzfunktionen und gemeinsame Korrekturkreuze zusammen) wird der ganze affine Raum, nicht bloß ein zufälliger Parameterpunkt, transformiert. Dimension 40; Konstante wird modulo dem Richtungsraum abgeglichen, sämtliche 40 Basisrichtungen liegen nach jedem Transformieren wieder im selben Richtungsraum. Damit ist die tatsächliche Kartenäquivarianz in allen drei vollständigen Bäumen direkt nachgerechnet.

[N] Ergebnis bei Modus 511, Knotenlimit 350, Tiefenlimit 22; kein Lauf erreicht eines der Limits, kein vollständiges Blatt mit unbekannten u bleibt. Zahlen der Prüfpfade sind deterministisch und werden im ZIP byteweise verglichen.

| Zeile | Knoten | negative Knoten | offene/deckelte Knoten | Bahnreduktionen | Ergebnis |
|---|---:|---:|---:|---:|---|
|212_2_0|251|154|0|318|fällt|
|224_0_0|252|154|0|318|fällt|
|234_0_0|248|146|0|294|fällt|

Die separaten Zähler für C13, Hall-/K13, J13 und Br13 sind in ref/single.txt aufgeführt. Einige zählen verworfene Optionen, manche ganze Knoten; sie dürfen nicht als disjunkte Zahl geschlossener Formen addiert werden. Insbesondere wird kein einzelner positive Kartenpunkt von XI als Ausschluss der zugehörigen Budgetzeile verwendet.

## 6. Ergebnisraum und genaue Hängestelle

[N] Zwölf Formen fallen: **106,117,119,121,156,164,168,174,220,212,224,234.** Die ersten acht (58 Zeilen) tragen ein besonders kleines Wurzel-Normalzertifikat, 220 (7 Zeilen) braucht zusätzlich gemeinsame Punktunterstützung. Die drei Einzelbäume liefern die letzten drei Zeilenabschlüsse.

| Form | offene Zeilen | Form | offene Zeilen |
|---|---:|---|---:|
|101|8|108|8|
|113|8|114|8|
|157|8|169|8|
|176|8|177|8|
|231|10|gesamt|74|

Die genaue alte ix/jx-Liste ist in ref/summary13.txt enthalten. Kein gedeckeltes Ergebnis zählt als Ausschluss.

### 6.1 Der Rest als Geometrie, nicht als bloße ID-Liste

[H] Nach §1–5 können sämtliche verbleibenden Karten mit dim J=4 betrachtet werden. Allgemein für U⊂A⊗C der Dimension 14 mit A=F₂³, C=F₂⁵ ist J der größte Koeffizientenraum mit A⊗J⊆U. Für dim J=4 ist der Quotient U/(A⊗J) zweidimensional in A⊗(C/J) ≅ A. Wähle e∉J. Es gibt genau eine binäre Ebene L₀⊂A der Dimension zwei mit

    U = (A⊗J) ⊕ (L₀⊗⟨e⟩),
    M_P = C für P∈L₀\{0},  M_P = J für P∉L₀.           (R13)

Insbesondere ist die einzige Hyperebenennormale von U ein einfacher Tensor α⊗η mit ker α=L₀, ker η=J. (Allgemein ist die Dimension des gemeinsamen J gleich 5 minus dem Rang der aus U^⊥ stammenden 3×5-Normale.) Gerade alle 65 Zeilen mit dim J=2, also Rang-drei-Normale, sind relativ zur geerbten Kette entfernt. Der nicht vorliegende Rang-zwei-Normalentyp wird in XIII nicht neu beurteilt.

[N] `structure13.py` rechnet R13 für die 74 Restzeilen nach. In **jeder** Restzeile liegen die beiden Y-Punkte außerhalb L₀; ihr Summenpunkt liegt in L₀. Bis auf die aufgeführten Farbreihenfolgen bleiben nur:

| gemeinsame Y-Nullfarbe? | (β_0,β_1,β_2) | g | t | ne | Zeilen |
|---|---|---|---|---:|---:|
|gleich|(8,10,7)|(0,1,0)|(0,0,1)|6 / 7|28 / 4|
|gleich|(8,7,10)|(0,0,1)|(0,1,0)|6 / 7|28 / 4|
|verschieden|(8,8,9)|(0,0,0)|(0,0,0)|6 / 7|7 / 1|
|verschieden|(8,7,10)|(0,0,1)|(0,1,0)|6|1|
|verschieden|(7,8,10)|(0,0,1)|(1,0,0)|6|1|

Die ersten zwei Zeilen sind genau die acht Formen 101–177 aus obiger Resttafel, die letzten drei gehören alle zu 231. Die Summen sind 64 und 10. Das ist die notwendige Struktur dieses gesamten Rests, nicht die Behauptung, jedes Objekt dieser Struktur realisiere einen Algorithmus oder eine der Karten.

### 6.2 Was nach diesen Abschlüssen nicht weiter trägt

[N] Ein zusätzlicher gemeinsamer Dimensions-Support pro Punkt (Präfix-/Suffix-DP aus §2) gibt am Ursprung für keinen der 74 verbliebenen Fälle eine neue negative Entscheidung. Für die zehn 231-Zeilen wurden die Bäume mit diesem Zusatz und 600 Knoten weiter vertieft: alle zehn laufen in den Deckel, keine vollständige Gruppenergänzung, kein negativer Zeilenabschluss (ref/explore231.txt). Die anfängliche Vertiefung einiger der gleichnullfarbigen Karten mit 350 Knoten endete ebenfalls offen und wurde nicht zu einem größeren Register ausgedehnt. Als dritter Anschlussversuch für eine Beispielzeile 212 wurde eine inkrementelle Boolean-Suche mit echten H-Mitgliedschaften und notwendigen Rangnormal-Klauseln erprobt, ohne sie als Beleg zu verwenden: 24 Kandidaten, 241 Brent-Normalbedingungen, dann Z3 `unknown` am Zeitlimit; kein Koeffizientenzeuge. Der später vollständige C++-Baum ist das Zertifikat für diese Zeile, nicht der Solver. Code/Diagnose sind optional beigelegt.

[H] Die Hängestelle liegt jetzt bei der Rang-eins-Normalen: Der maximal zugelassene gemeinsame Ausgangsspann kann dort 42 erreichen, und die gemeinsamen lokalen Farbenkerne und Dimensionslisten erzwingen noch nicht, dass die im vierdimensionalen J verschiedenen Slotoptionen tatsächlich inkompatibel sind. Das Überleben aller hier angewandten notwendigen Lockerungen ist kein positiver Koeffizientenzeuge. Der offene Schritt bleibt, dieselben H_{cP} und u gleichzeitig so zu wählen, dass exakte β,g, Nullschnitt, alle G11-Pfade, die tatsächlichen Inaktiven und Br12 gelten. Kein Schluss auf andere H6-Zweige.

[V] Nächster Hebel: R13 als eigener Normalentyp behandeln und **nicht** die 74 Zeilen unverbunden vergrößern. Die drei Punkte von L₀ erlauben jeweils genau eine zusätzliche Richtung modulo J, die vier äußeren Punkte nur J. Ein gemeinsamer Quotientenrangpreis für die Ergänzung der drei äußeren Koeffizientenrichtungen (über dieser J-Hyperebene) könnte die gleichnullfarbige Familie einheitlich treffen. Für die zehn Zeilen mit zwei verschiedenen Y-Nullfarben ist die korrespondierende gemeinsame Kopplung in J unter K13.2 zu suchen. Die aktuelle Einschränkung auf R13 ist erreicht; ein allgemeiner Ausschluss dieser Rang-eins-Normale ist noch nicht hergeleitet.

## 7. Reproduktion und Lean-Perspektive

[N] ZIP: genau die 142 übernommenen Inputkarten, Hashlisten aus XII, gemeinsame C++-Prüfung und unabhängige Python-Programme; Referenzen als .txt, SHA256SUMS, POSIX-run.sh. Keine fremden Berichte oder CLAUDE.md enthalten. `run.sh` wiederholt alle 142 Ursprungstests, die 58 kleinen Normalzertifikate, die drei vollständigen Einzelbäume, die beiden unabhängigen Optionsrechnungen, die wortgenaue Kartenäquivarianz, die 79er- und Mutantengegenproben sowie die Restliste und Struktur. Die optionale Exploration mit Zeitdeckel ist keine Voraussetzung für die Abschlüsse und wird nicht als negativer Test wiederholt. Python-Standardbibliothek und g++ C++20 genügen für die Abnahme, kein Solver und kein Netzwerk. Zwei gleichzeitig laufende Prozesse maximal. Vollständiger Abnahmelauf mit `PYTHONSAFEPATH=1 sh run.sh`: **49,595 s Wandzeit (1 min 2,400 s CPU-Zeit Benutzer)**, Rückgabecode 0, sämtliche Referenzvergleiche identisch.

[H/V] Für Lean sind Br13.1 und C13 am günstigsten: Rang unter Auswertung einer linearen Abbildung bzw. Dimensionsformel im Quotienten. Die 58 Wurzelzertifikate benötigen nur obere Optionsmasken und feste Normalen; statt Verzweigung über alle 40 freien Parameter. K13.2 benötigt die lineare Kernaussage über endliche direkte Summen (nicht eine eigenständige Matching-Theorie). J13 und die drei kleinen Einzelbäume lassen sich über endliche Listen und `decide` abnehmen. Noch wichtiger: Die weitere Formalisierung sollte R13 nutzen, ehe die 74 übrigen Zeilen in Lean zerlegt werden.

Fundstellen: [Auftrag XIII](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-dreizehn.md), [Teil XII](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/chatgpt-f2-x-drei-zwoelf.md) §§1–3,5–7, [Teil XI](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/chatgpt-f2-x-drei-elf.md) §§1–3, [H6](https://github.com/Justus42/matmul-rank-n2m/blob/415580e977be8ed37b884d5f33d602183c907335/erkundung/char2-allgemein/chatgpt-14-3-h6.md) §1; weitere Eingänge wie in XII §0. Keine neue Literaturprioritätsbehauptung.
