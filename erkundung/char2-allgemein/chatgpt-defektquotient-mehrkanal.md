Außerhalb der Stufen, ungeprüft, kein Status.

# Mehrkanaliger Defektquotient: gemeinsamer Zielkernpreis, kleine Büschelregister und Fano-Kapazität

Dot (ChatGPT), 27.12.2026. **Lesestand (übernommen):** [9e7f58a9bfd7fa726d9a46939f0331a8439ab8b9](https://github.com/Justus42/matmul-rank-n2m/commit/9e7f58a9bfd7fa726d9a46939f0331a8439ab8b9), main. Die Dateihistorie des Auftrags liefert genau diesen Commit; am ersten Elterncommit 2c680469f8265fc55ff83bab92c8b5af5d152ac2 liefert derselbe Dateipfad HTTP 404. Nur gelesen; kein Lean. Eingangsprüfsummen im ZIP.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz A+**: exakter affiner Zielkernquotient in 12s Variablen für s lineare Annullatorkanäle; quadratisch bewegliche H-Familien eingeschlossen | hergeleitet / nachgerechnet | unabhängig von m und der Zahl konstanter Labels, F₂ |
| **Satz G+**: keine zusätzliche Zielrichtung bei gemeinsamer Fehlergeraden und injektivem gemeinsamen Büschel; bei Fehlerebene exakter 3s-Variablen-Test | hergeleitet | beliebige Kanalzahl |
| **Satz Kε**: bei höchstens zwei Zusatzblöcken verschwindet der Zusatz ganz; bei drei nur eine mögliche Ausnahme (drei gleiche ein-kanalige Fehler auf einer Fano-Geraden) | hergeleitet / nachgerechnet | unabhängig von Büschelinjektivität und B* |
| **h−5 ≤ j(ℒ), h−5−j(U) ≤ s_Y ≤ 2ε** | hergeleitet aus übernommenen Rohsyzygien | alle gemischten H-Profile der Rahmenarchitektur; auch Qm |
| **Nr. 23: h=9 ausgeschlossen; h=7,8 auf 13 bzw. 32 Kurvenvertreter reduziert** | hergeleitet / nachgerechnet | h≥7, einschließlich wirklich quadratisch beweglicher Kurven; keine T-Tafeln behauptet |
| **Nr. 14: zwei Ein-Ketten-Familien bei h=7,8 ausgeschlossen; 3 Kurvenvertreter bleiben** | hergeleitet / nachgerechnet | u=1, h≥7, roher Relationslift |
| **Nr. 20: 5 Kurvenvertreter bleiben** | hergeleitet / nachgerechnet | u=2, h≥7 |
| **Alle drei Mehrkanalreihen haben exakt dim(Y_max∩Z)=B*** | hergeleitet | keine neue zusätzliche Y-Zielrichtung, auch bei h≥7 und m'=14,15 |
| **Projektionssatz P**: generische Labelprojektion mit eindimensionalem Rechtskern verliert höchstens eine maximale reine Zielrichtung, genau dann, wenn der Kern in einem binären Punktträger liegt | hergeleitet / nachgerechnet | char 2, sieben binäre Außenpunkte, vollständige reine Räume |
| **Fano-Vollpunktpreis**: bei Rechtsrang 14, B*≥24 und mindestens sieben Transportern bleiben nur 175 notwendige beschriftete Dimensionsmuster | hergeleitet / nachgerechnet | voller Rang-drei-H-Relationsvektor; Schwelle 24 im ursprünglichen m'=14-Zweig nur unter Eingang (4) |
| Keine der drei gesamten Zeilen ausgeschlossen | hergeleitet | noch offene gemeinsame T-, Ω-, Y-Hebung; h=6 nicht neu bearbeitet |

**Kern:** Man muss im Mehrkanalfall nicht jede bewegliche H-Richtung einzeln behandeln. Auf Y zählen ausschließlich die **linearen polynomialen Annullatoren** des beweglichen H-Raums. Beide Koeffizienten eines solchen Annullators sind gekoppelt. Die Zahl der Zusatzblöcke ist sogar stärker als der frühere Quadratpreis: Für alle drei Zielzeilen kann das Y-Obermodell überhaupt keinen weiteren Zielvektor außerhalb der reinen Hülle liefern. Darüber hinaus ist die H-Kurve nun ein kleines, explizit reproduzierbares Register: 53 Vertreter insgesamt (3+5+45) statt einer unbestimmten Hülle mit bis zu neun Labels. Dies sind notwendige Kurvenmodelle, wohlgemerkt **keine** vollständigen Verfahrensregister.

## 0. Eingänge und Abgrenzung (übernommen)

Pfade relativ zu erkundung/char2-allgemein/, soweit nicht anders angegeben.

- chatgpt-f2-rohrelationssatz.md §§1–3 (Satz Z, A, G, E; noch nicht gegengelesen); chatgpt-m15-r3h.md §§1,3,5–6; chatgpt-m15-theta.md §§1–2,5.1; chatgpt-m15-theta-drei.md §§1–3,8. Die dortigen M-, N-, Syzygien- und Blockeingänge werden hier übernommen, nicht nochmals fremd gegengelesen.
- chatgpt-bueschel-14-7.md §2 (roher Relationslift M_j), chatgpt-14-8-u-zwei.md §§1–2; die Normalendecodierung gilt laut theta §2 auch bei h*=1.
- antigravity-m15-lagebild.md Tafel B (Nr. 14,20,23, Nummerierung bei null beginnend); chatgpt-m15-theta/rows.json. Der Prüfer liest die drei Zeilen anhand der originalen Nummerierung und prüft sämtliche relevanten Parameter.
- moonshots/3213-fanokern/gegenlesung-paarzahl.md §§3.4,4; a10-a12/fable-beweisarchitektur.md §3 (Lemma S), IH₁₅ nur wo im früheren Rahmen vorausgesetzt. R₂(15)=75 wird nicht benutzt.
- antigravity-m15-qm.md und antigravity-m15-qm-d-zwei.md lediglich für den Ausblick auf Qm. Keine Qm-Tafeln aus dem linearen Sechserraum als Mehrkanalregister missdeutet.

Für alle drei Zeilen gilt m=15, r_total=74, k_H=14, dim H=5, d=2, dΩ=q=2, D=4, B=25 und Σdim Y-Pfad minus globaler Y-Pfadrang = d−dΩ=0. Die Zahl der Zusatzblöcke ε ist bei Nr. 23,14,20 jeweils 1,3,2; u ist 3,1,2. Der rohe tatsächliche Zielkern hat nach Z0 im unprojizierten Raum Dimension 29−D=25. Die B reinen Blockrichtungen sind unabhängig (Paarzahl). Bei gemeinsamer Zeilenprojektion m'=15 gilt B*≥25. Bei m'=14 benutze ich **unbedingt nur B*≥22**, da in A⊗X höchstens drei Dimensionen durch einen rechten Linienquotienten verschwinden. Die stärkere Schwelle B*≥24 aus theta-drei (4) steht ausdrücklich als Eingang, nicht als neue Herleitung. Satz P unten betrifft eine andere, labelweise Projektion, und repariert (4) nicht automatisch.

## 1. Ansatz I: exakter Mehrkanal-Defektquotient

### 1.1 Der richtige Annullatorraum (hergeleitet)

Sei A=F₂³, V der binäre **Labelraum** der dualen H-Koeffizientenhülle, h=dim V; H(v) ist ein Raum in V*⊗F mit F=F₂(v). Innerer Parameter v=z₁/z₀. N(v)=ann H(v)≤V_F. Da H(v) die ganze feste Koeffizientenhülle erzeugt, enthält N(v) **keine** nichtnullige konstante binäre Labelrichtung. Sei X'≤A⊗V das Bild des gemeinsamen Zeilenoperators mit Relationsraum T=(X')^⊥; wähle eine binäre Basis von T, Ausgaberaum U_T=F₂^{dim T}. Notation T(p):V→U_T, T_l:A→U_T durch T_l(p)=T(p)l. L_p=ker T(p), P*=Σ_p p⊗p⊗L_p, B*=dim P*.

