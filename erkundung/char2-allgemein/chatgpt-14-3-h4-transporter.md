Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 H4: gemeinsamer Vierer-Koeffizientenraum und Transporter

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Lesestand (nachgerechnet):** [8671d9bf1eb5ce61701ce4285c645adfa4211592](https://github.com/Justus42/matmul-rank-n2m/commit/8671d9bf1eb5ce61701ce4285c645adfa4211592), Merge #2124, erster Commit auf der Main-Linie mit der Auftragsdatei. Am ersten Elterncommit 6625dfb1a46a40aa6fed220daf88c925392a23a5 liefert die Auftragsdatei HTTP 404. Die drei Restregister und das alte nichtbinäre Maskenregister sind bytegleich mit den Dateien dieses Lesestands; die übernommene Zwischenrechnung raw.in hat genau die veröffentlichte SHA256 aus ref/generated.sha256 des Vorgängerberichts (333b0507feb3cbd1e3644f436b9c451175d204bb45f70fb1af45a50242999733). Prüfsummen in ref/repo-blobs.txt und ref/input.sha256. Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle 39 Vertreter der acht H4-Masken haben dieselbe kanonische Bildlage U** | hergeleitet, nachgerechnet | 1 332 851 U-Kandidaten → 39, alle identisch; unabhängige Python- und C++-Rangrechnung |
| **Die Inaktiven haben einen gemeinsamen Vierer-Koeffizientenraum M.** Die einzige zusätzliche Bildrichtung liegt am linken Punkt 4. | hergeleitet, nachgerechnet | sämtliche 256 Auswahlzweige unter den Eingängen |
| **Für κ₀=8 und 9 ist X_in immer derselbe 13-Raum X₀; genau eine rechte Quotientendimension.** | hergeleitet, nachgerechnet | zusammen 252 Auswahlzweige; κ₀=9 nur (g,t,s)=(9,9,1), κ₀=8 nur (8,8,2) oder (8,9,1) |
| Explizite Slot-Multimengen der Vertreter: **396 → 317 → 156** | hergeleitet, nachgerechnet | η-Filter und gemeinsamer Quotiententest aller Spaltenwörter mit wirklichen nativen Bits; nicht Anzahl Masken |
| κ₀=7, bisher lockerer δ*=2-Rest: **s*=3 oder 4** statt Intervall 2…8 | hergeleitet, nachgerechnet | 34 645 vorgefilterte Slot-Codes → 928, davon 164 mit s=3 und 764 mit s=4; exakte Codes auch bei wiederholten Slots |
| Fix-U-Graphen: 909 → 69 | hergeleitet, nachgerechnet | Vergleich durch identischen Koeffizientenkern mit den 69 übernommenen rohen Graphfällen; keine neuen Ausschlüsse aus dem alten Graphfilter beansprucht |
| Gemeinsamer Farb-Koeffizienten-Transporter mit Labelgleichungen und tatsächlicher Inaktivwahl | hergeleitet, nachgerechnet (begrenzter Lauf) | 59 Graphen bei κ₀=9, 9 bei κ₀=8, einer bei κ₀=7. Alle 69 als LIMIT behalten; Fehlerkanal-Modell für g<9 noch nicht vollständig ausgerechnet. |
| **Rest: weiterhin dieselben acht Masken und 256 Zweige** | nachgerechnet | jetzt jeweils dieselbe U-Lage, exakte Quotientencodes und 1 084 konkrete Slotregistereinträge. Kein Maskenausschluss aus LIMIT. |

**Kern:** Erstmals ist bei H4 außen der gemeinsame rechte Bildraum auf allen Resten festgelegt, nicht nur bei einem Pilot. Noch stärker: bei den 208 Neuner- und 44 Achterzweigen ist sogar der gesamte Inaktivrechtsspann festgelegt. Die übrig gebliebenen Slots liegen in einem eindimensionalen rechten Quotienten. Die sieben Fälle des lockeren Slotregisters wurden nicht mit einer Obergrenze von acht Slots weitergetragen: Für den Siebener ergibt der gemeinsame Skalar- und Quotiententest genau drei oder vier Slots im δ*=2-Zweig. Der eigentliche Transporter durchsucht jetzt gemeinsame lineare Koeffizientenkarten, nicht mehr beliebige einzelne Ω; die vollständige Ausschöpfung dieses letzten Teils ist noch nicht erreicht.

## 1. Übernommene Eingänge

**Übernommen.** Notation, (IH₁₄), H4, H4NB, die Sätze A bis H, K, L wie in H4-rest §§1–3. Besonders: chatgpt-14-3-h4-rest.md §§2–7 (H4R), chatgpt-14-3-h4-nichtbinaer.md §§1–4 (H4NB), opus-satz-k-d-allgemein.md §3 (Satz D und K4) sowie opus-theta-zwei-allgemein.md §§2–3 (KV, KM, N). Die generische Eichung und der Slotcode der H5-Kette sind inzwischen in opus-gegenlesung-h5-kette.md (a)–(f) mit Präzisierungen P1–P8 gegengelesen; gelesen. Die benötigte Registervoraussetzung β_c−w_c≤1 gilt in allen acht Masken, k=1. H4R selbst ist laut Auftrag nicht gegengelesen: dessen Ergebnisse sind hier Eingänge. Keine Benutzung von R₂(14). H5 und H6 nicht bearbeitet.

**Übernommen.** A=F₂³, X=F₂¹⁴. β=23, V=27, 46 Paarglieder, sechs Y in zwei wirklichen Dreierpaketen an P=1,Q=2, 17 Ω. N=F₂⁵, H=⟨1,2⟩ in Bitdarstellung; die drei skalierten Keile sind (1,2,3). U=ℰ(X), k=dim kerℰ=1, dim U=13. Die rohen Punktgruppen W_{c,p} bilden eine direkte Summe G mit dim G=23, ihre Summenabbildung s:G→X ist surjektiv, J=ker s hat Dimension 9. Für die κ inaktiven Ω bezeichnet g ihren Gruppentupelrang, b=dim G_in, j=dim X_in, t=b−j; der Slotcode hat s*=23−b Spalten und Relationsrang δ*=9−t. (H4R §§1–3.)

**Übernommen.** Gleichung (L) aus H4R für die sichtbaren rechten Werte v_c, native Paketwerte r_c,s_c und Labels t_c:
    
    ℓ_c⊗v_c + [t_c,e₁] P⊗r_c + [t_c,e₂] Q⊗s_c ∈ B_c.

Ein Y-Paket an P mit den drei nativen Rechten r=(r₀,r₁,r₂) hat modulo der reinen Paarglieder die drei Produkte

    b(0,P;r₁+r₂,r₁), b(P,0;r₀,r₀+r₂), b(P,P;r₀,r₁).

Analog auch das **zweite vollständige Paket** an Q. Dies ist der H4-spezifische Eingang; kein stillschweigender Übertrag eines einzelnen Y von H5. Die beiden Bit-Koordinaten eines Labels sind [t,e₁],[t,e₂].

## 2. Ansatz 1: vollständige U-Aufzählung und ihr strukturelles Ergebnis

### 2.1 Die kanonischen Räume

**Hergeleitet.** Entsprechend H4R §6 und der nun gegengelesenen U-Normierung in H5D fixieren wir die Keilebene H punktweise. C=U∩(A⊗H) hat Dimension vier; U projiziert voll auf A⊗(N/H), Dimension neun. C muss über F₂(z) Rang drei besitzen, weil die neun äußeren Liftgeneratoren gemeinsam mit C den F-Rang zwölf erreichen. In der Bitrechnung wird die lineare Keilkoeffizientenbasis von H als 1,z repräsentiert; der Rangtest verwendet die 3×3-Determinanten als Polynome und nicht die zufällige Auswertung z=0. Der Rang von C+W_f ist beim f durch P,Q genau sechs; an den übrigen f gelten die notwendigen KM-Inklusionen.

Wir zählen sämtliche vierdimensionalen Unterräume C von A⊗H (Dimension sechs) auf. Zu jedem C bilden wir für die drei äußeren Koeffizientenrichtungen die Signaturabbildungen a↦F_a∈(A⊗H)/C; die sieben KM-Gleichungen sind linear. Ihr homogener Lösungsraum enthält die Scherungen η→η+h, h∈H. Wir quotientieren danach durch diese Scherungen. Eine lineare Abbildung aus dem Dreierraum N/H in den Signaturquotienten ist bis GL(N/H) durch ihren Bildraum bestimmt; sämtliche Bildräume der Dimension 0,1,2,3 werden enumeriert. Dies ist dieselbe gemeinsame Koordinatenkarte für alle Farben, nicht eine getrennte Normalisierung. Die Liftbasis zusammen mit C liefert 13 Generatoren für U. Die Gleichungen und der Rangtest gelten als notwendige Bedingungen; ein Kandidat ist noch keine Zerlegung.

**Nachgerechnet.** planespilot.py (H4R) wird für alle 39 Vertreter ausgeführt. fastU.py benutzt dieselbe vollständige lineare U-Aufzählung; fastU.cpp ersetzt nur die teuren Ränge des oberen Bildtests. Für jeden U-Kandidaten sind die möglichen puren Rechten p⊗ν vollständig durch die Inklusion in U definiert. Der Test verlangt Spannrang 13, den maximalen reinen Tensorpreis ≥23−3k, den maximalen Normalenspann nach N, jedes tatsächliche aktive Schlüsselbild (KV) und die Möglichkeit der sechs nativen Y-Rechten. Danach wird der maximale Produktspann aller zulässigen puren Paarbilder, aller potentiellen inaktiven Ω, aller Bildmöglichkeiten der tatsächlichen aktiven Schlüssel und beider wirklicher Dreierpakete gebildet. Er muss τ(A⊗U) enthalten (Brent in der Projektion). Für die Y-Bilder wird der affine Lösungsraum der Keilgleichung mit einer Basis seines linearen Kerns benutzt; die Produktform ist linear in den nativen Rechten. Dieser Test übertreibt die Wahlfreiheit, also kann nur ein negativer Ausgang ausschließen.

| Stufe des Bildtests | verworfene Kandidaten |
|---|---:|
| Pure Rechte spannen U nicht | 58 818 |
| Maximaler reiner Tensorpreis | 15 208 |
| Normalenpreis bereits zu klein | 180 320 |
| Mindestens ein aktiver Schlüssel ohne Bild | 851 739 |
| Gemeinsamer Normalenspann | 119 674 |
| Maximaler Brent-Bildspann | 107 053 |
| verbleiben | **39** |
| Summe | 1 332 851 |

Die vollständigen Listen der Python-Version und der C++-Version wurden für alle 39 Vertreter verglichen: dieselben 39 Einzelräume. In den Referenzen steht je Vertreter die vollständige Basis; alle sind die identische Bitbasis

    16384,8192,4096,2048,1024,512,256,128,96,16,8,4,3.

Hinweis: C++ verwendet 180-Bit-Produktvektoren (vier Blöcke von 45 Bits), nicht abgeschnittene 64-Bit-Werte. Die Bildprüfung für einen U hat 39 Ergebnisse (ein Raum pro Vertreter); kein roher Kernelwert wird hier auf null gesetzt.

### 2.2 Konsequenz: X₀ und η

**Hergeleitet aus der nachgerechneten Basis.** Setze

    M = span_F₂{3,4,8,16} ⊂ N, dim M=4,
    η = 1 mod M, p*=4 ∈ A.
    U = (A⊗M) ⊕ span{p*⊗1}.

Die lineare Form θ_N auf N mit den beiden niederwertigen Bits summiert (θ_N(ν)=par(ν & 3)) hat Kern M. Weil die X-Auswertung die zusätzliche Richtung ausschließlich bei p*=4 trägt, gilt:

    {ν : p⊗ν ∈ U} = M    für p≠4,
    {ν : 4⊗ν ∈ U} = N.

Für jedes inaktive Ω gilt KV mit gemeinsamem ν und zwei verschiedenen nichtnull linken Punkten p,q. Zumindest einer der beiden ist nicht p*, also ν∈M. Somit liegen sämtliche inaktiven Rechte in

    X₀ := ℰ⁻¹(A⊗M),    dim X₀=12+k=13.

Die Form η_X auf X liest den Koeffizienten von p*⊗1 modulo A⊗M aus; in Rohkoordinaten ist dies die Parität der Bits 10,11. Sie verschwindet auch auf dem wirklichen Auswertungskern. Jede pure Gruppe außerhalb X₀ hat linken Punkt p*. Damit j≤13 und η_X∈ann(X_in). Jede tatsächliche Slotbelegung braucht mindestens einen Slot am Punkt p*. Diese Form wird im Weiteren tatsächlich festgehalten und nicht durch eine freie Skalarform ersetzt.

**Nachgerechnet:** Aus den 396 ausdrücklich aufgelisteten Slotmultimengen der 39 Vertreter bleiben nach j≤13 und mindestens einem Slot am Punkt 4 genau 317. Bei κ=9 verschwinden sämtliche s*=0-Varianten (sie hätten j=14). Bei den 32 Neunervertretern bleibt jeweils nur s*=1, g=t=9, Slottyp 17=(Farbe 2,Punkt 4). Der lockere κ=7-Eintrag erhält s*≥3 statt ≥2. Dies ist bereits eine übergreifende Folge aus U ohne Rohliftsuche.

## 3. Ansatz 2: tatsächliches η-Wort und alle Quotientenformen gemeinsam

### 3.1 Exakte scalar tuples

**Hergeleitet.** Fixiere einen Slotmultimengen-Eintrag und die dadurch bezeichneten reinen Typen. Für eine Skalarform auf X/X_in ist der Träger ein Wort im dualen Slotcode (H4R §2). Ein Slot, den die Skalarform trifft, liefert die beiden entsprechenden reinen Paarglieder; nicht getroffene Slots und alle inaktiven Ω liefern null. Bezeichne einen skalaren Tupelwert durch die sechs nativen Bits r₀,r₁,r₂,s₀,s₁,s₂ und je zwei Bits der rechten Werte x,y jedes aktiven Schlüssels.

coherent.py erzeugt zu einem sichtbaren Slotträger alle **tatsächlich** zulässigen Tupelwerte:
- vollständig 64 native Bitwerte;
- für jeden Schlüssel sämtliche vier skalaren Rechtspaare, die die drei Gleichungen (L) in den jeweiligen sichtbaren reinen Farbspannen erfüllen;
- die sechs wirklichen Y-Produkte und die reinen Paarglieder;
- im selben Zweig genau ein erlaubtes Rechtspaar je Schlüssel, dann der skalare Brent-Test.

Kein Sammeln von Produkten verschiedener nativer Belegungen in einem Spann und kein Sammeln unterschiedlicher Rechtspaare für denselben Schlüssel. Der maximale Oberraum dient nur als Vorfilter vor der vollständigen Rekursion. Dies ist eine neue, gegenüber dem Vorgängerbericht stärkere exakte skalare Prüfung.

**Hergeleitet und nachgerechnet.** Im festen U ist der skalare Tupelwert e der Form η_X für jeden Vertreter **eindeutig**. Für native Rechte r_c bei P oder Q ist die Keilgleichung in U affin; ihr Kern sind ausgerichtete Rechten an P bzw. Q und diese liegen in X₀. Deshalb hat η_X auf dem ganzen nativen affinen Lösungsraum einen konstanten Wert. Für jedes aktive Ω (p,q) wird KV für sämtliche ν∈N geprüft. Da p,q verschieden sind, kann die η-Komponente von ν nicht variieren, ohne bei einem der beiden E-Bilder eine η-Komponente außerhalb des Punkts p* zu erzeugen. Der Prüfer testet die Einzigkeit für jedes Rechtspaar direkt. Die sechs nativen η-Bits sind bei allen 39 Vertretern (1,1,0,1,1,0); die aktiven Bits sind auswahlabhängig. An der ersten Auswahl ist die native Maske 27; die unabhängige Rechnung findet den skalaren Spannrang 8.

### 3.2 Gemeinsame Quotientencodes, nicht unabhängige Skalarprüfungen

**Hergeleitet.** Ist q*=dim X/X_in, dann bildet ihr Dual einen q*-dimensionalen binären Unterraum der Slotwörter, mit s*−δ*=q*. Die Abbildung des Quotientenduals in die skalaren Tupelwerte ist linear, weil alle nativen und aktiven Rechten gemeinsam gewählt sind. Somit sind für die von η_X erzeugte Form und eine zweite Form mit Slotwort v die tatsächlichen Tupelwerte e,t,e+t (XOR) gemeinsam zulässig. Für q*=3 gilt dieselbe Bedingung für alle sieben Nichtnullformen. Die Slotwörter müssen dabei unabhängig sein. Das ist erheblich stärker als die bloße Existenz eines zulässigen Bitmusters je Wort.

Für q*=1,2,3 bauen wir anschließend die **wirklichen ganzen q*-dimensionalen Produktlisten** zusammen: In jeder rechten Komponente stehen die q* Skalare nebeneinander, ebenso in jedem Slot. Auf dieser Liste, nicht nur auf den einzelnen Projektionen, wird Brent verlangt und der Spannrang muss mindestens R₂(q*) erreichen (6 bei q*=1, 11 bei q*=2, mindestens 5q* sonst; (IH₁₄)). Für jeden tatsächlichen unverkürzten Lift hätte jede Wahl einer Basis \(\eta_X,\phi,\ldots\) des Quotientenduals ein solches Modell geliefert. Eine positive Prüfung ist weiterhin nur eine notwendige Bedingung, denn diese Quotientendaten sind noch nicht in X verankert.

**Nachgerechnet:** Von den 317 expliziten Mustern verbleiben 156. Besonders:

| Gruppe (Vertreter) | bisher explizite Multimengen | nach U | nach gemeinsamem Quotient |
|---|---:|---:|---:|
| κ=9: 32 Vertreter | 55 | 32 | 32 |
| κ=8: 6 Vertreter | 308 | 255 | 117 |
| κ=7: 1 Vertreter, expliziter δ*=1-Teil | 33 | 30 | 7 |
| Summe | 396 | 317 | **156** |

Hier sind mehrere Muster eines Vertreters getrennt gezählt. Für κ=8 **fallen alle s*=3-Muster**. In der Lage (g,t)=(8,8) ist s*=2; in (8,9) ist s*=1. Beide ergeben j=13. Der explizite Siebener mit (g,t)=(7,8), s*=2 hat ebenfalls j=13. Mit §2.2 ergibt sich daher ohne weitere Wahl:

    208 Neunerzweige + 44 Achterzweige:
    X_in = X₀, rechter Quotient genau η_X.

Die acht Masken werden hierdurch nicht einzeln ausgeschlossen. Für die 252 Zweige ist aber der vorher noch bewegliche Inaktivrechtsspann vollständig determiniert. Dies wird im nächsten Rohlift zu einer festen Spannforderung.

### 3.3 Vollständige Behandlung des zuvor lockeren Siebenerrands

**Hergeleitet.** Für κ=7, g=t=7, δ*=2 muss die Relationsmatrix des Slotcodes zwei Zeilen und Rang zwei haben. Bis GL₂ sind die drei von null verschiedenen Spaltenklassen ungeordnet; jede hat eine Multimenge von Typen. Die Klasse der Nullspalten enthält höchstens einen Slot (den erlaubten Einzeltyp 17). Jede Nichtnullklasse ist eine Clique bezüglich zulässiger Zweierwortträger, mit den in H4R §2 hergeleiteten Multiplizitätsgrenzen. Hat sie zwei gleiche Typen, kann dieser Typ nicht auch in der Nullklasse doppelt sichtbar sein. Ein Vertreter jeder der drei Nichtnullklassen bildet ein Dreierwort; dies muss für alle solche Dreier gelten. Mindestens zwei Nichtnullklassen müssen belegt sein. Eine leere **dritte** Nichtnullklasse ist erlaubt. Die 21 Typen werden nicht weiter nach Farbe oder Punkt identifiziert.

relaxed7.py enumeriert alle erlaubten Klassenmultimengen, einschließlich leerer Klassen, mit einem Gesamtschlupf zwischen 3 und 8; b_c≤g fordert bei β=(7,7,9) mindestens zwei Slots der Farbe 2. Für jede Klassenverteilung werden alle Nichtnullwörter des dualen Slotcodes erzeugt. Jedes muss skalare echte Rechtstupel besitzen; mindestens eines muss mit dem feststehenden Tupel e von η_X kompatibel sein und nur Slots am Punkt p*=4 treffen. Für jeden anderen Codewortträger v muss dann ein Tupel t existieren, dessen Summe mit e auch auf v+w (w=η-Wort) zulässig ist. Dies ist für höhere Quotientendimensionen eine sichere notwendige paarweise Bedingung. Für q*=1 und 2 wird zusätzlich die tatsächliche gesamte gemeinsame Quotientenzerlegung wie in §3.2 geprüft.

**Nachgerechnet:**
- Einzeltypen: nur 17. Zweiertypen: 24. Multimengen von Clique-Typen: 72 einschließlich leerer Klasse.
- 34 645 Klassenverteilungen nach den genannten Größen- und Dreierbedingungen.
- 928 verbleibende konkrete Slot-Codes, davon **164 bei s*=3, 764 bei s*=4**. Sämtliche s*=5,6,7,8 fallen bereits in der notwendigen Wort-/η-Kopplung. Damit sind die verbleibenden Quotientendimensionen 1 oder 2 (j=13 bzw. 12); diese werden wirklich gemeinsam getestet.
- qregister.py schreibt zu allen 156 expliziten und 928 expandierten Einträgen die möglichen η-Wörter und bei q*=2 auch den unabhängigen zweiten Slotwortträger mit seinem tatsächlichen vollen Skalartupel (bis Addition des η-Wortes). Aus den nach den Filtern verbliebenen 1 084 Einträgen ergeben sich 32 Tupel bei κ=9, 139 bei κ=8 und 164+6 294+9 bei κ=7.

Das ist das **neue Quotientenregister**: kein lockeres Slotintervall mehr. Es ist nicht mit der Anzahl Auswahlzweige gleichzusetzen. Die 928 Einträge sind die expandierte eine vorher lockere Zeile, nicht 928 neue Profilmasken. Die an der Wortkopplung beseitigten 33 717 Klassenverteilungen sind ebenfalls keine ehemaligen Profilmasken.

## 4. Ansatz 3: der wirkliche Farb-Koeffizienten-Transporter

### 4.1 Herleitung

**Hergeleitet.** Sei D der Raum F₂²⊗N und D:G→F₂²⊗N die Farbabbildung aus H4R §3, auf Gruppe (c,p) gegeben durch d_c⊗ν mit d₀=1,d₁=2,d₂=3. Zur Unterscheidung nennen wir hier die Abbildung D_col. Sie tötet alle inaktiven Gruppentupel. Setze F=D_col(J), dim F≤9−g. Daher definiert die Abbildung auf G modulo F über s:G→X einen gemeinsamen linearen Transporter

    T:X→(F₂²⊗N)/F,
    T(w)=d_c⊗ν mod F für w∈W_{c,p}, ℰ(w)=p⊗ν.

Dies gilt global auch für die fehlenden Slots, nicht bloß für die beobachteten Inaktiven. Bei g=9 ist F=0. Bei g=8 bzw. 7 ist ein Fehlerraum von höchstens 1 bzw. 2 Dimensionen mitzunehmen.

Für g=9 und κ=9 ist nach §3 X_in=X₀ und T(X₀)⊂F₂²⊗M, denn X₀ wird von den wirklichen inaktiven Endpunkten erzeugt. Die beiden η-Ausgabekomponenten von T sind beide η_X: alle inaktiven Rechten haben η=0, und der einzige fehlende Slot liegt in Farbe 2 am Punkt 4. Zusammen mit X₀ liefern diese Gruppen ganz X. Insbesondere erhält man auf X₀ einen wirklichen Acht-Ausgaben-Transporter, nicht nur eine dimensionsweise Deckung.

**Hergeleitet: neue Labelgleichungen.** Für b∈B_c gilt
\[
(id_A\otimes T)b = d_c\otimes \operatorname{diag}\big((id_A\otimes\mathcal E)b\big)\pmod {A\otimes F}.
\]
Hier wird die Farbkomponente nach außen permutiert; diag nimmt aus den 3×3 A-Koeffizientenblöcken nur die Diagonalwerte. Für einen reinen Tensor p⊗w ist dies direkt \(p_i^2=p_i\) über F₂ und \(T(w)=d_c\otimes\nu\). Durch Linearität folgt die Gleichung für den ganzen reinen Spann.

Wende dies auf Gleichung (L) an. Für die beiden nativen Paketpunkte P=1,Q=2 können wir unbekannte Vektoren Z_c,Y_c im Ausgaberaum einführen, je einer für die native Korrektur des P- bzw. Q-Labels. Für jedes erzwungene einfache Recht x an p mit Label \((t_1,t_2)\) und jede A-Zeile j entsteht
\[
p_j T(x)+t_1 P_j Z_c+t_2 Q_j Y_c
= d_c\otimes p_j\mathcal E(x)_j \pmod F.
\]
Diese Gleichungen umfassen auch jeden beobachteten reinen Tensor (Label 0). In den Unbekannten T und den sechs nativen Transporterkorrekturen sind sie linear, mit einer zehnbitigen Vektorrechten. Durch Elimination stehen am Schluss Zeilen \(0=R\); der Spann ihrer Vektorrechten muss in F liegen. Der Rang dieses Spanns ist ein notwendiger Preis für den Fehlerkanal, unabhängig von seiner Wahl. So werden nicht mehr lediglich Farbsummen auf bereits reinen Rechtswerten verglichen.

### 4.2 Fix-U-Graphen und gemeinsame Auswahl

**Nachgerechnet.** Nach der Fixierung des kanonischen U werden die unteren gemeinsamen Labelgraphen in dessen Koordinaten erzeugt (fixedprep.py, fixedgraphs.py). Ohne eine weitere Normierung entstehen 909 Graphmodelle. Ein Vergleich der gesamten geordneten Basisrelationskarten mit den früheren 69 Rohgraphen ist exakt durch den Koeffizientenkern möglich: Schreibe sämtliche N-Koeffizienten nebeneinander und stelle die beiden festen H-Basisvektoren 1,2 voran. Zwei solche Listen sind genau dann durch eine GL(N)-Abbildung mit H punktweise fest miteinander verbunden, wenn ihre binären linearen Relationsräume übereinstimmen. Denn der gleiche Kern induziert eine eindeutige Isomorphie der beiden erzeugten Unterräume, die sich zu N fortsetzen lässt. Die Reihenfolge sämtlicher Punkt- und Labelplätze wird beibehalten. orbitfilter.py prüft die Gleichheit dieser Kerne. Nach den übernommenen Ausschlüssen von H4R bleiben exakt 69 Graphen (59 κ9, 9 κ8, 1 κ7). Dies reproduziert die übernommenen 69 und ist kein neuer Graphenausschluss. Eine zusätzliche direkte rohe Rechnung pclass.cpp auf allen 909 Fix-U-Graphen ergibt genau 840 OUT und 69 PASS der gelockerten Oberraumprüfung, dieselben 69 wie orbitfilter.py; Referenz pclass-full.out. Dieser langsamere Zusatzlauf wurde nicht in den Standardlauf aufgenommen und behauptet keine tatsächliche Inaktivhebung.

**Hergeleitet und nachgerechnet, begrenzter Test.** transport.cpp führt die gemeinsamen T-Gleichungen zusätzlich zum rohen Aktiv-/Inaktivlift aus. Es sucht nur in der festen U-Lage. Bei κ=9, g=9 eliminiert es die sechs nativen Korrekturen und die einzige η-Richtung, um die bekannten linearen Bedingungen auf X₀ (jetzt Koordinaten A⊗M plus ein tatsächliches Kernelbit) zu erhalten. Für jede der acht Ausgabekoordinaten des Transporters werden sämtliche linearen Funktionale auf X₀ mit den entsprechenden vorgegebenen Werten erzeugt. Die möglichen Inaktivkandidaten (gleicher ν∈M, 42 Orientierungen, beide unabhängigen Kernelbits) werden durch deren skalare Transporterwerte gleichzeitig gefiltert.

Nach jedem Schnitt werden der maximale gemeinsame Rechtsspann, die Gruppenanzahlen und -ränge, die K4-Kreuzklassen und der gemeinsame Normalenspann geprüft; ein leerer oder zu kleiner Oberraum schließt nur den entsprechenden Schnitt aus. Die Kandidatendomänen werden gemeinsam verengt; bei identischen oder enthaltenen Mengen (gleiche verbleibende Funktionale) genügt es, die maximalen Mengen als Oberräume zu untersuchen. Für kleine Mengen folgt eine tatsächliche gemeinsame Auswahl, mit denselben Slots und den tatsächlichen K4-Kreuzklassen, keine unabhängigen Farbwahlen (exactpart.hpp). Falls ein kompletter Kandidatensatz reicht, wären die weiteren nativen Brent-Bedingungen noch zu prüfen. Die Suche wird hier nur als Ausschlussversuch verwendet.

Ein Bereich mit g<9 wird **nicht** so behandelt, als verschwände F: der vollständige Transporter modulo einem unbekannten Fehlerraum ist noch nicht implementiert und liefert ausdrücklich LIMIT. Die gemeinsame Hängestelle der Neuner ist die maschinell sehr große Zahl von unterschiedlichen maximalen Transporter-Oberräumen, noch bevor eine tatsächliche gemeinsame Inaktivwahl gefunden wird. Eine zusätzliche Unterteilung der bloßen Koeffizientenrichtungen allein genügt nicht.

**Nachgerechnet, Diagnose, keine Ausschlüsse:** bei einem Pilotgraphen schrumpft ein vollständig gewählter Transporter auf 21 mögliche Inaktive (ein anderer kleiner Teilzustand auf 36). Die anschließende gemeinsame Auswahl scheitert in den geprüften Schnitten; viele weitere Transporter liefern jedoch symmetriegleiche oder verschiedene Kandidatenmengen. Der dokumentierte Lauf auf allen 69 Graphen mit 2 500 Suchknoten pro Graph endet in 69 LIMIT (darunter die bewusst nicht exakt behandelten g<9-Fälle). Kein OUT wird daraus abgeleitet. Weitergehende Pilotversuche mit 50 000 und 200 000 Knoten im Einzelfall führten ebenfalls nur zu LIMIT. Nicht als neue Beweiszeile verwendet.

## 5. Endregister und nächster Schritt

**Nachgerechnet.** Die acht Masken und 256 Auswahlzweige aus H4R bleiben als solcher Zweigregisterbestand:

| Ursprungsindex | β | w | κ₀=7 | κ₀=8 | κ₀=9 |
|---:|---|---|---:|---:|---:|
| 215,241,265,286 (je) | (6,7,10) | (6,7,9) | 0 | 1 | 9 |
| 656,689,727,757 (je) | (7,7,9) | (7,7,9) | 1 | 10 | 43 |
| Summe | | | 4 | 44 | 208 |

Der **neue kleinere Rest in Datenform** ist ref/qregister.jsonl, pro Vertreter mit g,t,δ*, Slotmultimenge, bei der expandierten Zeile sogar der konkreten Relationsmatrix (Spaltentypen), sowie den möglichen η-Wörtern und tatsächlichen skalaren Quotiententupeln. Für die anderen Slotcodes bestimmen die aufgezeichneten Wörter die duale Codebasis. Die Abbildung der 256 Originalzweige auf 39 Vertreter bleibt im Eingang rest-branches.jsonl erhalten. Die exakten U-Basen stehen in ref/plane-rest.jsonl, die verbleibenden 69 Fix-U-Graphen in ref/keptgraphs.jsonl. Für κ8,9 gilt immer X_in=X₀ und j=13; für κ7 gilt j∈{12,13}. Die letzten acht Masken werden ausdrücklich nicht als ausgeschlossen eingetragen.

**Hergeleitet (zusätzliche endliche Reduktion für den nächsten Schritt).** Bei κ=9 erzeugen die ν-Werte M, da die Bilder aller inaktiven Rechte A⊗M erzeugen. Folglich hat T auf X₀ Rang genau acht (die Bilder der inaktiven Endpunkte in Farben 0 und 1 erzeugen beide Kopien von M), Kern fünf. Sei L_c ⊂ F₂⁹ der Code der Gruppengleichungen in Farbe c (direkte Summe der Relationsräume an den einzelnen Punkten). Seine Dimension ist 9−b_c. Für α:F₂⁹→M, α(e_i)=ν_i, gilt L_c⊂ker α, dim ker α=5. Im formalen Paarraum F₂¹⁸ = F₂⁹⊕F₂⁹ stehen die Relationen

    (L₀,0), (0,L₁), {(v,v): v∈L₂}.

Ihr Spann ist genau der Kern der surjektiven Abbildung (a,b)↦Σ_i(a_i x_i+b_i y_i) nach X₀. Denn der formale Endpunktraum F₂²⁷ hat einerseits den Gruppenrelationsraum ⊕L_c von Dimension 27−b=5 und andererseits die neun formalen Tupelsummen; seine Quotientierung nach diesen beiden Räumen ergibt G_in/span(g_i)=X_in=X₀ (weil g=t=9). Die Tupelsummen werden im Paarraum durch die Ersetzung z_i=x_i+y_i exakt eliminiert; die Gruppenrelationen haben darin Rang fünf. Die ℰ-Auswertung des Paarraums hat Kern sechs, genau eine Dimension mehr. Auf dem Bild dieser sechsdimensionalen Kernmenge unter (α,α) ist der Rang höchstens eins, weil der tatsächliche T-Wert einer solchen Relation durch T(ker ℰ) bestimmt wird. Das ist eine gemeinsame Codebedingung in Dimension neun bzw. achtzehn und gilt ohne Annahme T(ker ℰ)=0.

**Vermutet (gezielter nächster Schritt):** Statt noch mehr vollständige skalare Transporterkarten zu enumerieren, sollte man die Inaktivwahl bei X_in=X₀ direkt über die Gruppencodes L_c und den fünf-dimensionalen Kern von α führen. Darin können Gruppenträger, K4 und T zugleich gefordert werden. Eine vollständige Klassifikation dieses Codes ist hier nicht erfolgt. Beim Fehlerraum F von Dimension eins sollte man überdies die nun festliegende Quotientensignatur nutzen, statt einen Fehlerraum in beliebiger Lage zu raten.

Abbruch nach den drei beschriebenen Ansätzen: vollständige U-Bestimmung, gemeinsame η-/Slotquotientenprüfung und begrenzte tatsächliche Transporterwahl. Der verbleibende Engpass ist nicht länger die U-Aufzählung. Es ist die gemeinsame Auswahl auf einem festen X_in, beim Neunerrand mit wirklichem Transporteurrang, bei kleineren κ mit korrekt berücksichtigtem Fehlerraum. Kein binärer 69er und keine Lean-Ausführung.

## 6. Prüfer und Gegenproben

**Nachgerechnet.** Die ZIP enthält nur eigene Programme, die übernommenen fünf Register/Prüfdaten und Referenzen/Prüfsummen; keine fremden Berichte, kein CLAUDE.md. Der POSIX-Lauf erzeugt sämtliche U-Kandidaten und Slotregister neu und vergleicht referenzierte Ausgaben. Die exakte T-Diagnose läuft mit höchstens zwei rechnenden Prozessen, alle LIMIT bleiben als Rest markiert. Zu den Gegenproben:

1. Unabhängige vollständige Python- und C++-Bildprüfung auf allen 39 Vertretern; sämtliche Einzel-U stimmt überein. Außerdem direkte Niederbit-Elimination aller sieben puren Fasern und 42 geordneten linken Paare, ohne Transporterrechnung: gemeinsamer M-Raum genau Dimension vier.
2. Unabhängig direkt in vier 3-Bit-Produktblöcken aufgebauter skalarer Quotient am Vertreter 0. Spannrang 8, kein abgeschnittener Block, native Maske 27, alle drei Brent-Ziele enthalten.
3. Absichtlich verfälschter Koeffiziententest: Die zusätzliche η-Richtung wird als möglicher inaktiver Koeffizient behauptet. control.py --false verlangt fälschlich das Vorliegen beider purer Werte an Punkten 1 und 2 und wird mit Fehlercode 1, Meldung „false extra coefficient detected“, erkannt. Der run.sh erwartet ausschließlich diesen Fehler. Zusätzlich wird der slotfreie η-Quotient in der normalen Gegenprobe verworfen.

**Abschluss:** Die U-Hängestelle aus H4R §6 ist vollständig entschieden und der Quotientenrest exakt kleiner. Die bisherige Lochstelle der gemeinsamen Wahl bleibt nicht verheimlicht: 39 Vertreter, acht Masken, 256 Auswahlzweige, 69 Rohgraphen, jedoch nur noch der hier vollständig ausgewiesene Quotienten- und Transporterraum.

**Laufvermerk (nachgerechnet):** Vollständiger finaler Replay mit PYTHONSAFEPATH=1 sh run.sh, Rückgabecode 0. Realzeit **230,052 s (3 min 50 s)**, CPU-Zeit 393,293 s, höchstens zwei rechnende Prozesse. Alle Referenzen einschließlich qregister.jsonl identisch; ref/replay.out endet mit „Referenzvergleich: identisch“.
