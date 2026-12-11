Außerhalb der Stufen, ungeprüft, kein Status.

# Das sl₂-Netz: exakte Sekantenbilanz im beidseitigen Split-Fall

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter Lesestand [`26ff657b7c9d281c6bbc9415590783e4d2ab8851`](https://github.com/Justus42/matmul-rank-n2m/tree/26ff657b7c9d281c6bbc9415590783e4d2ab8851). Auftrag [`auftrag-chatgpt-sl2-netz.md`](https://github.com/Justus42/matmul-rank-n2m/blob/26ff657b7c9d281c6bbc9415590783e4d2ab8851/erkundung/steigung-fuenf/auftrag-chatgpt-sl2-netz.md), Blob `70b75988b3304f617be06fbf61008fd04e4d8456`. Keine Repo-Änderung, kein Lean.

Gelesene Auftragsbasis unter `erkundung/steigung-fuenf/`: `chatgpt-m2-kreuzraum.md` (Herleitungen und bisherige Kontrollzahlen), `chatgpt-moonshot-hasse-paarraum.md` (§1 und zum Zahlenabgleich die LP-Zeilen aus Anhang A), `pruefung-m2-m3-gemini.md` (§§2,5,9), `claude/fable-m3-stoerung.md` (§§3–4 sowie zur Notationskontrolle §§0–2), `begleitchat-m2-sl2-pruefung.py` (ganz). Zusätzlich zur Abgrenzung des anderen Netzes und der bekannten Paarzerlegung: `chatgpt-netzkorang.md`, `chatgpt-gegenlesung-fable-paarzerlegung.md` (§3). Zum Zahlenabgleich `begleitchat-lp-kappe-c.py`; für die HK-Kontrollen die vier JSON-Verfahren HK5–HK8 aus `verfahren/`; HK3 und HK4 nach der im M2-Bericht dokumentierten Konstruktion. Keine neue Literatur- oder Neuheitsrecherche, keine unabhängige Prüfung der übernommenen Lean-Kette oder des M3-Störsatzes.

**hergeleitet (Prosa)** — Im beidseitig exakten Fall Δ_A=Δ_B=0 gilt für jeden nichtnulligen spurfreien Netzpunkt M, ausdrücklich auch auf der nilpotenten Konik und in Charakteristik 2,

$$\boxed{\operatorname{rk}D_M=3m-\ell-\tfrac12 z(M),\qquad z(M)=\#\{t:A_tMB_t=0\}.}\tag{SN}$$

Dabei ist jede Sekante mit einer geraden Multiplizität 2d_e belegt. Hinter (SN) steht eine direkte Zerlegung des Ausgaberaums modulo die Kernfunktionale in Sekantenstücke. Auf jedem Stück faktorisiert der ganze spurfreie Kreuzoperator durch die eine Sekantengleichung. Dies ist mehr als die generische Kappe k×≤g_A: (SN) beschreibt nichtgenerische Rangabfälle exakt und bleibt bei Δ=0 inhaltlich nichttrivial.

**gerechnet (Programm)** — Für HK3–HK8 über F₂, F₃, F₅ bestehen sämtliche 306 projektiven Netzpunkte die Formel (SN). Die vollständigen Brent-Gleichungen der 18 Verfahren wurden dabei erneut modular geprüft. Code und unveränderte Rohausgabe stehen im Anhang.

**offen** — Die exakte Sekantenformel liefert weder ℓ≤m noch den Ausschluss der Minimalindizes 2–4 des anderen Lift-Büschels. Ein extensiver abstrakter linearer Zeuge bei r/m=44/9 erfüllt die Sekantenformel, alle linearen Brent-Kontraktionen des Netzes und beide abstrakten Split-Inversen. Er erfüllt nicht die geforderte äußere Tensorfaktorisierung und ist ausdrücklich kein Gegenverfahren. Der Durchgang endet gemäß Abbruchregel an dieser Lücke.

## 1. Teilfrage 1 — Struktur (Kurzfassung)

**hergeleitet (Prosa)** — Setze V=K³⊗K^m, c_t∈V* als Ausgabe-Koeffizientenfunktional, E:V→K^r mit (Ev)_t=c_t(v), C_raw=ker Eᵀ. Es gelten die vollständigen Brent-Kontraktionen D_M E=tr(M)I_V für M∈gl₂. Schreibe c=r−3m=dim C_raw; E ist injektiv. Für M∈sl₂ liegt im D_Mᵀ in C_raw. In Koordinaten M=[[x,y],[z,−x]] lautet die Konik x²+yz=0. (Hier ist z eine Projektivkoordinate, nicht die Nullspaltenzahl z(M).)

Für einen (1,1)-Term A_t=x_t α_t, B_t=β_t y_t mit Zeile α_t und Spalte β_t sind die beiden Endpunkte a=ker α_t und b=Kβ_t in P¹. Seine Nullgerade α_t M β_t=0 schneidet die nilpotente Konik M=u wᵀ, wu=0, genau in a,b (mit Multiplizität). Fallen sie zusammen, ist es die Tangente. Bei (1,2) bzw. (2,1) gibt es genau den zu a bzw. b gehörenden Nullpunkt; bei (2,2) keinen. Im beidseitig exakten Fall liefert die Diagonalblockgleichung α_tβ_t·c_t(x_t⊗y_t)=1; also gibt es keine Tangenten und keine gemischten Typen.

Allgemein, für Z(M)={t:D_M e_t=0}, ist

$$k(M):=c-\operatorname{rk}D_M\ \ge\ |Z(M)|-3m+\operatorname{rk}(c_t:t\notin Z(M)).\tag{1}$$

Denn im D_Mᵀ liegt in C_raw∩K^{Z(M)^c}. Soll k(M)≤δ gelten, darf die Zahl der Nullspalten somit höchstens δ plus den Rangverlust der verbleibenden Ausgaben betragen. Für nichtskalare invertierbare spurfreie M ist nach Körpererweiterung und projektiver Skalierung M zu J konjugiert (auch im nichtskalaren Jordanfall bei 2=0). M2.1 samt der dort bewiesenen Inklusion P_A∩P_B⊂S× liefert schärfer

$$|Z(M)|\le2k(M)\le |Z(M)|+\Delta_A+\Delta_B.\tag{2}$$

Insbesondere dürfen bei k(M)≤δ höchstens 2δ Sekantenspalten durch einen solchen Punkt gehen. Das ist keine untere Schranke für ℓ. Die generische Konik-Kappe k≤g_A aus der Lesenotiz darf nicht an Sonderpunkten eingesetzt werden. (2) wird im positiven Defekt nicht auf nilpotente Punkte oder das skalare I in Charakteristik 2 ausgedehnt.

**hergeleitet (Prosa)** — Die B-seitige Familie ist dieselbe Konik: Nach Transposition des Produkts ist (B_tᵀ N A_tᵀ)ᵀ=A_t Nᵀ B_t; N↦Nᵀ erhält Spur und Determinante. In den Hasse-Koordinaten M(s)=[[-s,1],[-s²,s]] entspricht die Transposition einer projektiven Umparametrisierung der Konik. Die Ableitung ist [[−1,0],[−2s,1]], Determinante −1. Bei 2=0 ist dies I und spurfrei; [I] ist der Nukleus der glatten Konik (alle Tangenten x²+yz=0 gehen durch [1,0,0]), kein Konikpunkt. Keine echte Sekante enthält ihn. Daher folgt aus (SN) im beidseitig exakten Fall rk D_I=c, auch bei 2=0. Die Konjugationsbahn von J enthält das skalare I nicht; dieser Sonderfall benötigt den folgenden direkten Beweis.

## 2. Teilfrage 2 — Exakte Sekantenformel und ihre Grenze

### 2.1 Beweis im beidseitig exakten Split

**übernommen (Quelle)** — M2 §1: die beiden Split-Abbildungen L_A,L_B besitzen dieselbe Ausgabeeinbettung R, nach Quotientieren der jeweiligen lokalen Kerne gilt L_iR=I. Bei Δ_i=0 gilt auch RL_i=I in den jeweiligen Split-Koordinaten. Setze Ω={Typ (2,2)}, Y={Typ (1,1)}, ℓ=|Ω|, r=6m−ℓ. Die volle Paarraumdimension aus Fable (Z) und M2 ist null. Die folgenden Ableitungen verwenden nur die exakten Split-Inversen; keine Behauptung über positive Δ, Hasse-Störungen oder neue Lean-Sätze.

**hergeleitet (Prosa)** — Identifiziere V mit 3×m-Matrizen. Schreibe c_s(v)=tr(C_s v), C_s∈K^{m×3}. Definiere X=∩_{ω∈Ω}ker c_ω. Die Ω-Kernblockgleichungen sind B_t C_ω A_t=δ_{ωt}I₂ für t,ω∈Ω. Sie folgen aus RL_A=I; insbesondere sind die c_ω unabhängig (für eine Relation multipliziere links mit B_t und rechts mit A_t). Somit dim X=3m−ℓ=c. Für s∈Y setze v_s=x_s⊗y_s mit A_s=x_sα_s, B_s=β_s y_s. Aus der Ω-Y-Blockorthogonalität folgt c_ω(v_s)=0 für alle ω, also v_s∈X. Die Y-Spalten β_s⊗v_s bilden eine Basis von K²⊗X: Sie sind unabhängig als Teil der exakten A-Split-Basis, liegen in K²⊗X und haben die Anzahl |Y|=6m−2ℓ=2dim X. Insbesondere spannen die v_s ganz X. Die Y-Funktionale c_s|X spannen X* (E injektiv und c_ω|X=0).

Für s,t∈Y lauten die beiden Split-Dualitätsgleichungen, nach Wahl der genannten Rang-eins-Faktoren,

$$ (\alpha_s\beta_t)c_s(v_t)=\delta_{st},\qquad (\alpha_t\beta_s)c_s(v_t)=\delta_{st}.\tag{3}$$

Die zweite Gleichung benutzt ausdrücklich den B-Split. Für s=t sind die Endpunkte a_s=ker α_s und b_s=Kβ_s verschieden. Bei s≠t mit c_s(v_t)≠0 folgt zwingend a_s=b_t und a_t=b_s. Mithin sind die v_s und c_s|X nach ungeordneten Endpunktpaaren e={a,b} blockorthogonal. Setze

$$X_e=\operatorname{span}\{v_s:\{a_s,b_s\}=e\},\qquad d_e=\dim X_e.$$

Es gilt X=⊕_e X_e: Die Räume spannen X; in einer Relation zwischen den Stückvektoren kann man mit allen c_s eines Stückes paaren, die auf allen anderen Stücken verschwinden. Weil alle c_s|X zusammen X* aufspannen, verschwindet jeder einzelne Stückvektor. Die beiden Orientierungen (a,b) und (b,a) innerhalb e liefern Spalten β_s⊗v_s in zwei verschiedenen inneren Richtungen. Aus der Y-Basis von K²⊗X folgt, dass beide Orientierungen jeweils eine Basis von X_e liefern. Also hat jede Sekante genau 2d_e Spalten. Dies ist die hier benötigte Version der bereits bekannten Paarzerlegung, nun direkt aus der gemeinsamen Split-Normalform. Die beiden Basen eines Stückes müssen nicht übereinstimmen.

**hergeleitet (Prosa)** — Sei l_e(M) eine nichtnullige Linearform auf sl₂ für die Sekante e. In der Basis aus den beiden Endpunktgeraden hat ein spurfreies M Diagonale (p,−p); die Nullbedingung α_s M β_s=0 bedeutet für beide Orientierungen p=0. Es gilt folglich für die Y-Spalten D_M e_s=α_s M β_s·v_s. Ist l_e(M)≠0, so spannen sie X_e, andernfalls verschwinden sie alle.

Der wesentliche Schritt betrifft **sämtliche Ω-Spalten gleichzeitig**. Für t∈Ω, s∈Y folgt aus den beiden Split-Inversen

$$\alpha_s B_t C_s A_t=0,\qquad B_t C_s A_t\beta_s=0.\tag{4}$$

Schreibe Q_{ts}=B_t C_s A_t. In der inneren Basis (a_s,b_s) ist Q_{ts} deshalb eine Matrix diag(λ,0): Bild in ker α_s=a_s, Kern enthält b_s. Daher

$$c_s(A_t M B_t)=\operatorname{tr}(M Q_{ts})=\lambda p.$$

Für M∈sl₂ ist dieser Ausdruck ein skalares Vielfaches von l_e(M). Das gilt auch bei 2=0. Außerdem liegt A_t M B_t in X: c_ω davon ist δ_{ωt}tr M=0. Die Funktionale c_s|X mit s aus e spannen X_e*, weil die anderen Stückfunktionale auf X_e verschwinden und alle c_s|X zusammen X* aufspannen. Ist l_e(M)=0, muss also die X_e-Komponente jeder Ω-Spalte null sein. Da die Y-Spalten alle anderen X_e bereits aufspannen, folgt die exakte Bildidentität

$$\boxed{\operatorname{im}D_M=\bigoplus_{e:l_e(M)\ne0}X_e.}\tag{5}$$

Für t∈Ω sind A_t injektiv und B_t surjektiv, also A_t M B_t≠0 bei M≠0. Damit ist z(M)=2Σ_{e:l_e(M)=0}d_e. Aus (5) folgt (SN), einschließlich sämtlicher nilpotenter und sonstiger nichtgenerischer Punkte. Die Rechnung verwendet keine generische Rangannahme, keine Division durch das Körperelement 2 und keine Additivität über überlappende lokale Träger. Die Halbierung in (SN) ist nur eine Dimensionsrechnung über ganzen Zahlen.

**hergeleitet (Prosa)** — Noch genauer: Für die Projektion π_e:X→X_e gibt es einen festen Vektor w_{et}∈X_e mit π_e(A_t M B_t)=l_e(M)w_{et} für alle spurfreien M. Der ganze Ω-Teil des Netzes faktorisiert somit nach den Sekantenzeilen. Auf der generischen Konik, außerhalb ihrer endlich vielen belegten Endpunkte, hat dessen Kern in K^ℓ die konstante Form ∩_e ker W_e, W_e=(w_{et})_t. Das ist eine Aussage über den Kreuzoperator, nicht über die Minimalindizes des Lift-Büschels M^E_f aus M3. Keine Gleichsetzung dieser beiden Kerne wird vorgenommen.

### 2.2 Verträglichkeit mit HK3–HK8

**gerechnet (Programm)** — Vollständige Projektivpunktaufzählung über F₂, F₃, F₅; pro Verfahren jeweils 7,13,31 Punkte. Alle 36m² Brent-Koeffizienten jedes HK-Verfahrens wurden geprüft, dann die vier Termtypen, die echten Sekantenmultiplizitäten und die Formel 2k(M)=z(M) für jeden Punkt. HK3 ist der erste Dreierblock von HK6, HK4 die aus dem M2-Bericht bekannte Konstruktion mit modular neu bestimmten Ausgaben, die übrigen stammen aus den vier HK-JSON-Dateien. Die Kontrollen sind keine unabhängigen Zufallsstichproben. Die d_e sind in allen drei Körpern gleich:

| m | ℓ | c=3m−ℓ | Sekantenstückdimensionen d_e (sortiert) |
|---:|---:|---:|---|
|3|3|6|2,2,2|
|4|4|8|2,2,4|
|5|5|10|3,3,4|
|6|6|12|4,4,4|
|7|7|14|4,4,6|
|8|8|16|4,4,8|

**hergeleitet (Prosa)** — Beispiel HK5: Die drei belegten Sekanten bilden ein Dreieck. Ein Punkt auf der Sekante des vierdimensionalen Stücks, aber auf keiner anderen, hat k=4 und Rang 6. Genau diese Art Entartung erklärt die Standardbasis-Messung am J aus M2; sie hat nichts mit generischem Konik-Rangabfall zu tun. Der Rangabfall an den drei Eckpunkten (auf der Konik) ist 6,7,7. Die Aussage, der Rangabfall auf der Konik sei höchstens g_A, ist ausschließlich generisch richtig, nicht punktweise. Die Kontrolle bei 2=0 enthält den Nukleus [I], dessen Rang c ist.

### 2.3 Extensiver abstrakter Zeuge: Warum die Sekantenbilanz allein nicht bis ℓ≤m führt

**hergeleitet (Prosa)** — Es lässt sich sogar ein ganzes abstraktes Netz konstruieren, das (SN), die vollständigen *linearen* Brent-Kontraktionen und die gemeinsame Split-Inversenbilanz erfüllt, ohne die gesuchte Längenkappe zu erfüllen. Das trennt die linearen Netzinformationen von der zusätzlich notwendigen Tensorfaktorisierung der Kernspalten. Es ist kein tatsächlicher exakter Blockkern und kein Verfahren.

Wähle eine positive ganze Zahl h und die Zahlen

$$m=9h,\quad r=44h,\quad \ell=10h,\quad c=17h,\quad \Delta_A=\Delta_B=0,$$

$$n_{11}=34h,\quad n_{12}=n_{21}=0,\quad n_{22}=10h.$$

Nehme drei verschiedene Punkte von P¹(K), beispielsweise die Geraden von (1,0), (0,1), (1,1), und die drei Sekanten e dazwischen. Wähle Stückräume X_e der Dimensionen 5h,6h,6h, mit X=⊕X_e. Setze abstrakt V=X⊕Q, Q=K^ℓ mit Basis q_1,…,q_ℓ. Damit dim V=27h=3m. Für jedes e normiere die beiden orientierten Rang-eins-Formen f_e(M)=α_e M β_e und f'_e(M)=α'_e M β'_e so, dass α_eβ_e=α'_eβ'_e=1. In der Basis der beiden Endpunkte sind dies die beiden Diagonaleinträge; also f_e+f'_e=tr M auf gl₂. Auf sl₂ bilden die drei f_e eine Basis des Dualraums: Auswertung an den drei Konikpunkten ergibt, nach Zuordnung zur gegenüberliegenden Sekante, eine invertierbare Diagonalmatrix. Das gilt auch über F₂.

Für jedes e wähle eine Basis v_{ei}, i=1,…,d_e, und für jeden t=1,…,ℓ einen nichtnulligen Vektor w_{et}∈X_e. Man kann sogar die zyklische Basisliste w_{et}=v_{e,1+((t−1) mod d_e)} nehmen, so dass jeder W_e vollen Zeilenrang d_e besitzt. Schreibe w_{et}=Σ_i w_{eit}v_{ei}.

Definiere abstrakte Spaltenabbildungen F_j:gl₂→V (also jeweils vier Koeffizientenvektoren), und die zugehörigen c_j∈V*, wie folgt:

- Y: Für jedes (e,i) zwei Terme mit F_{ei,+}(M)=f_e(M)v_{ei} und F_{ei,−}(M)=f'_e(M)v_{ei}. Die Funktionale sind c_{ei,+}=v_{ei}^*−Σ_t w_{eit}q_t^* und c_{ei,−}=v_{ei}^*. Hier sind alle Basisdualen durch null auf den übrigen Stücken fortgesetzt.
- Ω: Für t=1,…,ℓ setze F_t(M)=tr(M)q_t+Σ_e f_e(M)w_{et}, c_t=q_t^*.

Dann gilt **exakt für alle M∈gl₂**

$$\sum_j F_j(M)c_j=\operatorname{tr}(M)I_V.\tag{6}$$

Beweis: Auf X addieren sich die beiden Orientierungen zu (f_e+f'_e)I_{X_e}=tr(M)I_{X_e}. Auf q_t geben die Y-Terme −Σ_e f_e(M)w_{et}, was genau den X-Anteil des t-ten Ω-Terms aufhebt. Der verbleibende Anteil ist tr(M)q_t. Also gelten alle vier linearen Brent-Kontraktionen durch Auswertung auf den Matrixeinheiten.

Auch die abstrakten Split-Inversen sind exakt: Setze v_{j,ab}=F_j(E_{ab}), und bilde L_A,L_B nach M2 (2) mit diesen vier Vektoren, R aus den c_j. Aus (6) folgt L_AR=L_BR=I auf V². Beide lokalen Abbildungen besitzen bei Y Rang eins (da F_j(M)=α M β·v_{ei}); bei Ω Rang zwei, denn modulo X liefert F_t(E_{ab})=δ_{ab}q_t. Die quotientierten Zwischenräume haben in beiden Fällen Dimension r+ℓ=6m. Damit sind die beiden quotientierten Split-Abbildungen invers, wie beim exakten Split.

Für spurfreies M liegen alle F_j(M) in X; auf dem Stück e sind sämtliche Spalten durch f_e(M) teilbar. Y spannt jedes nichtverschwindende Stück. Ω hat keine Nullspalten für M≠0, denn die drei f_e sind unabhängig und alle w_{et} sind ungleich null. Also gelten (5), (SN), gerade Sekantenmultiplizitäten und sämtliche projektiven Rangabfallformeln. Der generische Rang ist c, insbesondere auch generisch auf der Konik. Der Rang des gesamten Ω-Netzes als gemeinsame Abbildung in die drei Stücke muss hierfür nicht klein gewählt werden. Alle Bedingungen sind mit ℓ=10h>9h=m verträglich. Auf der Konik an den drei Eckpunkten beträgt der Rang 5h,6h,6h (die jeweiligen nichtinzidenten Stücke).

**hergeleitet (Prosa)** — Der Zeuge ist auch als reine Zahlenergänzung der A-seitigen Relaxation bei Δ_A=0 möglich. In der Skalierung m=9h setze x=4h, v=3h, h*=h, n=3h, s=0, L=17h, δ_T=h; alle übrigen LP-Variablen aus Anhang A des Hasse-Berichts null. Hier ist h der Skalierungsparameter und nicht der Name der Codevariablen `h` für h*. Einsetzen in DIM1, DIM2 und n=s+v ergibt die Gleichheiten; insbesondere 5s=27h−32h+5h=0. LPQ lautet 18h≤17h+h, `new-kernel` ebenso 18h≤17h+h, `L-dimS` hat Gleichheit. Die übrigen Zeilen in diesem Anhang sind null oder folgen aus 0≤h, n=3h, L=17h; insbesondere sind auch alle drei Hasse-Zeilen gleich null und die δ_T-Kappen eingehalten. `ell` in jenem Code ist die GA-Schlupfvariable und nicht die Ω-Anzahl hier. Das ist der charakteristikfreie Relaxationswert mit zugelassenem Diagonalverlust (nicht das odd-LP mit δ_T=0). Der Wert 44/9 stimmt mit dem übernommenen Lauf in Lesenotiz §9 überein. Kein neues LP wurde ausgeführt; die Verifikation dieses Punkts erfolgt durch Einsetzen, nicht durch Optimierung. Das ist keine Behauptung, dass dieser Zahlenpunkt alle außerhalb des LP bekannten exakten Split-Ausschlüsse erfüllt.

**offen** — Die fehlende Bedingung lässt sich am Zeugen scharf lokalisieren. Für wirkliche Ω-Terme muss F_t(M)=A_t M B_t mit A_t∈K^{3×2}, B_t∈K^{2×m} gelten. Insbesondere müssen die vier Koeffizientenvektoren v_{t,ab} in einer gemeinsamen äußeren Tensorstruktur aus zwei A-Spalten und zwei B-Zeilen entstehen. Auf der Konik müssen die nichtnulligen F_t(M) sogar Rang-eins-Matrizen sein, und außerhalb der Konik Rang zwei. Die abstrakte Konstruktion beweist weder diese Faktorisierung noch die Existenz eines gemeinsamen äußeren 3×m-Raums mit dieser Eigenschaft; auch die echten Lift-Operatoren T,N und die Minimalindizes werden nicht realisiert. Die y- und x-Faktoren der Y-Stücke wurden im Modell lediglich als abstrakte Vektoren geführt. Die linear-kontrahierte Brent-Identität (6) ist daher nicht die vollständige Aussage, dass es eine Zerlegung in tatsächliche A⊗B⊗C-Terme gibt.

Damit ist präzise erklärt, warum sich aus der bloßen Sekantenanordnung samt ihren exakten linearen Rangbedingungen keine Längenkappe ℓ≤m ableiten lässt: Selbst bei Δ=0 bleiben alle diese linearen Bedingungen im Verhältnis r/m=44/9 realisierbar. Ein neuer Satz müsste die äußere Faktorisierung in die gemeinsame Stückzerlegung (5) einbringen oder einen bewiesenen Zusammenhang zu den Minimalindizes des anderen Lift-Büschels herstellen. Insbesondere reicht es nicht, die generische Nullität des Kreuzoperators nochmals durch Δ zu bezahlen. Die Identität (5) ist ein nichttrivialer Strukturfilter, aber keine neue untere Schranke für die verlangten Ausgabegrößen und keine obere Schranke für ℓ. Der Auftrag endet hier; kein weiterer lokaler LP-Schnitt, keine einseitige Δ_B-Schranke und kein neuer Angriff auf T,N.

## Anhang — Code und unveränderte Rohausgabe

**gerechnet (Programm)** — Ausgeführt im JavaScript-Tool mit den GitHub-Dateiabrufen am fixierten Commit; reine exakte modulare Ganzzahlrechnung (alle auftretenden Zahlen im exakt darstellbaren Integerbereich von JavaScript). Die Funktion `hk4` rekonstruiert die 20 Produkte nach der bereits im M2-Bericht benutzten HK4-Konstruktion und löst die Ausgabekoeffizienten modular. Das Skript benötigt die GitHub-Connector-Funktion `tools.mcp__GitHub__fetch_file` und die Ausgabe-Funktion `text` der Ausführungsumgebung. Es wurde nicht als eigenständige lokale Node-Datei ausgeführt.

```javascript
const ref="26ff657b7c9d281c6bbc9415590783e4d2ab8851",repo="Justus42/matmul-rank-n2m";
const load=async m=>JSON.parse((await tools.mcp__GitHub__fetch_file({repository_full_name:repo,path:`verfahren/3x2x${m}-r${5*m}-hk71.json`,ref})).result.content).products.map(t=>[t.u,t.v,t.w].map(M=>M.map(a=>a.map(Number))));
const all=await Promise.all([5,6,7,8].map(load)),h3=all[1].slice(0,15).map(([A,B,C])=>[A,B.map(r=>r.slice(0,3)),C.map(r=>r.slice(0,3))]);
const ar=n=>Array.from({length:n},(_,i)=>i),mod=(x,p)=>(x%p+p)%p;
function rref(rows,p,ncol=rows[0]?.length||0){let a=rows.map(r=>r.map(x=>mod(x,p))),k=0;for(let j=0;j<ncol&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]!==0);if(i<0)continue;[a[k],a[i]]=[a[i],a[k]];let t=1;while(mod(t*a[k][j],p)!==1)t++;a[k]=a[k].map(x=>mod(x*t,p));for(i=0;i<a.length;i++)if(i!==k&&a[i][j]){let t=a[i][j];a[i]=a[i].map((x,l)=>mod(x-t*a[k][l],p))}k++}return [k,a]}
const rank=(rows,p)=>rref(rows,p)[0];
function hk4(p){const M=[[1,0,0],[0,1,0],[0,0,1],[1,1,1]],uv=[];const u=(r,v)=>r.map(x=>v.map(y=>x*y));const v=(x,y)=>[x,y].map(o=>ar(4).map(i=>o[i]||0));const add=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j]));for(let k=0;k<4;k++){let r=M[k];if(k%2===0){uv.push([u(r,[0,1]),v({[k]:1},{[k]:1})],[u(r,[1,-1]),v({[k]:1},{})])}else{uv.push([u(r,[1,-1]),v({},{[k]:1})],[u(r,[1,0]),v({[k]:1},{[k]:1})])}}
for(let a=0;a<4;a++){let b=(a+1)%4,r=M[a],s=M[b],d=r.map((x,i)=>x-s[i]);if(a%2===0){uv.push([add(u(r,[0,1]),u(s,[-1,0])),v({[a]:1},{[b]:-1})],[u(d,[0,1]),v({},{[a]:1,[b]:1})],[u(d,[1,0]),v({[a]:1,[b]:1},{})])}else{uv.push([u(d,[0,1]),v({},{[a]:1,[b]:-1})],[u(d,[1,0]),v({[a]:1,[b]:-1},{})],[add(u(r,[1,0]),u(s,[0,-1])),v({[b]:1},{[a]:1})])}}
let aug=[];for(let i of ar(3))for(let a of ar(2))for(let b of ar(2))for(let j of ar(4))aug.push(uv.map(([A,B])=>A[i][a]*B[b][j]).concat(ar(12).map(k=>+(a===b&&k===4*i+j))));let [k,R]=rref(aug,p,20);if(k!==20)throw Error("HK4 rank");return uv.map(([A,B],t)=>[A,B,ar(3).map(i=>R[t].slice(20+4*i,24+4*i))])}
function test(m,T,p){let r=T.length,N=3*m,c=r-N,Y=[],O=[],groups={};const proj=v=>{let i=v.find(x=>mod(x,p));let j=1;while(mod(i*j,p)!==1)j++;return v.map(x=>mod(x*j,p)).join(",")};
for(let i of ar(3))for(let a of ar(2))for(let b of ar(2))for(let j of ar(m))for(let k of ar(N)){let s=T.reduce((s,[A,B,C])=>s+A[i][a]*B[b][j]*C[Math.floor(k/m)][k%m],0);if(mod(s-(+(a===b&&k===i*m+j)),p))throw Error("Brent")}
for(let [A,B,C] of T){let a=rank(A,p),b=rank(B,p);if(a!==b)throw Error("mixed");if(a===2){O.push([A,B,C]);continue}let al=A.find(row=>row.some(x=>mod(x,p))),be=ar(m).map(j=>[B[0][j],B[1][j]]).find(row=>row.some(x=>mod(x,p))),a0=proj([-al[1],al[0]]),b0=proj(be);if(a0===b0)throw Error("tangent");let e=[a0,b0].sort().join("|");groups[e]=(groups[e]||0)+1;Y.push([A,B,C])}
if(O.length!==m||Y.length!==4*m||Object.values(groups).some(n=>n%2))throw Error("split");
const pts=[];for(let y of ar(p))for(let z of ar(p))pts.push([1,y,z]);for(let z of ar(p))pts.push([0,1,z]);pts.push([0,0,1]);
let hist={},nhist={};for(let [x,y,z] of pts){let M=[[x,y],[z,-x]];let D=T.map(([A,B])=>A.flatMap(row=>ar(m).map(j=>mod(row[0]*(x*B[0][j]+y*B[1][j])+row[1]*(z*B[0][j]-x*B[1][j]),p))));let zc=D.filter(v=>v.every(x=>x===0)).length,rho=rank(D,p),k=c-rho;if(2*k!==zc)throw Error("rank law");hist[k]=(hist[k]||0)+1;if(mod(-x*x-y*z,p)===0)nhist[k]=(nhist[k]||0)+1}
text(`HK${m} F${p} Brent=${36*m*m} pairdims=${Object.values(groups).map(n=>n/2).sort((a,b)=>a-b).join(",")} points=${pts.length} k_hist=${JSON.stringify(hist)} conic=${JSON.stringify(nhist)}`)}
for(let p of [2,3,5])for(let m=3;m<=8;m++)test(m,m===3?h3:m===4?hk4(p):all[m-5],p)
```

**Unveränderte Rohausgabe:**

```text
HK3 F2 Brent=324 pairdims=2,2,2 points=7 k_hist={"0":1,"2":3,"4":3} conic={"4":3}
HK4 F2 Brent=576 pairdims=2,2,4 points=7 k_hist={"0":1,"2":2,"4":2,"6":2} conic={"4":1,"6":2}
HK5 F2 Brent=900 pairdims=3,3,4 points=7 k_hist={"0":1,"3":2,"4":1,"6":1,"7":2} conic={"6":1,"7":2}
HK6 F2 Brent=1296 pairdims=4,4,4 points=7 k_hist={"0":1,"4":3,"8":3} conic={"8":3}
HK7 F2 Brent=1764 pairdims=4,4,6 points=7 k_hist={"0":1,"4":2,"6":1,"8":1,"10":2} conic={"8":1,"10":2}
HK8 F2 Brent=2304 pairdims=4,4,8 points=7 k_hist={"0":1,"4":2,"8":2,"12":2} conic={"8":1,"12":2}
HK3 F3 Brent=324 pairdims=2,2,2 points=13 k_hist={"0":4,"2":6,"4":3} conic={"0":1,"4":3}
HK4 F3 Brent=576 pairdims=2,2,4 points=13 k_hist={"0":4,"2":4,"4":3,"6":2} conic={"0":1,"4":1,"6":2}
HK5 F3 Brent=900 pairdims=3,3,4 points=13 k_hist={"0":4,"3":4,"4":2,"6":1,"7":2} conic={"0":1,"6":1,"7":2}
HK6 F3 Brent=1296 pairdims=4,4,4 points=13 k_hist={"0":4,"4":6,"8":3} conic={"0":1,"8":3}
HK7 F3 Brent=1764 pairdims=4,4,6 points=13 k_hist={"0":4,"4":4,"6":2,"8":1,"10":2} conic={"0":1,"8":1,"10":2}
HK8 F3 Brent=2304 pairdims=4,4,8 points=13 k_hist={"0":4,"4":4,"8":3,"12":2} conic={"0":1,"8":1,"12":2}
HK3 F5 Brent=324 pairdims=2,2,2 points=31 k_hist={"0":16,"2":12,"4":3} conic={"0":3,"4":3}
HK4 F5 Brent=576 pairdims=2,2,4 points=31 k_hist={"0":16,"2":8,"4":5,"6":2} conic={"0":3,"4":1,"6":2}
HK5 F5 Brent=900 pairdims=3,3,4 points=31 k_hist={"0":16,"3":8,"4":4,"6":1,"7":2} conic={"0":3,"6":1,"7":2}
HK6 F5 Brent=1296 pairdims=4,4,4 points=31 k_hist={"0":16,"4":12,"8":3} conic={"0":3,"8":3}
HK7 F5 Brent=1764 pairdims=4,4,6 points=31 k_hist={"0":16,"4":8,"6":4,"8":1,"10":2} conic={"0":3,"8":1,"10":2}
HK8 F5 Brent=2304 pairdims=4,4,8 points=31 k_hist={"0":16,"4":8,"8":5,"12":2} conic={"0":3,"8":1,"12":2}
```

**Steigungszeile (offen):** Kein neuer Steigungsgewinn. Mit der bisherigen Buchhaltung bleibt die allgemeine Vergleichsschranke 354/73≈4,849315; im beidseitig exakten Split wird die bisherige skalare 44/9-Hürde durch (SN) und die lineare Sekantenbilanz nicht überwunden. Der Durchgang ist beendet.