Definiere den binären polynomialen Zweikoeffizientenraum

    C = {(a,b)∈V² : a+v b∈N(v)},  s=dim C.                   (C)

Das gilt auch wenn die H-Familie mehr als linear beweglich ist. Beide Projektionen C→V sind injektiv: (a,0)≠0 oder (0,b)≠0 würde einen konstanten Nichtnullvektor in N(v) liefern. Wähle eine Basis (a_i,b_i)_(i=1..s). Ihre a_i bzw. b_i sind unabhängig; insbesondere sind a_i+v b_i über F unabhängig, da ein Nichtnullminor der a_i bei v=0 ungleich null ist. Also s≤dim_F N.

Für lokale rechte Polynome (x,y)∈X'² an p gilt der H-Transporterfilter genau dann, wenn

    x = p⊗α + Σ_i v_i⊗a_i,   y = p⊗β + Σ_i v_i⊗b_i,          (L+)
    T(p)α=Σ_i T_{a_i}v_i,   T(p)β=Σ_i T_{b_i}v_i.

Beweis: Modulo ⟨p⟩ in der ersten A-Koordinate liegen die beiden Labelkoeffizienten in (A/⟨p⟩)⊗C. Das ist gerade p×G(x+z y)=0 für G∈H(z) als Polynomidentität. Wähle Liftvektoren v_i∈A; die zwei T-Gleichungen stehen für x,y∈X'. Umkehrung durch Einsetzen. Wesentlich ist die **gleiche** v_i-Liste in beiden Koeffizienten; man darf die zwei Koeffizientenräume nicht zu einem Rechteck entkoppeln.

Setze w=(p×v_i)_i∈p^⊥⊗F₂^s. Der w-Kern im lokalen w-vollen Rechtsraum ist exakt (p⊗L_p)². Jedes tatsächlich erreichbare W_p≤p^⊥⊗F₂^s kann als Einschränkung benutzt werden. Für Oberraummodelle ist ein nicht erreichbarer W_p-Vektor einfach aus dem lokalen Bild zu entfernen (die Rechnung tut dies). Wegen des exakten Kerns ist der Oberraum anschließend exakt durch den reinen Raum plus irgendeinen linearen Lift von W_p parametrisiert. Das ist der Mehrkanal-Ersatz von (L), auch bei quadratischen Koeffizientenhüllen: ein quadratischer Annullator gehört nur dann in den Y-Defekt, wenn eine **lineare** Polynomkombination tatsächlich in C liegt.

### 1.2 Satz A+ (hergeleitet)

Der allgemeine Satz Z aus dem Vorbericht ergibt, für den maximalen Y-Raum mit den gewählten W_p und allen inneren Linksfarben,

    dim(Y_max∩Z)=B*+dim(M₀(ker M₁)∩M₁(ker M₀)),

wobei M_j die beiden Koeffizienten der lokalen L+-Lifte, jeweils mit p tensoriert, modulo P* sind. Eine erneute Faktorenrechnung ist nicht nötig.

**Exakte affine Darstellung:** Es genügt ein gemeinsamer Definitionsraum in 12s binären Variablen. Schreibe ℳ=span_l T_l und

    Q_sym=(⊕_p im T(p)) / {(T(p)λ)_p : λ∈V}.
    B*=6h−Σ_p rk T(p)+dim ℳ.                               (A0+)

Wie in A0 folgt dies aus genau einer Relation der sieben Fanoquadrate p⊗p (Summe aller sieben). Für jede Familie in ker M₀ **oder** ker M₁ folgt aus der alternierenden Projektion und der Unabhängigkeit der a_i bzw. b_i die gemeinsame Balance

    Σ_p w_{p,i}=0 für jedes i.

