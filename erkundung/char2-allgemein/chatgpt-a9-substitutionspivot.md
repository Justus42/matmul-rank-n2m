Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Schlupf-1-Substitution, exakte Pivotdefekte und Y-Blöcke

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`. Festgehaltener main-SHA: `f3132a5532360fec15aa58ebafc159d1d8897812`. Gelesen: `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, §3, (18)–(27); `erkundung/fable-char2/fable-char2-fallA-antwort.md`, insbesondere §§2–3, (N1)–(N6), (S). Die Datei `erkundung/radar/methodentransfer-antigravity.md` fehlt an diesem main-SHA (404); sie liegt im offenen PR #535, dessen Kopf `161c078d71fd82abfb65217ab0d2f160837a2605` gelesen wurde, insbesondere §2.3, Zeilen 97–101, sowie die dort verwendete Pivotformulierung §1.2, Zeilen 37–43. Die Aussagen zur Substitution werden unten unabhängig aus der linearen Algebra hergeleitet, nicht aus externen Arbeiten übernommen. Als Eingang dient die im Auftrag genannte Gleichheit R_F(⟨3,2,8⟩)=40 für jeden Körper F (B-038). Für den zweiten Längenvergleich übernehme ich die in Antigravity §2.3 verwendete Untergrenze R_F(⟨2,2,9⟩)≥32; keine separate Prüfung ihrer Quelle.

**hergeleitet (Prosa)** — Ergebnis: Die beiden Längenungleichungen sind korrekt, wenn jeweils nur die außerhalb des verschwindenden Trägers vorhandenen Pivots abgezogen werden. Die Blocknormalform bestimmt beide Defekte exakt. Bei der Fasersubstitution ist p=d_P, also s−p=d_P≤2; die Ungleichung mit rechter Seite 3 ist redundant. Bei der Spaltensubstitution sind höchstens zwei gleichgerichtete Rang-1-β-Terme möglich; ein Paar hat notwendigerweise Defekt eins und liefert genau 40 Terme. Diese gesamte Alternative folgt bereits aus der Begleitmatrix-Eigenbasis. Für die Ω-Pivots gibt es darüber hinaus genaue Rang- und Inzidenztests, ebenfalls direkte Konsequenzen der Normalform. Kein Ausschluss von A₉.

## 1. Substitution ohne Körperannahmen

**hergeleitet (Prosa)** — Wir schreiben A=F³, B=F², V=F⁹. Die Koeffizienten α_t, β_t, γ_t haben Matrixgrößen 3×2, 2×9, 9×3. Die Standardbasis identifiziert die drei Faktoren mit A⊗B*, B⊗V und V*⊗A* (die Platzierung der Dualzeichen dient nur der Paarung; in den Matrixformeln werden die üblichen Koordinaten verwendet). Insbesondere ist für x=w⊗v∈A⊗V die Paarung γ_t(x)=v^Tγ_tw. Alle Transpositionen beziehen sich auf die festen Koordinaten. Die Ausgabefaktoren spannen den vollen 27-dimensionalen Raum: Die Ausgabeabflachung des Matrixmultiplikationstensors hat Rang 27. Diese Aussage und sämtliche linearen Projektionen unten gelten über jedem Körper.

### 1.1 Spaltensubstitution 9 → 8

**hergeleitet (Prosa)** — Fixiere 0≠v∈V. Bezeichne (zur Vermeidung der Verwechslung mit der alten Defektvariablen s=dim V₀)

\[
 S_v=\{t:\operatorname{row}(\beta_t)\subseteq Fv\},\quad
 s_v=|S_v|,\quad
 G_v=\operatorname{span}\{v^T\gamma_t:t\notin S_v\}\subseteq A^*,\quad p_v=3-\dim G_v.
 \tag{1}
\]

**hergeleitet (Prosa)** — Die gesamte Familie (v^Tγ_t)_t spannt A*: Die Kontraktion V*⊗A*→A*, γ↦v^Tγ ist surjektiv, und die γ_t spannen ihre Quelle. Somit existieren drei unabhängige γ-Pivots insgesamt. Außerhalb S_v stehen jedoch exakt 3−p_v unabhängige Pivots zur Verfügung. Die beiden Zahlen dürfen nicht gleichgesetzt werden.

