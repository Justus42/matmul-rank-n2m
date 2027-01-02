Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: kubische doppelseitige Normalenkopplung

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean ausstehend.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Kubische Doppelprojektion der echten Brent-Gleichung auf gemeinsamen B-Transporter und duale C-Polarisierung | H/N | alle Breiten; λ-Kanäle mit tatsächlicher Y-Ergänzung |
| Exaktes Y-Matrixgesetz mit gemeinsamem Eichparameter je Farbe | H/N | alle gültigen Kanäle gleichzeitig, nicht nur skalare Modelle |
| Rang23-Zertifikat je Farbe: unsichtbarer Raum exakt die drei normal-linearen Kanäle | H/N | fester 42-Rahmen-Koeffizientenraum |
| Sichtbarkeitspreis (b-6\sigma_3-c-2e/7-(\xi+d_R)/4) | H/N | alle binären Verfahren, auch nichtstraff; volle Ω-Klassenabdeckung |
| Allgemeine 16er-Ungleichung | V | bleibt offen |

Anders als die nun abgeschlossene Einlinienquotientensuche betrifft dies direkt den allgemeinen Beweis. Neu ist, dass die rechte und die Ausgabeseite **gemeinsam** auf die tatsächlichen Faktoren angewendet werden. Das Ergebnis ist ein Matrixgesetz zwischen mehreren Y-Gruppen, keine bloße skalare Normalenbilanz.

## 1. Eingänge [Ü]

Verwendet werden die gemeinsamen Transporter des Hilbertmodul-Berichts und die duale Polarisierung aus Runde X. Notation: V=F₂³, X=F₂^m; Z=ker F, F:X→V⊗H* gemeinsame Transporterauswertung, N=dim H. F ist surjektiv (Hilbert-Eingang). Ω-Rahmen (p,q,p+q) haben Normale n=p×q, rechten Werte x,y,x+y, B-Faktor in üblicher Reihenfolge (y,x). Es gilt

    F(x_t)=p_t⊗h_t, F(y_t)=q_t⊗h_t  (t∈Ω).

Bei Y hat A=Pψ^T mit ψ∈F₂²∖{0}; rechte Werte in der Transporterauswertung liegen in P⊗H*. Nach Umtausch der inneren Zeilen (B̃=(x,y)) schreibe die projizierten B̃-Faktoren am Y-Label als P⊗β_t, β_t∈F₂²⊗H*.

Λ bezeichnet die vollen Punkt-Farb-Gruppenrelationen, b=dimΛ. J⊂Λ sei der Unterraum derjenigen λ, für die alle 21 Einzelmasken tatsächlich durch ihre passende Y-Klasse ergänzbar sind. Wegen der summierten Maskenobstruktionen (Runde X) gilt b_v=dim J≥b−6σ₃. Die C-seitige Polarisierung aus X ist für jedes λ∈J eine lineare Abbildung Φ_λ mit Werten in F₂^{3×2}, so dass

    Φ_λ(C_t)=λ_t A_t                 (t∈Ω),
    Φ_λ(C_t)=D_{t,λ} ψ_t^T          (t∈Y).

D_{t,λ}∈V kann von P_t abweichen; es wird nicht vorausgesetzt, dass beide parallel sind. Definiere die beiden Normalenmomentabbildungen K₀,K₁:V→X auf λ durch

    K₀=Σ_{Ω}λ_t x_t n_t^T, K₁=Σ_{Ω}λ_t y_t n_t^T.

Φ_λ(C) hat als Spalten die Kreuzvektoren der 3×3-Matrizen C K₀ und C K₁, also die drei Offdiagonalpaar-Summen. Für den Zieleintrag C=e_i⊗e_l^* ist ihre Spalte v der Vektor e_i×(K_v^T e_l^*). Alle diese Identitäten wurden im vorige Bericht hergeleitet.

## 2. Doppelseitige Projektion: kubisches Y-Gesetz [H]