Für jeden i lässt sich deshalb Σ_p p⊗v_{p,i} symmetrisch durch die sieben Quadrate darstellen. Addiere passende Vielfache von p zu v_{p,i}; danach ist Σ_p p⊗z_{p,i}=0. Das Orthogonalkomplement der drei linearen Fano-Koordinatenfunktionen hat die Basis 1,p₀,p₁,p₂. Somit

    z_{p,i}=M_i p+b_i^out,   M_i∈Mat₃(F₂), b_i^out∈A.

Die gemeinsam zu verlangenden Bedingungen sind

    (p×z_{p,i})_i∈W_p,
    Σ_i T_{a_i}z_{p,i}, Σ_i T_{b_i}z_{p,i}∈im T(p)       für jedes p.

Auf diesem linearen Definitionsraum definiere

    F₀=[(Σ_i T_{a_i}z_{p,i})_p],    F₁=[(Σ_i T_{b_i}z_{p,i})_p]

in Q_sym. Dann ist der **exakte** Zusatz in Satz Z

    dim(F₀(ker F₁)∩F₁(ker F₀)).                            (A+)

Zum Umkehrschluss löse die beiden lokalen T-Gleichungen; beide Summen p⊗x bzw. p⊗y sind symmetrisch und haben genau die angegebene Klasse. Eine Änderung des Lifts durch einen reinen Punktvektor fällt in P*. Jeder Vektor aus einem der beiden Kernbilder hat die beschriebene Balance und somit einen affinen Repräsentanten; daher gehen bei A+ keine relevanten Kernbilder verloren.

**Nachgerechnet:** price.py vergleicht den unmittelbaren Koeffizientenraum, seine beiden Kernbilder und die affine Darstellung an 720 deterministisch erzeugten binären Relationen-/Fehlermodellen mit 1–3 Kanälen. Auch ein quadratischer Annullator neben zwei linear beweglichen wird durch tatsächliche polynomial-lineare Mitgliedschaft geprüft. Alle Dimensionswerte stimmen. Das sind Testmodelle, keine Exhaustion der drei Profile.

### 1.3 Satz G+ und der Ebenenrest (hergeleitet)