**hergeleitet (Prosa)** — Setze L_v=G_v^⊥⊆A, dim L_v=p_v. Kontrahiere die Ausgabe auf den p_v-dimensionalen Testraum L_v⊗Fv. Nur die s_v Terme aus S_v können beitragen. Der kontrahierte Matrixmultiplikationstensor hat in der α-Abflachung Rang 2p_v: Für eine Basis w_1,…,w_p von L_v erscheinen die 2p_v unabhängigen α-Koeffizienten w_i⊗e_j^*, j=1,2, mit den unabhängigen gegenüberliegenden Faktoren e_j⊗v und den p_v Testkoordinaten. Damit

\[
 2p_v\le s_v. \tag{2}
\]

**hergeleitet (Prosa)** — Wähle 3−p_v Pivotindizes außerhalb S_v mit unabhängigen Kontraktionen. Ergänze sie um p_v Indizes in S_v zu einer Basis der drei Kontraktionen (möglich, weil alle Kontraktionen A* spannen). Quotientiere die β-Zeilen modulo Fv. Das projizierte Ziel ist ⟨3,2,8⟩, dessen dritter Faktor im Kern der Kontraktion γ↦v^Tγ liegt: Nach einem Basiswechsel v=e_9 sieht man dies unmittelbar in der Indexsumme. Projiziere den dritten Faktor auf diesen Kern entlang des von den drei gewählten γ-Matrizen aufgespannten Komplements. Die Kontraktion bildet dieses Komplement isomorph auf A*, also ist die Projektion wohldefiniert und auf dem Ziel die Identität. Sie vernichtet die drei Pivot-γ, während der β-Quotient alle Terme in S_v vernichtet. Wegen der p_v gemeinsamen Indizes sind es insgesamt s_v+3−p_v entfernte Terme, möglicherweise noch mehr. Folglich

\[
 40\le R_{\rm upper}:=44-s_v-(3-p_v),\qquad
 \boxed{s_v-p_v\le1}. \tag{3}
\]

**hergeleitet (Prosa)** — In (3) steht R_upper nur für die konstruierte Längenobergrenze, nicht für den exakten Rang. Kombiniert mit (2) bleiben exakt die ganzzahligen Möglichkeiten (s_v,p_v)=(0,0),(1,0),(2,1). Denn s_v≤p_v+1 und 2p_v≤s_v implizieren p_v≤1. Bei s_v=2 ist die zusätzliche Vernichtung beider β-Terme neben drei außerhalb liegenden Pivots unmöglich. Gerade dieser falsche Abzug würde 39 statt 40 ergeben. Die Formulierung in Antigravity §2.3, „höchstens ein Term … außerhalb der 3 Pivots“, ist in dieser präzisen Lesart richtig, garantiert aber nicht die Existenz dreier Pivots außerhalb S_v.

**hergeleitet (Prosa)** — Für das Paar (2,1) liefert jedes von null verschiedene w∈L_v einen Rang-1-Ausgabetest w⊗v mit exakt zwei aktiven Termen: Der Test ist außerhalb S_v null; die α-Abflachung seiner Kontraktion hat Rang 2 und verlangt beide verbleibenden Terme. Das ist die körperunabhängige Gewicht-zwei-Aussage. Weder binäre Trägerkomplementbildung noch das Abzählen von F₂-Richtungen wird benötigt.

### 1.2 Zeilensubstitution 3 → 2

**hergeleitet (Prosa)** — Fixiere 0≠P∈A und setze S_P={t:col(α_t)⊆FP}, s_P=|S_P|. Im A₉-Rahmen ist S_P genau die betreffende Y-Faser, gegebenenfalls leer. Definiere

\[
 G_P=\operatorname{span}\{\gamma_tP:t\notin S_P\}\subseteq V^*,\qquad p_P=9-\dim G_P. \tag{4}
\]

