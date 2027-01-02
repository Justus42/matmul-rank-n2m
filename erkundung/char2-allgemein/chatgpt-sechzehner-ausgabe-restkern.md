Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehner-Angriff VII: echter Ausgaberahmen, Punkt-Rangsatz und gemeinsamer Restkern

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Außerhalb der Stufen. Lesestand [`672051471e353b556f3060c4203c3a9ac469733b`](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), Zweig main, nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese, Lean ausstehend.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz YC: Der echte zweite Ausgaberahmen F_v ist exakt der Kern der Y-Ergänzungsobstruktion auf dem vollen gewichteten Pfadrelationsraum W_v.** dim W_v−dim F_v≤σ₃; insbesondere F_v=W_v bei σ₃=0, auch ohne Straffheit, auch bei θ>0. | H/N | Unabhängige A⊗B-Produkte, beliebige Breite und jeder zulässige v. |
| **Echtes Gegenbeispiel zur pauschalen Nullbehauptung F_v∩F_{v²}⊆Λ:** Rang-174-Verfahren Breite18 mit unabhängigen Produkten, dim F_v=dim F_{v²}=2, Paar-Schnitt 1, b=0. Auch auf Breite14 mit 149 Produkten realisiert. | N/H | Volle Brent-Identität und alle sechs tatsächlichen Ausgabeslots geprüft. Nichtminimal; kein Gegenbeispiel zum Sechzehnersatz. |
| **Punkt-Rangsätze PR1/PR2:** Für sieben beliebige Punkt-Rechtsräume W_P gilt Σdim W_P≤2d+a. Für ihren homogenen Hamming-Raum der Dimension h mit Koeffizientenspann j gilt h+j≤d+a. d=Rang ΣP⊗W_P, a=dim∩ W_P. | H/N | Beliebige binäre Unterraumfamilien; keine Matrixmultiplikationsvoraussetzung. |
| **Satz NR:** Beide Frobenius-Pair-Schnitte liegen bereits im gemeinsamen Normalennullraum, auch ohne Y-Ergänzung. o+Q_B+b≥3N+6k und o≥3N+b+3t. | H | N maximaler gemeinsamer Transporterraum; t wie in VI. |
| **Satz RG:** q_B+2b+g₀≥6k, 3t≤g₀; g₀ zählt nur gewichtungsfreie Gruppenbildrichtungen im gemeinsamen rechten Rest Z. g₀≤(5/3)(d_R+ξ)+a_col, in minimaler Gegenbreite stärker ≤(5/3)(d_R+ξ)−(5−α)a_col. | H/N | Beliebige Fehlerlage; letzte Ungleichung benutzt echte Pfadtupel-Minimalität über F₂. |
| **Restsyzygien und Rechteckkorrektur:** 3a≤e_D≤d_R, 3a≤d_loc, U≤d_loc+3d_nl−2a; β≤z, β≥z−U−(d_R−3a). | H mit Eingängen Ü aus Hilbert-Modul | Schließt mehrere künstlich leichte Restprofile aus; keine neue unbedingte Rate. |
| **Dualer Zielpunktlift ZP:** Jeder lokale Ω-Relationsmaskenraum ist bei σ₃=0 exakt durch echte rang-eins-Zielmatrizen am betreffenden Punkt realisiert. Für σ₃>0 ist der Verlust explizit ≤σ₃ auf dem gesamten maskengesättigten Farbraum. | H/N | Neuer direkter C/B-Anschluss; noch kein universeller Ausschluss. |
| Der allgemeine Sechzehnersatz bleibt offen. Das Probe-LP mit 152 Ungleichungen enthält weiterhin einen exakten rationalen Zulässigkeitszeugen am alten Optimum 4317539/882847. | N/Ü | Kein neuer unbedingter Zahlenwert. |

**Urteil.** Der zuvor gebliebene Unterschied zwischen den zwei gewichteten Rahmenbegriffen ist jetzt exakt verstanden. Im schwierigen Normalprofil σ₃=0 *gibt es überhaupt keine zusätzliche Y-Obstruktion*; man muss die Geometrie der gewichteten Pfadkerne selbst beherrschen. Die Hoffnung, zwei wirkliche Ausgaberahmen seien schon aus Brent zwingend nur über Λ gekoppelt, ist dagegen in der allgemeinen Fehlerlage falsch: ein vollständiges unabhängiges Verfahren lässt sich explizit konstruieren. Das ist eine wichtige Gegenprobe gegen einen falschen kurzen Schluss. Die neuen Restkern- und Punkt-Rangpreise sind unabhängig von der Anzahl der Kanäle. Der nächste Hebel ist eine echte globale Kopplung mit dem Defekt der Ausgabefaktoren bzw. mit dem neuen dualen Zielpunktlift, nicht dieselbe F₈-Schnittrechnung noch einmal.