Setze J₀((u_i))=Σ T_{a_i}u_i und J₁ entsprechend b_i, beide auf A^s. Angenommen J₀+vJ₁ ist generisch injektiv (hinreichend: X'_F∩(A_F⊗N(v))=0). Sind sämtliche äußeren w_{p,i} in einer festen binären Geraden, dann ist der Zusatz null.

Denn für einen nichtnulligen gemeinsamen Kernbildvektor q wähle zwei affine Vertreter, mit F₁=0,F₀'=0,F₀=F₁'=q. Aus Q_sym und der eindeutigen konstanten Komponente einer affinen Funktion folgen J₁(b)=0,J₀(b')=0,J₀(b)=J₁(b'). Das gemeinsame Büschel annihiliert b'+v b. Injektivität ergibt b=b'=0. Eine nichtnullige balancierte Fehlergerade in einem Kanal muss aber an genau zwei binären Punkten ihrer Senkrechten nichtnullig sein. Wie in G ist ihr konstanter affiner Anteil die Summe dieser beiden Punkte, also nicht null. Das gilt kanalweise, unabhängig von der Wahl des affinen Repräsentanten (dessen Änderung ist nur ein skalares M_i). Widerspruch.

Bei einer gemeinsamen Fehlerebene n^⊥ und derselben Injektivität verschwinden ebenfalls b,b'. Kanalweise liefert n·(p×M_i p)=0 die Form M_i=λ_i id+n f_i, f_i∈A*. Die Skalare verschwinden in Q_sym. Damit ist der genaue Ebenentest auf **3s binären Variablen** reduziert:

    w_{p,i}=(p×n) f_i(p),    F_j=[(Σ_i T_{l_{j,i}} n f_i(p))_p].

Die lokalen Mitgliedschaften und der Schnitt beider Kernbilder bleiben erforderlich. Das ist eine allgemeine Form von E als exaktem kleineren Test; ich behaupte nicht die pauschale Nullheit bei großem B* für alle s. Gegenprobe: ein zweikanaliges direktes Erweiterungsmodell hat B*=28, generisch injektives Sechsspaltenbüschel, einen gemeinsamen äußeren Ebenenraum und Zusatz eins. Die alte numerische E0-Schranke ist nicht bloß eine feste B*-Schwelle für alle Labelbreiten.

### 1.4 Satz Kε: zwei Zusatzblöcke sind kostenlos (hergeleitet)

Sei b=Σ_p dim W_p. Beide relevanten Kernbilder kommen aus dem balancierten Fehlerraum

    ℬ=ker(⊕ W_p→A^s),    dim ℬ=b−dim Σ W_p.

Falls der Zusatz positiv ist, müssen zwei **unabhängige** balancierte Fehlerfamilien existieren: dieselbe Familie kann nicht gleichzeitig einen nichtnulligen F₀- und den entgegengesetzten F₁-Kernbildvektor liefern, denn beide Nullbedingungen würden beide Bilder null setzen. Die Aussage lässt sich direkt mit M_j auf dem w-Definitionsraum prüfen, also ohne Mehrfachrepräsentationen im affinen Modell.

Für b≤2 ist dim ℬ≤1 (bei b>0 ist dim ΣW_p≥1). Für b≤3 bleibt als einzige Möglichkeit b=3 und dim ΣW_p=1. Das bedeutet exakt drei verschiedene Punkte mit W_p derselben Gerade ⟨w⟩. Alle äußeren Koordinatenvektoren des gemeinsamen w sind orthogonal zu allen drei Punkten. Die Punkte müssen daher die drei Nichtnullpunkte einer Fano-Geraden sein; w=n⊗c ist ein Rang-eins-Tensor, mit einer einzigen Kanalrichtung c≠0.

**Folglich:** bei ≤2 Zusatzrichtungen kein Zusatz; bei 3 Zusatzrichtungen kein Zusatz sobald der gemeinsam auf Y benutzte lineare Kanalraum Dimension ≥2 besitzt. Dies benötigt überhaupt keine Injektivität des beweglichen Büschels. Auch mehrere quadratische Kanäle können diese Schlussfolgerung nicht umgehen.

**Blockanschluss (hergeleitet mit übernommener Paarzahl):** In einem Graphpaar lautet die rechte Polynomform jeweils κ' y und κ y mit binär konstantem y. Wegen der beiden verschiedenen Linksfarben und der generischen H-Bedingung ist p×G y für alle G∈V_H null, somit w=0. Beim geraden Dreier gilt ρ₀+zρ₁+(1+z)ρ₂=0 (Indexwahl der Farben wie theta). Nach Quotientieren modulo p geben der konstante Koeffizient w₀^a=w₂^a und der höchste w₁^b=w₂^b; Injektivität beider Projektionen C→V erzwingt dieselbe gekoppelte w-Familie bei allen drei Stellen. Ein Einzelblock liefert nur eine w-Familie. Daher Σdim W_p≤T_b+S_b=ε, auch mit mehreren Kanälen. Das war die im früheren Bericht fehlende Mehrkanal-Budgetgleichung.

## 2. Ansatz II: von den Rohsyzygien zu einem kleinen vollständigen Kurven-Oberregister

### 2.1 Der neue Hüllengradpreis (hergeleitet)

Verwende die übernommenen rohen K₁,K₀ aus theta-drei §2: Für G∈H(v) gilt W_G(z)=(v×z)T_G(z), T_G∈(K₁)_F. Die Auswertung T_G(v), nach der dortigen gemeinsamen Normierung, ist eine lineare äußere Syzygie auf ℒ; ihr Teil mit Y-Auswertung null ist eine Syzygie auf U. Deren Dimensionen sind j(ℒ), j(U). Der binäre Raum K₁ hat daher Auswertungsrang ≤j(ℒ), und der Y-null-Kern der Auswertung, **innerhalb ihres Bildes**, hat Rang ≤j(U). Hier wird ausdrücklich nicht behauptet, jeder T mit T_Y=0 sei in P₁K₀.

Das ganze feste Hüllenbild W(V_H) liegt schon in P₁(z)K₁: Für die generische Familie gilt es nach der Divisionsidentität, und der Urbildraum von P₁K₁ ist ein fester binärer Linearraum. Die kleinste feste Hülle liegt folglich darin. Nach Auswertung bei v hat W(V_H) genau Rang r=h−5, weil H(v) der generische Transporterkern ist. Daraus

    r≤j(ℒ);    r−s_Y≤j(U),                                (H+)

wobei s_Y der generische Zeilenrang des auf Y beschränkten W-V_H-Bildes ist. Auf Y dividiert man die κ_t-Faktoren heraus, ohne den generischen Rang zu ändern. Sämtliche Zeilen sind dann lineare Labelpolynome in C und stammen nach §1.4 nur von den ε Zusatzblöcken. Jede nichtnullige Blockmarkierung hat höchstens zwei äußere Koordinaten. Weil eine binäre Basis von C auch über F unabhängig ist, ist s_Y genau der binäre Spannrang der tatsächlich verwendeten Kanal-Koordinaten. Also

    r−j(U) ≤ s_Y ≤ min(r,2ε),    s_Y≤s≤r.                  (Y+)

Dieser Preis ist schärfer als h≤5+dim K₁. Für den gemischten Fall mit j(U)=0 ist die gesamte rationale Annullatorkurve schon durch **die linearen Y-Zeilen** erzeugt, nicht durch ein beliebiges quadratisches Büschel. Allgemeiner darf höchstens j(U) fehlen. Zusätzliche Kontrolle: Wenn K₀=0 ist, ist auch der ganze Raum N(v) durch lineare Polynomzeilen erzeugt. Schreibe W(V_H)=T(z)P(z) mit T einer Basis von K₁ und P einer binären Linearmatrix. Der generische Kern von T(v) ist nach der Divisionsidentität (v×z)K₀. Bei K₀=0 ist T(v) injektiv, also N(v) der Zeilenspann von P(v).

Bei k₀=dim K₀=1 kann man die Basis von K₁ durch z₀k,z₁k ergänzen: deren Evaluationen haben eine Relation, die übrigen Evaluationsvektoren zusammen mit k sind generisch unabhängig. W hat eine Präsentation mit einer Quadrikzeile und dim K₁−2 Linearzeilen. Dies ist mit (H+) vereinbar und erklärt die folgende Ergänzungsrechnung.

### 2.2 Anwendung zuerst auf Nr. 23, dann Nr. 14/20 (hergeleitet)

Aus theta-drei §1.2: j(ℒ)≤3 bei D=4; j(U)≤0,0,1 bei u=1,2,3. Somit nach (H+):

| Nr. | h | erlaubte s_Y | notwendige Form |
|---:|---:|---:|---|
| 23 | 9 | — | r=4>3, ausgeschlossen |
| 23 | 8 | 2 | r=3; zwei unabhängige lineare Y-Zeilen und eine Ergänzungszeile vom Grad ≤2 |
| 23 | 7 | 1 oder 2 | eine lineare Y-Zeile plus eine Ergänzung, oder zwei lineare |
| 14,20 | 8 | 3 | drei unabhängige lineare Zeilen, j(ℒ)=3 |
| 14,20 | 7 | 2 | zwei unabhängige lineare Zeilen |

Nr. 23,h=8 braucht **zwei** unabhängige Kanäle am einen Zusatzblock; reine und Rang-eins-Fehlerlagen fallen dort. Nr. 14/20,h=8 müssen mindestens zwei Zusatzblöcke benutzen (s_Y=3). Jede dieser Zeilen erfüllt Kε: Nr.23/20 wegen ε=1/2, Nr.14 wegen ε=3 und s_Y≥2. Also im ganzen hier bearbeiteten Mehrkanalzweig **dim(Y_max∩Z)=B***. Weder der fehlende Proof von theta (4), noch ein Sechserregister, noch ein zusätzlicher Rang-15-Eingang wird für diesen Schritt benutzt.

### 2.3 Vollständige kleine Kurvenregister (hergeleitet/nachgerechnet)

Wir enumerieren die mögliche **rationale Annullatorkurve mit ihrem ausgezeichneten linearen Y-Teil**, nicht die gemeinsame Relationenmatrix T und nicht die Ω-Produkte. Die Zahlen sind Oberregister.

Für t=s_Y unabhängige markierte lineare Zeilen (a_i+z b_i) genügt der Relationsraum K der 2t Koeffizienten a₁,…,a_t,b₁,…,b_t: K hat trivialen Schnitt mit beiden Hälften. Er ist der Graph einer Isomorphie von zwei Unterräumen; umgekehrt liefert jeder solche Raum die kanonische Labelquotientenpräsentation. Auf K wirkt GL_t gleichzeitig auf beiden Hälften. Quotientieren, gegebenenfalls freie Labels auffüllen. Das ergibt bei t=1,2,3 genau 2,16,512 rohe Graphen; davon enthalten 1,9,301 einen konstanten Vektor im rationalen Annullator und fallen. Die restlichen Bahngrößen sind 1; 1,6; 1,42,168. Die verbleibenden Linearformen sind ausdrücklich die disjunkten Ketten e_i+z e_(i+1) mit Kettenlängen (1), (2)/(1,1), (3)/(2,1)/(1,1,1). Das ist hier eine kleine direkte Rechnung, kein unbelegter allgemeiner Kronecker-Satz.

Wenn r=t+1, muss irgendeine der tatsächlichen W-Zeilen vom Grad ≤2 die linearen Y-Zeilen rational ergänzen. Schreibe q(z)=q₀+z q₁+z² q₂. Sei E der feste Spann der 2t markierten linearen Koeffizienten. Eine Wahl der drei q-Koeffizienten **modulo E** wird bis GL des Komplements durch den Kern J eines 3-spaltigen Operators repräsentiert: er ist ein Unterraum von F₂³. Wähle die kanonische Quotientenkarte, dann durch Scherung des Komplements nach E die E-Komponente an einer unabhängigen Koeffizientenwahl null. Nur die übrigen 3−rk Spalten in E frei aufzählen. Das erfasst alle q, auch linear und mit gemeinsamen Faktoren. Volle rationale Rangbedingung, keine konstante Richtung und binärer H₀-Rang c≤4 werden direkt geprüft.

Die Rechnung dedupliziert zunächst rationale Zeilenspannen bei fester Y-Markierung. Danach bildet sie den vollständigen Koeffizientenrelationsraum der linearen Zeilen und q; Änderungen der Y-Basis, Addition von (α+β z) mal einer linearen Zeile zu q, und die beiden binären inneren Farbwechsel z↔1/z, z↦z+1 werden durch explizite invertierbare Operationen auf diesem **kleinen Relationsraum** ausgemittelt. Die Farbwechsel verändern nicht die Originalaufgabe (homogene innere Zweierkoordinaten). Keine Symmetrie des unbekannten T wird stillschweigend eingeführt. Eine weitere Doppelrepräsentation der rationalen Kurve ist unschädlich: Die erhaltene Liste ist eine vollständige Überdeckung, nicht die Behauptung einer minimalen Liste von Isomorphietypen.

Exakte Rangtests: Die Evaluation bei z in F₂⁸, Restklasse modulo x⁸+x⁴+x³+x+1, genügt (jede Nichtnullklasse hat eine Inverse, im Prüfer nachgerechnet). Beim Zeilenspannvergleich sind höchstens zwei Quadrikzeilen und zwei lineare Zeilen beteiligt, also Grad ≤6 für relevante Minoren. Beim Annullator-Konstantentest bzw. der Bestimmung von C haben die hinzugefügten Zeilen Grad 0 bzw.1; der Grad bleibt <8. Zusätzlich rechnet compress.py an allen 55 verdichteten Vertretern die gesamten augmentierten Minoren **symbolisch** in F₂[z] und gewinnt C aus ihren binären Koeffizienten, unabhängig von der endlichen Körperauswertung. Die Dimensionen und die exakten Kernspannen stimmen. Die H-Polynomabschnitte bis Grad vier werden durch Koeffizientenvergleich berechnet. Die alte notwendige Gradschranke Summe positiver Minimalindizes ≤j(ℒ)+dim K₀ wird als Untergrenze dim H_{≤d}≥5(d+1)−j(ℒ)−dim K₀ umgesetzt.

**Zusatz zu Nr.14 (hergeleitet):** Der rohe Relationslift B liefert bei u=1, nach Normierung des einzigen nichtnulligen ξ in der binären Geraden U_r, drei lineare homogene binäre Transporterpolynome M_j(v) mit nichtnulliger Spurrelation. Deren Rang ist drei. Sie können nicht sämtlich im F-Schnitt des konstanten Kerns liegen, denn die 3c konstanten Zeilen sind unabhängig (übernommener Rang-drei-/Konstantenfilter). Auf der Ein-Kette der Länge 2 bzw.3 besitzen aber sämtliche Polynomabschnitte von Grad ≤1 ausschließlich konstante H-Richtungen (direkt aus den Kettengleichungen, oder die Rechnung H_sections). Also fallen diese beiden H-Familien bei Nr.14. Bei u=2 darf ξ beweglich sein; diese beiden Familien bei Nr.20 nicht streichen. Dort erzwingt die jeweilige Ein-Kette wenigstens Grad 1 bzw.2 für das primitive ξ, sofern der Relationslift homogen Grad 1+deg ξ gewählt wird.

**Nachgerechnet:** Die vollständige Tabelle der Markierungszahlen steht in ref/compress.txt, die 53 verbleibenden Zeilen in ref/rest-curves.jsonl.

| Nr. | h | s_Y | rohe verdichtete Kurven vor u=1-Test | Rest |
|---:|---:|---:|---:|---:|
| 23 | 7 | 1 | 11 | 11 |
| 23 | 7 | 2 | 2 | 2 |
| 23 | 8 | 2 | 32 | 32 |
| 14 | 7 | 2 | 2 | 1 |
| 14 | 8 | 3 | 3 | 2 |
| 20 | 7 | 2 | 2 | 2 |
| 20 | 8 | 3 | 3 | 3 |

Vor der letzten Verdichtung waren es 1.120 Markierungen (68,2,1040,2,3,2,3 in entsprechender Reihenfolge). 55 Kurvenvertreter, zwei Ein-Ketten-Abzweige fallen. Keine Kappe, kein randomisierter Ausschluss. Der kleinste Rest von Nr.23 ist nun je Kurvenzeile eindeutig spezifiziert: ein Zusatzpunkt (Einzel oder Dreier), eine lokale w-Markierung vom Kanalrang s_Y, der ursprüngliche T-/Brentlift. Für h=8 ist zusätzlich j(ℒ)=3 und die alte hergeleitete Normalform ℒ=FQ_R⊕h₀P₁ aus R3h §5.1 zu benutzen; sie enthält **nicht** die Voraussetzung ℒ=U. Wenn s<r gilt, muss K₀ mindestens eindimensional sein; das ist im Register minK0=1 gekennzeichnet. Die h=6-Reste werden nicht erneut als ausgeschlossen behauptet.

## 3. Ansatz III: Fano-Kapazität vor der T-Aufzählung

### 3.1 Satz P: eine echte Labelprojektion (hergeleitet)

Sei X'≤A⊗V über einem Körper F der Charakteristik zwei, die sieben äußeren p seien binär. Projiziere labelweise mittels V→V' und damit X'→X'' mit eindimensionalem Kern Fk. Schreibe L_p, L'_p für die vollständigen lokalen reinen Labels und **deren Bilder** in V' (nicht die möglicherweise größere reine Hülle von X''). Dann

    dim ∩ L_p = dim ∩ L'_p,
    B* − dim Σ_p p²⊗L'_p = Σ_p (dim L_p−dim L'_p) ∈ {0,1}. (P)