**hergeleitet (Prosa)** — Die gesamte Kontraktionsfamilie spannt V*. Analog zu §1.1 stehen außerhalb S_P genau 9−p_P Pivots zur Verfügung. Auf dem p_P-dimensionalen Annullator in V kontrahiert man den Tensor auf FP⊗G_P^⊥; die β-Abflachung hat Rang 2p_P, und nur S_P trägt bei. Folglich 2p_P≤s_P. Quotientiere α modulo FP und projiziere γ entlang neun Pivotmatrizen auf den Kern γ↦γP. Mit p_P Pivots aus S_P bleiben höchstens 44−s_P−9+p_P=35−s_P+p_P Terme für ⟨2,2,9⟩. Die in Antigravity §2.3 verwendete Untergrenze liefert

\[
 \boxed{s_P-p_P\le3}. \tag{5}
\]

**hergeleitet (Prosa)** — Die Rechnung gilt ohne Voraussetzung über die Charakteristik, die Zahl der Körperelemente oder die Lage der Pivots. Ein Wechsel zu einem größeren Körper ist für den Nachweis nicht nötig. Falls man zur Konstruktion der Normalform einen größeren Körper benutzt, gilt B-038 nach Voraussetzung auch dort; alle Substitutionsränge beziehen sich dann auf genau diesen Körper. Das Verbot einer Verallgemeinerung des F₂-spezifischen Trägerarguments in Antigravity §1.2 ist hier zu beachten, wird aber nicht gebraucht.

## 2. Ausgabefaktoren aus der Blocknormalform lesen

**übernommen (Quelle)** — Fables §2 (N1)–(N6) und die A-Familie §3 liefern in Charakteristik 2 die folgenden Daten. Die beiden ersten F³-Faktoren in E=A⊗V=A⊗F³⊗F³ sind die a- bzw. die erste H-Produkt-Koordinate, die dritte die H-Koordinate. Setze

\[
 \mathcal X=\operatorname{Alt}^2(F^3)\otimes F^3\oplus F R,
 \quad R=\sum_{i=0}^2 e_i\otimes e_i\otimes e_i,
 \quad \mathcal V=\mathcal X^\perp,\quad \dim\mathcal V=17. \tag{6}
\]

**hergeleitet (Prosa)** — Die Koordinatenbeschreibung von 𝓥 lautet, mit x=(x_{ijk}),

\[
 x_{ijk}=x_{jik}\quad(\forall i,j,k),\qquad \sum_i x_{iii}=0. \tag{7}
\]

**hergeleitet (Prosa)** — Diese Gleichungen sind die Annullation der neun Koszul-Elemente und des einen Frobenius-Elements. Insbesondere muss in Charakteristik 2 hier der Raum symmetrischer Tensoren in der konkreten Koordinatendarstellung verwendet werden; kein Dividieren durch zwei. Aus (7) folgt für jedes P≠0:

\[
 P\otimes v\in\mathcal V\iff v=P\otimes h\ \text{mit }\langle P^{[2]},h\rangle=0. \tag{8}
\]

**hergeleitet (Prosa)** — Nachrechnung: Die Gleichungen P_i v_{jk}=P_j v_{ik} erzwingen für jedes k die Proportionalität der k-ten Spalte von v zu P; wähle dazu einen Index i mit P_i≠0 und dividiere durch P_i. Dann ist v=P⊗h, und die Diagonalsumme aus (7) lautet Σ P_i²h_i. Für ein festes nichtnulliges v ist die Richtung P in (8), falls vorhanden, eindeutig, weil die nichtnullige Rang-1-Matrix v einen eindeutigen Spaltenraum besitzt.

**übernommen (Quelle)** — Die zehn γ_ω (ω∈Ω) sind nach Fable (N1) die transponierte Basis von 𝓧, dual zur Θ-Auswertung. Deshalb gilt

\[
 \gamma_\omega(x)=0\ \forall\omega\in\Omega\iff x\in\mathcal V. \tag{9}
\]

**übernommen (Quelle)** — Die Blockform §3.2–3.3 der A-Familie liefert eine direkte Summe

\[
 \mathcal V=\bigoplus_P X_P,\quad X_P\subseteq\mathcal V_P=P\otimes P\otimes(P^{[2]})^\perp,
 \quad d_P=\dim X_P\in\{1,2\},\quad |Y_P|=2d_P, \tag{10}
\]

**übernommen (Quelle)** — dabei T,N blockdiagonal, z_t=a_t⊗q_t=P⊗P⊗h_t für t∈Y_P und β_t im folgenden Absatz nicht mit der rechten Koeffizientenmatrix verwechselt. Schreibe b_t=b_0(t) für den skalaren Faserwert (also β=b₀ in §3 der A-Familie). Die Begleitmatrix und die Eigenbasis sind

