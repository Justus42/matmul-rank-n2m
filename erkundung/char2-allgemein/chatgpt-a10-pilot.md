Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — Gegenlesung des Dreipunkt-Lemmas und Ausschluss des regulären Pilot-Charts

**hergeleitet (Prosa)** — Ergebnis: Fables Dreipunkt-Lemma trägt einschließlich des Vorzeichens und gilt auch im Zweig D=Fk. Der in Fable §6.3 vorgeschlagene reguläre Dreipunkt-Chart ist leer, sofern die übernommenen Eingänge aus AF und der Arbeit über A₁₀ gelten. Hierzu ist keine große Gröbnerbasis nötig. Zwei neue geometrische Filter schließen jede mehrfach belegte Rohgerade aus. Danach bleiben 98 Inzidenztypen bis auf Umnummerierung der Y-Punkte; die vollständige Enumeration der notwendigen lokalen Steigungsgleichheiten lässt von ihnen keinen einzigen Typ übrig. Diese Enumeration benötigt nicht einmal die Schranke m_β≤13. Der Ausschluss betrifft beide Defekthaushalte, aber nur den nachfolgend ausdrücklich abgegrenzten Pilot-Chart.

| Kontrollpunkt | Urteil | Ergebnis |
|---|---|---|
| 1 — Dreipunkt-Lemma | trägt | Beide Defekte; Wurzeln −s_j/t_j, −s_k/t_k |
| 2 — Pilot-Chart | trägt mit Korrektur | 69 bzw. 54 geometrische Koordinaten; tatsächliche Steigungswerte und FE sind davon zu unterscheiden |
| 3 — Vorstufe | erreicht | Keine doppelte Rohgerade möglich; 98 einfache Inzidenztypen, 0 überlebende Steigungstypen |
| 4 — Pilot-System | erreicht für die leere Restliste | Kein großes Ideal erforderlich; zusätzlicher lauffähiger Chartgenerator im Anhang, Singular-Ausführung nicht kontrolliert |
| 5 — kleiner Testlauf | erreicht | Kombinatorischer Gesamtlauf und kleines exaktes Einheitszertifikat; kein großer Gröbnerlauf |