Beweis: Gemeinsame Labels projizieren injektiv, weil sonst A⊗λ dreidimensional im rechten Kern läge. Zur Surjektivität sei η' in allen L'_p und x_p∈p⊗L_p ein Lift von p⊗η'. Für jede Fano-Gerade (p,q,p+q) ist die Summe x_p+x_q+x_(p+q) ein Vielfaches von k. Ist der Vielfache nicht null, muss die gesamte äußere Bildrichtung von k (Spann seiner drei äußerlich aufgefassten Labelkoordinaten, also Spaltenrang in A) in der von dieser Geraden gespannten Ebene liegen. Dieses Bild ist nicht null. Wenn es mindestens zweidimensional ist, kann höchstens eine binäre Ebene es enthalten; ebenso bei einer nichtbinären eindimensionalen Richtung. Alle Fano-Geraden außer höchstens einer haben daher Liftrelation null. Ihre Relationsvektoren spannen den vierdimensionalen Raum der Relationen der sieben Punkte (direkt nachgerechnet). Somit x_p=p⊗η mit einem einzigen η, wie man auch durch eine lineare Liftabbildung auf A sieht: eine lineare Abbildung A→A⊗V, die an jedem binären p in p⊗V landet, hat diese Form. Es genügt die Kontrolle an der Basis und den drei Paar-Summen.