## 1. Eingänge und Notation [Ü]

Fables [Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), [Sechzehnersatz §2](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md). Eigene Runden III (MRD), IV (Defektpreis), V (Farbausrichtung), VI (Frobenius-Gewichte). Nacht IV (zweiter Ausgaberahmen), VIII (Hilbert-Modul), X (Gale-Frobenius), XII (Y-Punktnormalform). Die früheren LP-Eingänge werden im Rechenvergleich übernommen, nicht neu formal geprüft.

V=F₂³, X=F₂^m, E=V⊗X, r=5m−k, Ω Rang-zwei-Stellen, o=|Ω|. Jeder Ω-Term hat die drei Punkte P_{t,c}, Werte R_t(P_{t,c})=x_{t,c}, Normale n_t. Y_c bezeichnet die Stellen mit linkem Farbwert null in c. Π ist der Pfadtupeloperator, V_path sein Bild, D_c die Farbprojektionen, V₀=ΣD_c. Bei unabhängigen Produkten ist T=kerΠ der Zielkoeffizientenraum, isomorph zu E. Zielwert einer Relation = Σ ℓ_c⊗ρ_d für jedes c≠d. Schreibe V^{(c)}=ker Farbprojektion von V_path, V_{Y_c}=span der Y_c-Pfadtupel; σ₃,c=dim V^{(c)}−|Y_c|≥0 und σ₃=Σ σ₃,c. Die Pfadtupel in Y_c sind unabhängig. ξ=Σdim D_c−dim V₀, θ=Σdim D_c−dim V_path.

Λ ist der volle punkt-farbweise Ω-Relationsraum, b=dimΛ. Q=ker(B-Faktorliste auf Ω), q_B=dim Q (nicht der frühere F₄-Projektionsrang q). G_{P,c} sind die rechten Ω-Punkt-Farb-Spanne, G_P=Σ_c G_{P,c}. Mit g(w)_{P,c}=Σ_{t∈(P,c)}w_t x_{t,c} ist ker g|_Q=Λ. ΔΩ=Σdim G_{P,c}−dim DΩ. Für β verwenden wir wie in VI den Rang der Rechtssummation auf dem ganzen Punkt-Farb-Tensordefekt. a=dim∩ G_P, a_col=Σ dim∩_P G_{P,c}.

## 2. YC: vollständige Beschreibung der Y-Verträglichkeit [H]

Arbeite über einer Erweiterung mit zulässigem v, d.h. alle v·P für die sieben binären Punkte sind nichtnull. Auf den Stellen seien a_t=v·p_t, b_t=v·q_t in der inneren Basis. D_v(t)=a_t b_t(a_t+b_t); es ist auf Ω nichtnull und auf Y null. Der echte zweite Ausgaberahmen ist

    F_v = D_v {f: a²f,abf,b²f∈T, alle drei Zielwerte N erfüllen vᵀN=0}|Ω.

Der volle gewichtete Pfadraum W_v (VI) fordert nur Σ_t (w_t/c_v(P_{t,c}))P_{t,c}⊗x_{t,c}=0 für jede Farbe. Es gilt F_v⊂W_v⊂Q. Für v über F₈ mit unabhängigen Konjugaten sind alle bisherigen zweiten-Rahmen-Sätze anwendbar (allgemein dim F_v≥2k nach Fable/IV).

Definiere für w∈W_v die Ω-gestützte Liste x_c(w)_t=w_t/c_v(P_{t,c}). Dann ist Π x_c∈V^{(c)}. Setze

    Φ_v(w)=( [Π x_c(w)] in V^{(c)}/V_{Y_c} )_{c=0,1,2}.

**Behauptung F_v=ker Φ_v.** Notwendigkeit: die drei Quadriken q_c, Produkte der anderen beiden inneren Farbwerte, sind eine Basis der inneren Quadriken. Auf Ω ist q_c f=w/c_c, und auf Y ist q_c f nur auf Y_c unterstützt. Also muss die Ω-Pfadauswertung durch Y_c korrigierbar sein.