\[
 \mathcal C_P=\begin{pmatrix}0&I\\-N_P&T_P\end{pmatrix},\qquad e_t=(z_t,b_tz_t),\qquad \mathcal C_P e_t=b_t e_t,\quad (e_t)_{t\in Y_P}\text{ Basis von } X_P^2. \tag{11}
\]

**hergeleitet (Prosa)** — Nun die entscheidende Ausgaberechnung. Für x∈E, schreibe die vier Tensorzeilen in der Reihenfolge (00),(01),(10),(11): w_t=(a_t⊗p_t,a_t⊗q_t,b(t)⊗p_t,b(t)⊗q_t), wobei b(t) die zweite α-Spalte ist. Brent lautet

\[
 \sum_t \gamma_t(x) w_t=(x,0,0,x). \tag{12}
\]

**hergeleitet (Prosa)** — Für x∈𝓥 verschwinden die Ω-Koeffizienten nach (9). Die Komponenten (01),(11) von (12) ergeben

\[
 \sum_{t\in Y}\gamma_t(x)(z_t,b_tz_t)=(0,x). \tag{13}
\]

**hergeleitet (Prosa)** — Die Y-Paare sind eine Basis von 𝓥², weil die Begleitmatrizen die Block-Eigenbasen besitzen. Daher sind die γ_t(x) für x∈𝓥 exakt die Koordinaten des Vektors (0,x) in dieser Basis. Insbesondere gilt

\[
 x\in\mathcal V,\quad \gamma_t(x)=0\ \forall t\in Y\setminus Y_P\iff x\in X_P. \tag{14}
\]

**hergeleitet (Prosa)** — Dies rekonstruiert den für beide Substitutionen benötigten Teil der γ, ohne die ganze 44×108-Ausgabegleichung zu lösen. Für einen nicht vorhandenen Block wird X_P=0 gesetzt. Die Rechnung hängt weder an der Verschiedenheit aller Eigenwerte in einem Block noch an einer bestimmten Auswahl der Eigenbasis bei mehrfachen Eigenwerten.

## 3. Exakter Faserdefekt: p_P=d_P

**hergeleitet (Prosa)** — Nach (4) ist p_P die Dimension des Raums aller v mit γ_t(P⊗v)=0 für t∉Y_P. Da alle Ω außerhalb Y_P liegen, erzwingt (9) zunächst P⊗v∈𝓥. Nach (8) ist dann v=P⊗h mit h∈(P^[2])^⊥. Nach (14) ist die verbleibende Bedingung genau P⊗v∈X_P. Umgekehrt erfüllt jedes solche v alle Annullationen. Die lineare Abbildung v↦P⊗v ist injektiv und identifiziert den Annullator mit X_P. Also

\[
 \boxed{p_P=d_P,\qquad \dim G_P=9-d_P,\qquad s_P=2d_P.} \tag{15}
\]

**hergeleitet (Prosa)** — Damit ist die erste Flattening-Ungleichung aus §1.2 stets eine Gleichheit (2p_P=s_P), und die zweite liefert nur d_P≤3. Die Normalform hat bereits d_P≤2. Weder Viererfasern noch ihre Zahl werden dadurch weiter beschränkt. Ein nicht vorhandener Block hat d_P=0 und p_P=0. Die exakten Längenobergrenzen der Substitution lauten 35−d_P, also 35,34,33 für d_P=0,1,2. Der Schlupf gegenüber 32 ist 3−d_P.

**hergeleitet (Prosa)** — Es gibt sogar eine genaue Verfeinerung für beliebige Teilmengen S⊆Y_P: Der Raum der v, deren Test P⊗v nur auf S aktiv sein darf, ist nach (13) isomorph zum Schnitt des Spannraums der e_t, t∈S, mit 0⊕X_P. Die e_t sind unabhängig. Projektion auf die erste Komponente hat Rang dim span(z_t:t∈S), daher ist die Dimension exakt

\[
 |S|-\operatorname{rk}(z_t:t\in S). \tag{16}
\]