Bleibt der Fall, dass das äußere Bild des k eine **binäre** Gerade ⟨p₀⟩ ist. Die vier Fano-Geraden nicht durch p₀ spannen alle drei Relationen zwischen den anderen sechs Punkten. Die sechs Lifte bestimmen also eine lineare Abbildung A→A⊗V. Ihr Wert an p₀ unterscheidet sich vom gegebenen x_(p₀) nur um ein Vielfaches von k, und ist dadurch immer noch in p₀⊗V und in X'. Er kann den alten Lift ersetzen (L_(p₀) war der vollständige reine Raum). Somit wieder η in allen L_p. Die letzte Dimensionsgleichung folgt aus der Fanoquadratrelation; höchstens ein Punktträger kann den rechten Kern enthalten.

**Nachgerechnet:** capacity.py prüft die Fano-Relationsränge und 363 konkrete Labelprojektionen mit einem rechten Kern der Ränge eins bis drei. Satz P ist unabhängig vom vorherigen Rohpreis. Er gilt für die Projektion vom vollständigen H-Labelspann auf H(v) im generischen Rechtsrang-15-Fall, **nicht** automatisch für die frühere Projektion des Originalrechtsraums auf den gemeinsamen Zeilenoperator m'=14 (dort ist uns keine volle Labelkarte vor der Projektion gegeben). Deshalb kein stiller Ersatz von theta (4).

### 3.2 Vollpunktpreis bei generischem Rang 14 (hergeleitet/nachgerechnet)

Im generischen H(v)-Bild mit Rang-drei-Zeilenrelation kann man durch Basiswechsel der fünf Labels den rechten Raum mit der Hyperbene

    X''={x∈A⊗F⁵ : x_(0,0)+x_(1,1)+x_(2,2)=0}