Projiziere die Brent-Gleichung gleichzeitig auf der B̃-Seite durch F und auf der C-Seite durch Φ_λ, und fasse die Kanäle h∈H* und λ∈J gemeinsam. Für jeden geordneten Rahmen e definiere das Matrixgewicht

    z_e=Σ_{t∈Ω,e_t=e} h_t⊗ ev_t|_J ∈ H*⊗J*,

wobei ev_t(λ)=λ_t.

Auf der Produktseite hat der Ω-Term die feste skalare Form A_e⊗A_e⊗A_e mit Gewicht z_e. Für Y ist es statt dessen die skalare Prototypfamilie

    (Pψ^T)⊗(Pβ^T)⊗(Dψ^T)

mit den zwei freien inneren β-Koordinaten und drei freien äußeren D-Koordinaten. Die Faktoren β und D tragen nun die Kanäle H* bzw. J*. Der Beitrag des Y-Produkts zu diesem Matrixparameter ist ein einziges äußeres Produkt, also vom Rang höchstens1.

Die projizierte Zielseite ist ebenfalls eine feste skalare Linearkombination der Ω-Gewichte. Für Rahmen e=(p,q,p+q) mit Normalen n setze P₀=p,P₁=q, M_v=P_v⊗n. Nach dem erwähnten Umtausch der inneren B-Zeilen enthält der Zieleintrag in drei A-artigen 6-Koordinatenblöcken (i,j), (ℓ,k), (u,v) die Zahl

    T_e(i,j;ℓ,k;u,v)=J_jk (e_i×M_v^T e_ℓ)_u,

J die 2×2-Austauschmatrix. Dies folgt unmittelbar durch Summieren über die alte Rechtskoordinate: auf die Zielseite wird F(K_v)=Σ_t λ_t P_{t,v}⊗n_t⊗h_t angewandt. Die vollständige Brent-Identität ergibt damit

    Σ_{e} (A_e^⊗3 + T_e) ⊗ z_e = Y-Gesamtbeitrag.       (CUB)

Hier ist das Plus zugleich das Minus. Das ist eine gemeinsame Identität über die drei Tensorfaktoren, keine aus unabhängig optimierten B- und C-Projektionen zusammengesetzte Relaxation.

### 2.1 Fester Y-Koeffizientenraum

Die 126 skalaren Y-Prototypen (sieben P, drei ψ, zwei β-Basisvektoren, drei D-Basisvektoren) haben Rang108. Grund ist die direkte Zerlegung nach den drei unabhängigen inneren Quadraten ψ⊗ψ und nach den beiden β-, drei D-Koordinaten; die sieben äußeren binären Quadrate P⊗P besitzen exakt eine Relation, ihre Gesamtsumme null. Man kann somit P=7 (Bitmaske) überall weglassen. Die verbleibenden 108 Spalten bilden eine Basis.

Jede der 42 kubischen Differenzen A_e^⊗3+T_e liegt im Y-Prototypspann (N). Schreibe ihre Basiskoeffizienten als c_{P,ψ,β,D;e}; diese sind vollständig durch Polynome und binäre Rangrechnung bestimmt. Aus z_e entstehe je (P,ψ) die Matrix M_{P,ψ} der Größe (2N)×(3b_v), in den β/D-Blöcken mit

    (M_{P,ψ})_{β,D}=Σ_e c_{P,ψ,β,D;e} z_e,

und M_{7,ψ}=0. Die tatsächliche Y-Matrix am Label lautet

    E_{P,ψ}=Σ_{Y_t mit A_t=Pψ^T} β_t⊗D_t(·).

Sie hat Rang≤Anzahl Y-Terme dieses Labels. Aus CUB und der eindeutigen Fano-Quadratrelation folgt die **exakte** gemeinsame Eichung

    E_{P,ψ}=M_{P,ψ}+Z_ψ     für alle P,             (CY)

mit je einer unbekannten, aber für alle sieben Punkte derselben Farbe identischen Matrix Z_ψ.

Dies ist eine notwendige Bedingung für echte Brent-Daten und erlaubt beliebige Mehrkanaldimension: die gesamte Rechnung ist tensorisiert, nicht nur eine Aussage über einzelne h und λ. Sie ist noch keine hinreichende Vervollständigung.

### 2.2 Rangpreise am Y-Teil

