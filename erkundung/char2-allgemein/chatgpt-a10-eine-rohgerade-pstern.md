Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — genau eine Rohgerade durch P_*

**Ergebnis (Prosa, mit übernommenem endlichem Kernsatz): Ausschluss des bezeichneten Sonderfalls.** Die Sonderstelle kann in keinem gemeinsamen zweidimensionalen Z7-Relationsraum aktiv sein; auch der Fall einer inaktiven Sonderstelle ist ausgeschlossen. Dies folgt nicht aus einem isolierten Peeling der Sonderstelle. Die zusätzliche binäre Teilbarkeit am Basispunkt stellt vielmehr die globale Zweier-Klassengrenze wieder her. Nach einer korrigierten Doppelgeradenreduktion ist der alte Z7-Trägerausschluss wieder anwendbar, bis auf einen Randfall, der unten symbolisch entfällt. Keine Aussage über die übrigen A₁₀-Charts.

## Übernommen

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`830f50ec7385b5ab4f6f7ff5ab95ed317d157a86`](https://github.com/Justus42/matmul-rank-n2m/commit/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86) (Merge #997, 12.12.2026). Alle drei Dateiabrufe wurden auf diesen SHA festgelegt. Nur gelesen; kein Repo-Schreibzugriff, kein Lean, keine neue Enumeration.

Quellen unter `erkundung/char2-allgemein/`:

- U: [chatgpt-a10-ungerade.md](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), insbesondere §§2–3, (4)–(9), (19), ferner der gemischte Rahmen (2) in §1.
- K: [chatgpt-a10-dreipunkt-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md), §1 (Z1, Z2, Z6, Z7); zur Anwendbarkeit zusätzlich §2 (K1–K5, Chart (e), Dreipunkt-Lemma), §3.1 (Lemma D) und der einfache Pilot K(10).
- Z: [chatgpt-a10-z7-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/char2-allgemein/chatgpt-a10-z7-kern.md), §1 (insbesondere T1, T2, T3 und T4/T5), §2 und die dort dokumentierte Leere der aktiven Obermenge.

Übernommene Eingänge: A₁₀, SC/FE, 2 ≠ 0; |Ω|=11, dim V=19, (u_Ω,dim D)=(9,0), K₀=0. Jeder Y-Block ist regulär im Sinne des Kerns: P≠P_*, κ(P)≠0, d_P=dim X_P∈{1,2}. Alle Ω-Stellen haben genau drei markierte Punkte; insbesondere auch die einzige Sonderstelle w_* auf der Rohgeraden L_* durch P_*. P_* ist nicht markiert. Alle übrigen Rohgeraden liegen außerhalb P_*. Der gemeinsame gemischte Rahmen hat ℓ₁=X₁, ℓ₂=X₂, P_*=(1:0:0), κ=X₂F₁−X₁F₂, und K₀ ist der Kern von h↦κ·h als Polynom. Die elf Θ-Klassen sind unabhängig. Die z-Projektionen spannen jeden Block; T,N sind blocktreu. Die alten endlichen Ausschlüsse werden als Quellenbefunde verwendet, nicht neu ausgeführt oder unabhängig zertifiziert.

## Hergeleitet

### 1. Die drei lokalen Gleichungen der Sonderstelle

Schreibe h=h_{w_*}≠0, a=a_{w_*}, b=b_{w_*}, G(sa+tb)=sx−ty. Für i=1,2 gilt aus U (2) auf L_*:

$$ F_i(sa+tb)\cdot h=\ell_i(sa+tb)G(sa+tb). $$

Wegen D=0 liegen die z-, Tz- und Nz-Projektionen auf L_* (U (19)); der Dreipunktträger besteht genau aus den drei regulären Punkten P₁,P₂,P₃. Wähle die gemeinsame affine Karte P₀=1 wie in U, und schreibe P_j=s_j a+t_j b. FE gibt t_j≠0; die drei β_j=−s_j/t_j sind verschieden. Es gibt eindeutige binäre Lagrange-Quadriken λ_j mit λ_j(s_i,t_i)=δ_{ij}.

Setze M(s,t)=s²I+stT+t²N. Die H-Komponente von M(s,t)z ist (sa+tb)⊗(sa+tb)⊗h. Die drei symmetrischen Quadrate P_j⊗P_j bilden eine Basis des binären symmetrischen Quadratraums: ihre Auswertungsmatrix ist die invertierbare Dreipunktauswertung von Q₂. Daher ist die H-Komponente der Projektion auf X_{P_j} genau λ_j(s,t) P_j⊗P_j⊗h. Der Lift am regulären Punkt ist injektiv und der Ergänzungswert eindeutig, weil dort wenigstens ein ℓ_i(P_j)≠0. Folglich

$$ \operatorname{pr}_{P_j}M(s,t)z=\lambda_j(s,t)\zeta(P_j,h),\qquad \zeta(P,h)=P\otimes(P\otimes h,G_P(h)). $$

Die Normierung λ_j(1,0) ist nichtnull. Der Quotient λ_j(s,t)/λ_j(1,0) ist (s+β_k t)(s+β_l t) für {j,k,l}={1,2,3}. Somit sind die drei markierten Vektoren gemeinsame T,N-Eigenrichtungen, mit dem üblichen ungeordneten Paar R_{w_*,P_j}={β_k,β_l}. Dies benutzt keine Division durch eine ℓ_i am Basispunkt. Der Basispunkt ist überhaupt kein Trägerpunkt.

Nach U (7),(9) und K §1.7 gilt für W=ker[(q_ω,p_ω)] exakt dim W=11−9=2. Die Liftabbildung auf V_∞ hat auf W Bild null, weil D=0. Für jedes j erhält man daher die tatsächlich gültige lokale Gleichung

$$ \sum_{\omega:\,P_j\in T_\omega} c_{P_j,\omega}\,\zeta(P_j,h_\omega)\otimes f_\omega=0,\qquad f_\omega=\mu\mapsto\mu_\omega\in W^*, $$

mit c_{P_j,w_*}=λ_j(1,0)/(b₀−β_j)≠0 und den entsprechenden nichtnulligen c der anderen reinen Dreipunktstellen (K §1.7). Die Gleichung gilt getrennt nach gemeinsamer Eigengruppe. Insbesondere zählt die Sonderstelle genau eine Richtung; sie bringt am regulären Punkt keine freie x-Koordinate mit.

Z1 liefert auch hier die Kapazität e_P≤2d_P: die h der markierenden Stellen liegen im durch X_P bestimmten h-Raum der Dimension d_P; ihre unabhängigen Θ-Klassen liegen im Bild von (F³/FP)⊗diesem Raum. Man kann dazu die in Z1 formulierte Liftabbildung auf die markierenden Stellen einschränken. Also höchstens zwei Markierungen am Einerblock, höchstens vier am Zweierblock. Die lokalen Gruppierungen und Wurzelpaare sind die gewöhnlichen K1/K2-Eingänge.

### 2. Die entscheidende Korrektur der Klassenregel

Die pauschale G1b-Aussage „höchstens zwei Rohgeraden für ein h“ außerhalb des P_*-Büschels darf nicht einfach auf eine beliebige dritte Büschelgerade erweitert werden. Aber im vorliegenden Sonderfall gilt ein stärkerer individueller Eingang, den die bloße kubische Geradenteilbarkeit nicht enthält.

Werte die beiden binären Gleichungen der Sonderstelle an P_* aus. Da P_*∈L_* und ℓ₁(P_*)=ℓ₂(P_*)=0, folgt

$$ F_1(P_*)\cdot h=F_2(P_*)\cdot h=0. \tag{S1} $$

Damit liegt die nichtnullige Kubik f_h=κ·h=X₂(F₁·h)−X₁(F₂·h) im Quadrat des homogenen Punktideals (X₁,X₂)². Die Nichtnulligkeit folgt aus K₀=0. Außerdem ist f_h durch L_* teilbar. Wären zwei verschiedene weitere Geraden L₁,L₂ außerhalb P_* Faktoren, so wäre aus Grad drei f_h=c L_* L₁ L₂ mit c≠0. In der lokalen Karte X₀=1 am P_* hätte dieses Produkt Verschwindungsordnung genau eins, im Widerspruch zu (S1).

**Folge (S2):** Für h=h_{w_*} kann höchstens eine verschiedene Gerade außerhalb P_* Faktor von f_h sein. Das gilt auch für eine solche Gerade, die gar keine Stelle mit Klasse [h] trägt. Für beliebiges h≠0 gilt weiterhin: höchstens zwei verschiedene Geraden außerhalb P_* sind Faktoren, weil f_h(P_*)=0 und f_h eine nichtnullige Kubik ist. Also ist die globale H-Klasse (projektive h-Klasse) jeder tatsächlich vorhandenen Stelle höchstens zweielementig. Hier ist die Eindeutigkeit der Sonderstelle wesentlich.

Auf derselben Rohgeraden können nicht zwei Stellen dieselbe h-Richtung haben: die Θ-Klasse auf fester Gerade hängt, bis auf Nichtnullskalar, linear von h ab (Z1 an einem regulären markierten Punkt bzw. K §2.2/G2). Bei regulärem P ist auch für die Sondergerade G_P(h) eindeutig. Daher würden zwei solche Θ-Klassen proportional. Für eine gewöhnliche Rohgerade liefert derselbe Lift an einem regulären Punkt zudem die Höchstzahl zwei von Stellen auf ihr. Die Sondergerade ist per Voraussetzung einfach.

Somit ist K3 vollständig wiederhergestellt: jede H-Klasse hat höchstens zwei Stellen, nicht beide auf derselben Rohgeraden. Paarorte bilden ein Matching, auch wenn w_* beteiligt ist; ein gegebenes Paar kann wegen der Geradenschnittregel nicht an zwei Punkten auftreten. Es wäre falsch, aus dem schwächeren allgemeinen G1b allein diese Schlussfolgerung zu ziehen. Keine lokale Paarungsregel aus §1.2 von Z geht unter (S1) tatsächlich verloren.

Konkret für jede Eigengruppe an jedem der drei Sonderpunkte (wie auch an allen anderen Punkten):

| Aktive Stellen | Gültige notwendige Z7-Bedingung |
|---|---|
| 0 | Kein Test. |
| 1 | Unmöglich. |
| 2 | Gleiche H-Klasse und proportionale f; die beiden gewichteten Funktionale summieren sich nach Normierung zu null. |
| 3 | Nur Skalargruppe von Dimension zwei; drei verschiedene H-Klassen, alle f proportional. |
| 4 | Nur Skalargruppe von Dimension zwei; entweder alle f proportional oder bei Rang zwei die Komplementärregel (C) aus Z. |

Die Gründe: bei zwei verschiedenen Richtungen sind diese unabhängig; bei drei aktiven Stellen würde eine doppelte H-Klasse die dritte Richtung isolieren. Rang zwei der h-Matrix bei drei Spalten lässt nur einen eindimensionalen lokalen Kern. Bei vier Spalten ist der Kern zweidimensional; falls die Einschränkung von W Rang zwei hat, ist sie der ganze Kern. Dann [f_i]=[f_j] genau dann, wenn [h_k]=[h_l] für das komplementäre Paar. Nichtnullfaktoren c ändern diese Aussagen nicht. Die lokalen Bedingungen allein zwingen f_{w_*} nicht unmittelbar null (eine lokale Zweiergruppe mit gleichem h und kompensierenden f ist beispielsweise algebraisch zulässig). Der Ausschluss muss den gemeinsamen Träger benutzen.

### 3. Symbolische Reparatur der Doppelgeradenreduktion

K Lemma D darf nicht unverändert zitiert werden: Z6 zählt unmittelbar nur weitere Geraden **außerhalb** P_*. An einer doppelten Rohgerade L (hier stets außerhalb P_*) bleiben die dortigen höchstens drei gewöhnlichen externen Stellen gültig, aber die Sonderstelle könnte als vierte hinzukommen. Wir benötigen keine Behauptung, dass auch diese vierte einzeln unmöglich sei. Stattdessen gilt folgende Reparatur.

Verwende wieder die markierte Vereinigung A_L einer doppelten Rohgerade. Ihre beiden h sind unabhängig und spannen U_L=ker κ(P) an jedem regulären P∈L. Beide markieren dieselben Zweierpunkte (Z2, voller Block), aber disjunkte Einerpunkte. Die markierte Vereinigung hat daher Blockdimensionssumme sechs. Für eine weitere Stelle, die einen Punkt dieser Vereinigung markiert, liegt h_ω∈U_L, also L | f_{h_ω}.

**(D1) Eine einfache Stelle kann höchstens eine doppelte Vereinigung treffen.** Träfe sie zwei, hätte ihre Kubik drei verschiedene Geraden als Faktoren: ihre eigene und zwei doppelte (beide außerhalb P_*). Ist ihre eigene gewöhnlich, widerspricht dies G1b; ist sie die Sonderstelle, widerspricht dies (S2). Innerhalb einer einzelnen Vereinigung gibt es ohnehin höchstens einen Schnittpunkt.

**(D2) Zwei doppelte markierte Vereinigungen sind disjunkt.** Bei gemeinsamem regulären Punkt stimmen ihre U-Ebenen überein. Jede Stelle einer dritten Rohgruppe, die einen Punkt einer der beiden Vereinigungen markiert, hätte damit die beiden doppelten Geraden und ihre eigene als Faktoren. Derselbe Widerspruch wie in (D1). Die Vereinigung der beiden Doppelgruppen trägt mindestens 12−2=10 Blockdimensionen; die sieben anderen Stellen brauchen 21 Inzidenzen außerhalb, bei Kapazität höchstens 2(19−10)=18. Widerspruch.

Sei a die Zahl der Doppelgruppen. Nach (D2) gilt 6a≤19, also a≤3. Für a=3 benötigen die fünf einfachen Stellen nach (D1) mindestens zehn Inzidenzen außerhalb, wo nur zwei möglich sind.

**(D3) Auch a=2 ist unmöglich — ohne den alten 3+3-Schritt.** Die sieben einfachen Stellen brauchen mindestens 14 äußere Inzidenzen, und die äußere Blockdimensionssumme ist 19−12=7. Kapazität genau 14. Also muss jede einfache Stelle genau einen Punkt einer der beiden doppelten Vereinigungen markieren; an jedem äußeren Punkt ist die Kapazität 2d_P ausgeschöpft. Weil alle d_P∈{1,2} und die äußere Dimensionssumme ungerade ist, existiert mindestens ein äußerer Einerpunkt. Dort markieren genau zwei einfache Stellen, deren h proportional sind (regulärer eindimensionaler Block). Wähle eine von ihnen und die doppelte Gerade, die sie trifft. Die gemeinsame Kubik hat als Faktoren die beiden verschiedenen einfachen Rohgeraden und diese doppelte Rohgerade. Sind beide einfach-gewöhnlich, sind alle drei außerhalb P_*, Widerspruch zu G1b. Ist eine die Sondergerade, sind zwei Faktoren außerhalb P_*, Widerspruch zu (S2). Damit entfällt a=2.

Ergebnis: höchstens eine Doppelgruppe, wie im alten aktiven Kern. Bei einer einzigen Doppelgruppe ist die Zahl k weiterer Stellen, die ihre markierte Vereinigung treffen, höchstens vier (Z6 für die gewöhnlichen, plus höchstens eine Sonderstelle). Mehr brauchen wir nicht. Insbesondere übernehmen wir nicht die alte schärfere k≤3-Schranke oder die daraus abgeleitete c≥14−n-Schranke ohne Prüfung.

### 4. Anwendung auf den gemeinsamen Z7-Träger; einschließlich inaktiver Sonderstelle

Sei A={ω:f_ω≠0}, M=|A|. Die beiden Funktionalrichtungen auf W sind gemeinsam, nicht punktweise wählbar. Wegen K3, der lokalen Regeln und höchstens einer Doppelgruppe sind die Beweise T1–T3 in Z unverändert anwendbar: jede einzelne Nichtnullrelation hat mindestens sechs Stellen, jede projektive f-Klasse hat Größe höchstens M−6, und M≥9. Insbesondere ist für eine feste f-Klasse C der Träger einer Nichtnullrelation in ihrem Kern genau A\C. Bei T1 zählt eine Stelle ohne zweite Trägerstelle auf ihrer Rohgeraden an ihren drei Punkten mindestens 1+2+2 verschiedene weitere Stellen; die Matching-Regel ist durch (S2) gedeckt. Bei T3 wird nur die Höchstzahl einer Doppelgruppe gebraucht, jetzt durch (D1)–(D3) gedeckt.

Seien H die Zahl hoher Gruppen (drei oder vier aktive Stellen, daher Skalarzweierblöcke) und p die Zahl Paarorte (genau zwei aktive Stellen). Jede aktive Stelle hat mindestens zwei hohe Inzidenzen. Die Paarorte sind disjunkte H-Paarungen; die hohen 2-/3-Mengen schneiden sich in höchstens einem Punkt, außer der höchstens einen explizit doppelten Menge. Bei zwei aktiven Doppelstellen sind ihre hohen Punkte identisch, weil jeder hohe Punkt ein voller Zweierblock ist. Für das Rangbudget werden auch die inaktiven Stellen mit höchstens drei Beiträgen gezählt. Damit gelten die T4/T5-Bedingungen, bis auf die zunächst noch zu prüfende obere Grenze H≤8:

$$ 9\le M\le11,\quad 5\le H\le19-n,\quad 0\le p\le\min(\lfloor M/2\rfloor,19-2H), $$
$$ 3H\le3M-2p\le4H,\qquad 19\le2H+p+3(11-M). $$

Die gesamte alte aktive Obermenge aus Z §2 ist für H=5,…,8, M=9,…,11, und null/eine aktive Doppelgruppe leer. Sie verwendet gerade diese projizierten Bedingungen und die lokale Komplementärregel; insbesondere weder die verschärften K4-Touch-Verbote noch Wurzelpaarwerte noch die Lage von P_*. Der alte Ausschluss kann daher in diesem Bereich als vorhandener Satz verwendet werden. Keine neue Gesamtaufzählung. Ist w_* inaktiv, ist M≤10 und ihr Beitrag im Term 3(11−M) bereits berücksichtigt. Man entfernt nicht irrtümlich die Sonderstelle aus der Dimensionssumme 19 oder ersetzt 11 durch 10. Ist w_* aktiv, gelten dieselben Bedingungen durch (S2). Somit sind beide Fälle bei H≤8 ausgeschlossen.

Es bleibt ausschließlich der mögliche Randfall H=9: wegen 19=Σd_P und d_P≤2 ist n≥10, also muss n=10 gelten, mit neun Zweierpunkten und genau einem Einerpunkt. (K3 und das gewöhnliche Überschussbudget geben außerdem n≤14, werden für die folgende Randbehandlung aber nicht benötigt.)

#### 4.1 n=10 ohne Doppelgruppe

Der einfache K(10)-Pilot in K §3.2/§2.1 ist bereits leer. Er verwendet für einfache Rohgruppen die Dreierinzidenzen, Kapazitäten, H-Klassen/Matching, lokale Wurzelpaare und Skalar-/Nichtskalargruppen, jedoch keine zusätzliche Doppelgeradenbedingung. Genau diese Eingänge sind in §§1–2 oben wiederhergestellt. Somit ist dieser Pilotbefund auch mit einer einfachen Sondergerade anwendbar. Das ist eine Übernahme des bestehenden endlichen Ausschlusses, keine neue Rechnung.

#### 4.2 n=10 mit einer Doppelgruppe — symbolischer Randabschluss

Sei c die Zahl ihrer gemeinsamen Zweierpunkte. Ihre markierte Vereinigung hat 6−c Punkte, davon c Zweierpunkte und 6−2c Einerpunkte. Die äußere Dimensionssumme ist 13, die Zahl äußerer Punkte b=n−6+c=4+c≤7. Von den neun einfachen Stellen treffen k≤4 die Doppelvereinigung je einmal. Die übrigen treffen sie nicht. Die einfachen Stellen benutzen 27−2k verschiedene äußere Punktpaare (eine Dreiermenge außen liefert drei Paare; eine mit zwei äußeren Punkten liefert ein Paar). Verschiedene einfache Rohgeraden können kein Punktpaar wiederverwenden. Daher

$$ \binom{b}{2}\ge27-2k\ge19. $$

Also b=7, c=3. Die drei Punkte der Doppelvereinigung sind sämtlich Zweierpunkte; außen liegen sechs Zweierpunkte und ein Einerpunkt. Ist k≤2, übersteigt 27−2k die 21 möglichen Paare. Ist k=3, werden sämtliche 21 äußeren Paare benutzt. Am äußeren Einerpunkt müsste dies sechs verschiedene Paar-Nachbarn bedeuten; die höchstens zwei dort markierenden Stellen liefern aber höchstens vier. Somit bleibt genau k=4.

Nun H=9: alle Zweierpunkte, insbesondere die drei Doppelgeradenpunkte, sind hoch. Sind nur null oder eine der beiden Doppelstellen aktiv, bräuchten die drei hohen Punkte mindestens sechs aktive einfache Inzidenzen; es gibt insgesamt nur k=4. Also sind beide Doppelstellen aktiv. Bezeichne sie mit d₁,d₂ und die Zahl der aktiven einfachen Stellen, die die Doppelvereinigung treffen, mit k_a. Da jeder der drei Punkte hoch ist und beide Doppelstellen enthält, ist k_a=3 oder 4. Diese k_a Stellen treffen jeweils nur einen der drei Punkte.

An mindestens zwei der drei Punkte sind genau drei Stellen aktiv (beide Doppelstellen und je eine einfache). Die Dreierregel ergibt [f_{d₁}]=[f_{d₂}], und alle dortigen einfachen f gehören zur gleichen Klasse C. Sind am letzten Punkt ebenfalls drei Stellen aktiv, gehört auch deren einfache Stelle zu C. Sind vier Stellen aktiv, kann der lokale Rang-zwei-Fall von (C) nicht vorliegen: die Gleichheit der beiden Doppel-f würde gleiche h der beiden einfachen Stellen erzwingen. Diese beiden hätten dann eine gemeinsame nichtnullige Kubik, die durch ihre zwei verschiedenen einfachen Rohgeraden und durch die doppelte Rohgerade teilbar wäre. Wie in (D3) ist das in beiden Fällen (beide gewöhnlich oder eine Sonderstelle) ausgeschlossen. Also ist der lokale Rang eins, und auch beide dortigen einfachen f gehören zu C.

Folglich |C|≥2+k_a. Ist k_a=4, erhält man |C|≥6> M−6, da M≤11. Ist k_a=3, so ist wegen k=4 wenigstens eine Stelle inaktiv, also M≤10 und |C|≥5> M−6. Beide Fälle widersprechen T2. Das erledigt den einzigen nicht vom alten H≤8-Lauf abgedeckten Randfall symbolisch.

### 5. Antwort auf den Auftrag

Unter den genannten Eingängen existiert kein W der Dimension zwei. Insbesondere kann die Sonderstelle nicht aktiv sein. Die stärkere Aussage ist, dass auch bei vorausgesetztem f_{w_*}=0 der verbleibende aktive Träger unmöglich ist: bei H≤8 durch die alte Obermenge mit unverändertem 19-dimensionalem Rangbudget, bei H=9 durch §4.1/4.2. Es ist nicht erforderlich und wurde nicht behauptet, die Sonderkoordinate allein an ihren drei lokalen Gleichungen wegpeelen zu können.

Der wesentliche neue Eingang ist (S1), nicht die allgemeine Kubik-Dreigeradengrenze. Ohne die tatsächliche binäre Gleichung der Sonderstelle wäre der Schluss auf das Matching unzulässig; ohne (D3) wäre die Anwendung des alten Ein-Doppelgruppen-Laufs unzulässig; ohne §4.2 wäre H=9 nicht abgedeckt. Die drei Stellen im Beweis sind getrennt zu prüfen.

## Offen

- Der Ausschluss ist Prosa auf Grundlage der übernommenen Rahmenlemmata, der Dreipunkt-Reinheit und der dokumentierten endlichen Kernsätze (einfacher K(10)-Pilot und Z §2 für H≤8). Deren Programme wurden nicht erneut ausgeführt und ihre Korrektheit nicht erneut unabhängig auditiert. Insbesondere ist dies kein vollständig neuer rein symbolischer Beweis des regulären Kerns.
- Nicht geklärt und nicht benötigt: ob die alte quantitative Z6-Grenze k≤3 auch bei der einen Sondergerade gilt. Hier wurde nur k≤4 verwendet und der dadurch entstehende Randfall geschlossen. Es wird kein Gegenbeispiel zur stärkeren Grenze behauptet.
- Bei zwei oder mehr Rohgeraden durch P_*, bei K₀≠0, einem markierten P_*, nichtregulären Blöcken oder größeren Trägern folgt die Zweier-Klassengrenze bzw. das aktive Kernmodell nicht aus diesem Argument. Auch keine Aussage für D≠0 in dieser Notiz. Keine Wiederholung von Brücke (38), kein A₁₁, keine neue Aufzählung, kein Lean.
- Keine Konstruktion oder Behauptung eines 49-Produkte-Verfahrens; der Ausschluss betrifft ausschließlich den bezeichneten A₁₀-Sonderchart. Abbruch nach diesem einen symbolischen Ansatz.