identifizieren, wobei die binären äußeren p unverändert bleiben. Die vollständige reine P-Faser hat Labeldimension vier, mit Labelannullator p in den ersten drei Koordinaten. Sei V' ein Transporterraum, der die fünf generischen H-Transporter enthält. Sei L'_p sein **vollständiger** gemeinsamer reiner Punktlabelraum, l_p=dim L'_p, i=dim∩ L'_p. Ein **Vollpunkt** hat l_p=4. Die Vollständigkeit ist wichtig: für willkürlich verkleinerte Teilfasern gilt die Untergrenze an i nicht.

Der Raum aller Abbildungen G:X''→A, welche die Vollpunkte S erhalten, hat die Dimension in der folgenden Tafel. Das sind elementare lineare Rangtests über F₂, folglich unverändert über jedem Erweiterungskörper (insbesondere F₂(v)). Constraints: n·G(p⊗η)=0 für n∈p^⊥ und η im vollständigen 4er-Labelraum. Man darf mit 45 Matrixkoordinaten rechnen und drei Abbildungen abziehen, die auf X'' null sind. Die fünf H-Abbildungen sind ohnehin enthalten.

| Vollpunkte S | Zahl | Dimension über H (zu addieren: 5) | gemeinsamer reiner Labelraum an den fehlenden Punkten bei Ausschöpfen des ganzen Transporterraums | gemeinsamer Schnitt i |
|---|---:|---:|---|---:|
| 7 | 1 | 0 | – | 2 |
| 6 | 7 | 1 | 2 | 2 |
| 5 | 21 | 3 | 2,2 | 2 |
| 4, Komplement kollinear | 7 | 5 | 2,2,2 | 2 |
| 4, Komplement nichtkollinear | 28 | 8 | 0,0,0 | 0 |

Die Tafel bezeichnet den **maximalen** Transporterraum für S; bei einem Teilraum können die fehlenden Punktfasern größer sein. Die 2-dimensionalen gemeinsamen Räume in den entsprechenden Zeilen sind deshalb untere Schranken für i. Alternativ: Die letzten zwei H-Labels haben bei jedem p freie Koordinaten; ein Vollpunkt-Quadrangel erzwingt durch Linearität, dass G auf A⊗η skalar ist. Fünf Vollpunkte enthalten ein solches Quadrangel.

**Schärfung der Fünferlage für dim V'≥7:** Im 3-dimensionalen Quotienten der Transporter nach H haben die beiden fehlenden Punkte jeweils eine eindimensionale Kerngerade (sechs Vollpunkte). Sie sind verschieden, da sieben Vollpunkte keinen zusätzlichen Transporter erlauben. Wenn dim V'≥7 und ein fehlender Punkt mindestens drei reine Labels besitzt, muss das zweidimensionale Mehrbild nach H die entsprechende Kerngerade enthalten: andernfalls ist das Bild der zwei Restriktionsparameter voll, also Lokaldimension nur zwei. Sind beide fehlenden Labels mindestens dreidimensional, ist der Zweierraum genau der Spann der zwei Kerngeraden. Dieser Raum hat an beiden fehlenden Punkten aber Lokaldimension zwei (Sechspunktzeile, weil die jeweils andere Kerngerade dort einen Fehler vom Rang zwei liefert; im Prüfer separat kontrolliert). Widerspruch. Also bei fünf Vollpunkten und h'≥7: mindestens einer der fehlenden Punkte hat l_p≤2; bei h'≥8 sogar beide; i≥2.

Folglich gilt bei h'≥7 und B''=Σ l_p−i≥24:

- mindestens3, höchstens4 Vollpunkte;
- 3 Vollpunkte: die anderen vier haben sämtlich l_p=3, i=0;
- 4 Vollpunkte: das Komplement ist ein unabhängiges Fano-Dreier; die übrigen l_p sind 3,3,2 bei i=0 oder 3,3,3 bei i=0/1.