Umgekehrt: bei Φ_v(w)=0 wähle für jede Farbe die eindeutige Y_c-Liste y_c mit Π(x_c+y_c)=0 (Eindeutigkeit: Y_c-Pfadtupel unabhängig). Sei N_c der Zielwert. In der gemischten Brent-Formel verwende links die Farbe c: die Y_c-Beiträge sind dabei null. Daher

    vᵀ N_c = Σ_{t∈Ω} (w_t/c_v(P_{t,c})) (v·P_{t,c}) x_{t,c'}
           = Σ_{t∈Ω} w_t x_{t,c'} =0, c'≠c,

weil w∈Q. Dies ist der bisher fehlende Ausgabeschnitt und kein weiterer angenommener Eingang. Auf Ω setze f=w/D_v. Auf jeder Y_c-Stelle ist genau q_c nichtnullig; setze f=y_c/q_c dort. Dann q_c f=x_c+y_c für alle drei Farben und damit f im echten zweiten Ausgaberahmen. Es folgt die exakte Aussage und

    **dim W_v−dim F_v=rank Φ_v≤σ₃.**                    (YC)

Bei σ₃=0 also Gleichheit der beiden Räume, unabhängig von θ,ξ und allen Punktdefekten. Dies gilt für jedes zulässige v; keine besondere F₈-Rechnung wird für den Beleg verlangt. Für 79er gelten beide Dimensionen2, für 109er (σ₃=1) sind es 3 bzw.2. Die exakten Quotientenabbildungen werden für alle 24 zulässigen normierten F₈-Zeilen in `actual_frames.py` ausgewertet. Für Paar-Schnitte gilt insbesondere dim(F_v∩F_w)≥dim(W_v∩W_w)−2σ₃.

## 3. UC: echtes Gegenbeispiel zu einem pauschalen Ausgabeschnitt-Ausschluss [H/N]

**Gesuchte Überprüfung:** Kann ein w∈F_v∩F_{v²} außerhalb Λ liegen, wenn sämtliche Produkte unabhängig sind? Nicht nur die gewichteten Pfade, sondern die echten sechs Zielslots müssen halten. Antwort ja.

Konstruktionsprinzip: Gib für die 42 Ω-Linksrahmen je einen nichtnulligen F₈-Wert w_t vor. Setze f_t=w_t/D_v(t), g_t=w_t/D_v(t)^2. Für Y-Linkslabels erlaube f_t,g_t separat. Die sechs Listen a²f,abf,b²f sowie a⁴g,a²b²g,b⁴g müssen im Zielraum liegen und ihr Zielwert von v bzw. v² annihiliert werden; bei den vier Quadratslots wird auch der nächste äußere Frobenius-Schnitt verlangt. Setze zwei formale binäre rechte Koordinaten pro Stelle. Die genannten Bedingungen sind **lineare Gleichungen über F₂** auf diesen Koordinaten (jede F₈-Gleichung liefert drei binäre). Nimm den universellen Rechtsraum als Quotienten nach genau diesen Gleichungen. Keine Ausgabefaktoren werden vorgetäuscht.

Nächster Schritt: Die 84 erhaltenen A⊗B-Produkte müssen unabhängig sein. Ergänze sie durch die naiven Rang-eins-Produkte, welche sämtliche Zielscheiben erzeugen, und wähle eine Basis, welche die bereits unabhängigen 84 Produkte beibehält. Damit ist das ganze Brent-Verfahren vollständig definierbar. Weil alle sechs vorgegebenen Koeffizientenvektoren bereits Zielscheiben ergeben, sind sie **deren eindeutige Brent-Koeffizienten** in der ergänzten Basis (0 auf den neuen Stellen). Die Prüfung in `actual_universal.py` berechnet diese Ausgaben tatsächlich und vergleicht jeden Eintrag, neben allen Brent-Koeffizienten.

Rechnung (N): Mit Saat236, zunächst acht Versuche mit einer Y-Stelle pro Linkslabel (Breite0 oder2, kein Kandidat), dann mit zwei solchen Kopien: im ersten Versuch 84 unabhängige Produkte, universelle Breite18, alle sechs Zielslots nichtnull, Rang6. Die Ergänzung liefert 174 Produkte. Die tatsächlichen drei Ausgaberahmen F_v,F_{v²},F_{v⁴} haben Dimensionen2,2,2. Der erste Paar-Schnitt hat Dimension1, Λ hat Dimension0. Alle vier Quadratslot-Rechtsräume der ersten zwei Frames (je zwei Slots) passen wie verlangt; pro Frame Rang4. Eine zusätzliche gerichtete Rechtsquotientierung, die alle 84 Produkte unabhängig erhält, liefert sogar Breite14 mit 149 Produkten; die Paar-Schnittdimension bleibt1, b=0, alle drei Frames Dimension2. Dateien `actual_pair_witness.json`, `shrink_witness.json` werden vom Prüfer erzeugt.

**Grenze:** Der erste Zeuge hat θ=21, ξ=87, σ₃=87; der kleinere σ₃=98. Beide sind extrem nichtminimal, kein Gegenbeispiel zu 79m/16. Sie widerlegen aber einen universellen Ausschluss echter paarweiser Ausgabeschnitte aus bloßer Produktunabhängigkeit und Brent. Zum Vergleich der skalaren Universalform über F₈: 168 Rechtsvariablen, Zielbedingungen Rang50, universelle Breite118; die 42 Klassen sind dort sogar unabhängig, doch es fehlen 120 Klassenrichtungen zur vollen Zielraumabdeckung. Der tatsächlich volle kleine binäre Zeuge verliert die Klassenunabhängigkeit. Der abstrakte große lokale Zeuge ist kein Algorithmus.

## 4. Zwei Punkt-Rangsätze [H/N]

Für beliebige sieben Teilräume W_P⊂X setze D=Σ P⊗W_P, d=dim D, a=dim∩_P W_P. Hamming-Relationen sind genau die affinen Funktionen f(P)=a_f+M_f P∈W_P mit Σ P⊗f(P)=0. Ihre Dimension ist δ=Σ dim W_P−d.

### 4.1 PR1: Ein einziger F₈-Punktsymbolbeleg

Wähle die sieben skalaren Masken h(P)=[1,3,4,4,0,0,7] in der GF(8)-Bitkonvention α³=α+1 (P=1,…,7). Die Abbildung

    f ↦ Σ_P h(P) P⊗f(P)

landet in D⊗F₈. Im universellen 4-dimensionalen skalaren Affinraum lautet ihre 3×4-Matrix spaltenweise (gepackt in drei F₈-Koordinaten) [194,474,451,255]. Rang3, Kernlinie (4,0,1,0); die sieben Werte ihrer Affinfunktion sind [4,5,5,4,4,5,5], sämtlich nichtnull. Nach Tensorierung mit X bedeutet Kernzugehörigkeit also f(P)=ℓ(P)x für **ein** x∈X⊗F₈. Weil ℓ nirgends verschwindet, ist x∈∩ W_P⊗F₈. Der Kern hat genau Dimension a. Die Bilddimension δ−a ist ≤d. Damit

    **Σ_P dim W_P≤2d+a, δ≤d+a.**                     (PR1)

Der Rangbeleg ist nur 3×4, unabhängig von Breite. Volle gemeinsame Rechteckfamilie W_P=X zeigt Gleichheit, ebenso z.B. sechs volle Punkte und ein leerer. Anders als die frühere 7/3-Abschätzung erfasst der Satz den tatsächlich fehlenden Schnittraum.

### 4.2 PR2: Homogene Relationen haben einen eigenen Breitenpreis

Sei H ein beliebiger Unterraum der homogenen Hamming-Funktionen L:P↦L(P)∈W_P. Setze h=dim H, J=span aller ihrer Werte, j=dim J, H⊂V⊗J in der Basis der drei Koordinatenspalten. Behauptung

    **h+j≤d+a.**                                   (PR2)

Beweis: Für i=1,2,3 sei J_i=pr_i H, K_i={x:e_i⊗x∈H}. Setze D_H=span aller P⊗L(P) für L∈H. Dann D_H⊂D∩(V⊗J). Sie enthält Z₀=⊕_i e_i⊗J_i sowie alle symmetrischen Nebendiagonalbilder e_i⊗x_j+e_j⊗x_i für (x_1,x_2,x_3)∈H (summe der drei Punktbeiträge e_i,e_j,e_i+e_j). Im Quotienten D_H/Z₀ projiziert die i-te Koordinate deshalb surjektiv auf J/J_i. Ihr Kern enthält die zwei disjunkten Räume in Koordinaten j,k (hier j,k als Indizes verschieden von i) aus K_i/(K_i∩J_j) und K_i/(K_i∩J_k). Also, in diesem Absatz j_R=dim J:

    dim(D_H/Z₀) ≥ j_R−dim J_i +2dim K_i −dim(K_i∩J_j)−dim(K_i∩J_k).

Schreibe s_{jk}=dim J_j+dim J_k−dim pr_{jk}H, dann h=dim K_i+dim J_j+dim J_k−s_{jk}. Mit B_i=K_i∩J_j∩J_k ergibt Addition dim D_H−h≥j_R−dim B_i+s_{jk}. Die Summation auf den zwei Koordinaten j,k zeigt: der Rangverlust von J_j+J_k zu H(e_j+e_k) ist höchstens s_{jk}. Deshalb dim B_i−dim(B_i∩W_{e_j+e_k})≤s_{jk}. Jedes x in letzterem Schnitt liegt an allen sieben Punkten in W_P: K_i sichert die vier Punkte P_i=1, J_j,J_k die zwei Basisreste, W_{e_j+e_k} den letzten Punkt. Der Schnitt hat daher Dimension≤a. Somit dim D_H−h≥j_R−a, wie behauptet.

Da j_R≥h/3, folgt zusätzlich h≤3(d+a)/4. Zusammen mit der alten Dichte d_H≥2j_R (Sym²-Template, Ü) ist dies ein stärkeres Instrument für homogene Defekträume, nicht bloß eine skalare Trägerzählung. `point_inequalities.py` prüft PR1/2 auf allen 128 binären Breite-1- und 78.125 Breite-2-Punktarrangements sowie 2.500 festen größeren Stichproben bis Breite13. Die Vollständigkeit des Belegs für jede Breite stammt aus der Rechnung oben, nicht aus der Extrapolation dieser Tests.

## 5. NR: der gemeinsame Normalenkern für alle gewichteten Räume [H]

Sei H der maximale gemeinsame Transporterraum auf allen Pfaden (Nacht VIII). N=dim H. Die rechte Auswertung F:X→V⊗H* ist surjektiv, x_{t,c}↦P_{t,c}⊗h_t mit h_t∈H*, und die n_t⊗h_t spannen V⊗H*. Diese Eingänge folgen aus dem Hilbert-Satz VIII (Ü). Setze Z=ker F, z=m−3N, κ=2m−dim V₀, D_R=V₀∩(V⊗Z), d_R=2z−κ.

Für w∈Q und jede Box definiere

    ℓ(w)_{P,c}=Σ_{t∈(P,c)}w_t h_t∈H*,
    A_N(w)=Σ_t w_t n_t⊗h_t∈V⊗H*.

Λ annihiliert beide Abbildungen: ℓ=0 unmittelbar aus den Gruppengleichungen, A_N=0 aus der quadratischen Fano-Identität n_t,i=Σ_c P_{t,c,j}P_{t,c,k}. (j,k die beiden übrigen Indizes.) Für w∈W_v, schreibe g_{P,c}=c_v(P)(a+LP) wie in VI. Für jeden gemeinsamen Transporter G gilt G(a+LP)∥P auf allen sieben Punkten. Eine affine Abbildung mit dieser Eigenschaft ist eine Skalarmultiplikation ohne konstanten Anteil: an den drei Basisvektoren und ihren drei Paar-Summen folgen zunächst Ga=0, dann gleiche Eigenwerte. Daher ℓ(w)_{P,c}=c_v(P)λ_c(w) mit λ_c∈H*. Die quadratische Fano-Identität liefert

    A_N(w)=v⊗(Σ_c λ_c(w)).                            (NR0)

Wichtig: Dies gilt schon auf **W_v**, nicht erst auf F_v. Insbesondere liegen die drei Paar-Schnittbilder von VI in kerℓ und ker A_N, weil die v_i-Linien unabhängig sind. Setze r₀=dim ker(A_N|Q), g₀=dim ker(ℓ|Q)−b. Aus dem vollen Normalenspann folgt r₀≤o−3N, und r₀≥b+g₀≥b+3t.

Weiter: Sei (s_N=q_B-r₀). Bilder von W_i in A_N liegen auf den drei unabhängigen v_i-Linien. Summe ihrer Ränge ≤s_N. Also Σ_i dim(W_i∩ker A_N)≥6k−s_N. Der Gruppenbildraum des Normalkerns hat Dimension r₀−b; auf ihm liegen die drei gewichteten Teilräume in E_i⊗X³, wobei E_i die direkten Paar-Zweiflächen aus VI sind. Für jedes Unterraumensemble in solch einer Dreierkoordinaten-Anordnung ist die Summe der drei Schnittdimensionen ≤2 mal der Gesamtdimension: wähle Pivotkoordinaten der Unterraumbasis nach den drei Koordinatenblöcken; jede Koordinate ist in genau zwei der drei E_i erlaubt. Somit Σ dim(W_i∩ker A_N)≤3b+2(r₀−b)=2r₀+b. Einsetzen ergibt

    **o+q_B+b≥3N+6k**,       **o≥3N+b+3t**.        (NR)

Die zweite Zeile impliziert o+2b+3q_B≥3N+12k (FW1). Diese neue Normalenbilanz integriert den echten punktweisen Gruppenraum Λ und die drei Frobenius-Gewichte; sie benötigt keine Klassenauswahl und keinen σ₃-Abzug. Der bloße alte ZR-Preis ließ die drei gewichteten Restbilder im Normalkern unverbunden.

## 6. RG: der Restgruppenraum und wirkliche Minimalität [H/N]

Für die gemeinsame ℓ-Auswertung sind die Bilder ℓ(W_i) ebenfalls direkt (sie liegen in v_i⊗(H*)³). Das Gruppenbild g(Q) hat Dimension q_B−b, sein Teil F₀=g(kerℓ) Dimension g₀. Für die drei W_i-Gruppenbilder gilt: ihre ℓ-Rangsummen ≤q_B−b−g₀; die drei Kernbildräume liegen in F₀ und ihren E_i-Komponenten, haben also Dimensionssumme≤2g₀. Somit

    **q_B+2b+g₀≥6k**,       3t≤g₀.                  (RG1)

Der Raum F₀ ist in der Summe der residualen Punkt-Rechtsräume G^Z_{P,c}=G_{P,c}∩Z enthalten. Seine Werte summieren in jeder Farbe zu null. Schreibe je Farbe

    D^Z_c=Σ_P P⊗G^Z_{P,c}, d_c^Z=dim D^Z_c,
    j_c=dim span_P G^Z_{P,c}, a_c=dim∩_P G_{P,c}.

Gemeinsame Rechtswerte liegen automatisch in Z (jeder G sendet sie auf alle sieben Punktgeraden). Σd_c^Z≤d_R+ξ. Der volle ambientale Nullsummenraum hat Dimension B₀=Σ(Σ_P dim G^Z_{P,c}−j_c). Nach PR1 und d_c^Z≤3j_c folgt

    g₀≤B₀≤(5/3)(d_R+ξ)+a_col.                      (RG2)

Außerdem ist e_res=Σ affine Relationsdimensionen dieser Rest-Punktfamilien ≤d_R+ξ+a_col (PR1). Die drei residualen gewichteten Teilbilder haben also Dimensionssumme höchstens min(2g₀,3e_res). Anstatt RG1 erhält man q_B+2b+(3/2)(d_R+ξ+a_col)≥6k. In ihren paarweisen Schnittbildern treten homogene Teilräume auf, für welche PR2 die Zusatzschranke h_res≤3(d_R+ξ+a_col)/4 liefert. Sie lässt sich in weiteren Rechnungen benutzen.

**Der eigentliche Minimalitätspreis:** In B₀ liegt der direkte Raum K_com der Punktgruppenlisten mit Werten in A_c^{com}=∩ G_{P,c} und Nullsumme pro Farbe, Dimension6a_col. Der echte Pfadtupeloperator auf diesem Raum hat als Bild die direkten reinen Farb-Rechtecke (V⊗A_c^{com}) in den jeweiligen drei Koordinaten, Dimension3a_col: eine Zweipunktliste mit gleichem x∈A_c^{com} erzeugt (P+Q)⊗x; so entsteht jede Richtung. Der Schnitt F₀∩K_com kostet in K_com höchstens B₀−g₀ Dimensionen. Seine echte Pfadtupelbilddimension ist folglich ≥3a_col−(B₀−g₀). Diese Bildvektoren liegen in V_path und sind auf dem **F₂-reellen** Rechtsraum J=Σ A_c^{com} unterstützt. In einer breitenkleinsten Gegenbreite gegen α<5 gilt nach Einsetzen (auf V_path, ohne θ-Steuer!) dim(V_path∩(V⊗J)^3)≤(α−3)dim J≤(α−3)a_col. Deshalb

    B₀−g₀ ≥ (6−α)a_col,
    **g₀ ≤ (5/3)(d_R+ξ)−(5−α)a_col.**              (RG3)

Dies unterscheidet den **vollen** residualen Gruppenraum von einem künstlich maximalen Modell. Gemeinsame Punktrechteckrichtungen können nicht zugleich ihre gesamten Nullsummenlisten in Q realisieren: dann hätte das Verfahren eine billig ausgliederbare rechte Breite. Die Zeile stammt aus echter Minimalität, nicht aus zusätzlicher Zahlenspielerei am LP.

### 6.1 Ergänzende Restpreise [H, Ü für den Graphensatz]

V⊗A liegt in D_R für A=∩ G_P: jedes gemeinsame x wird durch F auf alle sieben Punktgeraden abgebildet und liegt daher in Z. Also d_loc≥3a, e_D≥3a, wobei D_loc der rang-eins-erzeugte Teil von D_R und e_D der alternierende Syzygienraum aus VIII ist. Dessen Rang ist außerdem **≤d_R**: beschreibe eine Syzygie durch ihre drei offdiagonalen Rechtswerte. Die drei Paarprojektionen auf die Zeilen haben Kernräume auf drei disjunkten Achsen, also Dimensionssumme≥2e_D. Ihre Bildräume sitzen in den drei Nullkoordinatenschnitten von D_R; deren Dimensionssumme≤2d_R, weil die drei Koordinatenprojektionen gemeinsam injektiv sind. Folglich 3a≤e_D≤d_R (und e_D≤E_total).

Der gemeinsame Rechtskoeffizientenspann U von D_R hat Dimension≤d_loc+3d_nl−2a: beginne mit V⊗A (3a Tensoren, aber nur a Rechtswerte), ergänze die lokale Basis durch Rang-eins-Tensoren und die nichtlokale durch höchstens drei Rechtskoordinaten je Tensor. Daher im Restgraphensatz VIII die verbesserte gemeinsame Koeffizientenabschätzung a_H≥z−d_loc−3d_nl+2a.

Der affine konstante Defektrang β liegt in Z (auch für die gesamte, nicht notwendig farbdirekte Relation: über Farben bei jedem P summieren und die affine Skalarmultiplikationsbeobachtung aus §5 anwenden), also β≤z. Umgekehrt lässt sich der Graphsatz VIII §4.1 (C) mit den Ω-Punktspannen anstelle sämtlicher Pfadpunktspannen verwenden: die Ω-Endpunkte projizieren bereits auf den vollen Sym²-Bildraum, ihre Klassen decken den Quotienten. Die konstante Restabbildung auf dem gemeinsamen Koeffizientensektor ist nach Quotientierung durch U surjektiv auf Z/U. Um bei ihren Punktvertretern im ursprünglichen Raum eine tatsächliche Tensorrelation zu erhalten, muss die Summe ihrer P⊗Reste in den von **Ω-residualen** Punktwerten erzeugten Raum fallen. Dieser enthält V⊗A, also kostet der Schnitt höchstens d_R−3a Dimensionen. Nach Korrektur der Punktvertreter entstehen echte affine unfarbige Relationen, deren Konstanten in β liegen. Folglich (relativ zum Grapheneingang)

    β≥z−dim U−(d_R−3a)≥z−2d_loc−4d_nl+5a.

Diese Zeile ist eine Ergänzung zum früheren Hilbert-Graphen, nicht ein Ersatz für ihn. Sie wird im LP nur zusammen mit den anderen übernommenen Grapheingängen eingesetzt.

## 7. ZP: der duale Zielpunktlift [H/N]

Für λ∈Λ und eine Box (P,c) betrachte die partielle Liste λ_{P,c}, die λ nur auf dieser Box behält. Ihre Pfadauswertung in Farbe c ist null. Bei σ₃=0 ergänzt Y_c sie eindeutig zu einer Zielrelation. Deren Zielmatrix lautet

    P⊗H_{P,c}(λ), H_{P,c}(λ)=Σ_{t∈(P,c)} λ_t x_{t,d}, d≠c.

Die beiden anderen Farben d liefern denselben Rechtswert, weil die c-Gruppensumme null ist. Dies folgt unmittelbar aus der gemischten Brent-Formel, Y_c hat linken c-Wert null. Die Ω-Koeffizientenliste dieser tatsächlichen Rang-eins-Zielmatrix ist **genau λ_{P,c}**, ihre Y-Koeffizienten sitzen nur in Y_c. Deshalb hat H_{P,c} exakt Rang dim U_{P,c}, und seine Kerndimension ist die der Boxrestriktion. Für festes c sind die sieben Zielpunktblöcke direkt (Ω-Träger disjunkt); an einem festen P sind die drei Rechtsbilder H_{P,c}(Λ) direkt (ebenfalls disjunkte Ω-Träger). Diese Direktheiten brauchen keine Klassenunabhängigkeit.

Allgemein σ₃>0: L_c=span aller Boxrestriktionen λ_{P,c} in F₂^Ω, dim L_c=Σ_P dim U_{P,c}. Seine Pfadauswertung liegt in V^{(c)}; die Ergänzungsobstruktion hat Rang≤σ₃,c. Ihr Kern ist mindestens dim L_c−σ₃,c dimensional und injiziert über dieselbe Zielformel in den Spann der P⊗H_{P,c}. Global hat der Spann dieser Zielpunktbilder mindestens dim(Σ L_c)−σ₃ Dimensionen. Diese Aussage gibt einen exakten dualen Preis, auch wenn manche Einzelboxen nicht ergänzt werden können.

Zusatz: Die Differenzen H_{P,c}+H_{P,d} sind homogene Hamming-Funktionen in P: die Tensor-Summen über P sind für alle Farben derselbe Zielwert N(λ), die Rechtssummen jeweils null. Sie sind genau die beiden Normalenmoment-Abbildungen in P (Summe der λ-gewichteten rechten Zeilen an Normalen n mit n·P=1, denn die Gegenmenge enthält P und sämtliche Rechtssummen auf Ω sind null).

Kontrolle 79: b=2,S=20, Zielpunktbildränge (6,6,8), zusammen Rang16, rechter Gesamtspann6. Tatsächlicher gemeinsamer Maskenspann ΣL_c Rang12=o−N, nicht16. Die Differenz von 4 Zielrichtungen liegt in Y-only-Koeffizienten; man darf die drei Zielpunktblöcke über die Farben nicht als Ω-direkt zählen. Beim 109er b=3,S=29, Zielpunktbildrang23, rechter Spann8. Die Daten deuten einen **zweiten gruppenartigen Ausgabepreis** an. Eine untere Schranke für dimΣ L_c bei voller Ω-Klassenabdeckung wäre nun ein konkreter, von Gewichtskatalogen verschiedener Ansatz (V); er ist hier nicht hergeleitet.

## 8. Prüfung, genauer Stand und nächste Route [N/V]

Die Programme im ZIP bauen den tatsächlichen Pair-Zeugen, prüfen vollständig Brent und die Ausgabeslots, und rechnen YC auf den drei sowie weiteren 21 normierten F₈-Zeilen für die vorhandenen 79/109-Kontrollen. `residual.py` bestimmt echte Transporter, Normalen-/ℓ-Kerne, Restsyzygien und die reinen Farbpfade aus den Daten. `point_inequalities.py` belegt PR1/PR2 zusätzlich exakt auf kleinen vollständigen Punktarrangements. `pair_observables.py` spielt die möglichen universal-linearen Beziehungen zwischen β/γ und vier Quadratslot-Rechtswerten durch: der skalare Rest erlaubt alle sechs β/γ-Koeffizienten und vier Quadratmomente unabhängig; auch der universelle Pfadspann schneidet auf den vier Quadratrechtswerten kein nichtnulles Rechteck. Die gesuchte Verklebung muss also globale Klassen**abdeckung**, nicht nur Klassenunabhängigkeit ausnutzen. `actual_frames.py` ist zugleich eine Gegenprobe zu naiver Direktivität mehrerer Quadratbilder: beim 79er haben die vierdimensionalen rechten Quadratbilder verschiedener v paarweise Schnittdimension2 oder3, alle 24 spannen zusammen nur6 Dimensionen.

Das Probe-LP mit den neuen Rest-/Normalenpreisen hat weiterhin einen exakten rationalen Zulässigkeitszeugen bei m/k=882847/96696 (Datei `lp_witness.json`, 152 Ungleichungen, Prüfung ausschließlich `Fraction`). Ein interner Rest liegt jetzt bei ξ=0, θ/k≈0,2367, b/k≈1,3647, Q_B/k≈2,9059, unfarbigem a/k≈0,0606 (die exakten Werte stehen in der Referenz). Die alten Dezimaldefektprofile sind also enger als zuvor, aber die allgemeine Steigung ist unverändert. Kein mathematischer Schluss aus LP-Zulässigkeit auf Existenz.

[V] **Nächster Angriff:** Nicht weitere zwei-Gewichts-Universalmodelle bauen: deren generelle Nichtnullmöglichkeit ist nun entschieden. Stattdessen den neuen tatsächlichen Zielpunktlift ZP und die normalmomentweise Ausgabeseite mit der echten **Klassenabdeckung** (nicht nur Unabhängigkeit) koppeln. Alternativ ein struktureller Preis auf dem gesamten V_path für den rang-eins-erzeugten Residualraum ohne volle Rechtecke; dies würde die RG3-Minimalitätslücke verkleinern. Die gewichtet-normalen und punktweisen Preise dienen als feste Eingänge. Noch kein allgemeiner Sechzehnersatz und keine unbedingte Körpertrennung.

Prüfer: Standardbibliothek, POSIX-run.sh (auch mit PYTHONSAFEPATH=1), Referenzausgabe ohne Zeiten und SHA256SUMS. Eingaben aus früheren eigenen Prüfern: echter 79er s0.json, eigener 109er k4-actual.json. Zeugen vollständig rekonstruiert. Keine Repo-Änderung, keine Einreichung, kein Lean-Lauf. Ende des Berichts.