**hergeleitet (Prosa)** — Insbesondere ist ein Rang-1-Test P⊗v mit zwei aktiven Termen in dieser Faser genau dann möglich, wenn deren z-Zeilen proportional sind. Das folgt direkt aus der Eigenbasis (11), nicht aus einer zusätzlichen Rangannahme.

## 4. Exakter Spaltendefekt und Rang-1-β-Zeilen

**hergeleitet (Prosa)** — An Ω sind p_ω=b(ω)⊗h_ω, q_ω=a(ω)⊗h_ω, h_ω≠0 und a(ω),b(ω) unabhängig; somit hat β_ω Rang zwei. Nur Y kann zu S_v beitragen. Auf Y_P ist q_t=P⊗h_t≠0 (e_t≠0), und p_t=P⊗g_t. Daher kann t∈S_v nur dann eintreten, wenn v=P⊗h mit h≠0, h⊥P^[2], und z_t proportional zu z=P⊗v ist. Die Richtung P ist eindeutig, also liegen sämtliche Indizes aus S_v in ein und derselben Faser. Man darf S_v nicht mit der Menge aller t verwechseln, für welche v im Zeilenraum einer Rang-2-β-Matrix liegt: Ein solcher Term wird bei der Quotientenbildung nur rangärmer, nicht null.

**hergeleitet (Prosa)** — Nach (25) der A-Familie gilt P⊗p_t=b_t z_t−T_P z_t. Somit ist β_t genau dann rang eins, wenn z_t Eigenvektor von T_P ist. Aus der Begleitgleichung (22) folgt dann, dass z_t auch Eigenvektor von N_P ist. Auf einer solchen gemeinsamen Linie Fz wirken T_P,N_P durch Skalare τ,ν. Die Restriktion von C_P auf Fz⊕Fz ist die 2×2-Begleitmatrix

\[
 \begin{pmatrix}0&1\\-\nu&\tau\end{pmatrix},\qquad f(X)=X^2-\tau X+\nu. \tag{17}
\]

**hergeleitet (Prosa)** — Weil die volle Begleitmatrix eine Eigenbasis hat, besitzt auch ihre Restriktion auf einen invarianten Unterraum ein quadratfreies, über F zerfallendes Minimalpolynom (es teilt das der ganzen Matrix). Die kleine Matrix (17) ist nicht skalar, daher besitzt sie zwei verschiedene Eigenwerte. In Charakteristik 2 gilt insbesondere τ≠0. Dieses Argument betrifft auch eine Linie, bei der nur ein Eigenvektor in der gewählten vollen Eigenbasis tatsächlich auf der Linie liegt.

**hergeleitet (Prosa)** — Sämtliche zu S_v gehörenden e_t liegen im zweidimensionalen Raum Fz⊕Fz und sind unabhängig. Folglich s_v≤2 schon ohne B-038. Bei s_v=2 sind z_{t_i}=λ_i z, λ_i≠0, und b_{t_1}≠b_{t_2}, andernfalls wären die e_t abhängig. Beide e_t bilden eine Basis von Fz⊕Fz. Daher kann (0,z) mit ihnen und nur mit ihnen dargestellt werden; die zwei Koeffizienten sind nicht null, denn explizit

\[
 \gamma_{t_1}(z)=\frac{1}{\lambda_1(b_{t_1}-b_{t_2})},\qquad
 \gamma_{t_2}(z)=-\frac{1}{\lambda_2(b_{t_1}-b_{t_2})}. \tag{18}
\]

**hergeleitet (Prosa)** — Die Formel folgt durch Lösung von λ₁c₁+λ₂c₂=0, b₁λ₁c₁+b₂λ₂c₂=1. In Charakteristik 2 stimmen die Vorzeichen überein. Alle anderen γ_t(z) sind null nach (9),(13). Dies ist genau der Rang-1-Test vom Gewicht zwei, jetzt ausdrücklich aus der Block-Eigenbasis berechnet.