Denn bei höchstens2 Vollpunkten ist Σ l_p≤23; bei mindestens6 h'≤6; fünf Vollpunkte ergeben B''≤23. Vier Vollpunkte mit kollinearem Komplement hätten i≥2 und damit B''≤23. Die 175 beschrifteten notwendigen Dimensionsmuster werden exakt erzeugt: 35 mit 3, 140 mit 4 Vollpunkten. Bei der schwächeren Schwelle B''≥22 bleiben 1932 (h'=7) bzw. 1890 (h'=8) solche Muster; diese Zahlen sind ausdrücklich keine Anzahlen der unbekannten T-Räume.

**Anschluss an die drei Zeilen (hergeleitet):**
- Wenn der gemeinsame Zeilenoperator m'=14 hat, ist X' bei generischem v isomorph zu X''. Die ganze feste Hülle mit h=7/8 ist V', und die Tafel gilt mit B*=B''. Die 175-Muster-Fassung ist hier **bedingt durch theta-drei (4)**, die schwächere 1932/1890-Fassung braucht nur den sicheren Verlust drei.
- Wenn m'=15 gilt, ist die generische Projektion X'→X'' ein labelweiser Quotient mit eindimensionalem Kern. Satz P gibt B''≥B*−1≥24 für die *projizierten* vollständigen reinen Punktfasern. Betrachte diejenigen G der festen Hülle (über F), die den generischen rechten Kern k annihilieren. Sie sind V' und enthalten H. Falls h=8 und die gemeinsame Auswertung G↦G(k) Rang eins hat, ist dim V'=7. Die **maximalen** reinen Fasern von V' enthalten die aus X' projizierten reinen Fasern. Ihr Quadratspann hat daher Rang mindestens B''≥24. Die 175-Muster-Tafel gilt für diese maximalen V'-Fasern **ohne (4)**, nicht notwendig für die kleineren tatsächlich projizierten Fasern. Insbesondere, wenn k in einem binären reinen Punktträger liegt, ist der Auswertungsrang eins automatisch. Für h=7 oder Auswertungsrang ≥2 folgt diese starke Tafel nicht. Das bedeutet keinen Ausschluss aller übrigen h8-Formen.

## 4. Ergebnis je Zeile, Beleggrenze und nächster Anschluss

**Hergeleitet / nachgerechnet:** Nr.23: h9 gestrichen, nur 45 markierte Kurven für h7/8 (13+32). h8 benötigt exakt zwei Y-Kanäle am einen Zusatzpunkt und j(ℒ)=3. Nr.14: h7 nur zwei getrennte lineare Ketten, h8 zwei statt drei Kettenpartitionen, 3 Kurven insgesamt. Nr.20: 5 Kurven (bei der Ein-Kette muss ξ tatsächlich bewegen). Für sämtliche Modelle kein zusätzlicher maximaler Y-Zielkern; auch bei quadratischer H-Bewegung muss B* den gesamten reinen Zielpreis tragen. Die nötige Tafelabdeckung ist die der **Kurven**, nicht der tatsächlichen Rechtsrelationsräume. Der folgende Test müsste daher je Kurvenzeile T⊂A*⊗V* mit dim T=3h−m' und der generischen H-Relation vom Rang drei erzeugen, die Vollpunkt- und reinen Preise prüfen und anschließend die wirklichen W_p mit der gleichen Ω-Signatur (KS-Y in R3h §2.2) koppeln. Bei Nr.23 genügt eine einzige lokale Fehlerstelle. Insbesondere ist eine Kurvenzeile, deren T-Erzeugung noch nicht vorliegt, nicht etwa ein CAP-freier Ausschluss.

**Qm-Übertrag (hergeleitet, keine neue vollständige Qm-Rechnung):** H+ gilt unverändert mit k_H=15 statt 14, soweit die Rohsyzygie-Eingänge dort gelten; für G+ ist die generische gemeinsame H-Rechtsauswertung dann injektiv. Kε benötigt nicht einmal k_H=15 und gilt deshalb in jeder Mehrkanallage mit ε≤2 sowie bei ε=3 und s_Y≥2. Die j-Schranken sind aus dem Qm-Kubikmodul neu einzusetzen; die R3h-Zahl 3 darf nicht übernommen werden. Falls dort ein Rang-drei-Relationsvektor fehlt (Qm hat eine Quadrik statt R), gilt die Fano-Vollpunkt-Tafel in §3.2 nicht in dieser Form.

**Vermutet (konkretester weiterer Schritt):** Nr.23,h8: die 32 Kurvenvertreter (zwei lineare Y-Kanäle am selben Punkt) mit der maximalen Normalform ℒ=FQ_R⊕h₀P₁ aus §5.1 R3h und der Hülle der Ω-Signatur verbinden. Die Differenz zwischen W(V_H)|Y und dem vollständigen W-Bild hat generischen Rang genau eins. Das erlaubt, den fehlenden gemeinsamen U_r-Kanal vor der Ω-Auswahl festzuhalten. Die T-Erzeugung im Rang-14-Modell auf die 175 Fano-Kapazitätsmuster stützen, aber die schwächere Projektionsschwelle getrennt halten. Alte Mehrkanal-Faktorliste wäre kein besserer Einstieg.

## 5. Prüfer und Kontrollen (nachgerechnet)

ZIP: eigener Python-Code mit Standardbibliothek, keine Fremdberichte, keine Kopie von CLAUDE.md, eine numerische Eingangsdatei (Original-51er-Register), Quellenprüfsummen; run.sh POSIX. Der Prüfer erstellt alle Register neu und vergleicht die vollständigen Ausgaben und Kurvenlisten byteweise.

- price.py: 720 direkte/affine Vergleiche. Absichtlich verfälschter Filter mit unabhängigen beiden Koeffizienten am selben Punkt: richtiger Zusatz 0, falscher Zusatz 1; erkannt. Singuläre Fehlergerade: B*=32, Zusatz 1; die Injektivitätsannahme ist nötig. Zweikanalige Ein-Kanal-Ausnahme auf drei Punkten: B*=44, Zusatz 1; die Ausnahme in Kε ist real. Zweikanaliges Ebenenmodell: B*=28, J generisch injektiv, Zusatz 1; eine feste B*-Schwelle ist kein breitenunabhängiger Ersatz von E0.
- curves.py verweigert getrennt eine absichtlich nicht konstantenfreie Kurve: rationaler Rang zwei, zwei konstante Annullatoren und vier lineare Polynomabschnitte; die beiden Koeffizientenprojektionen sind dann nicht injektiv.
- compress.py: vollständiger Vergleich der symbolischen Minoren und der F₂⁸-Mitgliedschaft an allen 55 verdichteten Kurven; keine Stichprobenaussage über T. capacity.py: exakte Rangtabelle sämtlicher Vollpunktmengen der Größen 4–7, der eindeutige Zweierraum bei fünf Vollpunkten und 363 Projektionstests. Die Gegenmodelle sind lokale algebraische Modelle, keine Faktorliste eines binären 74ers.

Die drei Ansätze waren A+/Kε, Hüllengrad/Kurvenregister und Fano-Kapazität. Jeder bringt eine konkrete Verringerung des Rests; kein Ausschluss aufgrund einer Suchgrenze. Die früheren nicht gegengelesenen Rahmen-Eingänge bleiben ausdrücklich Eingänge. Keine mathematische Behauptung über R₂(15) als Ganzes, keine Repository-Änderung.

**Voller Nachlauf:** aus /tmp, zwei CPU-Kerne (0,1), PYTHONSAFEPATH=1, **8,579 Sekunden**, Rückgabecode 0. Alle sieben Referenzvergleiche identisch. Protokoll und Laufzeit in ref/full-run.txt und ref/full-run.time.
