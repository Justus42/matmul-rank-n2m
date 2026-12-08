Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Grenze der gemeinsamen Spezialisierung und exakter lokaler Ersatz

**hergeleitet (Prosa)** — Urteil: Eine gemeinsame feste Auswertung wie in (MR1), die zugleich den Defekt auf allen Blöcken beseitigt und die reinen Rohpfadtensoren inzident macht, existiert bei ρ=3 nicht, auch nicht nach Körpererweiterung oder Ersetzen der Auswertung durch eine nichtnullige konstante Kombination der drei quadratischen Koeffizienten. Ein exakter lokaler Ersatz besteht aus einer homogenen Inzidenzgleichung im Quotienten nach den einzelnen Defektlinien Fk_P und einer gesonderten Konsistenzgleichung auf K; er liefert insbesondere eine Deckungsbedingung bei nur einer Defektgeraden. **offen** — Die für (MR2)/(MR3) nötige Richtungs- und Trägerkontrolle im Quotienten folgt daraus nicht, und schon bei einer einzigen leeren Defektgeraden ist die Konsistenzgleichung nicht entbehrlich; deshalb Abbruch nach Teilfrage 1 mit dem fehlenden Satz in §5.

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`400996c21700ca238c1f87453f6b29bfd9fa53fd`](https://github.com/Justus42/matmul-rank-n2m/commit/400996c21700ca238c1f87453f6b29bfd9fa53fd). Positivliste (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-rho3-ersatz.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz |
| MR | `claude/chatgpt-a9-mischrelation.md` | ganz, Blob `cedfe91a` |
| OM | `claude/opus-gegenlesung-a9-mischrelation.md` | Übersicht, §§1–6, Blob `b7ba51b4` |
| FP | `claude/chatgpt-a9-f12-pol.md` | §§0–3, Blob `ab06708c` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–3, Blob `d4f2451e` |
| AS | `openrouter/astra-a9-rho3.md` | Eingänge, Quartiktest, Operatoren, GF(16)-Grenze und Bilanz, Blob `f6e00854` |
| FA | `claude/fable-a9-interpolation.md` | ganz, Blob `b8ede3f5` |

**hergeleitet (Prosa)** — Beim Abruf von OM war auch §0 sichtbar, bei AS Teile der früheren Rechenberichte und Codeausschnitte; keine dortige Rechnung wurde ausgeführt oder als eigener Nachweis ausgegeben. Die Abschnittsgrenzen von FP wurden anhand der Überschriften bestimmt. Keine weiteren oder gesperrten Dateien geöffnet, keine Repository-Änderung. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Automatisch eingeblendeter früherer Gesprächskontext war vorhanden, wird aber nicht als zusätzlicher mathematischer Eingang benutzt. Kein Fremdmodell, kein Subagent, kein Lean, keine Feldsuche, kein Rechenblock. Alle neuen Aussagen sind Herleitungen in Prosa unter den übernommenen Eingängen.

**übernommen (Quelle)** — OM §§1–6: (MR3) benutzt den x-Koeffizienten der Polynomform von MR1, nicht nur dessen Auswertung. In MR §2 decken die nichtverschwindenden Λ-Beiträge bei der Ausnahmegeraden höchstens zwei Punkte. Die Lesarten zu MR2 sind: (a) innere direkte Blocksumme im Tensorraum, (b) tatsächliche Markierung genau dann, wenn P²⊗ν_L∈X_P bzw. ν_L∈G_P, (c) auf einer Ausnahmegeraden höchstens zwei Markierungen. (b) steht ausdrücklich in DQ §2 vor (C9). Die Unabhängigkeit aller w_L nach FP9 wird nur in der Reichweite ρ≤2 übernommen. Bei ρ=3 stehen zwar FL/EI, FP3–FP6, FP8 und der q-Büscheltest samt 4,7,9 zur Verfügung, aber nicht der Ausschluss über dim 𝒞≤2 und daher nicht FP9. Es wird hier insbesondere nicht r≤7 vorausgesetzt.

**übernommen (Quelle)** — FP §0, DQ (C7)–(C15), MR §0: Wir arbeiten über F mit Charakteristik 2, mit V=⊕_P X_P, dim V=17, X_P=P²⊗G_P, P₀=1, 1≤dim G_P≤2 und G_P⊆(P^[2])^⊥. Das Tensorquadrat ist P²=P⊗P, das koordinatenweise Quadrat P^[2]. T,N sind blocktreu. B=(π₀,π₀T,π₀N), D=ker B=Fk≠0, K=supp k, D⁺=⟨k,Tk,Nk⟩, ρ=dim D⁺=3. M(y)=y²I+yT+N, K₂(y)=M(y)k. Die zehn Rohgeraden L haben Rahmen a_L,b_L mit a_{L,0}=1, [a_L] kein Y-Punkt (FE), λ_L≠0, ν_L=n_L^[2], kubisch unisolvente Normalen n_L. Ihre Pfade und gepaarten Zeilen sind

\[
 h_L(y)=M(y)z_L=\lambda_L(ya_L+b_L)^2\otimes\nu_L,
 \qquad q_L=\lambda_La_L\otimes\nu_L,\quad p_L=\lambda_Lb_L\otimes\nu_L.
\]

Für R=ker(F^Ω→U′), e_L↦(q_L,p_L), gilt dim R=3. Defekt bedeutet A_{n_L}z_L=s_Lk, s_L≠0. K meidet jede defekte Gerade, t≥1, K ist nichtkollinear (DQ C18); AS gibt sogar |K|≥6. Bei ρ=3 sind alle defekten Geraden regulär und unmarkiert, haben nur Einerblöcke auf L und d_L≤5 (DQ C9–C13). Nichtdefekte Ausnahmegeraden kosten acht Blockdimensionen und tragen höchstens zwei Markierungen; daher gibt es höchstens zwei (drei kosten mindestens 24−6>17). Im Folgenden zählt e alle Ausnahmegeraden, die hier automatisch nichtdefekt sind; r=|Λ|, Λ die nichtdefekten regulären Geraden. Es gilt r+t+e=10.

## 1. Was die Wurzel in MR1 genau leistet und warum sie nicht ersetzbar ist

**hergeleitet (Prosa)** — Aus FP10/FP11 und den in OM §1 übernommenen expliziten Lifts folgt für jedes c∈R ein lineares Skalarpolynom d_c(x) mit

\[
 \sum_L c_L F_{L,P}(x)z_{L,P}=d_c(x)k_P
 \quad\text{für jeden Block }P.\tag{RE1}
\]

Hier z_{L,P}=pr_P z_L, k_P=pr_P k. Auf L ist F_{L,P}(x)=(x+τ_{L,P})/(τ_{L,P}+b_{L,0}), außerhalb L ist die feste zulässige Indexwahl i=i_L mit c_i=b_{L,i}+a_{L,i}b_{L,0}≠0 beizubehalten:

\[
 F_{L,P}(x)=1+(x+b_{L,0})(P_i+a_{L,i})/c_i.
\]

**Charakteristik 2:** Die Pluszeichen sind diejenigen der Liftidentität z+(x+b₀)v⁰. Die formale Variable x bleibt von einer Auswertung des Operators M unabhängig. RE1 ist FP18 vor Abspaltung der Nichtinzidenzanteile, direkt aus den Liftidentitäten; es wird kein singulärer Operator gekürzt.

**hergeleitet (Prosa)** — Setze für einen zweiten Parameter y den Operator M_P(y) an RE1 an. Blocktreue liefert die zweivariable Identität

\[
 \sum_L c_L F_{L,P}(x)h_{L,P}(y)=d_c(x)K_{2,P}(y),\qquad
 K_{2,P}(y)=M_P(y)k_P.\tag{RE2}
\]

Auf K gilt für defekte L wegen C12/C13 (K∩L=∅, A_n kommutiert mit T,N)

\[
 h_{L,P}(y)=\frac{s_L}{n_L(P)}K_{2,P}(y).\tag{RE3}
\]

Auf allen anderen Blöcken außerhalb L ist h_L null. Für nichtdefekte L ist h_L bereits in X_L. RE2 erklärt die beiden Funktionen der alten gemeinsamen Wurzel α: Sie tötet d_c(x)K₂(α) für **alle** Relationen, und sie entfernt zugleich sämtliche Nichtinzidenzanteile der defekten Rohpfade, unabhängig von c. Erst dann ist der reine Tensor h_L(α) als Ganzes auf L getragen. Die Polynomform in x bleibt für die Büschelgleichungen erforderlich (OM §1).

**hergeleitet (Prosa)** — Bei ρ=3 sind k,Tk,Nk unabhängig. Für jedes projektive (u:v) gilt

\[
 u^2k+uvTk+v^2Nk\ne0.
\]

Das gilt auch über dem algebraischen Abschluss, da lineare Unabhängigkeit bei Körpererweiterung erhalten bleibt. Insbesondere gibt es für **jede** defekte Gerade und **jede** Auswertung mindestens einen nichtnulligen Blockanteil auf K außerhalb L, nach RE3. Die projektive Stelle (1:0) ist keine Ausnahme. Das widerlegt die Möglichkeit einer globalen MR1-Spezialisierung im ursprünglichen Tensorraum, nicht die Möglichkeit beliebiger anderer Beweismethoden.

**hergeleitet (Prosa)** — Auch eine konstante Kombination der drei Koeffizienten des y-Polynoms rettet diesen Weg nicht. Für θ=(u,v,w)∈F³ setze C_θ=uI+vT+wN. Dann ist C_θk=uk+vTk+wNk genau dann null, wenn θ=0. Ferner ist

\[
 C_\theta z_L=\lambda_L\bigl(u a_L^2+v(a_L\otimes b_L+b_L\otimes a_L)+w b_L^2\bigr)\otimes\nu_L.
\]

In der Rahmenbasis der ersten zwei Faktoren ist die Matrix [[u,v],[v,w]]. Sie hat genau dann Rang eins, wenn θ≠0 und uw=v². **Charakteristik 2:** Die Determinante ist uw+v². Nur dieser Rang-eins-Fall ist eine projektive Auswertung bis auf Skalar (auch über nichtperfekten Körpern: bei u≠0 ist der Tensor u(a+(v/u)b)², sonst v=0). Jede andere Wahl zerstört bereits die pure Quadratrichtung, die für MR2/MR3 gebraucht wird. Die gemeinsame Koeffizientenkombination kann weder allgemein den Defekt entfernen noch einen neuen reinen Zielpunkt erzeugen.

**hergeleitet (Prosa)** — Äquivalent hat der Raum 𝒞={f(K₂(y)):f∈V*} Dimension drei und ist ganz F[y]_{≤2}. Kein von null verschiedenes lineares Funktional auf den skalaren Quadriken annihiliert sämtliche Elemente von 𝒞. Für eine einzelne Relation kann d_c eine Nullstelle haben; die Wahl ist aber relationsabhängig, und selbst wenn d_c(α)=0 gilt, bleibt RE3 im Allgemeinen nichtnullig. Auch der Kern der linearen Abbildung c↦d_c (Dimension mindestens eins, da dim R=3 und deg d_c≤1) löst das Inzidenzproblem nicht: Für diese Relationen verschwindet rechts RE1/RE2, links bleiben die nichtinzidenten Terme. Die Abbildung hängt zudem von den Liftwahlen ab; mit linear gewählten Liftsektionen kann man alle d_c null machen, ohne die Rohpfadträger zu ändern. Sie ist daher für sich kein zusätzlicher Rangfilter.

## 2. Der lokale Ersatz und seine genaue Reichweite

### 2.1 Blockweise Auswertung

**hergeleitet (Prosa)** — Für einen festen y=α setze K_α={P∈K:K_{2,P}(α)≠0}. Auf allen P∉K_α gilt bereits die homogene Gleichung

\[
 \sum_{L\ni P}c_L F_{L,P}(x)h_{L,P}(\alpha)=0.\tag{RE4}
\]

Das umfasst alle P außerhalb K, außerdem die Blöcke von K mit einer lokalen Defektwurzel. Begründung: Rechts in RE2 steht null, und die nichtinzidenten Beiträge RE3 verschwinden an genau diesen Blöcken. Das ist die wörtliche lokale Form von MR1, inklusive der formalen x-Variable; sie gilt für jede Relation und hängt auf diesen Blöcken nicht von der Indexwahl ab.

**hergeleitet (Prosa)** — Für jedes P∈K hat der lokale Koeffizientenraum ⟨k_P,T_Pk_P,N_Pk_P⟩ Dimension 1 oder 2. Er besitzt also mindestens eine annihilierende Kombination C_θ mit θ≠0. Daraus folgt jedoch keine lokale Auswertungsnullstelle: Der Kern der Abbildung θ↦C_θk_P muss die Konik uw=v² schneiden. Bei lokalem Rang zwei ist der Kern nur eine Gerade im dreidimensionalen Koeffizientenraum, projektiv ein Punkt, der außerhalb der Konik liegen kann.

**hergeleitet (Prosa)** — Ein rein lokales Hindernis, das selbst mit voller Begleiteigenbasis verträglich ist: Auf einem Zweierblock wähle T_P,N_P diagonal so, dass M_P(y)=diag((y+α₁)(y+α₂),(y+α₃)(y+α₄)) mit vier verschiedenen α_i, und k_P=(1,1). Beide Begleitmatrizen besitzen je zwei verschiedene Wurzeln im Körper, aber M_P(y)k_P hat keine gemeinsame Nullstelle. Das ist nur eine lokale Modellfamilie, kein SC/FE-Gegenmodell; sie zeigt, warum Blocktreue, dim X_P≤2 und eine diagonalisierbare Begleitmatrix allein keine lokale Wurzel erzwingen. Bei lokalem Rang eins ist dagegen das Skalarpolynom wegen der Begleiteigenbasis in zwei verschiedene Linearfaktoren zerlegt: Die Einschränkung auf Fk_P⊕Fk_P ist diagonalisierbar und die 2×2-Begleitmatrix nicht skalar. Auch dann können verschiedene Blöcke verschiedene Wurzelpaare haben. Bei dim X_P=1 ist M_P(α) an einer lokalen Wurzel der Nulloperator und liefert dort keine Inzidenzinformation.

**offen** — Eine blockabhängige Wahl α_P könnte nur dann RE4 auf ganz K erzwingen, wenn jeder lokale Defektvektor überhaupt eine Wurzel hat. Selbst unter dieser Zusatzannahme sind die resultierenden Blockvektoren h_{L,P}(α_P) nicht die Blockzerlegung eines einzelnen reinen Tensors h_L(α). Der Quartiktest aus DQ C10/MR2 setzt genau eine solche gemeinsame Tensorsumme voraus. Die fünf bzw. sechs unabhängigen transversalen Beiträge lassen sich daher nicht unverändert aus MR2 übernehmen. Entsprechendes gilt für unterschiedliche θ_P, auch wenn sie lokale Annihilatoren sind.

### 2.2 Wurzelfreier Quotient: homogene Inzidenzgleichung auf allen Blöcken

**hergeleitet (Prosa)** — Es gibt dennoch eine einheitliche homogene Gleichung mit echter Inzidenz, wenn man den Verlust an Blockinformation ausdrücklich mitführt. Definiere

\[
 J_P=\begin{cases}Fk_P,&P\in K,\\0,&P\notin K,\end{cases}
 \qquad Q_P=X_P/J_P,\qquad Q=\bigoplus_P Q_P,
 \quad \varpi_P:X_P\longrightarrow Q_P.
\]

Dann hat Q Dimension 17−|K|. Auf K sind alle nichtinzidenten z_{L,P} proportional k_P (C12/C13, RE3 am Leitkoeffizienten); außerhalb K gibt es keine. Anwendung von varpi_P auf RE1 ergibt daher ohne Spezialisierung

\[
 \boxed{\sum_{L\ni P}c_L\frac{x+\tau_{L,P}}{\tau_{L,P}+b_{L,0}}\,
                  \varpi_P(z_{L,P})=0\quad\text{in }Q_P[x]_{\le1},\quad\forall P.}\tag{RE5}
\]

Voraussetzungen sind nur die direkten Blockdaten, D=Fk, die Liftidentitäten und der gemeinsame Nichtinzidenzträger. Auf P∈K ist die Summe automatisch über nichtdefekte Geraden. RE5 ist unabhängig von der Wahl der Liftindizes: Eine Änderung eines Liftvektors um ein Vielfaches von k wird blockweise entfernt, und auf L ist F_{L,P} ohnehin kanonisch. RE5 gilt auch bei ρ=3. Anders als bei MR1 sind die Vektoren auf K jedoch Quotientenbilder, nicht die wirklichen Markierungsrichtungen.

**hergeleitet (Prosa)** — Die entsprechende Form nach jeder Auswertung α ist ebenfalls gültig: Ersetze in RE5 den Quotienten Q_P durch Q_P(α)=X_P/FK_{2,P}(α), wobei bei K_{2,P}(α)=0 der Quotient X_P ist, und z_{L,P} durch h_{L,P}(α). RE2/RE3 ergeben dieselbe homogene Gleichung in diesem Quotienten. Die lineare Abbildung X_P→Q_P(α), v↦M_P(α)v mod FK_{2,P}(α), annihiliert J_P und faktorisiert daher durch Q_P. Bei invertierbarem M_P(α) ist sie auf Q_P ein Isomorphismus; bei singulärem M_P(α) kann sie weitere Richtungen verlieren. Formal über F(y) sind alle M_P(y) invertierbar (monische Leitmatrix), sodass die quotientierten Zweivariable-Gleichungen genau RE5 entsprechen, nicht mehr. Die Wahl verschiedener Spektralwerte kann allein keine zusätzliche lineare Bedingung auf c gegenüber RE5 erzeugen.

**hergeleitet (Prosa)** — Auf P∉K bleibt die volle Blockinformation erhalten: Bei einer einzigen aktiven inzidenten Komponente ist keine Relation möglich; bei genau zwei müssen die z-Richtungen proportional und die Parameter τ gleich sein. Bei drei aktiven Λ-Markierungen in einem Zweierblock sind die drei Richtungen paarweise unabhängig (in dem Sinne, dass je zwei unabhängig sind); der Relationsraum der drei Vektoren ist eindimensional. Der x-Koeffizient und der konstante Koeffizient von RE5 erzwingen dann einen gemeinsamen Parameter τ für die drei Geraden (derselbe Koeffizientenvektor muss beide Relationen erzeugen). **Charakteristik 2:** Die Richtungsverschiedenheit folgt aus Frobeniusinjektivität für ν_L. Dieser lokale Test ist die in FA §5 genannte Parameterkopplung, hier ausdrücklich auf P außerhalb K angewandt.

**offen** — Auf einem Einerblock in K ist Q_P=0; RE5 ist dort leer. Auf einem Zweierblock in K ist Q_P eindimensional; verschiedene Markierungsrichtungen können im Quotienten proportional werden, und eine kann verschwinden. Daher kann man dort weder den Mindestgrad drei der MR3-Gruppen noch den Richtungsvergleich aus FP3 voraussetzen. Bei zwei nichtnulligen Quotientenbeiträgen erzwingen die zwei Koeffizienten von RE5 nur gleiche Parameter, nicht die Unmöglichkeit der Beiträge. Auch hat eine defekte Gerade keine Markierungen, und ihre inzidenten Blöcke sind Einerblöcke. Die unmarkierten Komponenten sind keine ν_L-Eigenlinien aus EI. Das ist die konkrete Grenze dieses Ersatzes.

## 3. Die verlorene Information ist ein expliziter Konsistenzoperator auf K

**hergeleitet (Prosa)** — RE5 lässt sich exakt ergänzen. Für jeden Koeffizientenvektor c∈F^Ω setze

\[
 A_P(c;x)=\sum_{L\ni P}c_L\frac{x+\tau_{L,P}}{\tau_{L,P}+b_{L,0}}z_{L,P},
 \qquad E(c)=(\varpi_P A_P(c;x))_P.
\]

E ist eine lineare Abbildung in ⊕_P Q_P[x]_{≤1}. Schreibe Z=ker E. Für c∈Z und P∈K existiert ein eindeutiges lineares Polynom a_P(c;x) mit A_P(c;x)=a_P(c;x)k_P; für P∉K gilt A_P=0. Setze

\[
 b_P(c;x)=\sum_{L\,\mathrm{defekt}} \frac{c_Ls_L}{n_L(P)}F_{L,P}(x),\quad P\in K,
\]

und definiere den linearen Operator auf Z

\[
 H(c)=[(a_P(c;x)+b_P(c;x))_{P\in K}]
 \in (F^K/F\mathbf1)\otimes F[x]_{\le1}.\tag{RE6}
\]

**Charakteristik 2:** Das Plus entspricht FP18; hier wird das gesamte lineare Polynom pro Block verglichen, nicht nur ein Wert. Die Nenner n_L(P) sind nichtnullig. Die Wahl eines Referenzblocks in K macht H zu zwei skalaren Differenzgleichungen je anderem Block. Ein Wechsel der Liftindizes verändert den Tupelrepräsentanten nur um ein Diagonalpolynom, also H nicht.

**hergeleitet (Prosa)** — Damit gilt exakt

\[
 \boxed{R=\{c\in Z:H(c)=0\}.}\tag{RE7}
\]

Hinrichtung: FP18 ergibt a_P+b_P=d_c für alle P∈K. Rückrichtung: H(c)=0 heißt, dass diese Polynome dasselbe d_c(x) sind; auf P∉K ist A_P bereits null. Damit gilt die vollständige Liftidentität RE1. Auf ihren x-Koeffizienten B anwenden liefert Σ c_L(q_L,p_L)=0. Diese Argumentation benutzt die von OM übernommene Äquivalenz und keine Kürzung an einem Spektralwert. RE7 separiert den exakt inzidenten Quotiententeil vom Nichtinzidenzteil. Es ist kein neuer unabhängiger Zwang zusätzlich zum vollständigen FP18.

**hergeleitet (Prosa)** — Eine nützliche Deckungsbedingung folgt schon für t=1. Sei L_* die einzige defekte Gerade und c∈R mit c_*=c_{L_*}≠0. Falls an einem P∈K keine aktive inzidente Komponente einer nichtdefekten Gerade vorhanden ist, gilt a_P=0. Für zwei solche verschiedene Punkte P,Q müssten nach RE6/RE7 die Polynome

\[
 \frac{F_{L_*,P}(x)}{n_*(P)}=\frac{F_{L_*,Q}(x)}{n_*(Q)}\tag{RE8}
\]

übereinstimmen, weil c_*s_*≠0. Bei x=b_{*,0} ist jeder Zähler eins, also n_*(P)=n_*(Q). Der x-Koeffizient liefert dann P_i=Q_i (mit der fest gewählten Koordinate i und c_i≠0). Auf der affinen Karte P₀=Q₀=1 sind die beiden Funktionen n_*(P) und P_i gemeinsam injektiv: Die lineare Richtung b_*+b_{*,0}a_* liegt in der Geradenrichtung, ihre i-te Koordinate c_i ist nichtnullig, und n_* hat einen nichtnulligen affinen linearen Teil (L_* enthält den affinen Punkt a_*). Deshalb sind die beiden linearen Teile unabhängig. P=Q, Widerspruch. Somit

\[
 \boxed{t=1,\ c_*\ne0\quad\Longrightarrow\quad
 \text{mindestens } |K|-1\text{ Punkte von }K\text{ tragen aktive nichtdefekte Inzidenzen}.}\tag{RE9}
\]

Insbesondere verlangt dies unter AS' Trägerschranke mindestens fünf Punkte. „Aktiv“ meint hier c_L≠0 und z_{L,P}≠0, nicht nur geometrisches Liegen auf L. RE9 erhält einen Teil der in MR1 verlorenen Trägerinformation direkt aus der Rationalität der Nichtinzidenzfaktoren. Es liefert noch keine Mindestzahl unabhängiger Markierungsrichtungen pro solchem Punkt.

## 4. Quartiktest und Rahmenhyperebene

**übernommen (Quelle)** — AS (I): Für m(n)=(Σ n_i E_i)⊗n^[2] mit den gemischten Tensoren E_i gilt Q₄(n)=A_n m(n)∈V∞, homogen vom Grad vier. An den zehn Normalen sind die Werte bei nichtdefekten Geraden null, bei defekten Geraden nichtnullige Vielfache von Tk. Aus der Unisolvenz für Kubiken folgt Rang zehn der Quartikauswertungen und Koeffizientenrang von Q₄ höchstens sechs. AS' GF(16)-System hat Quartikrang fünf und erlaubt auf der Ebene der gekoppelten Pfadbilder neun nichtdefekte reguläre Geraden plus eine leere Defektgerade; es scheitert ausdrücklich an der Operatorfortsetzung (II). Dies ist kein vollständiges SC/FE-Beispiel und wird hier nicht nachgerechnet.

**hergeleitet (Prosa)** — Der Quartiktest kontrolliert gerade den gemischten Koeffizienten Tk des Defektpolynoms, nicht eine gemeinsame annihilierende Kombination der drei Koeffizienten. Selbst wenn alle Q₄-Werte auf der Geraden FTk liegen, ist Tk bei ρ=3 nicht null. Ein Skalarfunktional, das diesen Wert annihiliert, liefert deshalb noch keine Auswertung, die k und Nk gleichzeitig entfernt. Der Koeffizientenrang ≤6 ist eine zusätzliche Bedingung an die **Blockgeometrie**, aber keine aus (I) unmittelbar folgende Schranke für den Konsistenzoperator H auf Z. Das Beispiel AS zeigt die Grenze der geometrischen Vorstufe, nicht die Existenz eines Kandidaten für RE7 mit voller Eigenbasis.

**übernommen (Quelle)** — FA (F5)/(F6): Die Rahmen erfüllen g₁(a_L)+g₂(b_L)=0 mit (g₁,g₂)≠0, und für einen gemeinsamen linearen Tensor Υ gilt g₁(P)T_P+g₂(P)N_P=Υ_P|_{G_P}. Diese Aussagen sind aus FA übernommen, nicht erneut aus Brent hergeleitet.

**hergeleitet (Prosa)** — Auf k_P liefert F6 eine P-abhängige Relation mit rechter Seite Υ_P k_P. Sie ist weder eine Annihilation von k_P noch eine P-unabhängige Relation zwischen k,Tk,Nk. Selbst wenn Υ_P k_P ein Vielfaches von k_P ist, ergibt das nur eine lokale Kombination C_{θ_P}k_P=0; sie braucht nicht die Konikbedingung aus §1 zu erfüllen. Ein global gleiches nichtnulliges θ ist bei ρ=3 unmöglich. Die Rahmenhyperebene kann die gemeinsame Wahl der Parameter und damit E,H einschränken, liefert aber ohne zusätzlichen Satz keine homogene Inzidenzgleichung mit den ursprünglichen Vektoren. Insbesondere wird aus g₁(a)+g₂(b)=0 nicht gefolgert, dass alle b_{L,0} gleich sind oder dass ein gemeinsamer Spektralwert ein Ziel aller defekten Geraden wäre.

## 5. Kleinster offene Teilfall und genau fehlender Satz; Abbruch

**offen** — Teilfrage 1 ist im für MR benötigten Sinn nicht abgeschlossen. RE4 und RE5 sind genaue homogene Ersatzgleichungen; der neue Quotient verliert aber gerade auf K die für MR2/MR3 nötigen Richtungen. Die zusätzlichen Bedingungen aus AS und FA müssen mit der konkreten Blockzerlegung und den gemeinsamen Operatoren verbunden werden. Es ist nicht gezeigt, dass überhaupt kein anderer, etwa von den Relationen abhängiger Ersatz möglich ist.

**hergeleitet (Prosa)** — Kleinster Defekt-/Ausnahmekomplexitätsfall: (r,t,e)=(9,1,0), also eine einzige reguläre defekte Gerade, keine Ausnahme, und im besonders einfachen Unterfall d_{L_*}=0. Hier bedeutet „kleinster“ minimal t und e (nur eine äußere Gerade, keine Ausnahme), nicht kleinster r; es wird keine Existenz im vollen Rahmen behauptet. Genau diesen leeren Typ lässt die DQ-Tabelle lokal zu, und AS liefert dafür eine geometrische Vorstufe, die aber nicht den Operatorentest (II) erfüllt. Rein nach der Zahlengleichung r+t+e=10 und e≤2 wären bei minimalem r=0 die Tupel (0,8,2),(0,9,1),(0,10,0) möglich; sie werden nicht weiter untersucht. Für die Lücke des Ersatzes genügt bereits der Ein-Defekt-Typ, statt auf möglichst viele defekte Geraden auszuweichen.

**hergeleitet (Prosa)** — Bei d_{L_*}=0 ist E(e_{L_*})=0, weil auf L_* keine Blockkomponente existiert und auf K alle Nichtinzidenzanteile quotientiert werden. Damit sieht die homogene RE5 diese ganze Gerade überhaupt nicht. H(e_{L_*}) ist dagegen nicht null: Sonst wären alle F_{L_*,P}(x)/n_*(P) konstant in P, im Widerspruch zu RE8 und |K|≥3. Schon die Auswertung bei x=b_{*,0} würde alle n_*(P) gleich machen, was wegen der Nichtkollinearität von K unmöglich ist. Es liegt also ein wirklicher Informationsverlust des Quotienten vor (für den isolierten Koeffizientenvektor, nicht die Behauptung einer Paarrelation auf nur einer Gerade).

**offen** — Genau fehlender Satz, in einer für den Ein-Defekt-Typ isolierten Form: Unter den **gemeinsamen** SC/FE-, Kubik-, Rohpfad-, Blockoperator- und Eigenbasisbedingungen bei ρ=3 muss die durch RE5 zugelassene Kompensation auf K durch aktive nichtdefekte Geraden so beschränkt werden, dass die Konsistenzgleichungen RE6 nicht drei unabhängige Paarrelationen tragen können. Die entscheidende lokale Lücke ist, ob sich die Defektfunktion P↦s_*F_{L_*,P}(x)/n_*(P) auf allen Punkten von K gleichzeitig durch die inzidenten Komponenten nichtdefekter Geraden bis auf ein Diagonalpolynom kompensieren lässt, ohne die echte Richtungs- und Eigenpolynomstruktur zu verletzen. RE9 ist eine notwendige Deckungsbedingung dafür, aber keine Unverträglichkeitsaussage.

**hergeleitet (Prosa)** — Als exakt abgegrenztes lineares Teilsystem (keine Rechnung): Für den leeren Ein-Defekt-Typ sei E_Λ die auf die neun nichtdefekten regulären Spalten eingeschränkte Abbildung E, Z_Λ=ker E_Λ, H_Λ der Konsistenzoperator auf Z_Λ mit c_*=0. Setze b_*=[(s_*F_{L_*,P}(x)/n_*(P))_{P∈K}]. Dann sind die zulässigen Koeffizienten genau

\[
 c_\Lambda\in Z_\Lambda,\quad c_*\in F,\quad
 H_\Lambda(c_\Lambda)+c_* b_*=0.\tag{RE10}
\]

Die fehlende Aussage ist hier beispielsweise, dass b_* außerhalb H_Λ(Z_Λ) liegt **und** dim ker(H_Λ|_{Z_Λ})≤2, oder allgemeiner

\[
 \dim\ker(H_\Lambda|_{Z_\Lambda})
   +\mathbf1_{b_*\in H_\Lambda(Z_\Lambda)}\le2.\tag{RE11}
\]

Dies benennt die noch zu kontrollierende Kompensation und die Dimension der reinen Λ-Relationen separat; insbesondere wird FP9 bei ρ=3 nicht eingeschmuggelt. RE11 ist eine hinreichende Arbeitsaufgabe im kleinsten bezeichneten Typ, keine bereits hergeleitete Rangschranke. Die Einträge in RE10 sind aus den **echten** gemeinsamen Rohdaten zu bilden, nicht mit freien Fehlerskalaren. Als Eingangsbedingungen für einen möglichen späteren Systemtest bleiben AS (I)/(II), FA (F5)/(F6), die innere direkte Zerlegung und die kubische Unisolvenz bestehen. Keine Feldsuche, kein Lösen dieses Systems.

**hergeleitet (Prosa)** — Bilanz: Der klassische MR1-Mechanismus ist bei ρ=3 formal ausgeschlossen; der wurzelfreie Quotient RE5 samt RE6/RE7 ist exakt, RE4 gibt die vollständige lokale MR1-Reichweite, RE9 eine neue notwendige Deckungsbedingung. Die fehlende Kontrolle steht in RE10/RE11; eine unabhängige Gegenlesung sollte besonders die Indexunabhängigkeit von RE6 und die Injektivität der affinen Funktionen in RE8 prüfen. Teilfrage 2 (allgemeine Schranken für r und dim R) wird gemäß Abbruchregel nicht begonnen. Keine Profil-für-Profil-Arbeit, kein Statuswechsel, keine Repository-Änderung.
