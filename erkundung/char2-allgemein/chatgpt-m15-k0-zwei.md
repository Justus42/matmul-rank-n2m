Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, 15.9 (2,1,1): der zweidimensionale rohe Normalkern K₀

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026. Nur lesend, keine Repo-Änderung, kein Lean-Lauf. Lesestand: [`dfb89bbc08437533ff868b959ab0baf601c2899d`](https://github.com/Justus42/matmul-rank-n2m/commit/dfb89bbc08437533ff868b959ab0baf601c2899d), Merge #2075, erster Commit auf der Erstelternlinie von `main` mit `erkundung/char2-allgemein/auftrag-chatgpt-m15-k0-zwei.md`. Am Vorgänger `6911ef050785617b7af14c85a7daf63982c3c321` fehlt die Datei (Raw-Ref: HTTP 200 bzw. 404 nachgesehen); Seiteneinstieg `9b82948303f8a833250d5d373fb0b8a39a5da5f3`.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **dim K₀ ≤ 2** | hergeleitet, §1; 704 Normalenträgerlagen nachgerechnet | allgemein u=2, binärer roher Normalkern; keine Gradschranke nötig |
| **Ein-Normalen-Lemma:** Nichtnullige W_G(v) einer generischen Bewegung können nicht ganz auf einer festen Normalengeraden liegen | hergeleitet, §2; 3.584 Matrix-Punkt-Proben | k_H=15, eindeutige primitive Quadrik Q, generischer H-Zeilenrang 15 |
| **dim K₀=2 ⇒ h=6, nicht 7** | hergeleitet, §3 | 15.9 (2,1,1), reine Lage, u=2; beide K₀-Normalenträger müssen verschieden sein |
| h=6 mit beweglichem gemeinsamen Normalenvektor s(z): **0 von 17.640 Modellen** mit voller 45er-Zielspanne | nachgerechnet, §4 | c=4, B*≥27; neues vollständiges Sechserregister mit zwei Normalenfeldern |
| h=6 mit festem gemeinsamen Normalenvektor: 30 Grundmodelle, 90 Zweinormalenmasken; **0 von 346.608 Formklassen/Masken** | nachgerechnet, §5 | c=3,4, B*=28, nach vollständigem n(z)-Test aus Fable; Polarrangfilter nicht nötig |
| **15.9 (2,1,1), k_H=15, dim K₀=2 ausgeschlossen** | hergeleitet und nachgerechnet, §§1–5 | relativ zu (IH₁₅) und den angegebenen Rahmen-/Qp-Eingängen; Restliste leer |
| Optional: Bei u=3, dim K₀=2 enthält K₀ immer eine Ein-Normalen-Richtung; daher auch dort kein h=7 | hergeleitet, §6; 3.359.232 Trägerlagen nachgerechnet | 15.10 (3,1,2), (3,2,1), k_H=15, rein; h=6 mit u=3 noch nicht registriert |

**Kern:** Der vermutete Siebenerraum wird **nicht** aufgezählt, sondern durch die Primitivität von Q ausgeschlossen. Der Grund ist ein neuer Zusammenhang: Ein beweglicher Transporter, der bei einer generischen Farbe nur eine Normalengerade sieht, erzwingt einen linearen Faktor der eindeutigen Quadrik Q. Danach müssen beide Fehlerkanäle gemeinsam in einer beweglichen **Geraden** liegen. Gerade dieser Gradeins-Fall und der Zweinormalenfilter auf Fables Formenklassen schließen den gesamten verlangten Zweierkern. Die 30 Modelle des Zweigs dim K₀=1 in der gleichen Zeile sind dadurch noch nicht ausgeschlossen.

## 0. Eingänge

**Übernommen**, nicht neu gegengelesen, alle Dateien unter `erkundung/char2-allgemein/`:

- `chatgpt-m15-theta.md` §0, §1.2, §2.2, §5.1 und §6: (IH₁₅); g=s=0, m=15, k=1, n=5, h*=1, r=74, d+e=2; S=K′, dim S=29. Bei k_H=15 ist J=HP₁ von Dimension 15; S=HP₂; es gibt die einzige primitive, polarrangdreierige Q∈H⊗P₂, und Q spannt den quadratischen Kern. §2.2: roher Ausgabekern K, U_r, K₀ und K₁, W_G, V_H; im reinen Zweig K₁=P₁(z)K₀ und W(V_H)⊂P₂(z)K₀. §5.1 und §6: 15.9 (2,1,1) ist rein (D=u=2, ℓ₀=0), d=1, B=27, ε=0, also 27 Graphpaare auf Y; |Ω|=20, dim C_Ω=18. Die Produkte sind unabhängig. R₂(15) ist kein Eingang.
- `chatgpt-m15-theta-drei.md` §§2–5: Relationenregister T⊂A*⊗V, Sternbedingungen und Zielspanntest. Dieses Registerprinzip wird verwendet, nicht die Endzählungen der dortigen anderen Rahmenzweige.
- `chatgpt-m15-theta-vier.md` §0, §1.1–1.2 und §2: Nichtkonstanz von H in Qp, h≥6; h−5≤dim K₀ (weil generische Auswertung auf W(V_H) in K₀ liegt und H genau deren Kern ist); h=6, m′=15 ⇒ dim T=3; Determinante und Normalform des vollständigen Sechserregisters; 228 überlebende Grundmodelle für festes einfeldriges Fehlerpolynom und B*≥25. Die Aussage „h=7“ aus H3 des Vorgängerberichts wird **nicht** übernommen: §2–3 unten prüfen gerade diese Vermutung. Die 228 Eingangsdaten werden übernommen aus Fables `ref/models.txt`, dessen Modus `base` sie bereits nachgerechnet hat. Der frühere volle Registerlauf ist kein neuer Teil von `run.sh`.
- `fable-m15-q-merkmal.md` §1.1–1.3 (Lemma P, Satz Z): In der reinen Lage ist P der Y-Labelspann von Dimension 29−u; 𝒵=P^⊥ die binäre Formenhülle von Dimension 16+u. Für jedes Φ∈𝒵 liegen alle drei Koeffizienten von Ψ(Φ) in U_r. Der generische Auswertungskern 𝒦(v) hat Dimension 16; 15 alternierende Formen zu H liegen darin, die sechzehnte Richtung entspricht Q. §1.4–1.5: quadratische Klassen modulo P₁T und die Auswertungsgleichungen; §2.2–2.3: Formklassenaufzählung und Symmetrie. **Die auf einem einzigen tatsächlichen W-Kanal beruhenden Teile dieser Aussagen werden in §5 erneut begründet, sodass dim K₀=1 nicht als Eingang dient.**

Schreibweise: A=F₂³, X=F₂¹⁵, F=F₂(v₁/v₀) mit generischer innerer Farbe v, die gegebenenfalls algebraisch erweitert werden darf. Die Faktoren A_t haben Spalten a_{t,0},a_{t,1}; ℓ_t(z)=z₀a_{t,0}+z₁a_{t,1}, ρ_t(z)=z₁b_{t,0}+z₀b_{t,1}. Für Ω ist N_t=a_{t,0}×a_{t,1}≠0; Y sind die Rang-eins-Linksfaktoren. H(v) ist der Raum aller G:X_F→A_F mit W_G(v)_t=ℓ_t(v)×Gρ_t(v)=0. H₀ ist der feste Kern der polynomialen Bedingungen; V=V_H ist der kleinste feste binäre Koeffizientenspann der H-Familie, h=dim V, c=dim H₀. Die Definitionen von K₀, U_r und K₁ stehen in `theta` §2.2.

## 1. Dim K₀ über den rohen Träger, ohne Macaulay-Schranke

**Hergeleitet.** Wähle eine binäre Basis u₁,u₂ von U_r. Jede k∈U_r³ entspricht genau einer linearen Abbildung f:F₂²→A, mit k_t=f(ε_t), ε_t=(u₁(t),u₂(t)). Wegen der Unabhängigkeit von u₁,u₂ spannen die tatsächlich vorkommenden Nichtnullwerte ε_t die ganze F₂². Auf Ω lautet die Bedingung für K₀ genau k_t∈⟨N_t⟩; auf Y ist k_t=0.

Für jeden vorkommenden ε≠0 definiere

    L_ε = ⋂_{t:ε_t=ε} ⟨N_t⟩  ⊂ A.                      (1)

Das ist null oder eine Gerade. K₀ entspricht den f, für welche f(ε)∈L_ε für alle vorkommenden ε gilt. Nimm zwei unabhängige vorkommende Werte ε₁,ε₂. Auswertung an ihnen bettet K₀ in L_ε₁⊕L_ε₂ ein. Deshalb dim K₀≤2. Das beweist die erste verlangte Schranke, unabhängig von d oder der Präsentation des kubischen Quotienten.

**Hergeleitet (Gleichheitsfall).** Bei dim K₀=2 ist die Einbettung auf dieses Produkt zweier Geraden surjektiv. Insbesondere wählen wir eine Basis k₁,k₂ von K₀, deren Bild an den zwei unabhängigen ε₁,ε₂ getrennt je eine Normalengerade besetzt. Kommt ε₃=ε₁+ε₂ vor, so gilt wegen f(ε₃)=f(ε₁)+f(ε₂) notwendig

    L_ε₁ = L_ε₂ = L_ε₃,

alle drei sind dieselbe nichtnullige Gerade. Falls nur zwei ε vorkommen, sind deren Normalen fest (auf allen Stellen ihrer Klasse). Entweder sind sie gleich oder verschieden. Im ersten Fall ist K₀ ganz auf einer Normalengeraden getragen. Im zweiten können wir U_r so basieren, dass die beiden nichtnulligen Stellenklassen die Werte (1,0) und (0,1) haben (die beiden Basiszeilen haben disjunkte Träger), mit unabhängigen Normalen N₁,N₂. Jede der beiden Basisrichtungen k_i ist dann auf genau einer Normalengeraden getragen. Nullwerte ε=0 sind weiterhin beliebig erlaubt.

**Nachgerechnet:** `check.py` prüft alle 704 Belegungstypen, bei denen mindestens zwei nichtnullige ε vorkommen (ein Typ pro ε: fehlt, Nullschnitt, eine der sieben Geraden). 154 Typen haben dim K₀=2, darunter 28 mit nur einer Normalengeraden und 126 mit zwei verschiedenen Normalen. In allen Fällen hat K₀ eine Basis aus zwei Ein-Normalen-Feldern. Diese Rechnung ist nur Gegenkontrolle der Herleitung, nicht ihr Ersatz.

## 2. Das Ein-Normalen-Lemma aus der primitiven Quadrik

Dies ist der neue, registerfreie Hebel. Er arbeitet an generischer Farbe, nicht an einer binären Spezialfarbe.

**Hergeleitet. Lemma E.** Unter k_H=15, n=5 und den Eingängen zur primitiven eindeutigen Q gilt: Ist G∈V⊗F mit W_G(v)≠0, dann kann es kein 0≠n∈A_F^* geben, für das sämtliche W_G(v)_t Vielfache von n sind.

**Hergeleitet (Beweis).** Der volle H-Zeilenrang 15 identifiziert X_F isomorph mit A_F⊗H(v)^*: Wähle eine Basis h₁,…,h₅ von H(v); dann ist x↦(h₁x,…,h₅x) ein Isomorphismus (X_F und A_F^5 haben beide Dimension 15). In dieser Darstellung schreibe G als fünf 3×3-Matrizen M_i:

    G(x₁,…,x₅)=Σ_i M_i x_i.

Der Raum der Bilinearformen auf A_F×X_F hat Dimension 45. Sein generischer Pfad-Auswertungskern 𝒦(v) hat nach Fable §1.1 Dimension 16. Die 15 Formen a×h_i bilden darin den vollen Raum, dessen fünf 3×3-Blöcke alternierend sind. Die Abbildung auf H-wertige äußere Quadriken (Matrixblock ↦ seine Diagonalquadrik) hat genau diesen 15-dimensionalen Raum als Kern. Folglich ist das Quadrikbild von 𝒦(v) die Gerade FQ.

Für a∈A_F betrachte die Form Φ_{a,G}(x,y)=a·(x×Gy) und ihre H-wertige Diagonalquadrik

    q_{a,G}(x)_i = a·(x×M_i x).                         (2)

Angenommen, W_G(v)_t∈⟨n⟩ für alle t, W_G(v)≠0. Dann liegen für jedes a∈n^⊥ die Formen Φ_{a,G} in 𝒦(v), denn die Auswertung ist a·W_G(v)_t=0. Somit liegen die Quadriken (2) für die ganze zweidimensionale Ebene n^⊥ in der eindimensionalen Geraden FQ. Die lineare Abbildung a↦q_{a,G} auf dieser Ebene hat einen nichtnulligen Kernvektor a₀.

**Zwischenschritt (hergeleitet).** Für a₀≠0 gilt q_{a₀,G}=0 genau dann, wenn jede M_i modulo Skalaren nur eine Abbildung mit Bild in ⟨a₀⟩ ist. Zum Nachweis ist basisfrei die Bedingung a₀·(x×M_i x)=0 eine alternierende Diagonalquadrik. Wähle eine Basis mit a₀=e₃ (das dreilineare Determinantenprodukt ändert sich nur um einen gemeinsamen Nichtnullfaktor). Die Bedingung ist dann: [e₃]_× M_i hat symmetrische Matrix mit Null auf der Diagonale. Daraus folgen für M_i die ersten zwei Zeilen (λ_i,0,0) und (0,λ_i,0); die dritte Zeile ist frei. Also M_i=λ_i I+a₀ φ_i mit einer Linearform φ_i. Umgekehrt verschwindet (2) bei genau solchen Matrizen.

Da G∉H(v), ist mindestens eine der Linearformen φ_i nichtnull. Wähle a₁∈n^⊥ unabhängig von a₀. In (2) verschwindet der skalare Teil der M_i; der verbleibende Ausdruck lautet

    q_{a₁,G}(x)_i = det(a₁,x,a₀) · φ_i(x).             (3)

Die erste Linearform in x ist nichtnull (proportional zu n(x)); mindestens eine zweite ist nichtnull. Also ist q_{a₁,G} eine nichtnullige Quadrik aus FQ. Nach (3) hat sie einen gemeinsamen nichtkonstanten Linearfaktor in sämtlichen H-Komponenten. Das widerspricht der **Primitivität von Q**. ∎

**Nachgerechnet:** Gegenkontrolle des Zwischenschritts über F₂ für alle 7 Punkte a₀ und alle 512 Matrizen M, 3.584 Tests. Das Argument oben gilt auch über F; die Rechnung setzt F nicht fälschlich mit F₂ gleich.

**Abgrenzung:** Es genügt nicht, dass die drei Rohzeilen von W_G(v) zusammen Rang≤2 haben. Die Aussage betrifft genau Rang eins (bzw. einen einzigen Normalenpunkt). Ein Beispiel mit zwei Normalen fällt nicht allein über E.

## 3. Konsequenz: h=6 und ein rank-eins-polynomialer Fehlervektor

**Hergeleitet.** Im reinen Fall liegt W(V)⊂K₀⊗P₂(z); generisch ist W(v):V⊗F→K₀⊗F eine lineare Abbildung mit Kern H(v) der Dimension fünf. H ist nach dem Qp-Eingang nicht konstant: h≥6. Bei dim K₀=2 ist h≤7.

Wäre h=7, so wäre W(v) auf K₀⊗F surjektiv. Nach §1 enthält K₀ ein nichtnulliges Ein-Normalen-Feld. Ein Urbild G davon widerspräche Lemma E. Falls K₀ ganz auf nur einer Normalengeraden liegt, fällt sogar jede nichtkonstante Bewegung aus demselben Grund. Es bleiben also **h=6**, genau zwei Nichtnullklassen von U_r, verschiedene feste Normalen N₁,N₂, und keine dritte Nichtnullklasse. Insbesondere sind dim T=3 und das Sechserregister aus `theta-vier` einschlägig; die anfänglich vermutete 6-dimensionale Relationentafel für h=7 wird gar nicht benötigt.

Die Abbildung W(v) hat Rang eins über F. Schreibe über der binären Polynomringbasis der beiden K₀-Felder

    W_G(z) = k₁ f_G(z) + k₂ g_G(z),  f_G,g_G ∈ P₂(z).

Alle 2×2-Minoren dieser Polynomkolonnen sind null, da sie an der generischen Farbe verschwinden. Ziehe aus einer Nichtnullspalte ihren ggT in F₂[z₀,z₁] und erhalte einen primitiven Vektor (s₁,s₂) mit beiden Komponenten nichtnull (sonst hätte die generische Bewegung eine einzige Normale, Lemma E). Die übrigen Spalten sind über dem Quotientenkörper proportional zu ihm. Weil (s₁,s₂) primitiv ist, sind ihre Proportionalitätsfaktoren Polynome (ein gekürzter Nenner müsste beide Komponenten teilen). Homogenität liefert

    W_G(z) = (k₁ s₁(z) + k₂ s₂(z)) p_G(z).             (4)

Hier haben s₁,s₂ denselben Grad D_s, p_G hat Grad 2−D_s. Der binäre lineare Polynomraum G↦p_G hat Kern H₀. Weil h=6 und H(v) nicht konstant, muss die Bilddimension mindestens zwei sein: Bei nur einer Bildgeraden wäre H(v) generisch überall H₀ und sein Koeffizientenspann hätte Dimension fünf. Deshalb D_s≤1.

- **Festes gemeinsames Feld, D_s=0:** s₁=s₂=1. Das Polynomregister ist das von `theta-vier` (c=3 oder 4). An Ω-Stellen mit χ=1 ist N_t genau einer von zwei fest gewählten verschiedenen Normalen N₁,N₂, nicht ein beliebiger Punkt einer Normalenebene.
- **Bewegliches gemeinsames Feld, D_s=1:** Die beiden s_i sind verschiedene Nichtnull-Linearformen (Primitivität über F₂). Der p-Raum ist ganz P₁(z), hat Dimension zwei; c=4. Nach Wahl der inneren Basis darf p₄=z₀ und p₅=z₁ gelten: GL₂(F₂) wirkt transitiv auf geordnete Basen von P₁(z), und seine Determinante ist 1; mit der Gegenänderung der rechten Faktoren bleibt der Zieltensor dasselbe Einsetzen der inneren Identität. Die Relationen T ändern sich dabei nicht. Die beiden s_i laufen weiterhin über alle sechs geordneten Paare verschiedener Linearformen. Für N_t=N_i lautet die erlaubte Fehlerform χ_t N_t s_i p_G, für andere N_t wird χ_t=0 verlangt. Auf Y gilt W=0.

**Hergeleitet (Vollständigkeit):** Diese Fallteilung umfasst auch den Fall, dass beide tatsächlichen K₀-Felder existieren, aber die W-Polynomfamilie nur in deren fester Summe lebt. Man darf h=6 nicht nur deshalb als erledigt behandeln, weil schon der dim-K₀=1-Fall gerechnet wurde. Genau hierfür ist der neue Zweinormalenfilter in §5 erforderlich.

## 4. Bewegliches gemeinsames Feld: vollständiges Register

**Übernommen (Registerprinzip):** `theta-vier` §1.1 Punkte 1,4,6 und `theta-drei` §3.1. Bild X′⊂A⊗V^* hat Dimension 15, T=ann X′ hat Dimension drei. T→A*⊗(V/H(v)) ist generisch bijektiv. Die Projektion von T auf die 3×2 beweglichen Labelkoordinaten ist injektiv; andernfalls gäbe es eine Relation ausschließlich in den konstanten H₀-Zeilen.

**Hergeleitet (angepasste Registerfilter).** Wähle je den kanonischen Vertreter eines 3-Raums Q_T in F₂^(3×2) modulo GL₃(A)×GL₂ der beweglichen Labels. Bei einer festen Relationsbasis sind die vier konstanten Labelspalten Vektoren in F₂⁹. Das Addieren konstanter Generatoren zu beweglichen H-Raum-Ergänzungen (in der dualen Relationsdarstellung) erlaubt, jede konstante Spalte modulo dem Spann der beweglichen Spalten zu wählen. GL₄ des konstanten Kerns normalisiert ihren gemeinsamen Spann; wir nehmen alle Teilräume bis Dimension vier im festen Komplement und füllen mit Nullspalten. So werden alle T bis auf diese Symmetrien erfasst. Äußere Basiswechsel ändern die Normalen; deswegen laufen N₁,N₂ nachher über alle 21 ungeordneten Paare mit beiden Zuordnungen der s_i. Die Normalisierung p=(z₀,z₁) erfolgt unabhängig davon erst durch die freie innere Koordinatenwahl.

Wie in `theta-vier` gelten:
- Injektivität V→Hom(X,A): A*⊗λ⊂T für λ≠0 ist unzulässig.
- k_H=15 genau dann, wenn det M(v)≢0 für M(v)[i][j]=Σ_g T_j[i,g]p_g(v). Hier p_g linear; s_i(v) werden **nicht** in diese Determinante hineingezogen, denn (4) hat generisch dieselbe Kernhyperbene wie p(v).
- Das Potential B*=36−Σ_R rk T(R)+rk span_R T(R) ist mindestens B=27. Das ist auch Fable Lemma P: dim P=29−u=27; W=0 auf Y impliziert b_s=R⊗η_s und P liegt im Potential. Die sieben Fano-Punktquadriken R⊗R haben genau die eine Summenrelation; damit gilt die Formel für B*.

**Nachgerechnet (`src/moving_final.cpp`, `moving_base.cpp`).** Aufbau wie die ursprüngliche Registerroutine von `theta-vier`, jedoch mit p=(z₀,z₁) und den beiden s-Faktoren am jeweiligen Normalenpunkt in den Produktgleichungen. Auf jedem der 63 linken Typen wird der erlaubte Raum der rechten Faktoren (b₀,b₁,χ) durch die linearen Gleichungen T(b₀)=T(b₁)=0 und

    ℓ(z)×G_g ρ(z) = χ N s_i(z) p_g(z)  falls N=N_i,
    ℓ(z)×G_g ρ(z) = 0                  sonst

exakt bestimmt. Dann gemeinsamer Zielspanntest aller 45 Basisrichtungen (τ(A⊗X′)). Die Rolle eines Normalentyps wird nicht mit einer einzelnen verwendeten Faktorstelle verwechselt: alle erlaubten rechten Richtungen werden in den universellen Spann aufgenommen. Ein zu kleiner Spann ist damit ein Ausschluss.

| Stufe | Anzahl |
|---|---:|
| Q_T-Räume / Bahnen | 1.395 / 11 |
| Relationentafeln T | 573.163 |
| injektive V | 573.162 |
| B*≥27 | 151 |
| det≢0 | 140 |
| je T: 21 Normalenpaare × 6 s-Zuordnungen | 126 |
| Modelle insgesamt | 17.640 |
| volle Zielspannen | **0** |

Histogramm der Dimension des Schnitts von erlaubtem Produktspann mit dem Zielspann (39,40,41,42,43,44): (3546,6771,5070,2031,216,6). Maximum 44. Keine Tabelle mit Rang 45; die Referenzausgaben enthalten getrennt beide vollständigen Bahnteile, einschließlich 24 deterministischer Prüfstichproben. Kein Zufallsfilter.

## 5. Festes gemeinsames Feld: Zweinormalenmasken und Formenklassen

### 5.1 Kopplung und erste Filter

**Übernommen:** `theta-vier` §1.2 liefert die 228 vollständigen Grundmodelle h=6 mit einem festen Fehlerfeld, det≢0, B*≥25 und voller Zielspanne. Sie liegen als 228 Zeilen in Fables `fable-m15-q-merkmal/ref/models.txt`. Genau diese Liste ist Eingang, keine Stichprobe eines größeren Restes. Für den hier nötigen Fall B*≥27 bleiben 60 Modelle.

**Nachgerechnet (`src/twomask.cpp` mit `twomask_base.cpp`).** Prüfe jedes der 21 Paare verschiedener Normalen N₁,N₂. Der universelle Span lässt χ=1 nur an diesen zwei Normalen zu, χ=0 überall. 1.260 Tests ergeben 90 volle Zielspannen an 30 Grundmodellen. Die Liste `ref/twomask.txt` nennt jede Maske genau. Alle Grundmodelle gehören zu zwei Tafeln mit B*=28:

| c | T (Bits i·6+g) | Grundmodelle | Normalenpaarmasken |
|---|---|---:|---:|
| 4 | {32,1024,65536} | 6 | 18 |
| 3 | {16,512,32768} | 24 | 72 |

Die Normalenpaare sind in beiden Tafeln (2,4), (2,6), (4,6), also jede Zweierauswahl in N₀=0. Die Grundmodelle mit B*=27 fallen bereits hier. Kein Modell mit drei aktiven Normalen wird als mögliche Zweierkern-Lage gezählt.

### 5.2 Warum Fables Formenklassen auch für dim K₀=2 gelten

**Hergeleitet aus Fable P/Z und (4), D_s=0.** Auf Y ist W_G=0 für alle G∈V. Deshalb haben die reinen Labeltensoren die Punktform R²⊗η, η∈L_R=ker T(R). Der potentielle Spann B* hat Rang 28. Der tatsächliche P hat Rang 29−u=27 und wird durch solche reinen Tensoren aufgespannt. Somit ist P eine Hyperbene von B*, die sich aus ihren reinen Punktkernelementen aufspannt.

Der gesamte binäre Raum 𝒵=P^⊥ hat Dimension 18. Die Formen a×G liegen in 𝒵, weil sie auf allen Y-Pfaden verschwinden. Ihre Dimension ist 18−σ, wobei σ die Koszul-Syzygienzahl von T ist (`qmerk` rechnet σ=1 in allen 90 Masken nach). Also gibt es genau eine zusätzliche Formklasse modulo diesem alternierenden Teil. Äquivalent hat P₁T Dimension 9−σ=8 im 36-dimensionalen quadratischen Labelraum. Die zwei Tafeln haben 28+8=36, also repräsentiert jede nichtnullige Hyperbenenform auf B* genau eine zusätzliche Quadrikklasse modulo P₁T.

**Wichtig (hergeleitet):** Die Formel für diese Klasse braucht nicht dim K₀=1. Weil der bewegte Fehler (4) ein einziges festes gemeinsames Feld k₁+k₂ benutzt und dessen zwei verschiedenen Normalen auf den zwei nichtleeren Stellenklassen vorkommen, spannen die drei binären Zeilen (χN)_l den ganzen zweidimensionalen U_r auf: Die Indikatorzeilen der beiden Klassen sind unabhängig, die zwei Normalen ebenfalls. Nach Satz Z muss daher für jedes Φ∈𝒵 ein festes n(z)∈A⊗P₂(z) existieren mit

    Ψ(Φ)_t(z) = χ_t (n(z)·N_t).                        (5)

Für die beiden gewählten unabhängigen Normalen sind dies pro Koeffizient zwei frei wählbare Bits; insgesamt 4³=64 Möglichkeiten. Die neue Modellaussage beschränkt, **welche** Normalen vorkommen, nicht die zulässigen n(z). Dies rechtfertigt den unveränderten gemeinsamen Merkmalswerttest von Fable, nun mit zwei statt drei möglichen aktiven Normalen.

### 5.3 Vollständige Formenklassen und Ergebnis

**Hergeleitet (Abdeckung, angelehnt an Fable §2.2).** Eine Hyperbenenform auf B* ist gegeben durch θ_R∈V/T(R), deren Werte auf der Relation aller sieben Punktquadriken kompatibel sind. Schreibe T_Σ=span_R T(R), ν=#{R : θ_R≠0 in V/T(R)}, r′=dim span_R(θ_R mod T_Σ). Der Spann sämtlicher reinen Richtungen in ihrem Kern hat Dimension B*−ν+r′ (Summenabbildung der sieben Punktkerne, die durch die einzige Relation korrigiert wird). Er ist genau eine Hyperebene, wenn ν=r′+1. Dies ist die in Fables `ThetaEnum` gezählte Klasse. Die dort benutzten GL(H₀)-Wechsel und Verschiebungen des freien beweglichen Labels um konstante Labels verändern die Formfamilie p_G nicht und wirken nur auf die Labels, also **nicht** auf die expliziten Normalenmasken. Die Orbitreduktion bleibt deshalb gültig. Für jede Form θ wählt man eine quadratische Hebung q; alle anderen Hebungen unterscheiden sich nur modulo P₁T bzw. durch alternierende Bilinearformen, die gleichfalls in 𝒵 liegen. Es genügt, für eine repräsentative Hebung alle Werte (5) zu testen.

**Nachgerechnet (`src/qmerk_final.cpp`).** Der Code stammt aus Fables `qmerk.cpp`, unverändert bis auf Einlesen der expliziten Zweinormalenmaske, χ=0 außerhalb der Maske und maskenspezifische Ausgabe. Für jede der 90 Masken vollständige Formklassenaufzählung mit allen 64 gemeinsamen n-Werten. Für die zwei Tafeln bestätigen die unabhängigen Kombinationszählungen die Bahnsumme von jeweils 3.898.579 bei 544 bzw. 4.678 Vertretern. Dies prüft die Anzahlen der Orbitzerlegung, nicht eine neue unabhängige Herleitung von Fables Satz Z.

| Tafel | Masken | Vertreter je Maske | Klasse-Masken-Tests | volle Zielspannen |
|---|---:|---:|---:|---:|
| c=4 | 18 | 544 | 9.792 | 0 |
| c=3 | 72 | 4.678 | 336.816 | 0 |
| **Gesamt** | **90** | | **346.608** | **0** |

In jedem der 90 Fälle ist die höchste mögliche Zielspanne höchstens 44. Die Referenzen `ref/q0.txt` und `ref/q1.txt` geben alle Masken, Zählungen und Histogramme an. Keine Formklasse mit Zielspann 45 bleibt. Ein zusätzliches Polarrangkriterium ist **nicht** Teil dieses Rechnerschlusses; die Primitivität von Q wird nur im Handargument §2 benutzt.

**Hergeleitet (Schluss).** §1–3 reduzieren jedes Verfahren der verlangten Zeile mit dim K₀=2 vollständig auf die beiden Sechserfälle; §4 und §5 schließen beide aus. Damit bleibt in dieser Teilzeile kein Modell. Das Ergebnis gilt relativ zu den Rahmen- und Registereingängen, nicht als neue selbständige Aussage, dass R₂(15)=75.

## 6. Nebenfrage u=3, dim K₀=2

**Hergeleitet (Teilsatz für 15.10 (3,1,2) und (3,2,1)).** Dieselbe Ein-Normalen-Barriere schließt auch bei u=3 den h=7-Fall aus, wenn dim K₀=2. Dazu muss man zeigen, dass K₀ eine Ein-Normalen-Richtung enthält. Wähle drei unabhängige vorkommende Supportlabels ε₁,ε₂,ε₃ und normiere sie zur Basis von F₂³. Wie in (1) sind die erlaubten Normalenwerte pro Label null oder eine Gerade. Wenn höchstens zwei der drei Basislabel einen nichtnulligen erlaubten Wert besitzen, bedeutet dim K₀=2 bereits zwei unabhängige Freiheitsgrade, die jeweils nur einen der beiden Basiswerte benutzen; ein solches Feld hat Bildrang eins.

Sind alle drei Normalen N_i nichtnull, wird ein Feld durch die drei binären Skalare c_i vor N_i bestimmt. Dim K₀=2 bedeutet, dass es in diesen Koordinaten genau eine unabhängige lineare Gleichung gibt. Hat die Gleichung Gewicht höchstens zwei, so ist mindestens eine Koordinate frei und ihr Einheitsfeld hat Bildrang eins. Hat sie Gewicht drei, muss wenigstens eine zusätzliche Supportbedingung diese Gleichung erzwingen. Es kann nur das Label (1,1,1) sein, denn die Gleichung enthält alle drei Skalare mit Nichtnullkoeffizienten. Die drei N_i müssen in A/L_{111} dasselbe Nichtnullbild haben (die dortige Quotientenabbildung hat Rang eins und Kern c₁+c₂+c₃=0). Da L_{111} null oder eine Gerade ist, enthält die betreffende Nebenklasse höchstens zwei binäre Vektoren; also sind zwei N_i gleich. Das Feld mit genau diesen zwei Koeffizienten gleich eins liegt im Kern und hat Bildrang eins. Damit existiert immer eine Ein-Normalen-Richtung. Bei h=7 wäre W(v) surjektiv auf K₀⊗F; Lemma E gibt den Widerspruch.

**Nachgerechnet:** Alle 3.359.232 normalisierten Supportlagen für u=3, davon 10.220 mit dim K₀=2, haben wie verlangt wenigstens eine Ein-Normalen-Richtung. Die Rechnung ist durch `check.py` reproduzierbar. Sie ersetzt nicht die obige Herleitung.

**Hängestelle der Nebenfrage:** Es bleibt h=6. Bei u=3 müssen die nichtnulligen Fehlerfelder nicht nur auf zwei Normalen wirken, und der tatsächlich benutzte gemeinsame Merkmalsraum U_r kann eine dritte Zeile enthalten. Daher kann das 64-Werte-Register aus §5 nicht ohne neue Aufzählung übernommen werden. Fables §4 H2′ benennt genau dieses Problem. Ich behaupte keinen Ausschluss der beiden u=3-Zeilen. Die vollständige Nebenregisterrechnung für u=3 fällt nicht unter den hier abgeschlossenen Hauptteil.

## 7. Prüfer, Abgleich, Gegenproben und Abbruch

**Nachgerechnet.** Anhang `chatgpt-m15-k0-zwei-pruefer.zip`. Der Lauf ist POSIX-sh, Standardbibliothek Python und C++17; ohne Solver, Netz oder Fremdpakete. Die beigefügten Referenzen sind komplette deterministische Registerausgaben der überlebenden Grundmodelle und Masken, sowie die Zählungen/Histogramme der vollständigen Formtests (die Restregister sind leer). Alle Ausgaben werden verglichen.

Die Prüfschritte:
1. `twomask` liest die 228 übernommenen Grundmodelle und prüft die Zweinormalenpaare mit dem vollständigen Zielspannschnitt.
2. `moving` erzeugt das frische bewegliche h=6-Register (zwei Prozesse mit fester disjunkter Bahnteilung). 1.395 Q-Räume in 11 Bahnen, 17.640 Modelle nach Filtern, keine vollen Zielspannen. Die 24 Stichproben umfassen jede 1024. Entscheidung der beiden Teile sowie alle mit Schnittdimension 44 in dieser Rechnung.
3. `qmerk` testet die 90 Zweinormalenmasken, 346.608 Formklassen-Vertreter über sämtliche 64 n-Werte je Klasse; zwei disjunkte Teilläufe. Kein Zufallsfilter, keine Auswahl einzelner Faktorkandidaten.
4. Orbitabdeckung der zwei Formtafeln: `cover` zählt die Bahnlängen und unabhängig die Hyperbenenfunktionale (je 3.898.579). `sample` erzeugt drei konkrete Formproben.
5. **Gegenprobe A**: `check.py` hat eigene Rang- und Kernrechnungen, parametrisiert die Rechten auf einer Basis von X′ (15+15 Variablen plus χ), und verwendet 180 Produktkoordinaten statt 216. Unabhängiger Abgleich aller 24 beweglichen Prüfstichproben sowie der drei Formproben über jeweils alle 64 Werte von n(z); maximale Zielspannen 43,43,44. Zusätzlich 704 Supporttypen, 3.584 Matrix-Punkt-Paare und die optionale Supportklassifikation u=3.
6. **Gegenprobe B, absichtlich verfälschte Bedingung**: Der falsche Wegfall des J₂-Tauschs in ρ ergibt beim ersten festen Zweinormalenmodell Zielspanne 28 statt 45 und wird vom unabhängigen Prüfer erkannt.
7. **Gegenprobe C, falsches Weglassen der Normalenbeschränkung**: Am gleichen ersten Grundmodell hat Fables originaler Test ohne Zweinormalenmaske 227 von 544 Formklassen mit voller Zielspanne; mit jeder Zweinormalenmaske null. Die vollständige Kontrollausgabe liegt vor. Damit ist der Ausschluss nicht eine bloße Wiederholung von Fables vorherigem eindimensionalen K₀-Resultat.

**Aufruf:** `PYTHONSAFEPATH=1 sh run.sh` aus beliebigem Arbeitsverzeichnis. Der vollständige Lauf beendet sich mit Code 0 nur bei Übereinstimmung aller Referenzen. Die zwei vorherigen stärkeren Registereintrittsbedingungen sind als übernommene mathematische Aussagen gekennzeichnet; die 228 alten Modelle werden übernommen, nicht erneut erzeugt. Die bewegliche Variante wird vollständig neu erzeugt. Die Quellfassungen von `sext15.cpp` und `qmerk.cpp` sind zur Nachvollziehbarkeit der Anpassungen beigelegt.

**Abbruch:** Drei Ansätze (Trägerstruktur/Ein-Normalen-Lemma; neue bewegliche Zweifeld-Aufzählung und Zweinormalenfilter; Fables Formenklassen über denselben U_r). Der Hauptfall ist damit relativ zu seinen Eingängen ausgeschlossen. Keine neue Faktorliste einer Länge 74, keine Folgerung auf die anderen Profilzweige. Nebenfrage teilweise wie §6, keine weitere Registeraufzählung. Fremdmodell-Anfragen 0, Subagenten 0.

**Voller Nachlauf:** aus `/tmp` mit `PYTHONSAFEPATH=1` und CPU-Affinität auf zwei Kerne (0,1), `sh run.sh`: **25,684 Sekunden** Wandzeit, 31,348 s CPU user, 1,195 s CPU sys; Rückgabecode 0. `verified-run.txt` und `verified-time.txt` stehen im ZIP.