## 0. Quellen, Rahmen und Grenzen

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`52d50d60758da9a9236c1dc17502dbc6cab9a5c8`](https://github.com/Justus42/matmul-rank-n2m/commit/52d50d60758da9a9236c1dc17502dbc6cab9a5c8). Ausschließlich folgende Dateien wurden abgerufen; die Blob-SHAs wurden am angegebenen Commit abgeglichen:

| Quelle | Blob-SHA |
|---|---|
| [`erkundung/char2-allgemein/auftrag-chatgpt-a10-pilot.md`](https://github.com/Justus42/matmul-rank-n2m/blob/52d50d60758da9a9236c1dc17502dbc6cab9a5c8/erkundung/char2-allgemein/auftrag-chatgpt-a10-pilot.md) | `fb89b8465bfca9b7923d5fc9a958cc740e5f4326` |
| [`erkundung/char2-allgemein/chatgpt-a10-ungerade.md`](https://github.com/Justus42/matmul-rank-n2m/blob/52d50d60758da9a9236c1dc17502dbc6cab9a5c8/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), kurz U | `e0714ccc05e7097d8700db7cd1e0c80eb884828a` |
| [`erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md`](https://github.com/Justus42/matmul-rank-n2m/blob/52d50d60758da9a9236c1dc17502dbc6cab9a5c8/erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md), kurz F | `e809c7c4ee0aa03d8ae3d6f4b570b7696b81c6de` |
| [`erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`](https://github.com/Justus42/matmul-rank-n2m/blob/52d50d60758da9a9236c1dc17502dbc6cab9a5c8/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), §§2–4, 8, kurz AF | `8ff42f23bb5a88fdf1d750a7d03d31bca3ee5eea` |
| [`versuche/V-Q2-kleinstfall-strassen-bloecke.md`](https://github.com/Justus42/matmul-rank-n2m/blob/52d50d60758da9a9236c1dc17502dbc6cab9a5c8/versuche/V-Q2-kleinstfall-strassen-bloecke.md) | `8c3f1f9d25c25564b06e00d08fa6e9bf09df05c9` |

**übernommen (Quelle)** — Rahmen ausschließlich A₁₀, SC/FE, 2≠0. Aus U und AF: |Ω|=11, |Y|=38, E=F³⊗F¹⁰, dim V=19, V=⊕_P X_P, dim ker π₀=9, T,N blocktreu, und AF (26) (die projizierten Ω-z spannen jeden X_P). Die elf Klassen b_ω⊗q_ω+V sind eine Basis von E/V; ihr Koszulanteil hat Rang neun. Die gemischten Relationen sind (F_i,−ℓ_i), ℓ₁=X₁, ℓ₂=X₂, κ=X₂F₁−X₁F₂, P_*=(1,0,0), κ(P_*)=0. Beide Defekthaushalte (u_Ω,dim D)=(8,1),(9,0) und das Spektralbudget U (13)–(17) werden als Eingänge benutzt. Diese älteren Eingänge werden nicht erneut vollständig geprüft.

**übernommen (Quelle)** — Der Strassen-Vermerk V-Q2 betrifft einen anderen Hebel (δ-Lemma für Paarraum und Brent-Fehler). In den dortigen 22 Läufen ist H=0. Fables Anhang C kontrolliert an vier kleinen echten Verfahren die Blockmechanik und die Vorzeichen, nicht die H-Produktstruktur von A₁₀. Der folgende Ausschluss verwendet deshalb keine Übertragung dieser Stichproben auf A₁₀.

**hergeleitet (Prosa)** — Alle mathematischen Schritte unten gelten in einem gemeinsamen Körper F; nötigenfalls darf zur Koordinatenwahl der algebraische Abschluss verwendet werden. Die Vorstufe arbeitet nur mit ganzen Indizes, Vereinigungen und Gleichheiten und ist nicht auf GF(p)-Punkte beschränkt. Keine Repository-Änderung, kein Lean. Die ausdrücklich gesperrten Dateien wurden nicht geöffnet.

## 1. Kontrollpunkt 1 — Dreipunkt-Lemma

### 1.1 Träger und Kollinearität unabhängig vom Defekt

**hergeleitet (Prosa)** — Fixiere ω und unterdrücke den Index. Sei Λ=span(a,b), dim Λ=2, a₀=1. Nach AF (10),(13),(19) gibt es die Linearform G auf Λ mit G(a)=x, G(b)=−y. Schreibe φ(v)=(v⊗h,G(v)), h≠0. Dann

\[
 M(s,t)z=(s^2I+stT+t^2N)z=(sa+tb)\otimes\varphi(sa+tb).
 \tag{P1}
\]

**hergeleitet (Prosa)** — Sei S_z={P:pr_P z≠0}. Wegen Blocktreue haben alle drei Koeffizienten von M(s,t)z Träger in S_z. Kontrahiere den H-Faktor mit einer Linearform θ mit θ(h)=1 und lasse den Ergänzungsteil weg. Die drei Koeffizienten werden zu a⊗a, a⊗b+b⊗a, b⊗b. Sie sind unabhängig und liegen im Spann der P⊗P für P∈S_z. Daher |S_z|≥3. Bei Gleichheit ist

\[
 \operatorname{span}\{P_i\otimes P_i:i=1,2,3\}=\operatorname{Sym}^2\Lambda
 \tag{P2}
\]

**hergeleitet (Prosa)** — in der Realisierung als symmetrische Tensoren (hier 2≠0). Kontraktion mit jeder Λ annihilierenden Linearform im ersten Faktor zeigt λ(P_i)P_i=0, also P_i∈Λ. Dies benutzt D überhaupt nicht. Insbesondere ergibt sich auch bei D=Fk im Dreipunktfall A_{n_ω}z_ω=0; der Skalar s_ω in U (20) ist null. Ein Dreipunktträger mit Nichtinzidenz ist unmöglich.

### 1.2 Blockanteile und Eigenwerte

**hergeleitet (Prosa)** — Schreibe P_i=s_i a+t_i b. Wegen FE ist [a] kein Y-Punkt, also t_i≠0. Verschiedene Punkte liefern s_jt_k−t_js_k≠0. Definiere λ_j(sa+tb)=st_j−ts_j und

\[
 g_i(s,t)=\frac{\lambda_j(sa+tb)\lambda_k(sa+tb)}{\lambda_j(P_i)\lambda_k(P_i)},\qquad \{i,j,k\}=\{1,2,3\}.
\]

**hergeleitet (Prosa)** — Die P_i⊗P_i sind eine Basis von Sym²Λ; die Koeffizienten der Entwicklung von v⊗v sind gerade die g_i, da die drei binären Quadriken bei den drei Basisvektoren die Kroneckerwerte haben. Setze ζ_i=P_i⊗φ(P_i). Schreibe den i-ten Blockanteil von (P1) als P_i⊗(P_i⊗h_i(s,t),x_i(s,t)). Aus dem H-Teil folgt durch (P2) h_i=g_i h. Der Ergänzungsteil von v⊗φ(v) ist ebenfalls die Summe der g_i-maligen Ergänzungsteile von ζ_i, weil G linear ist.

**hergeleitet (Prosa)** — Bei P_i≠P_* bestimmt eine nichtnullige ℓ_j(P_i) durch AF (21) die Ergänzung x_i aus h_i; also x_i=g_iG(P_i). Falls ein Trägerpunkt P_* ist, gilt dies für die zwei übrigen und aus der Summengleichung auch für P_*, da P_*≠0. Damit M_{P_i}(s,t)pr_{P_i}z=g_i(s,t)ζ_i. Bei (1,0) folgt pr_{P_i}z=g_i(1,0)ζ_i mit g_i(1,0)≠0. Insbesondere liegt ζ_i tatsächlich in X_{P_i}, auch wenn d_{P_i}=1.

\[
 \boxed{M_{P_i}(s,t)\zeta_i=
 (s-\tfrac{s_j}{t_j}t)(s-\tfrac{s_k}{t_k}t)\zeta_i.}
 \tag{P3}
\]

**hergeleitet (Prosa)** — Die Vorzeichen sind zwingend: mit β_j=−s_j/t_j und β_k=−s_k/t_k ist T_{P_i}ζ_i=(β_j+β_k)ζ_i und N_{P_i}ζ_i=β_jβ_kζ_i. Der Spektraloperator ist M(−β,1)=β²I−βT+N. Auf ζ_i ergibt er (β−β_j)(β−β_k)ζ_i. Die Begleitmatrix hat folglich die Eigenwerte β_j,β_k, nicht die positiven Quotienten s_j/t_j. Beide Wurzeln sind verschieden. Das stimmt mit AF (22),(23) und F (K4) überein.

**hergeleitet (Prosa)** — Urteil 1: **trägt**, einschließlich D=Fk und des Sonderfalls P_i=P_*. Der nachfolgende Pilot verwendet den Sonderfall P_* nicht. Die Aussage „Y-Steigungen am Punkt sind die Rahmenparameter der beiden anderen Punkte“ ist richtungsbezogen: an einem Zweierblock können zwei verschiedene Paare vorkommen.

## 2. Kontrollpunkt 2 — Teilchart und Koordinaten

**übernommen (Quelle)** — Definition des Piloten nach F §6.3: alle elf Ω-z haben genau drei Trägerpunkte; alle Y-Punkte sind regulär (P≠P_*, κ(P)≠0); keine Ω-Rohgerade geht durch P_*; genau zehn Y-Punkte, davon neun Zweierblöcke und ein Einerblock. Das ist 9·2+1=19. Der Einerblock wird später mit 0 bezeichnet.

**hergeleitet (Prosa)** — Dieser Teilchart ist zulässig im Sinn einer Einschränkung des exakten Problems AF §3.3 und U §4.1. Die Regulärbedingung setzt X_P=V_P an jedem Zweierblock. An einem Einerblock bleibt nur eine Richtung. Ein Teilchart kann selbstverständlich leer sein. Er darf nicht mit der gesamten Überdeckung verwechselt werden. Nach (P3) und AF (26) sind die Operatoren durch die jeweiligen gemeinsamen Eigenrichtungen bestimmt; eine Basis aus solchen Richtungen liefert auf jeder Richtung zwei verschiedene Begleitmatrix-Eigenwerte, daher eine Eigenbasis des ganzen Blocks. Die Operatorvariablen und die zusätzlichen Grassmannvariablen sind eliminierbar. Der Rang 19 der zusammengesetzten Blockbasen und der Θ-Rang 11 bleiben nötig. Die lokale Verträglichkeit der Wurzelpaare ist nicht automatisch, sondern der Gegenstand der Vorstufe.

### 2.1 Zählung und tatsächliche Eichung

**hergeleitet (Prosa)** — 27 Koeffizienten von κ (drei Kubiken ohne X₀³), zehn projektive Y-Punkte mit je zwei Koordinaten, elf projektive h-Richtungen mit je zwei Koordinaten: 27+20+22=69. Diese Zahl gilt vor der Ausnutzung der h-Gleichheitsklassen; jede zusammengelegte h-Richtung spart weitere zwei Koordinaten. Die 44 binären Koeffizientengleichungen κ|_{L_ω}·h_ω=0 und die elf Kollinearitäten sind korrekt gezählt. Abhängigkeit zwischen Gleichungen ist nicht ausgeschlossen; Gleichungszahlen sind keine Dimensionsabschätzung.

**hergeleitet (Prosa)** — Die sechs linken Eichparameter können auf projektiven Karten wirklich verwendet werden, sofern ein solcher Pilot vorläge. U §2.5 zeigt, dass die Projektion von V∞=ker π₀ auf die Summe der Blöcke einer beliebigen Geraden surjektiv ist. Damit ist die Summe ihrer Blockdimensionen höchstens neun. Also gibt es mindestens drei verschiedene Richtungen der neun Zweierpunkte aus P_* (pro Gerade höchstens vier Zweierpunkte). Es gibt drei Y-Punkte auf drei verschiedenen P_*-Geraden, die nicht kollinear sind: Andernfalls lägen, durch Vergleich mit zwei Punkten auf zwei anderen P_*-Geraden, alle Y-Punkte auf derselben Geraden, im Widerspruch zu 19>9. Zusammen mit P_* bilden diese drei Punkte einen projektiven Rahmen. PGL₃ mit festem P_* kann die drei Punkte z.B. auf (1,1,0),(1,0,1),(1,1,1) legen. Die Spanne von ℓ₁,ℓ₂ bleibt dabei erhalten und kann erneut auf X₁,X₂ normiert werden.

**hergeleitet (Prosa)** — Für die neun rechten Eichparameter: Nach dem unten separat hergeleiteten Lemma G1 gibt es höchstens zwei Ω-Stellen je projektiver h-Richtung, somit mindestens sechs verschiedene h-Richtungen. Der Koszulrang neun impliziert, dass für jede zweidimensionale H-Ebene mindestens drei Ω-Stellen h außerhalb dieser Ebene haben (Projektion des Koszulraumes in F³⊗(H/Ebene)). Es gibt also mindestens zwei verschiedene h-Richtungen außerhalb jeder solchen Ebene. Damit enthalten die projektiven h-Punkte einen projektiven Rahmen: Falls drei auf einer Geraden liegen, wähle zwei weitere außerhalb und zwei der drei auf der Geraden so, dass keiner auf der Verbindungsgeraden der äußeren Punkte liegt. Falls keine drei kollinear sind, genügen beliebige vier. Eine PGL₃(H)-Eichung fixiert vier h-Punkte und spart acht Koordinaten. Die verbleibende Skalierung des Ergänzungskanals skaliert κ und kann einen gewählten nichtnulligen κ-Koeffizienten auf 1 setzen. Das spart eine weitere Koordinate. Somit 69−6−8−1=54 auf den entsprechenden endlichen Rahmen- und Koeffizientencharts.

**hergeleitet (Prosa)** — Dabei ist zwischen homogenen projektiven Karten und der gemeinsamen affinen SC/FE-Karte zu unterscheiden. Eine vorab festgelegte PGL-Eichung lässt nicht notwendigerweise alle übrigen P₀≠0. Für die geometrische Suche darf man pro Punkt einen projektiven Pivot wählen; für die endgültige Normalisierung der α-Rahmen wählt man anschließend wieder eine gemeinsame generische affine Karte. Nicht zulässig wäre, ohne Überdeckung eine bestimmte Dreier- oder Viererwahl der Rahmen oder einen bestimmten κ-Koeffizienten als nichtnull vorauszusetzen.

### 2.2 Präzisierung der Stufentrennung

**hergeleitet (Prosa)** — Die 69 bzw. 54 zählen den geometrischen Teil, nicht die vollständige algebraische Realisierungsfrage für einen verbleibenden Steigungstyp. Sind nur Gleichheiten/Ungleichheiten der Steigungen vorgegeben, müssen die verschiedenen globalen β-Werte noch gewählt werden. Auf jeder Rohgeraden bestimmen ihre drei verschiedenen Werte eine eindeutige projektive Koordinate; das bestimmt (a,b) bis auf einen gemeinsamen Skalar, da P↦−s/t gilt. Das ermöglicht die Elimination der separaten fünf Ω-Rahmenkoordinaten, macht aber FE an den übrigen Y-Punkten oder bei mehrfachen Ω-a-Fasern nicht automatisch. Auch u_Ω und die Koränge δ_β hängen von den tatsächlichen Rahmen ab. Die Θ-Klasse dagegen ist bei Umparametrisierung der Geraden bis auf den nichtnulligen Determinantenfaktor unverändert (siehe G2 unten).

**hergeleitet (Prosa)** — U/F zählen 141 als 27+77+21+16; das ist ein korrektes oberes Budget der alten Parametrisierung (zehn Y-Punkte, eine zusätzliche Grassmannkoordinate am Einerblock). Die 102=69+33 ergeben sich, wenn man elf unabhängige projektive Geradenkoordinaten mit jeweils drei Parametern zulässt. Nach Festlegung eines globalen Gleichheitsmusters mit b verschiedenen Werten benötigt man stattdessen höchstens 69+b bzw. 54+b, b≤16 aus U (17). Der geometrische 54-Koordinaten-Chart ist also nicht allein hinreichend für die Existenz eines vollständigen Rahmens. FE, Paar-Rang, exakte Koränge und die Rankonstruktion bleiben bei einem geometrischen Treffer zu prüfen.

**hergeleitet (Prosa)** — Urteil 2: **trägt mit Korrektur** in genau diesem Sinn. Die Block- und Operator-Elimination trägt. Der geometrische Parameteretat stimmt auf geeigneten Karten; die wirklichen Steigungswerte und die abschließenden Prüfungen sind davon zu unterscheiden.

## 3. Kontrollpunkt 3 — Neue Vorfilter und vollständige kombinatorische Enumeration

### 3.1 G1: Kein gemeinsamer h-Kern und höchstens zwei verschiedene Rohgeraden je h

**hergeleitet (Prosa)** — Für h∈F³ setze f_h=κ·h. Behauptung im Piloten:

\[
 h\ne0\quad\Longrightarrow\quad f_h\not\equiv0.\tag{G1a}
\]

**hergeleitet (Prosa)** — Denn f_h=0 würde X₂(F₁·h)=X₁(F₂·h) als Polynomidentität bedeuten. Da X₁,X₂ teilerfremd sind, existierte eine globale lineare Form G_h mit F_i·h=ℓ_i G_h. Dann läge ζ(P,h)=P⊗(P⊗h,G_h(P)) für jeden der neun regulären Zweierpunkte in V_P=X_P. Diese neun Vektoren sind nichtnullig und wegen der direkten Blockzerlegung unabhängig. Andererseits liegen alle im Bild der linearen Abbildung auf symmetrischen Tensoren, die P⊗P auf ζ(P,h) schickt. Deren Definitionsraum hat Dimension sechs. Widerspruch 9>6. Das Argument benötigt weder den Wert von u_Ω noch die Spektralsummen.

**hergeleitet (Prosa)** — Folglich hat f_h als nichtnullige homogene Kubik höchstens drei verschiedene lineare Faktoren. Drei verschiedene Ω-Rohgeraden L₁,L₂,L₃ mit demselben projektiven h würden f_h proportional zu deren drei Geradengleichungen machen. Keine der Geraden geht durch P_*, aber f_h(P_*)=0. Das ist unmöglich. Allgemeiner gilt:

\[
 \boxed{\bigcap_{i=1}^{3}\{h:\kappa|_{L_i}\cdot h=0\}=0
 \quad\text{für drei verschiedene Rohgeraden des Piloten}.}\tag{G1b}
\]

**hergeleitet (Prosa)** — Hier darf h beliebig sein, nicht nur eine der ausgewählten Ω-Richtungen. Diese stärkere Form wird bei mehrfachen Geraden gebraucht. Der Ausschluss nutzt wesentlich die Bedingung, dass keine Ω-Gerade durch P_* geht.

### 3.2 G2: Θ-Lift an einem festen Punkt und lokale Kapazität

**hergeleitet (Prosa)** — Schreibe [v] für die Klasse in E/V. Für eine Rohgerade L mit h und der zugehörigen linearen Form G_L ist die Abbildung v↦φ_L(v)=(v⊗h,G_L(v)) linear auf Λ_L. Wegen AF (13),(19) liegt v⊗φ_L(v) in V für jedes v∈Λ_L. Durch Polarisation liegen auch v⊗φ_L(w)+w⊗φ_L(v) in V. Deshalb ist die Klasse

\[
 [w\otimes\varphi_L(v)]
\]

**hergeleitet (Prosa)** — alternierend in den beiden Geradenkoordinaten v,w und ändert sich bei einem Basiswechsel auf Λ_L genau um dessen Determinantenfaktor. Insbesondere können wir zur Berechnung der Θ-Klasse jeden beliebigen Punkt P∈L als ersten Basisvektor wählen. Für P≠P_* definiert ein ℓ_i(P)≠0 die lineare Abbildung

\[
 G_P(h)=\frac{F_i(P)\cdot h}{\ell_i(P)}\quad(h\in\ker\kappa(P)),
 \qquad \phi_P(h)=(P\otimes h,G_P(h)).
\]

**hergeleitet (Prosa)** — Diese Definition ist auf ker κ(P) unabhängig von der Wahl des nichtnulligen ℓ_i, und P⊗φ_P(h)∈V. Für alle Ω-Stellen mit markiertem Punkt P ist ihre Θ-Klasse daher bis auf einen nichtnulligen Faktor das Bild von

\[
 (F^3/FP)\otimes H_P\longrightarrow E/V,\quad
 \bar Q\otimes h\longmapsto[Q\otimes\phi_P(h)],
 \tag{G2}
\]

**hergeleitet (Prosa)** — wobei H_P der Spann ihrer h-Richtungen ist. Die Abbildung ist wohldefiniert, weil P⊗φ_P(h) in V liegt. Nach (P3), AF (26) und Regularität ist dim H_P=d_P (die Abbildung h↦ζ(P,h) ist injektiv und spannt X_P). Da alle elf Θ-Klassen unabhängig sind, folgt für den Inzidenzgrad e_P, also die Anzahl markierter Ω-Stellen am Punkt, nicht bloß die Anzahl verschiedener Geraden:

\[
 \boxed{d_P\le e_P\le2d_P.}\tag{G2a}
\]

**hergeleitet (Prosa)** — Insbesondere haben die neun Zweierpunkte Grad 2,3 oder 4 und der Einerpunkt Grad 1 oder 2. Zwei Ω-Stellen auf derselben Rohgeraden mit proportionalem h würden wegen des Determinantenfaktors proportionale Θ-Klassen haben. Sie sind also verboten. Zusammen mit G1b gibt es in der gesamten Liste höchstens zwei Ω-Stellen pro projektiver h-Klasse. Bei elf Stellen sind das höchstens fünf Zweierklassen.

### 3.3 G3: Mehrfach belegte Rohgeraden haben denselben Dreipunktträger; maximal zwei Ω-Stellen

**hergeleitet (Prosa)** — Fixiere eine Ω-Rohgerade L mit h. Für jeden regulären Zweierpunkt P auf L liegt ζ(P,h)=P⊗φ_L(P) in V_P=X_P. Zugleich liegt ζ(P,h) im Spann der drei ζ_i aus (P3): Die Abbildung v↦v⊗φ_L(v) ist quadratisch, und auf der projektiven Geraden genügen die drei verschiedenen markierten Punkte für ihre lineare Spannentwicklung. Wegen der direkten Blocksumme muss P also zu diesen drei markierten Punkten gehören. Jede Rohgerade enthält folglich genau die Zweierpunkte, die sie markiert, und höchstens drei davon. Falls es zwei sind, muss der dritte markierte Punkt der einzige Einerblock sein. Sind es drei, ist kein Einerblock markiert. Somit haben zwei Ω-Stellen mit derselben Rohgeraden notwendig dieselbe Dreiermenge.

**hergeleitet (Prosa)** — Für festes L ist die Θ-Klasse linear in h nach Wahl einer festen Geradenbasis (G2). Alle h dieser Geraden liegen in ker κ(P) an einem markierten regulären Punkt, also in einer Ebene. Daher höchstens zwei Ω-Stellen je L. Im Doppelbelegungsfall sind die beiden h unabhängig, und an jedem der drei markierten Punkte spannen sie zwei Richtungen. Keiner dieser Punkte kann der Einerblock sein. Schreibe

\[
 U_L=\{h:f_h|_L=0\},\qquad \dim U_L=2\quad\text{für eine doppelte Rohgerade}.
 \tag{G3}
\]

**hergeleitet (Prosa)** — An jedem ihrer drei markierten Punkte P ist U_L=ker κ(P). Jede weitere Ω-Stelle, die an einem dieser Punkte markiert ist, hat also ihr h in U_L.

### 3.4 G4: Zwei oder mehr doppelte Rohgeraden unmöglich

**hergeleitet (Prosa)** — Angenommen, L und L′ seien zwei verschiedene doppelte Rohgeraden. Teilen sie einen markierten Punkt, gilt U_L=U_{L′} nach G3. Keine dritte Rohgerade kann einen der fünf markierten Punkte von L∪L′ markieren, denn ihr h läge dann in U_L∩U_{L′} und verletzte G1b. Vier Ω-Stellen belegen L,L′; die übrigen sieben benötigen 21 Inzidenzen an den übrigen vier Zweierpunkten und dem Einerpunkt. Deren Kapazität nach G2a ist nur 4·4+2=18. Widerspruch.

**hergeleitet (Prosa)** — Alle doppelt belegten Geraden haben daher disjunkte Dreipunktträger unter den neun Zweierpunkten. Keine dritte Rohgerade kann zwei Punkte aus Trägern zweier verschiedener doppelter Geraden markieren: Ihr h läge in beiden U-Räumen und wieder entgegen G1b. Eine andere Rohgerade kann auch nicht zwei Punkte desselben Trägers markieren, da sie dann dieselbe Rohgerade wäre. Bei genau zwei doppelten Geraden bleiben vier Punkte außerhalb ihrer sechs markierten Punkte. Jede der sieben übrigen (einfachen) Rohgeraden müsste mindestens zwei der vier übrigen Punkte markieren; die sieben verwendeten Paare müssten verschieden sein, es gibt aber nur sechs Paare. Bei drei doppelten Geraden sind alle neun Zweierpunkte belegt; jede übrige Rohgerade dürfte davon nur einen markieren und könnte zusammen mit dem Einerpunkt höchstens zwei markieren. Vier doppelte Geraden sind schon wegen der disjunkten Dreierträger unmöglich.

**hergeleitet (Prosa)** — Also gibt es höchstens eine doppelte Rohgerade. Der folgende Konikhebel beseitigt auch diese Möglichkeit.

### 3.5 G5: Konikbüschel an einer doppelten Rohgeraden — höchstens drei weitere Rohgeraden treffen ihren Träger

**hergeleitet (Prosa)** — Sei L doppelt, mit U=U_L von Dimension zwei. Schreibe L auch für eine nichtnullige lineare Geradengleichung. Für h∈U gilt f_h=L Q_h, wobei Q_h eine homogene Quadrik ist und h↦Q_h linear ist. Weil L(P_*)≠0 und f_h(P_*)=0, gilt Q_h(P_*)=0. Wegen G1a ist Q_h≠0 für h≠0. Für jede andere Rohgerade L_i, die einen der drei markierten Punkte von L markiert, gilt h_i∈U und

\[
 Q_{h_i}=L_i M_i,\qquad L_i(P_*)\ne0,\qquad M_i(P_*)=0.
 \tag{G5a}
\]

**hergeleitet (Prosa)** — Die projektiven h_i dieser verschiedenen weiteren Rohgeraden sind paarweise verschieden: Sonst verschwände f_h auf L und zwei weiteren verschiedenen Rohgeraden, entgegen G1b. Wir zeigen, dass höchstens drei solche weiteren Rohgeraden vorkommen. Für null oder eine ist das klar. Andernfalls seien zwei der h_i als Basis von U gewählt.

**hergeleitet (Prosa)** — Fall a: Es gibt zwei nichtproportionale M_i. Wähle gemeinsame homogene Koordinaten X=M₁, Y=M₂, Z mit Z(P_*)≠0. Durch Skalierung der beiden h und der Faktoren kann das Konikbüschel geschrieben werden als

\[
 Q_{s h_1+t h_2}=sX(Z+aX+bY)+tY(Z+cX+dY).
 \tag{G5b}
\]

**hergeleitet (Prosa)** — Für jeden weiteren zulässigen Parameter muss ein Faktor durch P_* gehen. Der Koeffizient von Z ist sX+tY, und dieser muss bis auf Skalar der durch P_* gehende Faktor sein (der andere Faktor hat einen nichtnulligen Z-Koeffizienten). Also muss die verbleibende quadratische Form in X,Y durch sX+tY teilbar sein. Einsetzen von X=t,Y=−s liefert die notwendige Bedingung

\[
 st\big((a-c)t+(d-b)s\big)=0.\tag{G5c}
\]

**hergeleitet (Prosa)** — Diese homogene Kubik in s,t ist nicht das Nullpolynom: a=c und d=b würden L₁=L₂ ergeben, obwohl zwei verschiedene Rohgeraden gewählt wurden. Sie hat höchstens drei verschiedene projektive Nullstellen über jedem Körper. Weil die projektiven h_i verschieden sind, gibt es höchstens drei weitere Rohgeraden. Dies ist eine elementare Faktorrechnung, keine Klassifikation singulärer Koniken und keine Annahme allgemeiner Lage.

**hergeleitet (Prosa)** — Fall b: Alle M_i sind proportional. Wähle zwei verschiedene h_i; dann hat das gesamte Konikbüschel den gemeinsamen Faktor M durch P_*. Also Q_h=M L_h mit h↦L_h linear und injektiv. Die zwei verschiedenen L_i bestimmen einen gemeinsamen Punkt Q≠P_*, auf dem jede L_h verschwindet. Dieser Punkt braucht weder ein Y-Punkt noch regulär zu sein. Für alle h∈U gilt f_h(Q)=0. Da Q≠P_*, kann G_Q(h) auf U wie in G2 linear definiert werden. Die G2-Abbildung mit festem Q und U ist also wohldefiniert; keine Regularität von Q ist für diese Abbildung erforderlich.

**hergeleitet (Prosa)** — Die Normale von L_h ist linear in h. Über die lineare Isomorphie F³/FQ→{n:n·Q=0}, gegeben durch Q×v, wähle den zur Normalen gehörigen zweiten Geradenvektor modulo Q. Damit ist die Θ-Klasse jeder weiteren Geraden (bis auf einen nichtnulligen Faktor) ein lineares Bild von h⊗h aus dem zweidimensionalen U. Die symmetrischen Tensoren in U⊗U haben Dimension drei. Alle diese Θ-Klassen zusammen haben also Rang höchstens drei. Wegen der Θ-Unabhängigkeit gibt es auch hier höchstens drei solche weitere Rohgeraden.

**hergeleitet (Prosa)** — Zusammengefasst: Jede doppelte Rohgerade hat höchstens drei andere Rohgeraden, deren Träger einen ihrer drei markierten Zweierpunkte trifft. Das zählt nur markierte Punkte; ein möglicher unmarkierter Einerpunkt auf L ist unschädlich.

### 3.6 G6: Auch genau eine doppelte Rohgerade unmöglich

**hergeleitet (Prosa)** — Angenommen, L sei die einzige doppelte Rohgerade. Es gibt neun weitere einfache Rohgeraden. Schreibe k für die Zahl dieser Geraden, die einen markierten Punkt des L-Trägers enthalten. Jede enthält höchstens einen solchen Punkt, und G5 gibt k≤3. Unter den sieben außerhalb des Trägers liegenden Y-Punkten benutzt jede der k Geraden ein Paar und jede der 9−k übrigen drei Paare. Keine zwei verschiedenen Rohgeraden benutzen dasselbe Paar. Deshalb

\[
 k+3(9-k)=27-2k\le\binom72=21.
\]

**hergeleitet (Prosa)** — Es folgt k=3 und Gleichheit: alle Paare der sieben äußeren Punkte sind benutzt. Für jeden dieser Punkte P bezeichne a_P die Zahl der Geraden vollständig außerhalb des Trägers und b_P die Zahl der Geraden, die den Träger einmal treffen, jeweils unter den Geraden, die P markieren. Wegen der vollständigen Paarbelegung gilt 2a_P+b_P=6. Sein Inzidenzgrad ist a_P+b_P=3+b_P/2≥3. Der Einerblock liegt unter diesen sieben Punkten (G3); sein Grad wäre mindestens drei, entgegen G2a. Widerspruch.

**hergeleitet (Prosa)** — Damit sind alle Fälle mit Mehrfachbelegung ausgeschlossen. Diese Herleitung ersetzt die Notwendigkeit einer Enumeration der mehrfachen Rohgeraden. Sie ist unabhängig von der Steigungssuche.

### 3.7 Einfacher Inzidenztyp und notwendige Steigungsgleichheiten

**hergeleitet (Prosa)** — Nach G6 sind die elf Ω-Träger elf verschiedene Dreiermengen von zehn Punkten; jedes Paar von Punkten kommt in höchstens einer Dreiermenge vor. Neun Punkte haben Grad 2–4 und der Einerpunkt Grad 1–2 (G2a). Wir betrachten beschriftete Punkte 0,...,9, wobei 0 der Einerpunkt ist. Bei dessen Grad s=1 bzw. 2 kann durch Umnummerierung sein Stern auf {0,1,2} bzw. {0,1,2},{0,3,4} gesetzt werden. Die übrigen elf−s Dreiermengen liegen unter 1,...,9; die bereits verwendeten Paare des Sterns sind gesperrt.

**hergeleitet (Prosa)** — Jeder Ω-Träger trägt drei verschiedene Steigungswerte β_{ω,P}=−s_P/t_P. An seinem Punkt P kommt das ungeordnete Wurzelpaar der beiden übrigen Werte vor. An einem Zweierblock spannen die gemeinsamen Eigenrichtungen den Block. Genau zwei Fälle sind möglich:

- **hergeleitet (Prosa)** — Skalarblock: T_P,N_P sind beide skalar. Alle am Punkt vorkommenden Wurzelpaare stimmen überein, jede der beiden verschiedenen Wurzeln trägt Multiplizität zwei.
- **hergeleitet (Prosa)** — Nichtskalarblock: Es gibt genau zwei gemeinsame Eigenrichtungen mit verschiedenen ungeordneten Wurzelpaaren. Da P regulär ist, entsprechen diese genau zwei verschiedenen projektiven h-Klassen. Jede Klasse hat an diesem Punkt eine oder zwei Ω-Stellen (G1/G2). Also muss die Liste der Inzidenzen in zwei nichtleere Gruppen von jeweils höchstens zwei Stellen partitioniert werden; innerhalb jeder Gruppe stimmen die Wurzelpaare überein, zwischen beiden Gruppen nicht.

**hergeleitet (Prosa)** — Am Einerblock gibt es genau eine h-Klasse und ein Wurzelpaar. Bei Grad zwei müssen die beiden Ω-Stellen dieselbe h-Klasse haben. Jede erzwungene h-Paarung an einem Nichtskalar- oder Einerblock verbraucht eine der höchstens fünf globalen h-Zweierklassen. Verschiedene Rohgeraden treffen sich in höchstens einem markierten Punkt; eine erzwungene h-Paarung kann also nicht an zwei Punkten denselben Überschuss bezahlen. Insbesondere dürfen diese Paarungen keine Ω-Stelle zweimal benutzen.

**hergeleitet (Prosa)** — Eine weitere billige notwendige Schranke: Es gibt 33 Inzidenzen bei Summe der Blockdimensionen 19, also 14 überzählige Inzidenzen. An allen Nichtskalarblöcken und am Einerblock zusammen kommen höchstens fünf überzählige Inzidenzen vor, weil jede einer erzwungenen h-Paarung entspricht. An einem Skalarblock sind höchstens zwei überzählige Inzidenzen möglich (Grad höchstens vier). Ist S die Zahl der Zweier-Skalarblöcke, so

\[
 14\le5+2S,\qquad \boxed{S\ge5}.\tag{G7}
\]

**hergeleitet (Prosa)** — G7 und die Paarungsschranke gelten auch dann, wenn an Skalarblöcken zusätzliche h-Gleichheiten vorliegen. Diese zusätzlichen Gleichheiten brauchen wir nicht zu enumerieren: Sie würden die freie Paarungskapazität nur weiter verkleinern. Wir suchen absichtlich in einer kombinatorischen Obermenge. Ein leerer Oberchart reicht aus.

### 3.8 Vollständigkeit des Zählverfahrens

**hergeleitet (Prosa)** — Anhang A enumeriert die einfachen Inzidenztypen. Rekursion nach dem jeweils kleinsten noch nicht abgearbeiteten Punkt v unter 1,...,9: Wähle sämtliche noch hinzukommenden Dreiermengen mit Minimum v. Jede entspricht einer ungeordneten Paarung zweier größerer Punkte; die Paarungen sind disjunkt in diesen Nachbarn, alle drei Kanten des Dreiecks müssen unbenutzt sein. Das Skript durchläuft die Paarungen in wachsender Reihenfolge ihres kleineren Endpunkts. Damit wird jede beschriftete einfache Inzidenzliste mit dem fixierten Stern genau einmal erzeugt. Die Kapazitätsprunen verwenden nur notwendige Summenbedingungen für verbleibende freie Paare und Minimal-/Maximalgrade. Zur Quotientierung werden alle Permutationen der neun Punkte verwendet, die den fixierten Stern als Menge erhalten (bei s=2 dürfen die beiden Sternpaare vertauscht werden). Pro Orbit wird ein deterministischer Repräsentant geschrieben. Das ist keine Annahme über projektive Realisierbarkeit: auch nicht realisierbare abstrakte Typen werden mitgezählt.

**hergeleitet (Prosa)** — Anhang B verarbeitet jeden Repräsentanten. Es gibt 33 Slots, je drei je Ω-Stelle; innerhalb jeder Dreiergruppe müssen die Slots verschiedene Werte tragen. Die lokale Gleichheit zweier ungeordneter Paare hat genau zwei mögliche Zuordnungen ihrer Slots. Eine Union-Find-Struktur erfasst erzwungene Gleichheiten. Für jeden Zweierblock werden beide Möglichkeiten (Skalarblock bzw. alle Partitionen in zwei Gruppen der Größe 1 oder 2) durchlaufen, am Einerblock nur eine Gruppe. Nichtskalar-Paarungen werden als disjunkte Paare von Ω-Indizes mitgeführt. Sobald zwei Slots eines Ω-Trägers identifiziert sind, oder die zwei Paare eines Nichtskalarblocks identisch geworden sind, kann die Lage nicht durch weitere Identifikationen repariert werden. Ebenso werden Überschreitungen der fünf h-Paarungen und eine unmögliche Zahl von fünf Skalarblöcken verworfen.

**hergeleitet (Prosa)** — Der zusätzliche Schalter m≤13 verwendet U (17): Jeder bereits festgelegte lokale Eigenpaarblock trägt 1 oder 2 zu jedem seiner beiden Wurzelslots bei; spätere Identifikationen können die Multiplizität nur erhöhen. Der Schalter ist hier redundant, wie der zweite vollständige Lauf zeigt. Die Union-Find-Klassen an einem Blatt wären nur die erzwungenen Gleichheitsklassen; zusätzliche zufällige Gleichheiten zwischen ihnen könnten anschließend enumeriert werden. Es gibt aber überhaupt kein Blatt. Daher entfallen sowohl diese Partitionierung als auch die zusätzlichen Spektralfilter Σδ=20−u, m≥3δ, (16), (17), Defektnullstellen und die übrigen algebraischen Ränge. Sie können einen bereits leeren Oberchart nicht erweitern.

**hergeleitet (Prosa)** — Die Vollständigkeit der notwendigen Steigungssuche beruht nicht auf der Wahl eines Körpers: Jeder wirkliche Rahmen erzeugt eine der aufgezählten lokalen Partitionen und für jede Gleichheit eine der beiden geprüften Zuordnungen. Er könnte niemals durch einen der genannten notwendigen Filter verworfen werden. Umgekehrt müssen die abstrakten Gleichheitslösungen nicht geometrisch realisierbar sein; dies wird für den Ausschluss nicht benötigt.

### 3.9 Ergebnis des ausgeführten Laufs

| Grad des Einerblocks | Beschriftete Inzidenztypen nach Sternfixierung | Typen modulo Stern-Stabilisator | Steigungsblätter |
|---:|---:|---:|---:|
| 1 | 24 360 | 5 | 0 |
| 2 | 78 240 | 93 | 0 |
| Summe | 102 600 | 98 | 0 |

**hergeleitet (Prosa)** — Diese Zahlen sind die Rohausgabe von Anhang A/B, nicht die Zahl geometrisch realisierbarer Konfigurationen. Der Lauf mit m≤13 und der Lauf ohne diese Schranke liefern je null Blätter, bei denselben 28 840 bzw. 93 029 besuchten Blockrekursionsknoten. Die 98 Repräsentanten decken den gesamten einfachen Inzidenzteil ab; die mehrfach belegten Geraden sind durch G3–G6 ausgeschlossen. Somit gibt es kein überlebendes Inzidenz- und Steigungsmuster des verlangten Piloten. Die Begründung besteht aus Prosa plus einer endlichen, vollständig mitgelieferten und ausgeführten ganzzahligen Enumeration.

**hergeleitet (Prosa)** — Urteil 3: **erreicht**. Das Ergebnis ist stärker als eine kleine Liste für Gröbnerrechnungen: Die Liste ist leer. Insbesondere wird keine Aussage über die Anzahl aller geometrisch zulässigen bloßen Inzidenztypen ohne die Steigungsgleichheiten beansprucht.

## 4. Kontrollpunkt 4 — Polynomsystem, Zertifikate und Umfang

**hergeleitet (Prosa)** — Da nach §3 kein Muster übrig ist, gibt es für den eigentlichen Pilotauftrag keine 54-Variablen-Ideale mehr abzuarbeiten. Eine große Gröbnerrechnung wäre hier redundant. Als Reserve liefere ich dennoch in Anhang C einen eigenständig ausführbaren Python/SymPy-Generator für ein vollständiges algebraisches Chartideal zu einem vorgegebenen hypothetischen Inzidenz-/h-/Steigungstyp. Er erzeugt eine Singular-Eingabedatei. Damit ist auch nachvollziehbar, welche Bedingungen bei einer späteren Lockerung der Vorstufe in einem echten Chart zu prüfen wären. Er ist nicht für größere Träger oder andere Blockdimensionen ausgelegt.

### 4.1 Aufbau des Reservegenerators

**hergeleitet (Prosa)** — Eingabe sind elf geordnete Dreiermengen von Punkten, die dazugehörigen elf Tripel von Steigungsklassen, die projektiven h-Klassen, die Ω-a-Faserklassen und u∈{8,9}. Ein h-Vektor wird je h-Klasse angelegt. Projektive P-/h-Pivots werden durch endliche Auswahl auf 1 gesetzt. Optional werden die oben beschriebenen Rahmen `pframe` (drei Y-Punktindizes) und `hframe` (vier h-Klassen) sowie `kfix` (ein gewählter κ-Koeffizientenindex) fixiert. Ohne zusätzliche Rahmeneichung erhält man die ebenfalls zulässige größere Überdeckung. Alle algebraischen Operationen sind exakt.

**hergeleitet (Prosa)** — Für eine Ω-Stelle mit P,Q,R als ihren drei markierten Punkten und drei globalen β-Werten β₀,β₁,β₂ ist der Geradenrahmen polynomial rekonstruierbar. Setze A=det₁₂(R,Q), B=det₁₂(P,R), D₀=det₁₂(P,Q). Wegen der Nichtinzidenz mit P_* und der Verschiedenheit sind A,B,D₀≠0, und D₀R=AP+BQ. Definiere c₀=A(β₂−β₀), c₁=B(β₁−β₂) und

\[
 a=c_0P-c_1Q,\qquad b=\beta_1c_0P-\beta_0c_1Q.
 \tag{P4}
\]

**hergeleitet (Prosa)** — Dann b−β₀a=(β₁−β₀)c₀P, b−β₁a=(β₁−β₀)c₁Q, und b−β₂a ist ein nichtnulliges Vielfaches von AP+BQ und damit von R. Also ist die projektive Geradenkoordinate exakt die verlangte. Zur Bestimmung der Ergänzung G wird bei jedem regulären Punkt ein nichtnulliges ℓ_i gewählt; die Nenner werden durch gleichzeitige Skalierung von q,p beseitigt. Die Polynomsysteme enthalten die 44 kubischen Restriktionskoeffizienten, elf Kollinearitäten, die FE-Ungleichheiten und die FE-Gleichheiten innerhalb einer angegebenen Ω-Faserklasse.

**hergeleitet (Prosa)** — An jedem Block wird für jedes Wurzelpaar eine Basisrichtung gewählt, beim Skalar-Zweierblock zwei unabhängige h-Richtungen. Die 19 daraus erzeugten Blockvektoren und elf Θ-Vertreter ergeben eine 30×30-Matrix, deren Determinante nichtnull sein muss. Dies ist genau die Kombination aus direkter Blockbasis und Θ-Basis modulo V. Die lokale Verträglichkeit folgt aus den vorgegebenen Paaren, der Gleichheit der h-Klassen bei eindimensionalen Paargruppen und Regularität. Für den Paar-Rang u und die Koränge 10−δ_β werden exakte Rangcharts erzeugt: Wähle einen r×r-Pivotminor, fordere ihn nichtnull, und fordere alle Erweiterungsminoren um je eine Nichtpivotzeile und -spalte gleich null. Das ist auf dem Pivotchart exakt die Rangbedingung. Bei den Korängen genügt die Matrix der q-Basisrichtungen mit Wurzelpaar ohne β, da M_β auf genau diesen Richtungen invertierbar und auf den anderen null ist. Ein gemeinsamer affiner Rahmen kann anschließend gewählt werden; die hierzu nötigen Zeilenskalierungen ändern die Ränge nicht.

**hergeleitet (Prosa)** — Die δ-Werte werden aus dem endlichen Haushalt gewählt: Σδ=20−u, 3δ≤m, m−δ≤9, δ≤4, m≤13 und (16) für jede markierte Gerade. Der übrige Teil von (16) und die Defektnullstellen sind notwendige Folgen einer vollständigen AF-Rekonstruktion; sie könnten als weitere Filter ergänzt werden. Der Generator erzeugt keine separaten Ausgabevektoren. Ein positiver algebraischer Treffer müsste anschließend gemäß AF (25),(17) rekonstruiert und vollständig an Brent geprüft werden. Der Ausschluss in §3 hängt von diesem Reservegenerator nicht ab.

### 4.2 Nichtnullcharts, Rabinowitsch und Einheitsdarstellung

**hergeleitet (Prosa)** — Jede Bedingung „ein Minor/ eine Komponente ist nichtnull“ wird als endliche Auswahl eines nichtnulligen Polynoms umgesetzt. Die Wahl der Zeilen- und Spaltenindizes der Rangpivots erfolgt ebenfalls endlich. Der Index `--chart` dekodiert diese Entscheidungen als gemischte Radixzahl. Bei verzweigungsabhängigen Radices (etwa anderen δ-Werten) ist die ausgegebene Zahl der Auswahlkombinationen das Produkt entlang dieses Zweigs, nicht eine globale Gesamtzahl; bei wirklicher Nutzung wäre die gesamte Auswahlbaumüberdeckung zu durchlaufen. Die Eingabepartitionen, optionalen Rahmenwahlen und ggf. weitere FE-Faserpartitionscharts sind äußere endliche Entscheidungen.

**hergeleitet (Prosa)** — Sei Δ das Produkt aller gewählten nichtnulligen Ausdrücke einschließlich der Pivotdeterminanten. Das Ideal enthält zusätzlich `rab*Delta-1`. Es wird über ℚ oder mit `--char p` über einem ungeraden Primfeld ausgegeben. Singular soll `std(I)` berechnen und bei Einheitsideal die Kofaktoren via `lift(I,ideal(1))` ausgeben. Das Programm druckt die tatsächlichen Idealerzeuger, die Kofaktoren und das Matrixprodukt zur Rückprüfung. Für eine Charakteristik-null-Rechnung ist zusätzlich der gemeinsame Nenner N der Kofaktoren zu bilden und jede ungerade Primzahl p|N durch ein eigenes Zertifikat zu behandeln. Bloße GB-Ausgabe 1 ohne Kombination der ursprünglichen Erzeuger wäre nicht ausreichend.

**offen** — Der Singular-Interpreter ist in der Rechenumgebung nicht installiert. Der Python-Generator wurde ausgeführt und hat die Eingabedatei geschrieben; die Syntax und die `lift`-Rückprüfung dieser großen Datei wurden nicht mit Singular ausgeführt. Insbesondere wird keine große Einheitsdarstellung behauptet. Dieser Generator ist Zusatzmaterial für ein leeres Restproblem; der ausgeführte kleine SymPy-Einheitszertifikatstest in §5 ist davon unabhängig.

### 4.3 Laufzeit und Abbruch

**hergeleitet (Prosa)** — Für den tatsächlichen Pilot gibt es keinen erwarteten Gröbneraufwand: null Restmuster. Auf der verwendeten Umgebung dauerte die Inzidenzsuche 0,14 s, die Steigungssuche 0,13 s, der Gegenlauf ohne m≤13 0,12 s (Rohausgabe Anhang A/B; ohne Kompilierzeit). Das kleine Zertifikat dauerte einschließlich Python-Start 1,08 s. Die Erzeugung eines unzulässigen, größeren Regressionscharts für Singular dauerte 3,67 s. Die Zeiten sind gemessene Einzelwerte und keine Zusage für andere Rechner.

**offen** — Für einen hypothetischen nichtleeren Restchart ist die Gröbnerlaufzeit nicht aus der Koordinatenzahl abschätzbar. Besonders die 30×30-Determinante und der Rabinowitsch-Produktterm können groß werden. Für einen reinen Pilotlauf empfehle ich ein hartes Budget von 180 s pro Chart, externes Zeitlimit (z.B. `timeout 180s Singular -q pilot.sing` auf einem System mit GNU timeout) und Speicherüberwachung. Ohne abgeschlossenen Basislauf und überprüftes Einheitszertifikat gibt es keinen algebraischen Ausschluss durch diesen Lauf. Ein Zeitlimit, Speicherfehler oder Abbruch während der Determinantenbildung ist nur ein Rechenabbruch.

**hergeleitet (Prosa)** — Urteil 4: **erreicht für die leere Restliste**. Zusätzlich ist der Generator vorhanden und sein Python-Teil getestet. Eine vollständige Singular-Ausführung des Reservegenerators ist ausdrücklich nicht Bestandteil des Ergebnisses.

## 5. Kontrollpunkt 5 — Kleiner ausgeführter Test und Grenzen

**hergeleitet (Prosa)** — Die eigentliche Vorstufe ist vollständig gelaufen. Zusätzlich nimmt der Selbsttest in Anhang C einen tatsächlich aufgezählten einfachen Inzidenztyp und einen darin verworfenen Orientierungszweig (alle neun Zweierblöcke skalar, Zuordnung der Paarslots in aufsteigender Reihenfolge). In diesem Zweig erzwingen die lokalen Gleichheiten die Identifikation der ursprünglich verschiedenen Slots x₀ und x₁ der ersten Ω-Stelle. Der gefundene Gleichheitspfad hat die drei linearen Polynome

\[
 f_1=x_0-x_4,\qquad f_2=x_4-x_{14},\qquad f_3=x_{14}-x_1.
\]

**hergeleitet (Prosa)** — Die Rabinowitsch-Gleichung für die notwendige Verschiedenheit ist f₄=rab(x₀−x₁)−1. SymPy gibt die Basis [1] aus und kontrolliert die ganzzahlige Identität

\[
 \boxed{1=\mathrm{rab}(f_1+f_2+f_3)-f_4.}\tag{P5}
\]

**hergeleitet (Prosa)** — Dies ist ein konkretes kleines Einheitszertifikat eines tatsächlich verworfenen Orientierungszweigs, nicht das Zertifikat für den gesamten Pilot. Für den gesamten Pilot genügt die Erschöpfung der endlichen Fallunterscheidung in §3. Der zweite Test in Anhang C erzeugt aus einem mehrfach belegten, durch G5/G6 bereits ausgeschlossenen Regressionsmuster eine große Singular-Datei. Es wird keine Gröbnerbasis dieser Datei gerechnet. Dieser Test dient nur der Kontrolle des Generators, nicht einem neuen mathematischen Ausschluss.

**hergeleitet (Prosa)** — Urteil 5: **erreicht**. Es existiert kein verbleibendes Muster für einen großen Pilottest; der ausgeführte kleine Test liefert das geforderte Format einer Einheitsdarstellung. Rohdaten und vollständige Programme stehen unten.

## 6. Was genau ausgeschlossen ist und was offen bleibt

**hergeleitet (Prosa)** — Unter den übernommenen Eingängen aus AF/U ist der folgende gemeinsame Teilfall in beiden Defekthaushalten unmöglich:

\[
 \begin{gathered}
 A_{10},\quad 2\ne0,\quad \text{SC/FE},\quad
 (u_\Omega,\dim D)\in\{(8,1),(9,0)\},\\
 \text{alle elf Ω-Träger genau drei Punkte},\quad
 \text{zehn reguläre Y-Punkte mit Dimensionen }2^9,1,\\
 \text{keine Ω-Rohgerade durch }P_*.
 \end{gathered}
\]

**offen** — Insbesondere sind nicht behandelt: Träger mit mindestens vier Punkten, mehr als zehn Y-Punkte oder andere Blockpartitionen, Sonderpunkte κ(P)=0 oder P_*, Rohgeraden durch P_* und im Defektzweig die Lagen mit s_ω≠0. G1 und G5 benutzen ausdrücklich die nicht durch P_* gehenden Rohgeraden; G1 verwendet die neun vollen regulären Zweierblöcke. Eine ungeprüfte Übertragung auf die anderen Lagen wäre unzulässig. Der Pilotabschluss ist kein Ausschluss des gesamten Zweigs u_Ω=8 oder u_Ω=9 und keine abschließende Aussage zum Tensorrang von ⟨3,2,10⟩.

**hergeleitet (Prosa)** — Vorschlag zur Gegenlesung: zuerst G1a/G1b und die Linearität des Θ-Lifts G2 nachprüfen, dann besonders G5c und den gemeinsamen-Faktor-Fall G5b (Θ-Rang höchstens drei), schließlich die Vollständigkeit der Enumeration in §3.8 anhand der beiden kurzen C++-Programme. Die Konikrechnung und die Kapazitätsrechnung sind die entscheidenden neuen Hebel gegenüber F §6.3. Das mathematische Resultat hängt nicht von der Reserve-Singular-Rechnung ab.

## Anhang A — Vollständiger Inzidenzcode

**hergeleitet (Prosa)** — Datei `inc_final.cpp` aus diesem Codeblock erzeugen und mit `g++ -O3 -std=c++17 inc_final.cpp -o inc_final` kompilieren. `./inc_final` schreibt `incidence_reps.txt` im aktuellen Verzeichnis. Der Code enthält zusätzlich die nicht aufgerufene Hilfsverzweigung für eine doppelte Gerade; `main` ruft nach G6 ausschließlich `run(s,0)` auf. In den Ausgaben steht `s` für den Grad des Einerblocks, die übrigen Punkte sind mit 1–9 nummeriert. Vollständiger ausgeführter Code:

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <map>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <unordered_set>
#include <fstream>
using namespace std;
using T=array<int,3>; using U=uint64_t;
using U128=unsigned __int128;
struct Hash { size_t operator()(U128 x)const{return (uint64_t)x ^ ((uint64_t)(x>>64)*0x9e3779b97f4a7c15ULL);} };
int idx[9][9][9]; vector<T> triples; unordered_set<U128,Hash> pool; ofstream reps("incidence_reps.txt");
int ti(T t){sort(t.begin(),t.end());return idx[t[0]][t[1]][t[2]];}
U128 encode(const vector<T>&v){U128 x=0;for(T t:v)x|=(U128(1)<<ti(t));return x;}
int bit[9][9]; U mask(T t){return (1ULL<<bit[t[0]][t[1]])|(1ULL<<bit[t[0]][t[2]])|(1ULL<<bit[t[1]][t[2]]);}
int deg[9]; int target,baseN,sd,nd; U total; map<array<int,3>,U> hist; vector<T> path,example; bool have=false;
void step(int v,U used,int n);
void pick(int v,U used,int n,int a,int k){
    if(k==0){step(v+1,used,n);return;}
    for(int i=a;i<9;i++) if(deg[i]<4 && !(used&(1ULL<<bit[v][i])))
      for(int j=i+1;j<9;j++) if(deg[j]<4 && !(used&(1ULL<<bit[v][j]))){
        T t={v,i,j}; U m=mask(t); if(used&m) continue;
        ++deg[v];++deg[i];++deg[j];path.push_back(t);
        pick(v,used|m,n+1,i+1,k-1);
        path.pop_back();--deg[v];--deg[i];--deg[j];
      }
}
void step(int v,U used,int n){
    if(n>target) return;
    if(v==9){if(n==target){++total;pool.insert(encode(path)); array<int,3> h={0,0,0};for(int d:deg)++h[d-2];++hist[h];if(!have){example=path;have=true;}}return;}
    int lo=0,hi=0,freepairs=0;
    for(int i=v;i<9;i++){
       int av=0; for(int j=v;j<9;j++)if(i!=j && !(used&(1ULL<<bit[i][j])))++av;
       int cap=min(4-deg[i],av/2); int need=max(0,2-deg[i]);
       if(cap<need)return;lo+=need;hi+=cap;freepairs+=av;
    }
    if(3*(target-n)<lo||3*(target-n)>hi||6*(target-n)>freepairs)return;
    for(int k=max(0,2-deg[v]);k<=min({4-deg[v],(8-v)/2,target-n});k++)pick(v,used,n,v+1,k);
}
int reduce_orbits(int sd,int nd,T dt){
  vector<array<int,84>> maps; array<int,9> p;for(int i=0;i<9;i++)p[i]=i;
  do{bool ok=true;for(int i=0;i<sd;i++){int a=p[2*i],b=p[2*i+1];if(a/2!=b/2||a/2>=sd)ok=false;}if(!ok)continue;
    if(nd&&ti({p[dt[0]],p[dt[1]],p[dt[2]]})!=ti(dt))continue;
    array<int,84> m;for(int k=0;k<84;k++){T t=triples[k];m[k]=ti({p[t[0]],p[t[1]],p[t[2]]});}maps.push_back(m);
  }while(next_permutation(p.begin(),p.end()));
  int cnt=0;while(!pool.empty()){
    U128 x=*min_element(pool.begin(),pool.end()); vector<int> t;for(int i=0;i<84;i++)if(x&(U128(1)<<i))t.push_back(i);
    for(auto &m:maps){U128 y=0;for(int j:t)y|=U128(1)<<m[j];pool.erase(y);}
    ++cnt;reps<<sd<<" "<<nd; if(nd)for(int j:dt)reps<<" "<<j+1;
    for(int k:t){if(nd&&k==ti(dt))continue;for(int j:triples[k])reps<<" "<<j+1;}reps<<"\n";
  }return cnt;
}
void run(int singletonDegree,int doubled){
    sd=singletonDegree;nd=doubled;target=11-sd-2*nd;
    vector<T> all;
    for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int k=j+1;k<9;k++)all.push_back({i,j,k});
    map<array<int,3>,pair<T,int>> orbit;
    U initial=0;for(int i=0;i<sd;i++)initial|=1ULL<<bit[2*i][2*i+1];
    if(nd){for(T t:all)if(!(mask(t)&initial)){
       array<int,3> a={0,0,0};for(int i:t)++a[i<2?0:(sd==2&&i<4?1:2)];if(sd==2&&a[0]>a[1])swap(a[0],a[1]);
       auto &q=orbit[a];if(!q.second)q.first=t;++q.second;
    }}else orbit[{0,0,0}]={{-1,-1,-1},1};
    U ans=0;map<array<int,3>,U> sum;bool sample=false;
    for(auto [a,q]:orbit){fill(deg,deg+9,0);for(int i=0;i<2*sd;i++)deg[i]=1;U used=initial;path.clear();if(nd){used|=mask(q.first);for(int i:q.first)deg[i]+=2;path.push_back(q.first);}
       total=0;hist.clear();have=false;pool.clear();step(0,used,0);int orbits=reduce_orbits(sd,nd,q.first);cout<<"orbits="<<orbits<<" ";ans+=total*q.second;for(auto [h,c]:hist)sum[h]+=c*q.second;
       cout<<"s="<<sd<<" doubled="<<nd<<" orbit="<<a[0]<<a[1]<<a[2]<<" weight="<<q.second<<" count="<<total<<"\n";
       if(have&&!sample){sample=true;cout<<"example (double first if doubled=1):";for(auto t:example)cout<<" ("<<t[0]+1<<","<<t[1]+1<<","<<t[2]+1<<")";cout<<"\n";}
    }
    cout<<"TOTAL s="<<sd<<" doubled="<<nd<<" count="<<ans<<"\n";
    for(auto [h,c]:sum)cout<<"  deg2,3,4="<<h[0]<<","<<h[1]<<","<<h[2]<<" count="<<c<<"\n";
}
int main(){for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int k=j+1;k<9;k++){idx[i][j][k]=triples.size();triples.push_back({i,j,k});}int k=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)bit[i][j]=bit[j][i]=k++;for(int s=1;s<=2;s++)run(s,0);}
```

## Anhang B — Vollständiger Steigungscode und gemeinsame Rohausgabe

**hergeleitet (Prosa)** — Datei `slopes_final.cpp` aus diesem Codeblock erzeugen. Kompilieren: `g++ -O3 -std=c++17 slopes_final.cpp -o slopes_final`. Ausführen: `./slopes_final incidence_reps.txt 1000000 1` und `./slopes_final incidence_reps.txt 1000000 0`. Der zweite Parameter ist lediglich die Obergrenze der Anzahl zu lesender Repräsentanten (hier größer als 98), der dritte schaltet die Multiplizitätsschranke m≤13 ein/aus. Die bei null Blättern leere Datei `slope_samples.txt` ist eine optionale Diagnose. Der Code benutzt keine Feldstichproben.

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <sstream>
#include <algorithm>
#include <map>
#include <cstdint>
using namespace std;
using T=array<int,3>;using Pair=array<int,2>;using U=uint64_t;
struct DS{array<int,33> p;DS(){for(int i=0;i<33;i++)p[i]=i;}int root(int x)const{while(p[x]!=x)x=p[x];return x;}void join(int x,int y){x=root(x);y=root(y);if(x!=y)p[max(x,y)]=min(x,y);}};
struct G{Pair xy;int d,P;};
vector<T> tri; vector<int> at[10],order; int mate[11];vector<G> groups;vector<array<Pair,2>> unequal;U nodes,leaves,patterns; map<int,U> compHist; int sdeg,nd,idx; bool one=false;bool limitM=true;ofstream samples("slope_samples.txt");
Pair pp(int w,int P){Pair x;int j=0;for(int k=0;k<3;k++)if(tri[w][k]!=P)x[j++]=3*w+k;return x;}
bool good(const DS&d){for(int w=0;w<11;w++){int a=d.root(3*w),b=d.root(3*w+1),c=d.root(3*w+2);if(a==b||a==c||b==c)return false;}for(auto x:unequal){Pair a={d.root(x[0][0]),d.root(x[0][1])},b={d.root(x[1][0]),d.root(x[1][1])};sort(a.begin(),a.end());sort(b.begin(),b.end());if(a==b)return false;}int mult[33]={};for(auto g:groups){mult[d.root(g.xy[0])]+=g.d;mult[d.root(g.xy[1])]+=g.d;}for(int m:mult)if(limitM&&m>13)return false;return true;}
void step(int z,DS d,int ns,int nm);
void equiv(int z,DS d,int ns,int nm,const vector<vector<int>>&gs,int g,int j){
    if(g==(int)gs.size()){if(good(d))step(z+1,d,ns,nm);return;}
    if(j==(int)gs[g].size()){equiv(z,d,ns,nm,gs,g+1,1);return;}
    int P=order[z];Pair a=pp(gs[g][0],P),b=pp(gs[g][j],P);
    for(int flip=0;flip<2;flip++){DS e=d;e.join(a[0],b[flip]);e.join(a[1],b[1-flip]);if(good(e))equiv(z,e,ns,nm,gs,g,j+1);}
}
void opt(int z,DS d,int ns,int nm,vector<vector<int>> gs,bool scalar){
    int P=order[z];vector<Pair> paired;
    if(!scalar){for(auto &g:gs)if(g.size()==2){int a=g[0],b=g[1];if(mate[a]>=0||mate[b]>=0||tri[a]==tri[b])return;paired.push_back({a,b});}if(nm+(int)paired.size()>5)return;}
    for(auto x:paired){mate[x[0]]=x[1];mate[x[1]]=x[0];}
    for(auto &g:gs)groups.push_back({pp(g[0],P),scalar?2:1,P});
    if(gs.size()==2)unequal.push_back({pp(gs[0][0],P),pp(gs[1][0],P)});
    equiv(z,d,ns+scalar,nm+paired.size(),gs,0,1);
    if(gs.size()==2)unequal.pop_back();for(size_t i=0;i<gs.size();i++)groups.pop_back();
    for(auto x:paired)mate[x[0]]=mate[x[1]]=-1;
}
void step(int z,DS d,int ns,int nm){++nodes;if(ns+(10-z)<5)return;
    if(z==10){if(ns<5)return;++leaves;int n=0;for(int i=0;i<33;i++)if(d.root(i)==i)++n;++compHist[n];if(!one){one=true;samples<<"idx "<<idx<<" s "<<sdeg<<" doubled "<<nd<<" comps "<<n<<" scalar "<<ns<<" pairs "<<nm<<"\n";for(int w=0;w<11;w++){for(int k=0;k<3;k++)samples<<tri[w][k]<<":"<<d.root(3*w+k)<<" ";samples<<" mate="<<mate[w]<<"\n";}for(auto g:groups)samples<<"P "<<g.P<<" d "<<g.d<<" "<<d.root(g.xy[0])<<","<<d.root(g.xy[1])<<"\n";samples.flush();}return;}
    int P=order[z];auto a=at[P];int k=a.size();
    if(P==0){opt(z,d,ns,nm,{a},false);return;}
    opt(z,d,ns,nm,{a},true);
    // two groups of size 1 or 2; first group contains a[0], no duplicate partitions
    for(int mask=1;mask<(1<<k)-1;mask+=2){vector<int>b,c;for(int j=0;j<k;j++)((mask>>j)&1?b:c).push_back(a[j]);if(b.size()<=2&&c.size()<=2)opt(z,d,ns,nm,{b,c},false);}
}
int main(int argc,char**argv){ifstream in(argc>1?argv[1]:"incidence_reps.txt");string line;idx=0;map<Pair,array<U,3>> totals;int lim=argc>2?stoi(argv[2]):1000000;limitM=argc<=3||stoi(argv[3])!=0;cout<<"m<=13 filter="<<limitM<<"\n";while(getline(in,line)&&idx<lim){istringstream ss(line);ss>>sdeg>>nd;tri.clear();for(int i=0;i<sdeg;i++)tri.push_back({0,1+2*i,2+2*i});T t;while(ss>>t[0]>>t[1]>>t[2]){tri.push_back(t);if(nd&&tri.size()==size_t(sdeg+1))tri.push_back(t);}if(tri.size()!=11)return 2;for(auto &v:at)v.clear();for(int w=0;w<11;w++)for(int P:tri[w])at[P].push_back(w);order={0,1,2,3,4,5,6,7,8,9};stable_sort(order.begin(),order.end(),[](int a,int b){if(a==0||b==0)return a==0&&b!=0;return at[a].size()>at[b].size();});fill(mate,mate+11,-1);nodes=leaves=0;one=false;step(0,DS{},0,0);auto &q=totals[{sdeg,nd}];++q[0];q[1]+=nodes;q[2]+=leaves;++idx;}
for(auto [k,v]:totals)cout<<"s="<<k[0]<<" doubled="<<k[1]<<" incidence="<<v[0]<<" nodes="<<v[1]<<" equality_leaves="<<v[2]<<"\n";for(auto [k,v]:compHist)cout<<"components "<<k<<" leaves="<<v<<"\n";}
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe des gemeinsamen, endgültigen Laufs (Zeitmessung je Programm mit `/usr/bin/time -f 'elapsed=%e s'`):

```text
orbits=5 s=1 doubled=0 orbit=000 weight=1 count=24360
example (double first if doubled=1): (1,3,4) (1,5,6) (2,3,5) (2,4,7) (2,6,8) (3,6,7) (3,8,9) (4,5,8) (4,6,9) (5,7,9)
TOTAL s=1 doubled=0 count=24360
  deg2,3,4=0,4,5 count=21840
  deg2,3,4=1,2,6 count=2520
orbits=93 s=2 doubled=0 orbit=000 weight=1 count=78240
example (double first if doubled=1): (1,5,6) (2,3,5) (2,4,7) (2,6,8) (3,6,7) (3,8,9) (4,5,8) (4,6,9) (5,7,9)
TOTAL s=2 doubled=0 count=78240
  deg2,3,4=0,5,4 count=49440
  deg2,3,4=1,3,5 count=27840
  deg2,3,4=2,1,6 count=960
elapsed=0.14 s
m<=13 filter=1
s=1 doubled=0 incidence=5 nodes=28840 equality_leaves=0
s=2 doubled=0 incidence=93 nodes=93029 equality_leaves=0
elapsed=0.13 s
m<=13 filter=0
s=1 doubled=0 incidence=5 nodes=28840 equality_leaves=0
s=2 doubled=0 incidence=93 nodes=93029 equality_leaves=0
elapsed=0.12 s
```

## Anhang C — Eigenständiges Pilot-Programm und kleiner Einheitszertifikatstest

**hergeleitet (Prosa)** — Den folgenden Code unverändert als `pilot.py` speichern; Python 3 mit SymPy ist erforderlich. `python pilot.py --selftest` führt den tatsächlichen kleinen Einheitszertifikatstest aus. `python pilot.py --pattern regression.json --output regression.sing` erzeugt das Singular-Programm für die unten angegebene Regression. Für einen echten hypothetischen Chart wären `--chart` und `--char` sowie die äußeren Eingabepartitionen entsprechend zu variieren. Die Regression ist durch die neue Konik-/Paarzählung bereits ausgeschlossen. Ausführung des generierten Singular-Programms ist optional und wurde hier nicht vorgenommen.

```python
#!/usr/bin/env python3
# Python 3 + SymPy. Emits a Singular input; does not launch Singular.
import argparse, itertools as it, json, math
import sympy as S
from collections import Counter, defaultdict

class Chart:
    def __init__(self, number):
        if number < 0: raise ValueError('negative chart number')
        self.number=number; self.rest=number; self.size=1
        self.vars=[]; self.eq=[]; self.nz=[]; self.lines=[]; self.serial=0
    def choice(self,n):
        if n<1: raise ValueError('empty chart family')
        j=self.rest % n; self.rest//=n; self.size*=n; return j
    def variable(self,name):
        x=S.Symbol(name); self.vars.append(x); return x
    def point(self,name,fixed=None):
        if fixed is not None: return tuple(map(S.Integer,fixed))
        k=self.choice(3); return tuple(S.Integer(1) if i==k else self.variable(f'{name}_{i}') for i in range(3))
    def nonzero(self,seq):
        seq=list(seq); self.nz.append(seq[self.choice(len(seq))])
    def matrix(self,A):
        n=len(A); m=len(A[0]); self.serial+=1; name=f'M{self.serial}'
        assert all(len(r)==m for r in A)
        self.lines.append(f'matrix {name}[{n}][{m}] = '+','.join(fmt(x) for r in A for x in r)+';')
        return name
    def determinant(self,A):
        m=self.matrix(A); self.serial+=1; name=f'det{self.serial}'
        self.lines.append(f'poly {name}=det({m});'); return S.Symbol(name)
    def exact_rank(self,A,r):
        n=len(A); m=len(A[0]); assert 0<=r<=min(n,m)
        if r==0: self.eq.extend(x for row in A for x in row); return
        I=nthcomb(n,r,self.choice(math.comb(n,r)))
        J=nthcomb(m,r,self.choice(math.comb(m,r)))
        sub=lambda ii,jj:[[A[i][j] for j in jj] for i in ii]
        self.nz.append(self.determinant(sub(I,J)))
        for i in range(n):
            if i in I: continue
            for j in range(m):
                if j not in J: self.eq.append(self.determinant(sub(I+[i],J+[j])))
    def emit(self,characteristic):
        if self.rest: raise ValueError('chart number out of range; count='+str(self.size))
        w=self.variable('rab'); ring='ring R='+str(characteristic)+',('+','.join(map(str,self.vars))+'),dp;'
        e=[ring,'option(redSB);']+self.lines
        e+=['poly Delta='+('*'.join('('+fmt(x)+')' for x in self.nz) or '1')+';',
            'ideal I='+','.join([fmt(x) for x in self.eq]+['rab*Delta-1'])+';',
            'print("original ideal"); print(I);',
            'ideal GB=std(I); print("Groebner basis"); print(GB);',
            'if (reduce(1,GB)==0) {',
            '  matrix Cert=lift(I,ideal(1));',
            '  print("unit certificate, coefficients against I"); print(Cert);',
            '  matrix Orig=I; matrix Check=Orig*Cert; print("I*Cert (must be 1)"); print(Check);',
            '} else { print("no unit in this chart over this coefficient field"); }', 'quit;']
        return '\n'.join(e)+'\n'

def fmt(x): return str(x).replace('**','^')
def nthcomb(n,k,j):
    out=[]; a=0
    while k:
        for i in range(a,n):
            c=math.comb(n-i-1,k-1)
            if j<c: out.append(i); a=i+1; k-=1; break
            j-=c
        else: raise ValueError('combination index')
    return out

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def ten(a,b): return tuple(x*y for x in a for y in b)
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def det12(a,b): return a[1]*b[2]-a[2]*b[1]
def scale(a,s): return tuple(s*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def minors2(a,b): return [a[i]*b[j]-a[j]*b[i] for i,j in it.combinations(range(len(a)),2)]

def build(data,number,characteristic):
    C=Chart(number); tri=[tuple(x) for x in data['triples']]; lab=[tuple(x) for x in data['slopes']]
    hc=list(data['hclasses']); u=int(data['u']); fib=list(data['fibers'])
    assert len(tri)==len(lab)==len(hc)==len(fib)==11 and u in (8,9)
    assert all(len(t)==len(set(t))==3 and all(0<=p<10 for p in t) for t in tri)
    assert all(len(t)==len(set(t))==3 for t in lab)
    # Optional projective frame gauges. Omission gives the ungauged projective charts.
    pf=data.get('pframe',[]); hf=data.get('hframe',[])
    assert len(pf) in (0,3) and len(hf) in (0,4)
    assert len(set(pf))==len(pf) and len(set(hf))==len(hf)
    pfix=dict(zip(pf,[(1,1,0),(1,0,1),(1,1,1)]))
    hfix=dict(zip(hf,[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]))
    P=[C.point('P'+str(i),pfix.get(i)) for i in range(10)]
    keys=list(dict.fromkeys(hc)); H={k:C.point('H'+str(j),hfix.get(k)) for j,k in enumerate(keys)}
    assert all(k in keys for k in hf)
    for i,j in it.combinations(range(10),2): C.nonzero(cross(P[i],P[j]))
    for i,j in it.combinations(keys,2): C.nonzero(cross(H[i],H[j]))
    X=S.symbols('X0 X1 X2'); s,t=S.symbols('s t')
    mon=[(a,b,3-a-b) for a in range(4) for b in range(4-a) if a!=3]
    kval=[]; kfix=data.get('kfix',None)
    if kfix is not None: assert 0<=int(kfix)<27
    for j in range(27): kval.append(S.Integer(1) if j==kfix else C.variable('k'+str(j)))
    K=[]; F1=[]; F2=[]
    for l in range(3):
        terms=[kval[9*l+j]*math.prod(X[i]**e[i] for i in range(3)) for j,e in enumerate(mon)]
        K.append(sum(terms)); F1.append(sum(kval[9*l+j]*X[0]**e[0]*X[2]**(e[2]-1) for j,e in enumerate(mon) if e[1]==0));
        F2.append(-sum(kval[9*l+j]*X[0]**e[0]*X[1]**(e[1]-1)*X[2]**e[2] for j,e in enumerate(mon) if e[1]>0))
    def ev(F,p): return tuple(f.subs(dict(zip(X,p)),simultaneous=True) for f in F)
    # choose one nonzero ell at each regular point, and one nonzero kappa component
    ell=[]; FP=[]
    for p in P:
        i=1+C.choice(2); ell.append(p[i]); C.nz.append(p[i]); FP.append(ev(F1 if i==1 else F2,p)); C.nonzero(ev(K,p))
    C.nonzero([kval[9*l+j] for l in range(3) for j,e in enumerate(mon) if e[0]==0])
    # actual global slope values, with finite projective normalization performed later
    bk=list(dict.fromkeys(x for L in lab for x in L)); beta={k:C.variable('be'+str(j)) for j,k in enumerate(bk)}
    for i,j in it.combinations(bk,2): C.nz.append(beta[i]-beta[j])
    # local common eigenpair groups, dimensions and choices of local basis
    at=[defaultdict(list) for _ in P]
    for w,T in enumerate(tri):
        for i,p in enumerate(T): at[p][tuple(sorted(lab[w][j] for j in range(3) if j!=i))].append(w)
    B=[]; qbasis=[]; mult=Counter()
    for p,G in enumerate(at):
        d=1 if p==0 else 2
        assert 1<=len(G)<=d
        for pair,ws in sorted(G.items()):
            dg=d if len(G)==1 else 1
            classes=list(dict.fromkeys(hc[w] for w in ws))
            if dg==1: assert len(classes)==1
            assert len(classes)>=dg
            chosen=list(it.combinations(classes,dg))[C.choice(math.comb(len(classes),dg))]
            for k in chosen:
                h=H[k]; q=scale(ten(P[p],h),ell[p])+(dot(FP[p],h),)
                B.append(ten(P[p],q)); qbasis.append((pair,q,p))
            for be in pair: mult[be]+=dg
    assert len(B)==19 and sum(mult.values())==38
    # relations on each marked line and polynomial Omega frames from their three values
    frames=[]; pairs=[]; theta=[]
    for w,(i,j,k) in enumerate(tri):
        p,q,r=P[i],P[j],P[k]; h=H[hc[w]]
        C.eq.append(dot(cross(p,q),r)); C.nz.append(det12(p,q))
        for v in (det12(r,q),det12(p,r)): C.nz.append(v)
        poly=S.Poly(S.expand(dot(ev(K,add(scale(p,s),scale(q,t))),h)),s,t)
        C.eq.extend(poly.coeff_monomial(s**a*t**(3-a)) for a in range(4))
        be0,be1,be2=(beta[b] for b in lab[w]); c0=det12(r,q)*(be2-be0); c1=det12(p,r)*(be1-be2)
        a=add(scale(p,c0),scale(q,-c1)); b=add(scale(p,be1*c0),scale(q,-be0*c1))
        den=ell[i]*ell[j]; x0=dot(FP[i],h)*ell[j]; x1=dot(FP[j],h)*ell[i]
        Q=scale(ten(a,h),den)+(c0*x0-c1*x1,)
        R=scale(scale(ten(b,h),den)+(be1*c0*x0-be0*c1*x1,),-1)
        frames.append((a,b)); pairs.append(Q+R); theta.append(ten(b,Q))
        for pp in P: C.nonzero(cross(a,pp))
    for i,j in it.combinations(range(11),2):
        a,b=frames[i]; c,d=frames[j]
        if fib[i]==fib[j]: C.eq.extend(minors2(a+b,c+d))
        else: C.nonzero(cross(a,c))
    # AF quotient basis test and pair rank (9). All matrix entries are polynomial.
    C.nz.append(C.determinant([list(col) for col in zip(*(B+theta))]))
    C.exact_rank(pairs,u)
    # delta profiles and rank pi0 M_beta. Each eigendirection has two distinct roots.
    D=[]
    for be in bk:
        m=mult[be]
        if m==0 or m>13: raise ValueError('spectral multiplicity')
        # (16) for each marked line. Other lines can only make this filter stronger.
        mg=max(sum(1 for pair,q,p in qbasis if be in pair and p in T) for T in tri)
        D.append([d for d in range(5) if 3*d<=m and m-d<=9 and d<=m-mg])
    ds=[v for v in it.product(*D) if sum(v)==20-u]
    if not ds: raise ValueError('no numerical spectral profile')
    vals=ds[C.choice(len(ds))]
    for be,d in zip(bk,vals):
        A=[list(q) for pair,q,p in qbasis if be not in pair]
        if not A or 10-d>min(len(A),10): raise ValueError('rank chart impossible')
        C.exact_rank(A,10-d)
    out=C.emit(characteristic)
    print('variables='+str(len(C.vars))+' equations='+str(len(C.eq)+1)+' nonzero_factors='+str(len(C.nz))+' matrix_defs='+str(sum(x.startswith('matrix ') for x in C.lines)))
    print('chart_choices='+str(C.size)+' chosen='+str(number)+' delta='+str(vals))
    return out

def selftest():
    # A rejected orientation branch on an actual incidence representative:
    # all nine double blocks scalar, pair matching in ascending Omega/point order.
    tri=[(0,1,2),(1,3,4),(1,5,6),(2,3,5),(2,4,7),(2,6,8),(3,6,7),(3,8,9),(4,5,8),(4,6,9),(5,7,9)]
    graph=[[] for _ in range(33)]; eq=[]
    for p in range(10):
        W=[w for w,T in enumerate(tri) if p in T]
        if not W: continue
        root=[3*W[0]+j for j in range(3) if tri[W[0]][j]!=p]
        for w in W[1:]:
            other=[3*w+j for j in range(3) if tri[w][j]!=p]
            for a,b in zip(root,other):
                j=len(eq); eq.append((a,b));graph[a].append((b,j,1));graph[b].append((a,j,-1))
    from collections import deque
    for w in range(11):
        for a,b in it.combinations(range(3*w,3*w+3),2):
            todo=deque([a]); prev={a:None}
            while todo and b not in prev:
                x=todo.popleft()
                for y,j,sign in graph[x]:
                    if y not in prev: prev[y]=(x,j,sign);todo.append(y)
            if b not in prev: continue
            path=[];x=b
            while x!=a:
                y,j,sgn=prev[x];path.append((j,sgn));x=y
            path.reverse();xs=S.symbols('x0:33');z=S.Symbol('rab')
            fs=[sgn*(xs[eq[j][0]]-xs[eq[j][1]]) for j,sgn in path]
            diff=xs[a]-xs[b];f= z*diff-1
            assert S.expand(sum(fs)-diff)==0
            assert S.expand(z*sum(fs)-f)==1
            vv=sorted(set().union(*(g.free_symbols for g in fs+[f])),key=str)
            G=S.groebner(fs+[f],*vv,domain=S.QQ)
            print('rejected orientation branch, omega='+str(w)+' distinct slots='+str((a,b)))
            print('linear generators along path:',fs)
            print('Rabinowitsch:',f)
            print('Groebner basis:',list(G))
            print('unit certificate: rab*sum(linear generators)-Rabinowitsch =',S.expand(z*sum(fs)-f))
            return
    raise AssertionError('expected equality collision')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--selftest',action='store_true');ap.add_argument('--pattern');ap.add_argument('--chart',type=int,default=0);ap.add_argument('--char',type=int,default=0);ap.add_argument('--output',default='pilot.sing');a=ap.parse_args()
    if a.selftest: selftest()
    else:
        if not a.pattern: ap.error('provide --pattern JSON or --selftest')
        if a.char!=0 and (a.char==2 or not S.isprime(a.char)): ap.error('use 0 or an odd prime')
        with open(a.pattern) as f: data=json.load(f)
        out=build(data,a.chart,a.char)
        with open(a.output,'w') as f:f.write(out)
        print('wrote',a.output)
```

**hergeleitet (Prosa)** — Vollständige Eingabedaten `regression.json` des Generator-Smoke-Tests. Der Typ stammt aus einem orientierungsverträglichen abstrakten Zwischenzweig mit einer doppelten Geraden, bevor G5/G6 angewandt werden. Die beiden Ω-Stellen mit Träger (3,4,5) haben verschiedene h-Klassen und dieselben Steigungswerte punktweise. Ihre gemeinsame FE-Faser wird dementsprechend eingetragen. Das ist nur eine Testeingabe für den Generator, kein überlebendes Muster.

```json
{
  "triples": [
    [
      0,
      1,
      2
    ],
    [
      3,
      4,
      5
    ],
    [
      3,
      4,
      5
    ],
    [
      1,
      4,
      9
    ],
    [
      1,
      5,
      8
    ],
    [
      1,
      6,
      7
    ],
    [
      2,
      4,
      8
    ],
    [
      2,
      5,
      7
    ],
    [
      2,
      6,
      9
    ],
    [
      3,
      6,
      8
    ],
    [
      3,
      7,
      9
    ]
  ],
  "slopes": [
    [
      0,
      1,
      2
    ],
    [
      1,
      0,
      2
    ],
    [
      1,
      0,
      2
    ],
    [
      1,
      0,
      2
    ],
    [
      1,
      2,
      0
    ],
    [
      1,
      2,
      0
    ],
    [
      2,
      0,
      1
    ],
    [
      1,
      2,
      0
    ],
    [
      1,
      2,
      0
    ],
    [
      1,
      2,
      0
    ],
    [
      1,
      0,
      2
    ]
  ],
  "hclasses": [
    0,
    1,
    2,
    3,
    4,
    5,
    0,
    7,
    7,
    4,
    3
  ],
  "u": 9,
  "fibers": [
    0,
    1,
    1,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10
  ]
}
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe von `python pilot.py --selftest`, `python pilot.py --pattern regression.json --output regression.sing` (jeweils mit `/usr/bin/time -f 'elapsed=%e s'`) und `wc -c regression.sing`:

```text
rejected orientation branch, omega=0 distinct slots=(0, 1)
linear generators along path: [x0 - x4, -x14 + x4, -x1 + x14]
Rabinowitsch: rab*(x0 - x1) - 1
Groebner basis: [1]
unit certificate: rab*sum(linear generators)-Rabinowitsch = 1
elapsed=1.08 s
variables=65 equations=93 nonzero_factors=292 matrix_defs=27
chart_choices=2921995667017862611300894275722227581432047244086944541162810364382496289798170467171868786458405004783847341621978610373982385794040830361600000 chosen=0 delta=(3, 4, 4)
wrote regression.sing
elapsed=3.67 s
394424 regression.sing
```

**offen** — Die ausgegebene große Singular-Datei ist reproduzierbar aus dem Code und den obigen Daten und muss nicht als weitere Datei abgelegt werden. Eine ausgeführte Singular-Einheitsrechnung wird nicht behauptet. Alle Ausgaben der tatsächlich vorgenommenen Rechnungen, auf die sich die Schlussfolgerungen stützen, sind in diesem Bericht enthalten.