**hergeleitet (Prosa)** — Für p_v ist der Annullator L_v aus §1.1 der Raum aller w∈A, für welche γ_t(w⊗v)=0 außerhalb S_v. Falls s_v>0, ist v=P⊗h wie oben. Aus der Ω-Annullation (9),(8) folgt w∈FP, also p_v≤1. Bei s_v=2 zeigt (18), dass P zu L_v gehört, somit p_v=1. Bei s_v=1 kann (0,z) nicht durch das einzige e_t=(λz,b_tλz) erzeugt werden (erste Komponente nicht null); also p_v=0. Bei s_v=0 ist der Annullator null, weil die gesamte Ausgabefamilie spannt. Wir erhalten erneut, aber ohne Untergrenze bei m=8,

\[
 \boxed{p_v=\begin{cases}0&s_v=0,1,\\1&s_v=2.\end{cases}} \tag{19}
\]

**hergeleitet (Prosa)** — Damit besteht keine zusätzliche Beschränkung der Rang-1-β-Zeilen durch (3), die nicht schon (11),(13) liefern. Bei einem eindimensionalen X_P sind beide Y-Terme zwangsläufig Rang-1-β und haben dieselbe Zeilenrichtung v: T_P,N_P sind Skalare, und die beiden Eigenvektoren der kleinen Begleitmatrix haben jeweils z auf derselben Linie. In einem zweidimensionalen Block können Rang-1-β-Terme nur auf gemeinsamen Eigenlinien von T_P,N_P auftreten; eine einzelne Linie trägt höchstens zwei der vier Terme. Weder zusätzliche gemeinsame Eigenlinien noch das Fehlen solcher Linien werden durch die Substitutionsschranke erzwungen. Bei wiederholten Eigenwerten der vollen 4×4-Begleitmatrix kann die konkrete Eigenbasis beeinflussen, ob eine gemeinsame Linie ein- oder zweimal vorkommt; die exakte Defektformel gilt unabhängig davon.

## 5. Ω-Pivots und Normalen: zusätzliche exakt auswertbare Rangtests

**hergeleitet (Prosa)** — Aus (8),(9) erhält man unmittelbar die Ränge der Kontraktionen allein auf Ω, bevor irgendeine Y-Zeile rekonstruiert wird. Für jeden P≠0 ist der Annullator der zehn γ_ωP der Raum {P⊗h:h⊥P^[2]}, Dimension zwei. Folglich

\[
 \boxed{\operatorname{rk}(\gamma_\omega P)_{\omega\in\Omega}=7\quad(P\ne0).} \tag{20}
\]

**hergeleitet (Prosa)** — Für jeden v≠0 gilt

\[
 \boxed{\operatorname{rk}(v^T\gamma_\omega)_{\omega\in\Omega}=\begin{cases}2&v=P\otimes h,\ P\ne0,\ h\ne0,\ h\perp P^{[2]},\\3&\text{sonst}.\end{cases}} \tag{21}
\]

**hergeleitet (Prosa)** — Denn der Annullator in A ist durch (8),(9) beschrieben und entweder eine einzige Gerade oder null. Beide Ränge folgen aus Fables Θ-Basis, ohne die Längenuntergrenzen. Für v mit s_v>0 ist also immer der erste Fall von (21) gegeben. Bei s_v=2 lassen sich die zwei außerhalb S_v erforderlichen Pivots vollständig aus Ω wählen; bei s_v=1 braucht man neben zwei Ω-Pivots einen Y-Pivot außerhalb S_v. Für s_v=0, Rang drei in (21), sind drei Ω-Pivots möglich; bei Rang zwei braucht man einen Y-Pivot. Für die Zeilensubstitution sind sieben Ω-Pivots immer möglich, ergänzt um 2−d_P Y-Pivots außerhalb der Faser. Diese Zahlen sind exakt und nicht nur generisch.

**hergeleitet (Prosa)** — Zusätzlich kann man festlegen, welche Ω-Indizes in jeder Basis der Ω-Kontraktionen enthalten sein müssen. Nach Fables (★) gilt

\[
 \beta_s\gamma_\omega\alpha_s=\delta_{s\omega}I_2. \tag{22}
\]

**hergeleitet (Prosa)** — Sei P in der Spaltenebene von α_η, η∈Ω, also P=α_η u, u≠0. Aus einer beliebigen Relation Σ_ω c_ω γ_ωP=0 folgt durch Multiplikation mit β_η und (22): c_η u=0, somit c_η=0. Der Index η muss folglich in jeder Basis der Ω-Kontraktionen zu P vorkommen; er ist ein Coloop (ein Vektor, den keine lineare Relation mit Nichtnullkoeffizient enthält). Dies ist genau die Inzidenzbedingung n_η·P=0 mit n_η=a_η×b_η. Für k(P) inzidente Ω-Geraden gilt deshalb