Sei y_{P,ψ} die Zahl der Terme am Label. Dann

    y_{P,ψ} ≥ rank(M_{P,ψ}+Z_ψ),
    Σ_P y_{P,ψ} ≥ ceil((Σ_{P<Q}rank(M_{P,ψ}+M_{Q,ψ}))/6).

Die zweite Zeile ist die Rangdreiecksungleichung für die 21 Paare, bei der jede der sieben Labelmatrizen sechsmal vorkommt. Schärfer: seien B_{P,ψ} der tatsächliche β-Spann und C_{P,ψ} der tatsächliche D(·)-Spann. CY verlangt linke/rechte Unterraumzugehörigkeit der Matrix zu diesen beiden Spannen. Außerdem folgt aus der Sylvester-Rangungleichung

    y_{P,ψ} ≥ dim B_{P,ψ}+dim C_{P,ψ}−rank(M_{P,ψ}+Z_ψ).

Diese zweite Rankopplung benutzt beide echten Faktorfamilien. Sie bietet einen neuen möglichen Minimalitätspreis, wenn die Y-Teilräume bereits durch andere Eingänge beschränkt werden.

## 3. Unsichtbarer Bereich: genau drei normale Kanäle [N/H]

Die skalaren Rahmengewichte erfüllen die 21 Boxgleichungen (Rang16), also liegen sie in einem 26-dimensionalen Code K. Hier gilt die Gleichung tensorisiert: Σ_{t∈Box}λ_t h_t=0 folgt aus den punkt-farbweisen Gruppenrelationen und der Transporterauswertung.

Für **jede einzelne** der drei Farben besitzt die lineare Abbildung K→(M_{P,ψ})_P Rang23. Ihr Kern ist exakt

    z_e=n_e·u        (u∈F₂³),

also drei normal-lineare Funktionen, konstant auf allen sechs Orientierungen einer Normalen. Der Verifier erzeugt aus den 42 Rahmen die vollständige 108×42-Matrix, bildet den Boxkernel und vergleicht den jeweiligen Kern mit den drei Normalenzeilen, nicht bloß die Rankzahl. Damit bestimmt schon **eine** Farbe sämtliche Rahmengewichte bis auf diesen exakt dreidimensionalen Kanal.

### 3.1 Preis im Mehrkanalmodell [H]

Jetzt betrachte die lineare Abbildung λ∈J↦ (M_{P,ψ}(λ))_P mit Werten in Matrizen über H*, d.h. die obige farbfeste Matrix als Funktion in J*. Ihre sichtbare Dimension ist im Folgenden h_vis.

Sei H_{P,c} der Spann der Ω-Transportkoeffizienten h_t an der Box, O_P=∩_c H_{P,c}. Ein unsichtbarer Rahmenvektor hat wegen des exakten Kanalkerns die Form z_e(λ)=U_λ(n_e) mit einer linearen Abbildung U_λ:V→H*. Da jede der sechs Orientierungen derselben Normalen denselben Wert liefert, gilt für jedes P auf ihrer Geraden:

    U_λ(n)∈O_P für alle n⊥P.

Die Dimension des Raums aller so zulässigen U ist höchstens (3/7) Σ_n dim(∩_{P⊥n}O_P) ≤ (3/7)Σ_P dim O_P: die drei Auswertungen an jeder geordneten Basis von V sind injektiv auf diesem Raum, und im Mittel über alle Basen tritt jede Normale gleich oft auf.

Sei ξ der wirkliche Farbüberlapp, d_R=dim(V₀∩(V⊗ker F)). Der projizierte Überlapp ξ^F ist höchstens ξ+d_R, da die Gesamtdimension durch F um d_R fällt, die einzelnen Farbdimensionen aber nicht steigen. Andererseits liegt W=Σ_P P²⊗O_P in allen drei projizierten Farbspannen, und wegen der einzigartigen Fano-Quadratrelation hat W Dimension mindestens (6/7)Σ dim O_P. Daher ξ^F≥2 dim W≥(12/7)Σ dim O_P. Die Dimension zulässiger verborgener U ist also **höchstens (ξ+d_R)/4**.

