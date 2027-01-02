Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff VII: Singer-Rangzertifikat statt weiterer Mehrkanalkataloge

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Repo nur lesend, Referenz [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an Nachtberichte I–III und VI. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet. Kein Lean-Lauf, keine Statussetzung, Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **r_M(X)−r_P(X)≤(40/17)t**, t=dim W. | H/N, endliches exaktes Rangzertifikat | Alle binären 14-Punkte-Koeffizientenanordnungen, beliebige Dimension und beliebiger Rangdefekt |
| Insbesondere L≥(113/17)t−δ_M (≥(113/17)t−δ). | H | Erster F₄-Rahmen, Eingänge wie Nachtbericht III |
| **882847 R ≥ 4317539 m**, Steigung ≥4317539/882847≈4,8904725281. | H/N auf Basis der übernommenen Rahmenzeilen | F₂, beliebiges m; Gegenlese offen |
| Ein einzelner invertibler punktweiser Blockmultiplikator kann Q und H=M^⊥ nicht mit normiertem Rangverlust 1 vergleichen; sogar Verlust ≥25/24. | H/N | Beliebige Blockdimension und Erweiterungskörper, nicht nur F₄ bzw. skalare Phasen |
| Die gewünschte Ungleichung r_M−r_P≤2t und der strikte Körperabstand bleiben offen. | Grenze | Keine Änderung der oberen Steigungen |

**Urteil zuerst.** Der wichtigste Gewinn ist das Rangzertifikat, nicht der Dezimalzuwachs. Der bislang offene Mehrkanaltransfer ist jetzt teilweise und ohne Breitenaufzählung durchgeführt. Statt Koeffizientensubräume einer festen Breite zu katalogisieren, berechne ich einen kleinen skalaren Unterraumverband über der Singergruppe und leite aus seinen lokalen Rangrelationen eine einheitliche Ungleichung in jeder Breite ab. Das am Ende verifizierte Zertifikat besteht aus 105 lokalen Ungleichungen, Nenner 34. Das ist prinzipiell Lean-freundlich (endliche Symbolarithmetik plus ein allgemeiner Dimensionssatz). Die numerische neue Steigung steigt gegenüber III nur um ungefähr 6,8·10⁻⁷; sie ist ausdrücklich kein Durchbruch zur Zielschranke.

Der Bericht ist vollständig; Prüfer und Suchprogramme sind getrennt. Zur Prüfung der behaupteten Ungleichung ist kein LP-Löser nötig.

## 1. Drei skalare Funktionsräume und ihre Singer-Zerlegung [Ü/N/H]

Notation wie I–III. In diesem Abschnitt verwende ich M_f für den skalaren gemischten Raum, um ihn vom Rahmendimensionsparameter M zu unterscheiden. Auf den 14 nichtbinären projektiven F₄-Punkten (je zwei über jeder Fano-Normale) gelten

    ℓ=u+ωv,  ℓ̄=ℓ²,  n=u×v,
    P=span(ℓ_i n_j), dim P=8,
    M_f=span(ℓ_i ℓ̄_j), dim M_f=9,
    Q=span(ℓ_i ℓ_j), dim Q=6, P=Q^⊥.

Die Dualität P=Q^⊥ wurde in II §4 hergeleitet. Erweiterung des Skalarkörpers auf F₆₄ ändert keinerlei Ränge in diesem Abschnitt. Auf den 42 Labels tragen P- und Q-Auswertungen nur eine nichtnullige Phasenpotenz; deshalb werden ihre Rangkerne beim Zusammenfassen der drei Projektivphasen exakt durch die Summen der binären Auswertungskovektorspannen an den 14 Punkten beschrieben. Es geht nicht um eine Annahme gleich großer Phasengruppen.

Schreibe u,v als binäre 3-Bit-Masken. Die Singergruppe C₇ ist Multiplikation mit x modulo x³+x+1 auf F₂³. Sie hat zwei Bahnen auf den 14 Projektivpunkten. In der Schreibweise u|(v<<3) sind passende Repräsentanten der beiden Bahnen

    (10,20,35,30,55,61,41)
    (11,22,39,29,49,58,44).

Ihre Normalen in beiden Bahnen sind (4,1,3,7,6,5,2). Natürlich wirkt dieselbe C₇-Multiplikation auf die beiden Spalten des jeweiligen binären Faktors.

Über F₆₄=F₂[z]/(z⁶+z+1) mit Bitpolynom 67 setze ρ=z⁹ (Ordnung 7). Jede skalare Funktionszeile zerfällt in Singergewichte w=0,…,6: auf einer Bahn ist das Grundzeichen i↦ρ^{wi}. Der gesamte Wert-Raum F₆₄¹⁴ ist somit direkt die Summe von sieben zweidimensionalen Gewichtsräumen. Ein Raum heißt hier graduiert, wenn er direkte Summe seiner Gewichtsanteile ist.

[N] scalar.py berechnet aus echten ℓ,n und den obigen 14 Repräsentanten exakt:

| w | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| P | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| M_f | 0 | 2 | 2 | 1 | 2 | 1 | 1 |
| Q | 0 | 1 | 1 | 1 | 1 | 1 | 1 |

Die Summe der jeweiligen Gewichtsränge stimmt mit dem Gesamtrang überein, also sind die drei Räume graduiert. Als Verhältnis (erste Bahn)/(zweite Bahn) eines Gewichtspaares werden die Logarithmen zur Basis z bei ein-dimensionalem Anteil verwendet. Die tatsächlichen Logarithmen sind

    P   : (voll, 7,49, 7,28,28,49)
    M_f : (null,voll,voll,0,voll,0,0)
    Q   : (null,14,35,35,56,14,56).

Für P kann man etwa durch eine relative Skalierung zwischen den zwei Bahnen die Werte auf (0,42,0,21,21,42) normieren. Frobenius liefert das äquivalente Muster (0,21,0,42,42,21). Analog werden die Gewichtsgeraden von Q auf F₄*-Verhältnisse normiert. Dies ist eine Skalierung der Auswertungsstellen, nicht ein Basiswechsel der physischen Koeffizienten.

## 2. Der Verbandshebel, gültig in jeder Breite [H]

Sei W beliebiger binär definierter Koeffizientenraum, t=dim W, und Z_C⊂W der Annullator des Auswertungskovektorspanns am Projektivpunkt C, wie Bericht II §4. Nach Körpererweiterung setze

    Z=⊕_{C=1}^{14} (Z_C)_F64,
    f(S) = dim_F64( Z ∩ (S⊗W_F64) )

für jeden skalaren Unterraum S⊂F₆₄¹⁴. Die zugehörigen Auswertungsränge sind

    r_S = (dim S)t − f(S).

Insbesondere f(P)=8t−r_P(X), f(M_f)=9t−r_M(X). Anders als bei einem bloßen Vergleich skalaren Zeilenrangs enthält dieses f die vollständige Mehrkanalstruktur.

Vier Regeln genügen:

1. **Monotonie** f(A)≤f(B) für A⊂B.
2. **Deckungsrang** f(B)−f(A)≤t, falls A⊂B mit Kodimension1.
3. **Diamant** f(A)+f(B)≤f(A∩B)+f(A+B). Denn der Schnitt der beiden physischen Unterräume ist genau Z∩((A∩B)⊗W), und ihre Summe liegt in Z∩((A+B)⊗W).
4. **Invarianz** f(DS)=f(S) für jede invertierbare skalare Diagonalmatrix D (Z ist punktweise definiert), und f(S^[2])=f(S) (W und Z_C binär).

Wir dürfen außerdem Bahnvertauschung benutzen, **aber nicht einfach die Auswertungsanordnung als symmetrisch voraussetzen**. Sei σ die Vertauschung der beiden Bahnen in gleicher Normalenreihenfolge und definiere die gemittelte Funktion

    f̄(S)=(f(S)+f(σS))/2.

Sie erfüllt dieselben Dimensionsungleichungen und Invarianzen (σ konjugiert Diagonalen wieder zu Diagonalen). Auf den tatsächlichen skalaren Räumen gilt σP=P̄, σM_f=M_f, σQ=Q̄, exakt geprüft. Daher f̄(P)=f(P) und f̄(M_f)=f(M_f). Der Mittelungswert braucht nicht ganzzahlig zu sein; alle verwendeten Ungleichungen sind linear.

### 2.1 Kleines Alphabet für den Verband

Ein graduierter Unterraum mit Gewichtsanteilen aus den beiden Koordinatenachsen, den drei nichtnulligen F₄-Steigungen, Null und Vollraum bekommt ein Wort aus sieben Ziffern:

    0 = Null
    1,2,3 = Gerade mit Verhältnis 1,z^21,z^42
    4,5 = erste bzw. zweite Koordinatenachse
    6 = Vollraum.

Schnitt und Summe sind koordinatenweise: zwei verschiedene Geraden schneiden sich in 0 und summieren sich zu 6. Eine Deckung ist 0→eine Gerade oder Gerade→6. Ein lokaler Diamant besteht aus zwei verschiedenen Deckungen desselben unteren Worts (auch zwei Geraden im selben Gewichtsraum möglich). Sein oberer Raum ist ihre Summe.

Zulässige Wortumformungen (f̄ invariant):

- sämtliche Gewichte zyklisch verschieben (Multiplikation mit einer Singer-Charakterzeile);
- die drei nichtnulligen Steigungen gemeinsam zyklisch skalieren (relative konstante Bahnphase);
- Frobenius 2 (Gewichte und Steigungsexponenten werden entsprechend verdoppelt);
- die beiden Bahnen vertauschen (Achsen tauschen, Verhältnisse invertieren).

Das entspricht genau den im Prüfcoderahmen can() implementierten 7·3·6·2 Transformationen. Das Wort wird auf seinen kleinsten ganzzahligen Basis-7-Code gebracht. Es ist keinerlei Vollständigkeitsannahme nötig, dass die so gebildeten Klassen die gesamte Monomialäquivalenz beschreiben. Jede einzelne benutzte Gleichsetzung ist gerechtfertigt; man darf weitere äquivalente Fälle unentdeckt lassen.

## 3. Exaktes universelles Rangzertifikat [N/H]

Die Entdeckung verlief in Stufen:

- Mit zwei gut gewählten Singer-Charakterskalierungen ergibt sich bereits f(P)≤3t/2+f(M_f). Der Quotient beider skalierten P-Räume modulo M_f liegt in zwei 2-Räumen, deren gemeinsamer Gewichtsanteil eine Gerade ist. Ihr Schnitt lässt sich durch einen weiteren nirgends nulligen Charaktermultiplikator in M_f einbetten. Daraus folgt 2f(P)≤3t+2f(M_f).
- Fünf ausgewählte Verbandsungleichungen verbessern auf f(P)≤7t/5+f(M_f); dies wurde mit einer kleinen Zwischensuche gefunden.
- Der vollständige graduierte Verband mit 5 Zuständen je Gewicht (ohne die beiden Koordinatenachsen; 5⁷=78125 Wörter, 709 kanonische Klassen) liefert die folgende stärkere Relation. Der erweiterte Verband mit sieben Zuständen (7⁷ Wörter, 4745 Klassen) liefert bei vorhandenen Orbits dasselbe Ergebnis mit einem wesentlich kleineren Zertifikat. Dies ist eine Suche im festen 14-dimensionalen skalaren Symbolraum, nicht im Koeffizientenraum W.

Das Zertifikat enthält 105 nichtnegative rationale Vielfache (gemeinsamer Nenner 34) von lokalen Diamant- und Deckungsungleichungen. Die Prüfung verify_lattice.py bildet **alle** darin vorkommenden Unterräume aus den Wörtern, verifiziert Schnitte, Summen, Kodimensionen und zulässige Umformungen. Sie addiert die Koeffizienten symbolisch exakt. Sämtliche f̄-Zwischenterme löschen sich; die übrig bleibende Ungleichung lautet

    **f̄(P) − f̄(M_f) ≤ (23/17)t.**        (SL)

In der Sprache der Auswertungsränge, ohne Mittelung:

    9t−r_Mf − (8t−r_P) ≥ −(23/17)t,
    **r_Mf − r_P ≤ (40/17)t.**            (SR)

Das ist ein echter Satz in jeder Breite, auch bei δ_M≠0. Er setzt nicht voraus, dass die Relationstensoren rein erzeugt werden. Der zertifizierte Koeffizient 40/17≈2,352941 ist noch nicht der erhoffte Wert 2. Insbesondere

    r_P ≥ (113/17)t−δ_M,   δ_M=9t−r_Mf.

In Nachtbericht III war der Gleichheitsrand L/t=97/15≈6,4667 bei δ=0; er fällt nun schon durch (SR). Die Rechnung mit dem Rangzertifikat verlangt bei voller Produktinjektivität r_P≥113t/17≈6,6471 (noch nicht 7t).

Kleiner Prüfer: singer_axes_exact.json enthält die 105 Terme; verify_lattice.py benötigt keine LP-Bibliothek. Auch das längere Zertifikat des Verbandes ohne Achsen ist enthalten. Die beiden Suchprogramme sind separat und für die Prüfung nicht nötig. Das Einfügen der Achsen und zusätzlicher Bahnprojektionsungleichungen hat in der Suche den optimalen Verbandswert nicht weiter abgesenkt, aber das kürzere Zertifikat ermöglicht. Kein Optimalitätsanspruch außerhalb dieses Verbands.

## 4. Einbau in die erste Steigungskette [H/N]

Die Notation m,k,g,d,e,q,D,u,μ,ρ,K,L,M,t,η,v,δ ist exakt die aus Nachtbericht III, Zertifikat conductor-deliver/cert.py dort. Der quadratische Frame-Koeffizientenraum W erfüllt N W⊂U₀; daher gilt L=dim ℓ U₀≥dim P W=r_P. Ferner δ_M≤δ=15t−dim(Q_f+M_f)W. Aus (SR)

    **17 L−113 t+17δ ≥0.**                (Singerfull)

Die übrigen 16 Zeilen sind die früheren Rahmen- und Konduktorzeilen aus Bericht III (teils übernommen, dort einzeln hergeleitet und mit Referenzzertifikat). Sie lauten im Vorzeichen ≥0:

    I1: 2m−19k−7g−6d−6e+K
    I2: m−9k−3g−3d−3e+ρ
    A: 11D+7u−3μ−2K
    R0: L−3ρ
    E1: 3u−L−t−η
    E2: 2L−M−η
    Dcap: g+d+q−D
    qcap: g+d−q
    g, e, μ
    F4v: 26D−26u+9t+5v+12η−2K
    Vcap: u−v
    F4exact: 13D−13u+15t−v+6η−K−δ
    P2union: 195D−210u+30M−36t−4v+45η−15K+7δ
    Singerfull: 17L−113t+17δ.

Die positiven ganzzahligen Multiplikatoren des Zertifikats sind in dieser Reihenfolge

    339741, 1931310, 33363, 643770, 1098015, 216030,
    3916188, 3916188, 339741, 7832376, 100089,
    46204, 129624, 72592, 7201, 1305.

Ihre Summe nach Einsetzen aller Zeilen ist exakt

    2610792 m − 23836869 k ≥0.

Da 2610792=27·96696 und 23836869=27·882847, mit k=5m−R:

    96696m ≥ 882847k,
    **882847 R ≥ 4317539m**.

Unter allen wohlgemerkt bereits früher verwendeten Rahmenannahmen, die in I/III dokumentiert sind, ist dies eine allgemeine binäre Untergrenze ohne Annahme über feste m. Der neue Wert bleibt weit unter dem Ziel 54/11 (≈4,90909). Der neue LP-Rand lässt δ>0 zu; man darf daher aus dem Ausschluss der alten δ=0-Lage nicht auf den Ausschluss aller neuen Profile schließen.

verify_slope.py prüft die ganze ganzzahlige Identität unabhängig vom LP-Löser und kontrolliert den strikten, aber sehr kleinen Gewinn gegenüber 541341/110693.

## 5. Warum ein einzelner multiplikativer Vergleich nicht bis zum Ziel reichen kann [H]

Diese zusätzliche negative Aussage geht über endliche Skalarphasentests hinaus. Sie setzt **keine** Annahme über den Grundkörper für die Diagonalen voraus (wir können algebraisch abschließen). Sie betrifft einen bestimmten Beweistyp, nicht die gewünschte Rangungleichung selbst.

Sei H_f=M_f^⊥. In der Singerordnung gilt exakt H_f=span der beiden Bahnkonstanten und der drei Normalenkoordinaten (Rang5; scalar_block.py prüft). Also bestehen seine Werte aus Paaren

    (a_+ + n_p·g, a_- + n_p·g),  p die sieben Normalen.

Auf den einzelnen Bahnen projiziert Q isomorph auf den Nullsummenraum Q₀ (Rang6); zwischen ihnen ist ein fester invertierbarer Fourier-Diagonaloperator T. Schreibe τ_w für seinen Faktor beim Singergewicht w. Aus den Q-Verhältnissen in §1: τ_3,τ_5,τ_6 sind paarweise verschieden. Die Normalenfunktionen haben die drei Singerexponenten I={1,2,4}. Für i≠j in I liegen i+j modulo7 in {3,5,6}; für i=j bleibt es in I. Diese kleinen Fakten sind unabhängig vom folgenden Argument.

### 5.1 Kein gewichteter Rangverlust 1, auch nicht im Matrix-Blow-up

Sei B ein Koeffizientenraum der Dimension b≥1. Erlaubt sind **beliebige invertierbare** punktweise b×b-Matrizen D_{p,+},D_{p,-} über einem Erweiterungskörper; bilde den Raum D(H_f⊗B). Ich zeige

    dim(D(H_f⊗B)∩(Q⊗B)) ≤ 4b−b/24.       (ND)

Würde der Schnitt Rang 4b haben, wäre der hierfür erhoffte Rangverlust (5b−4b)/b=1. (ND) verhindert das sogar gleichmäßig für beliebige Blockdimension.

Beweis. Ziehe den Schnitt mit D^{-1} in H_f⊗B zurück und nenne ihn K, dim K=4b−s. Seine Projektionen auf die vier Koeffizienten (a_+,g_1,g_2,g_3) bzw. (a_-,g_1,g_2,g_3) sind injektiv: ein Vektor mit ganzen Nullwerten auf einer Bahn kann nach D kein nichtnulliger Vektor von Q⊗B sein. Die beiden Projektionsbilder U_± haben jeweils Kodimension s in B⁴. Insbesondere s≥0.

Wähle E_+⊂B aus dem Schnitt der vier Einzelslot-Unterräume von U_+: für x∈E_+ liegen (x,0,0,0),(0,x,0,0),… in U_+. Dim E_+≥b−4s, ebenso E_- für U_-. Auf E_+⁴ ist a_- eine lineare Funktion A a_+ +Σ_j B_j g_j. Jetzt wähle

    E = E_+ ∩ E_- ∩ A^{-1}(E_-) ∩ ⋂_{j=1}^3 B_j^{-1}(E_-).

Hier alle Urbilder in E_+. Dim E≥b−24s. Die Behauptung folgt, wenn E=0 bewiesen ist.

Für jedes x∈E_+ erzwingen die Nullsummen auf der Plusbahn, dass die Funktion p↦D_{p,+}x alle vier Affin-Hamming-Zeilen annihiliert (einzeln a_+=x bzw. g_j=x). Daher ist diese Funktion linear in den drei Normalenkoordinaten; entsprechend p↦D_{p,-}y für jedes y∈E_-. Über dem Singerkörper können wir sie schreiben

    D_{p,+} x = Σ_{i∈I} a(p)^i X_i x,
    D_{p,-} y = Σ_{i∈I} a(p)^i Y_i y,

mit linearen Abbildungen X_i:E_+→B, Y_i:E_-→B. Die Behauptung folgt auch durch die elementare Dualität des binären Affincodes (Rang4) auf sieben Punkten; sein orthogonaler Raum wird von den drei linearen Normalenfunktionen erzeugt.

Sei nun x∈E. Setze a_+=0 und wähle g so, dass n_p·g=a(p)^j x für ein j∈I. Diese Koeffizienten liegen in E_+, und das resultierende a_- (eine Linearkombination der B_j x) liegt in E_-. Da auch x∈E_-, gilt die Fourier-Verknüpfung durch T:

    T( D_{p,+} a(p)^j x ) = D_{p,-}( a(p)^j x + a_- ).

Für i∈I verschieden von j liegt das Gewicht i+j außerhalb I. Der rechts addierte konstante Koeffizient a_- kann nur Gewichte in I beitragen. Vergleich der Koeffizienten des Gewichts i+j liefert

    τ_{i+j} X_i x = Y_i x.

Für jedes feste i kommen zwei verschiedene j≠i in Betracht. Ihre τ_{i+j} sind verschieden, deshalb X_i x=0. Somit D_{p,+}x=0 für sämtliche p, und wegen der Invertierbarkeit D_{p,+} ist x=0. Also E=0 und b≤24s, wie benötigt.

Für b=1 erhält man schon durch Ganzzahligkeit: jeder voll getragene skalare Multiplikator D hat dim(Q∩DH_f)≤3. Damit muss jede solche Ein-Multiplikator-Methode mindestens zwei skalare Rangslots bezahlen. Frühere F₄- und F₆₄-Phasenrechnungen sind konsistent damit (die Singer-Suche liefert sogar Beispiele mit genau drei Schnittdimensionen). Die Aussage für Matrixblöcke ist eine zusätzliche allgemeine Gegenkontrolle: auch ein immer größerer Blockmultiplikator kann den gewünschten Verlust 1 auf diesem Weg nicht asymptotisch erreichen. Sie ist **kein** unterer Rangwert für echte Brent-Verfahren.

## 6. Weitere kurze Prüfsteine und genaue Hürde

- [N] In der Singer-Fourierdarstellung haben die 441 Charakterskalierungen der P-Zeilen gegen M_f maximal Schnittdimension 6; drei erreichen 6. Ihre Quotienten haben alle eine gemeinsame Gewichts-0-Gerade und je eine zusätzliche Gerade in den Gewichten 3,5,6. Das erklärt den ersten Paarpreis aus §3.
- [N] Unter GL(3,2)-Permutation der 3 optimalen Skalen von P und ihren konjugierten Skalen entstehen 48 verschiedene Quotientenebenen über M_f. Keine zwei haben identischen Quotienten. Die 24 Ebenen einer Art teilen jeweils eine Gerade; es gibt zusätzlich 24 Zweifachüberlappungen zwischen den beiden Arten. Das kann nicht durch die einfachste Gleichquotientenpaarung weiter verschärft werden. Diese Rechnung ist ein optionaler Pilot, nicht Eingang in das Rangzertifikat.
- [N] Eine weitere kleine Ranglatticesuche mit P und P̄ gemeinsam auf den 42 Phasenlabels (21 Singer-Phasen-Gewichte) lieferte in der eingeschränkten geprüften Schließung keinen besseren Wert für den gemeinsamen Rang M. Sie war nicht vollständig. Daher keine neue allgemeine Abschätzung für den gemeinsamen Zweifarbenrest behauptet.
- [N] Die exakte Prüfdatei lehnt das Streichen eines positiven Zertifikatsterms, eine veränderte Multiplikatorzahl und das Streichen der neuen Singer-Zeile aus dem Steigungszertifikat ab. Alle sind algebraische Gegenproben, nicht nur Prüfsummenveränderungen.

**Nächster sinnvoller Hebel.** Das alte t=2-Ergebnis bleibt wesentlich schärfer als die gerade erreichte allgemeine Schranke. Der skalare graduierte Verband alleine hat in den durchgerechneten Fassungen die Grenze 23/17 für f(P)−f(M_f), nicht 1. Man muss daher zusätzliche physische Eigenschaften (Z punktweise und binär, Kopplung der drei F₄-Phasen, die tatsächlichen dualen Brent-Restkanäle aus IV–VI) oder nichtgraduierte Räume nutzen. Die negative Aussage (ND) rät von noch größeren Ein-Multiplikator-Experimenten ab. Die kommenden Runden sollten einen eigenständigen Hebel nehmen, statt nur ein großes Zertifikat noch etwas aufzublähen.

## 7. Reproduktion

POSIX run.sh verifiziert SHA256SUMS, läuft mit PYTHONSAFEPATH=1, erzeugt dieselbe Referenz ohne Zeiten. Die eigentliche Prüfung ist mit der Python-Standardbibliothek möglich. Die LP-Suchprogramme (optional) benötigen NumPy/SciPy; sie gehören nicht zur Belegkette des gelieferten exakten Zertifikats. Kein Lean-Lauf. Die gesamte Datei enthält den vollständigen Beweis des neuen Rangsatzes und seiner numerischen Folgerung; keine Repo-Änderung.