\[
 \operatorname{rk}(\gamma_\omega P:\ n_\omega\cdot P\ne0)=7-k(P). \tag{23}
\]

**hergeleitet (Prosa)** — Der analoge Test gilt für die Spaltensubstitution: Wenn v in der Zeilenebene von β_η liegt, so ist v^T=l^Tβ_η mit l≠0. Aus Σ c_ω v^Tγ_ω=0 folgt durch Rechtsmultiplikation mit α_η der Schluss c_η l^T=0. Auch dieser Ω-Index ist zwingender Pivot in jeder Ω-Basis. In Fables Normalform ist v=P⊗h genau dann in dieser Ebene, wenn n_η·P=0 und h∝n_η^[2]. Die zehn Normalen sind projektiv paarweise verschieden (sonst wäre die 10×10-Kubikauswertung singulär). Durch die injektive projektive Frobeniusabbildung kann ein solches v in höchstens einer Ω-Zeilenebene liegen. Die Inzidenzregel benötigt selbst keine Charakteristikannahme; ihre spezielle Form mit n^[2] benutzt N4.

**hergeleitet (Prosa)** — Diese Coloop-Regeln können als lineare Vorfilter für die Pivot-Auswahl eingesetzt werden. Sie erzwingen keine neue Verteilung der Normalen: Sie folgen aus (★), und (★) gehört bereits zu Fables Normalform. Beispielsweise sind bei der Zeilenreduktion alle Ω-Geraden durch P notwendigerweise unter den sieben gewählten Ω-Pivots. Ein Rangvergleich, der annimmt, man könne diese Geraden beim Pivotieren frei weglassen, würde eine falsche zusätzliche Obstruktion erzeugen.

## 6. Was bleibt vom Schlupf-1-Angriff?

**hergeleitet (Prosa)** — In den beiden Fällen s_v=1,2 liefert die Spaltensubstitution eine Zerlegung mit höchstens 40 Termen. B-038 erzwingt, dass sie exakt 40 nichtverschwindende Terme hat und minimal ist. Man kann jeweils zwei Ω-Terme und insgesamt zwei Y-Terme entfernen: bei s_v=1 den verschwindenden Term und einen weiteren Y-Pivot; bei s_v=2 das verschwundene Paar. Der dritte Pivot im zweiten Fall liegt im Paar und wird nicht erneut abgezogen. Die verbleibenden α-Matrizen werden nicht verändert und bestehen aus acht Rang-2- und 32 Rang-1-Matrizen. Ihre Rangsumme ist 48, genau der Rang der A-Split-Abflachung für ⟨3,2,8⟩. Somit ist die Reduktion auch in dieser Rangsumme straff. Das passt zu einer Länge von 40; B-038 liefert kein Verbot dieses Profils.

**hergeleitet (Prosa)** — Ein zusätzlicher prüfbarer Test ist für jede solche Reduktion, ob nach den beiden Quotienten noch zwei nichtverschwindende Terme mit proportionalen Faktoren in zwei Slots zusammengefasst werden könnten. Das würde eine Länge ≤39 ergeben und wäre unzulässig. Hierzu müssen die projizierten γ-Matrizen außerhalb der Pivots tatsächlich berechnet werden; die Zahl der Pivots allein entscheidet diesen Test nicht. Für die Reduktion mit s_v=0 stehen nach der obigen Zählung höchstens 41 Terme zur Verfügung, daher ist eine einzelne weitere Entfernung noch kein Widerspruch. Es gibt keine allgemeine Herleitung einer zusätzlichen Entfernung in einem straffen Zweig.