Es verbleibt der Kernel W₀ jener Abbildung, die λ auf die gesamten Rahmengewichte z_e(λ) schickt. Für λ∈W₀ hat jede Normalenmaske nach F verschwindende Gewichtssumme. Sie gehört damit zum Kern der normalen Klassenabbildung (Rang3N, Ü aus dem Hilbertmodul). Dieser hat Dimension e=o−3N. Die sieben Maskenräume haben disjunkten Träger, ihre Dimensionssumme ist ≤e. Unter Vernachlässigung des Klassendefekts c=dim(Λ∩Klassenkern) sind je zwei Normalenrestriktionen gemeinsam injektiv: lässt eine Gruppenrelation zwei Normalen aus, so liegt ihre Klassensumme null (Sechs-Normalen-Lemma aus Runde III; die Klassenunabhängigkeit war dort erst am Schluss nötig). Daher ist die Kernmenge je Paar höchstens c-dimensional. Summiert über die sieben Normalen:

    (7/2)(dim W₀−c) ≤ e.

Zusammen mit dim J≥b−6σ₃ ergibt sich der neue **Sichtbarkeitspreis**

    h_vis ≥ b−6σ₃−c−2e/7−(ξ+d_R)/4.                (VIS)

Er gilt je einzelner Y-Farbe, für beliebige Breite und sämtliche Defekte. Das ist ein quantitativer Übergang der echten Ω-Relationsdimension in die Y-Matrixkopplung, auch ohne Punktdirektheit. Er liefert noch nicht allein die für 16k nötige Rangsumme.

## 4. Prüfsteine [N]

| m/r | N | b_v | sichtbare Dimension | Summe wirklicher Y-Matrixränge | Zahl Y-Produkte |
|---|---:|---:|---:|---:|---:|
|16/79|5|2|2|58|62|
|17/84|5|2|2|59|66|
|18/89|5|2|2|58|70|
|22/109|7|2|2|62|85|
|16/81|2|2|2|38|64|

Zwei nichtminimale 4/48-Brent-Kontrollen besitzen keine voll ergänzbaren Maskenkanäle, daher ist die Nullprojektion korrekt.

Gegenprobe: Die sieben nichtnulligen unsichtbaren normal-linearen Arrays haben jeweils Trägergröße24. Deshalb ist die Behauptung, die kubische Restabbildung selbst injiziere den ganzen Boxcode, falsch. Zweite Gegenprobe: Für ein skalares normal-ausgerichtetes H-Kanalmodell mit an jedem Punkt genau einer Farbe (oder keiner) gibt es unter den 4^7 Zuordnungen 168 mit nichtnulligem Boxkernel, jeweils Dimension1. Alle diese Relationen überstehen den kubischen Test mit den korrekten Y-Zeilenräumen. Die kubische Kopplung darf daher nicht als automatischer Ausschluss des ganzen ausgerichteten Falls missverstanden werden.

Der Prüfer kontrolliert alle Brent-Tensoren erneut, die vollständige skalare Rangrechnung, CY auf allen tatsächlichen Faktoren der Kontrollen sowie VIS und die engeren Zwischenabschätzungen. Standardbibliothek Python3, POSIX-run.sh mit SHA256SUMS und Referenz, ohne Zeitangabe.

## 5. Nächster allgemeiner Hebel [V]

Um 16k zu erreichen, müsste der sichtbare Kanalpreis einen ausreichend hohen **zusätzlichen** Y-Rangpreis gegenüber den schon bekannten Pfad-/Klassenbilanzen erzwingen. CY fixiert hierfür je Farbe sämtliche sieben Matrizen gemeinsam; ihre tatsächlichen β/D-Spannen dürfen nicht durch freie Matrixräume ersetzt werden. Insbesondere die Kombination der Zeilenraumzugehörigkeit mit dem Sylvester-Preis in §2.2 ist noch nicht ausgeschöpft. Bare kubische Projektion modulo frei erlaubter Y-Prototypen liefert dagegen keine verbesserte Schranke; gerade deshalb ist der gemeinsame Eichparameter entscheidend.