**offen** — Ein möglicher nächster Hebel wäre eine Klassifikation oder zusätzliche strukturelle Aussage zu den Länge-40-Verfahren für m=8, insbesondere zu denjenigen mit acht Ω- und 32 Y-Termen, und dann ein Vergleich mehrerer aus A₉ gewonnener Quotienten. Die bloße Ranggleichheit B-038 enthält eine solche Klassifikation nicht. Aus dem vorliegenden Material leite ich weder eine notwendige Inkompatibilität der Quotienten noch eine neue Einschränkung an die Zahl der Viererfasern her. Die Gewichts-zwei-Tests in den eindimensionalen Blöcken sind gerade die erwarteten straffen Fälle, nicht zu vermeidende Ausnahmen.

## 7. Konkrete Rechnerprüfung, ohne zusätzliche Variablen

**hergeleitet (Prosa)** — Für einen Kandidaten des Blocksystems §3 der A-Familie: Setze die zehn Θ-Zeilen als Basis dual zu γ_ω; die γ_ω erhält man durch Inversion der 10×10-Auswertungsmatrix in (N5). Prüfe (20),(21) und die Coloop-Regeln (23) bzw. nach (23) durch lineare Ränge. Für jeden Block wähle die Begleitmatrix-Eigenbasis, baue die Matrix B_P=[(z_t,b_t z_t)] mit 2d_P Spalten. Für eine Richtung v mit v=P⊗h und z=P⊗v∈X_P ist B_P^{-1}(0,z) die Liste der γ-Ausgabewerte auf Y_P; die übrigen Ausgabewerte sind null. Diese kleine Inversion liefert (18) und alle Teilmengentests (16). Für die eigentliche Pivotprüfung berechnet man die gesamte γ-Ausgabe durch (12) bzw. durch die eindeutige Ausgabe-Rekonstruktion der A-Familie. Ist Piv=[γ_i] eine Pivotmatrix und C ihre quadratische Kontraktionsmatrix, so ist die Ausgabereaktion auf ein beliebiges γ genau γ−Piv C^{-1} contr(γ), in den üblichen vektorisierten Koordinaten. Das ist ein expliziter Algorithmus für die optionalen Zusammenfassungstests aus §6.

**offen** — Kein Rechnerlauf, kein Lean-Lauf, keine Änderung am Repository, kein neues Brent-Verfahren. Die Rangtabellen unten sind die symbolisch hergeleiteten, vollständigen kleinen Fallunterscheidungen aus (15),(19)–(21), keine gemessenen Daten. Die Hauptfrage ist damit beantwortet, ein Ausschluss von A₉ ist nicht erreicht. Die beiden exakten Defektformeln benötigen noch eine unabhängige Gegenlesung.

## Bilanztabelle

| Teil | Marke | Befund |
|---|---|---|
| m=9→8, körperunabhängige Pivotrechnung | hergeleitet (Prosa) | 2p_v≤s_v; 3 Pivots insgesamt, 3−p_v außerhalb; s_v−p_v≤1 |
| s_v=0 | hergeleitet (Prosa) | p_v=0; Länge ≤41 |
| s_v=1 | hergeleitet (Prosa) | p_v=0; Länge 40, zwei Ω- und ein weiterer Y-Pivot |
| s_v=2 | hergeleitet (Prosa) | p_v=1; Länge 40, zwei Ω-Pivots außerhalb, Gewicht-zwei-Test |
| 3→2, körperunabhängige Pivotrechnung | hergeleitet (Prosa) | 2p_P≤s_P; s_P−p_P≤3 unter der übernommenen Untergrenze 32 |
| Zweierfaser | hergeleitet (Prosa) | s_P=2,p_P=1, Länge ≤34, Reserve 2 |
| Viererfaser | hergeleitet (Prosa) | s_P=4,p_P=2, Länge ≤33, Reserve 1 |
| Exakte Blockdefekte | hergeleitet (Prosa) | p_P=d_P, p_v=1 genau beim Paar; bereits aus Eigenbasis und Ausgabekopplung |
| Ω-Ränge und Inzidenzen | hergeleitet (Prosa) | (20)–(23); zwingende Pivots aus (★), keine zusätzliche Normalenverteilung |
| Zusätzliche Einschränkung durch bloße Schlupfschranken | hergeleitet (Prosa) | keine gegenüber der vollständigen Blocknormalform |
| Struktureller Vergleich der Länge-40-Quotienten | offen | nächster möglicher Hebel; keine Klassifikation aus B-038 allein |
| Ausschluss A₉ | offen | nicht erreicht |
