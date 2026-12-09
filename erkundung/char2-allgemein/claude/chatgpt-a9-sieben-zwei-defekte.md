Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: sieben Λ-Geraden, drei Defektgeraden

**hergeleitet (Prosa)** — Urteil: Teilfrage 1 reduziert sich im übernommenen Rahmen auf einen gemeinsamen Zweierträger im Fernvektorraum: An jeder Defektgeraden müssen genau zwei der sieben übertragenen Richtungen paarweise denselben Schnittpunkt besitzen, und in jedem dieser Paare steht genau eine tatsächliche Blockrichtung. Insbesondere entfallen sämtliche Fälle mit einer leeren Defektgeraden, und die beiden verbleibenden Fernrichtungen liefern zwei gemeinsame *lokale Zielparameter*, jedoch keine gemeinsame Nullstelle von K₂. **offen** — Die simultane Kompensation dieses Zweierträgers ist noch nicht ausgeschlossen; deshalb Abbruch nach Teilfrage 1, ohne Untersuchung von (7,2,1).

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`09a8f5453794674a7f7f7258033f14be4c97f56b`](https://github.com/Justus42/matmul-rank-n2m/commit/09a8f5453794674a7f7f7258033f14be4c97f56b). Lesebasis (Pfade relativ zu `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-sieben-zwei-defekte.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz |
| SZ | `claude/chatgpt-a9-sieben-eins-zwei.md` | ganz, Blob `c04f9ae8` |
| LR | `claude/chatgpt-a9-lambda-rho3.md` | ganz, Blob `dd41799f` |
| OL | `claude/opus-gegenlesung-a9-lambda-rho3.md` | Übersicht, §§3–6, Blob `e2528595` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | §§1–3, Blob `9ce2f048` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, Blob `d4f2451e` |
| AS | `openrouter/astra-a9-rho3.md` | optional, Eingänge/Träger und (I), Zeilen 7–41, Blob `f6e00854` |

**hergeleitet (Prosa)** — Bei den abschließenden Zeilenabrufen von RE und DQ waren auch der Anfang von RE §4 und die Überschrift von DQ §6 sichtbar; sie werden nicht zusätzlich benutzt. Keine gesperrte Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Keine Rechnung, Feldsuche, externe Recherche, Lean, Fremdmodell-Anfrage, Subagent oder Repo-Änderung. Die SC/FE-Grundlagen, insbesondere [a_L] kein Y-Punkt, werden wie in OL übernommen, nicht erneut aus Brent hergeleitet.

**übernommen (Quelle)** — Notation aus LR §0, SZ §0, DQ C7–C15: V = ⊕ X_P (innere direkte Summe im Tensorraum), X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, dim V=17, dim X_P≤2. P² ist das Tensorquadrat. V ist der Kern der Diagonalkontraktion tr. T,N sind blocktreu, M(x)=x²I+xT+N, D=ker(π₀,π₀T,π₀N)=Fk, K=supp k, D⁺=⟨k,Tk,Nk⟩⊆V∞=ker π₀, dim V∞=8, dim D⁺=ρ=3. Für eine Gerade L mit Normaler n_L sei ν_L=n_L^[2], A_n=Σ_P n(P)pr_P und h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L. Die zehn Normalen sind kubisch unisolvent. Insbesondere gehen höchstens vier Ω-Geraden durch einen Punkt. Jede Λ-Gerade hat drei verschiedene tatsächliche Markierungen, z_L und w_L haben dort genau drei nichtnullige Komponenten der Richtung P²⊗ν_L (FL/EI, LR §1, SZ1). Die w_L liegen in V∞. Auf jeder defekten Geraden H gilt A_{n_H}h_H=s_H K₂ mit K₂=M(x)k, s_H≠0, K∩H=∅. H hat ausschließlich unmarkierte Einerblöcke, d_H≤5. AS liefert |K|≥6, bei leerer Defektgeraden |K|≥8. Keine Annahme voller Fasern auf K.

**übernommen (Quelle)** — LR10/OL §6: Bei r=7 bilden die sieben Λ-Paare eine Basis von U′; die sieben w_L zusammen mit k bilden eine Basis von V∞ (B-Bilder der w_L sind die Paarbilder). R→F^{Ω∖Λ} ist ein Isomorphismus. In Teilfrage 1 sind die drei äußeren Geraden H₁,H₂,H₃ defekt. Die zugehörigen Einheitsrelationen heißen c^j (äußeres Tupel e_j).

## 1. Teilfrage 1: drei Defekt-Einheitsrelationen

**hergeleitet (Prosa)** — RE1 und SZ2 gelten für c^j unverändert mit H=H_j: Die beiden anderen defekten Geraden haben Koeffizient null. Schreibe C_P(c;x)=Σ_{L∈Λ,P∈L} c_L F_{L,P}(x)z_{L,P}, F_{L,P}=(x+τ_{L,P})/(τ_{L,P}+b_{L,0}) auf L. Für einen festen zulässigen Liftindex außerhalb H gilt

\[
 C_P(c^j;x)=\begin{cases}
 (d_j(x)+s_jF_{H_j,P}(x)/n_j(P))k_P,&P\in K,\\
 F_{H_j,P}(x)z_{H_j,P},&P\in H_j,\\
 0,&P\notin K\cup H_j.
 \end{cases}\tag{SD1}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Das Umstellen erfolgt mit Plus. Wie in SZ2/RE8 sind die Polynome a_P^j=d_j+s_jF_{H_j,P}/n_j(P) für verschiedene P∈K paarweise verschieden. Einsetzen bei x=b_{H_j,0} und der x-Koeffizient ergeben bei Gleichheit n_j(P)=n_j(Q) und P_i=Q_i; die beiden affinen Funktionen sind unabhängig. Also deckt jede Einheitsrelation mindestens |K|−1 Punkte durch aktive Λ-Markierungen. Die folgende neue Kopplung benutzt zusätzlich die ganze Fernvektorbasis, nicht nur diese drei Deckungszahlen.

### 1.1 Sieben übertragene Richtungen auf jeder Defektgeraden

**hergeleitet (Prosa)** — Fixiere H. Sei X_H die Summe seiner tatsächlichen Blöcke und W_H=(Γ²(ker n_H)⊗F³)∩V. Wie LR7/OL §4 hat W_H Dimension acht. Auf V gilt π₀A_n=π_n. Daher ist W_H=ker π_{n_H} (Symmetrie der ersten zwei Faktoren), und A_{n_H} bildet W_H genau auf V∞∩X_{P∉H} ab: Für jedes Element dieses Schnitts invertiert man A_{n_H} auf der Blocksumme außerhalb H, und die Kontraktion π_n des Urbildes ist null. Der Kern auf W_H ist X_H. Also hat die Projektion von V∞ auf X_H Rang d_H. Da k auf H null ist, müssen die w_L diesen ganzen Raum auf H erzeugen.

**hergeleitet (Prosa)** — Ein Einerblock auf H kann höchstens eine Λ-Markierung tragen; verschiedene Normalen haben verschiedene quadrierte Richtungen (Frobeniusinjektivität, **Charakteristik 2**). Weil jede Λ-Gerade H höchstens einmal trifft und alle w_L nur an ihren Markierungen getragen sind, folgt: Jeder Blockpunkt auf H ist von genau einer Λ-Gerade markiert, und diese Zuordnung ist injektiv. Bezeichne die Menge dieser d_H Λ-Geraden mit D_H (nicht der Defektraum D). Für L∈D_H setze u_{H,L}=(w_L)_P, P=L∩H, die nichtnullige tatsächliche Blockrichtung. Für L∉D_H setze u_{H,L}=A_{n_H}^{−1}w_L, wobei nur auf der Blocksumme außerhalb H invertiert wird. Diese sieben Vektoren sind unabhängig: Die ersten bilden eine Basis von X_H, die anderen haben unabhängige A_n-Bilder w_L und liegen außerhalb X_H.

**hergeleitet (Prosa)** — LR4–LR6 gelten für die zweite Sorte, denn alle Markierungen meiden H, auch wenn sie nicht sämtlich in K liegen. Skalare Blockmultiplikation erhält U_L, π_n des Urbilds ist null; mit der Schnittformel aus OL §3 folgt

\[
 u_{H,L}\in F^{\times}Q_{H,L}^{2}\otimes\nu_L,
 \qquad [Q_{H,L}]=L\cap H \quad(L\in\Lambda).\tag{SD2}
\]

**hergeleitet (Prosa)** — Auch die erste Sorte erfüllt SD2 per Definition. Die sieben Richtungen liegen in W_H. Ihr Spann heißt W_H⁰. An einem Schnittpunkt können höchstens zwei dieser Vektoren liegen, weil P²⊗(P^[2])⊥ Dimension zwei hat und die sieben unabhängig sind. Bei einem tatsächlichen Blockpunkt auf H gehört genau eine der Richtungen zur ersten Sorte. Die übrigen sind *tensorielle* Richtungen, keine zusätzlichen tatsächlichen Blöcke.

### 1.2 Der gemeinsame zweidimensionale Kern

**hergeleitet (Prosa)** — Setze W=⟨w_L:L∈Λ⟩, J=D⁺∩W. Wegen V∞=Fk⊕W und k∈D⁺ ist dim J=2. Schreibe J in den sieben w-Koordinaten und nenne S die Menge der Indizes, deren Koordinatenfunktional auf J nicht null ist. Für alle H gilt S∩D_H=∅, denn D⁺ verschwindet auf H und pro Blockpunkt auf H gibt es genau eine markierende w-Spalte.

**hergeleitet (Prosa)** — A_{n_H}:U_H→D⁺ ist ein Isomorphismus (C13, ρ=3). Das Urbild von J in U_H liegt in W_H⁰: Für ein Element von J invertiert man seine w-Koordinaten auf den nichtmarkierenden Geraden, der verbleibende Anteil des Urbildes liegt in X_H. Umgekehrt bildet A_n den Schnitt U_H∩W_H⁰ in J. Folglich

\[
 U_H\cap W_H^0\cong J,\qquad \dim(U_H\cap W_H^0)=2.\tag{SD3}
\]

**hergeleitet (Prosa)** — Der Schnitt ist genau der Kern der Projektion des letzten Faktors modulo Fν_H auf W_H⁰. DQ C10 liefert eine Quartikauswertungsrichtung an jedem der p_H verschiedenen Schnittpunkte Q_{H,L}; keine der sieben Spalten projiziert zu null, weil L≠H. **Charakteristik 2:** ν_L annihiliert Q^[2] wegen n_L(Q)=0; Frobeniusinjektivität sichert ν_L∉Fν_H. Je bis zu fünf verschiedene Punkte liefern unabhängige Richtungen. Der Projektionsrang ist nach SD3 fünf, somit p_H∈{5,6,7}. Für L∉D_H ist das Koordinatenfunktional des Kerns in der Basis u_{H,L} genau dasjenige von J in der Basis w_L; für L∈D_H ist es stattdessen der tatsächliche Blockkoeffizient des Urbildes. Diese Unterscheidung ist wesentlich.

**hergeleitet (Prosa)** — Die möglichen Kerne sind elementar:

- p_H=5: zwei doppelt belegte Punkte, drei einfache. Der Kern ist die direkte Summe der beiden eindimensionalen Paarrelationen; genau vier Koordinatenfunktionale sind nichtnullig, paarweise proportional innerhalb eines Paars, zwischen Paaren unabhängig.
- p_H=6: ein doppelt belegter Punkt und fünf einfache. Der Kern enthält die Relation des Doppelpaares. Auf den sechs verschiedenen Quartikrichtungen gibt es genau eine Relation, alle sechs Koeffizienten nichtnullig. Daher sind alle sieben Koordinatenfunktionale nichtnullig. Die fünf einfachen sind proportional zueinander, und die beiden des Doppelpaares sind untereinander sowie von der einfachen Richtung projektiv verschieden.
- p_H=7: alle Koordinatenfunktionale sind nichtnullig und paarweise projektiv verschieden. Genauer sind ihre projektiven Richtungen eine projektive Parametrisierung der sieben Q_{H,L}. Zum Nachweis darf man den Körper algebraisch erweitern und einen affinen Parameter t auf H ohne Fernpunkt unter den sieben wählen. Die Projektionsspalten sind dann skalare Vielfache a_L(1,t_L,…,t_L⁴). Eine Basis des Kerns hat L-te Zeile proportional zu (1,t_L), mit Faktor 1/(a_L∏_{L'≠L}(t_L−t_{L'})). Dies folgt durch Vergleich des Leitkoeffizienten in der Lagrangeinterpolation der Monome vom Grad höchstens fünf auf sieben Punkten. Kein numerischer Test, keine Annahme eines hinreichend großen Grundkörpers.

### 1.3 Aktive Blockrichtungen und zwei große p_H

**hergeleitet (Prosa)** — Ist das Kernkoordinatenfunktional einer tatsächlichen Blockrichtung u_{H,L} nichtnullig, so ist z_{H,P}≠0 an P=L∩H: Andernfalls wäre h_{H,P}(x) identisch null, also auch die Projektion aller U_H-Vektoren auf diesen Block. Nach SD1 ist c^H_L≠0, da L die einzige Λ-Markierung auf P trägt. Hat L eine weitere Markierung auf einer anderen Defektgeraden H′, so muss diese am selben P liegen. Denn an P′∈H′\H liegt weder K noch H, und dort kann der einzige aktive Λ-Beitrag nicht verschwinden. Wir nennen dies den Aktivitätsfilter (SD4).

**hergeleitet (Prosa)** — Bei p_H≥6 sind alle sieben Kernkoordinaten nichtnullig. Folglich D_H=Λ\S (für unmarkierte Indizes stimmen die Kernkoordinaten mit J überein). Sind H und H′ beide vom Typ p≥6, haben sie also dieselbe Markierungsmenge D_H=D_{H′}. Nach SD4 muss jedes L dieser Menge am gemeinsamen Blockpunkt H∩H′ markieren, und wegen des Einerblocks kann es höchstens eines geben. Daher

\[
 \text{zwei Geraden mit }p\ge6\quad\Longrightarrow\quad |S|\ge6.\tag{SD5}
\]

**hergeleitet (Prosa)** — Zwei Geraden vom Typ p=7 sind unmöglich. Ihre projektiven Kernkoordinaten auf S sind dieselben (der gemeinsame Raum J); nach §1.2 gibt es daher eine Projektivität zwischen H und H′, welche die Schnittpunkte mit sämtlichen L∈S einander zuordnet. Im dualen Normalenraum sind die Abbildungen n↦H∩ker n und n↦H′∩ker n lineare Rang-zwei-Projektionen auf zweidimensionale Zielräume, mit Kernen Fn_H bzw. Fn_{H′}. Die Projektivität liefert eine homogene Quadrik in n durch Gleichsetzen der projektiven Ausgaben (2×2-Determinante). Sie ist nicht das Nullpolynom: Zwei Rang-zwei-lineare Abbildungen mit überall proportionalen Ausgaben sind proportional (nach Wahl von zwei Urbildern unabhängiger Ausgaben prüft man deren Summe und den gemeinsamen Kern); hier sind die Kerne verschieden. Diese Quadrik verschwindet auf den beiden Zentren n_H,n_{H′} und auf den mindestens sechs Normalen aus S. Kubische Unisolvenz erlaubt höchstens sieben Normalen auf einer nichtnulligen Quadrik, denn ihre Produkte mit den drei Linearformen bilden einen dreidimensionalen Raum verschwindender Kubiken. Widerspruch. Das Argument gilt auch nach Körpererweiterung.

**hergeleitet (Prosa)** — Ein Typ p=6 und ein Typ p=7 sind ebenfalls unverträglich: Auf S (mindestens sechs Indizes) stehen beim Sechsertyp mindestens vier proportionale einfache Kernkoordinaten, beim Siebenertyp sind je zwei unabhängig. Bei drei Typen p=6 ist D_H dieselbe Menge mit höchstens einem Element. Das doppelt belegte Indexpaar ist für alle drei H dasselbe: Ist D_H leer, liest man es als die beiden Ausnahmen von der fünfgliedrigen Proportionalitätsgruppe ab; ist D_H ein Singleton, liest man auf S entweder zwei Ausnahmen von einer viergliedrigen Gruppe (markierter Index einfach) oder eine Ausnahme von einer fünfgliedrigen Gruppe (markierter Index Teil des Paars). Im zweiten Fall ergänzt der einzige markierte Index das Paar. Die beiden festen Λ-Geraden dieses Paars schneiden sich auf allen drei H. Das wären fünf verschiedene Ω-Geraden durch denselben Punkt, verboten. Damit können nicht alle drei H den Typ p≥6 haben.

### 1.4 Ausschluss bis auf einen Zweierträger

**hergeleitet (Prosa)** — Mindestens ein H hat also p_H=5, woraus |S|≤4 folgt. Nach SD5 gibt es höchstens eine Gerade mit p≥6. Mindestens zwei H haben p=5. Wegen dim J=2 hat S mindestens zwei Indizes. Bei jedem Fünfertyp treffen beide Kernpaare S (sonst hätte die Projektion des Kerns auf die unmarkierten Koordinaten Rang höchstens eins, im Widerspruch zu SD3). Ihre Einteilung auf S in zwei projektive Koordinatengruppen ist für alle Fünfertypen dieselbe, da J fest ist.

**hergeleitet (Prosa)** — |S|=4: Beide Paare bestehen ausschließlich aus unmarkierten Indizes. Zwei Fünfertypen müssten durch beide festen Schnittpunkte der beiden Paare gehen. Diese Punkte sind verschieden, also wären die Defektgeraden identisch. Unmöglich.

**hergeleitet (Prosa)** — |S|=3: Ein festes Paar besteht aus zwei unmarkierten Indizes, das andere aus einem festen unmarkierten Index L und einem markierten Partner. Alle Fünfertypen gehen durch den Schnittpunkt des festen Paars. Drei solche H sind wegen der Fünferkonkurrenz unmöglich, also gibt es genau zwei Fünfertypen und eine Gerade H′ mit p≥6. H′ markiert sämtliche Indizes außerhalb S. Der markierte Partner im zweiten Paar jedes Fünfertyps hat ein nichtnulliges Kernkoordinatenfunktional. Nach SD4 liegt sein Markierungspunkt auf H′, zugleich auf L. Für die beiden Fünfertypen sind diese Punkte verschieden (sonst gingen beide durch denselben Punkt des festen Paars und denselben zweiten Punkt). Damit träfe H′ die von ihm verschiedene Gerade L an zwei Punkten. Unmöglich.

**hergeleitet (Prosa)** — |S|=2: J=⟨w_{L_1},w_{L_2}⟩ für zwei Λ-Geraden. Jeder Fünfertyp hat zwei Paare, jeweils einen unmarkierten Index aus S und einen markierten Partner. Gäbe es eine Gerade H′ mit p≥6, markierte sie alle fünf Indizes außerhalb S. Beide aktiven Blockpartner eines Fünfertyps müssten nach SD4 an ihren beiden verschiedenen Markierungspunkten auf H′ liegen. Unmöglich, da H′ von diesem Fünfertyp verschieden ist. Somit bleibt ausschließlich

\[
 \boxed{J=\langle w_{L_1},w_{L_2}\rangle,\quad p_{H_j}=5\ (j=1,2,3),\quad
 \text{je zwei aktive markierte Partner, }d_{H_j}\ge2.}\tag{SD6}
\]

**hergeleitet (Prosa)** — Dies schließt insbesondere jede leere Defektgerade aus, auch den Fall dreier leerer Geraden. Die Schranke folgt nicht aus einer angenommenen unteren Schranke für d_H in der DQ-Tabelle, sondern aus der gemeinsamen Kerngeometrie. Sie benutzt die drei Defektgeraden und ihre Einheitsrelationen, nicht das globale Quartikranglimit (I).

## 2. Der verbleibende Zweierträger und der genaue fehlende Satz

**hergeleitet (Prosa)** — Für SD6 setze Q_{ij}=L_i∩H_j. Auf jedem H_j sind Q_{1j},Q_{2j} verschieden und tatsächliche Einerblockpunkte, jeweils markiert von einem Partner L′_{ij}∈Λ\S, aber nicht von L_i. Da w_{L_i}∈D⁺⊆X_K, liegen alle drei Markierungen von L_i in K. Der Kernvektor zum i-ten Paar ist ein reiner Tensor Q_{ij}²⊗ν_{H_j} (die letzte Richtung liegt im Kern der Projektion); sein A_n-Bild ist ein nichtnulliges Vielfaches von w_{L_i}. Unter der durch K₂(x,y) gegebenen gemeinsamen quadratischen Parametrisierung von D⁺ entspricht diese reine Richtung einem Parameter α_i, unabhängig von j. Genauer ist A_n h_H=s_H K₂ die lineare Identifikation der drei binären Quadrikkoeffizienten, und die reinen Quadrate auf H sind exakt die Parameterkonik. α_i ist endlich (der Leitvektor k liegt nicht in J), α₁≠α₂. Daher

\[
 K_2(\alpha_i)\in F^\times w_{L_i},\qquad
 [\alpha_i a_{H_j}+b_{H_j}]=Q_{ij}.\tag{SD7}
\]

**hergeleitet (Prosa)** — Das sind keine gemeinsamen Defektwurzeln. Der k-Koeffizient von K₂ in Fk⊕W ist die monische Quadrik (x+α₁)(x+α₂). An Q_{ij} erzwingt SD1 wegen des einzigen aktiven Partners Gleichheit der linearen Faktoren bis auf Skalar, also dessen Markierungsparameter α_i. In der Spezialisation α_i hat h_{H_j} außerhalb K nur den Block Q_{ij} (aus SD3, dem einzelnen Paar), und Φ_{H_j}(α_i) aus RE2 mit x=y=α_i vernichtet gerade diesen Block. Auf K liegt es in den drei markierten Linien von L_i, da K₂(α_i) proportional w_{L_i} ist. Es liegt zudem in V∞ (explizite Lifts, LR/RE); U_{L_i}∩V∞ ist eindimensional, der Fernvektorraum. In der Polynomrelation Σ c_L^j Φ_L=d_j K₂ folgt aus der Unabhängigkeit der sieben w_L damit

\[
 c_L^j\ne0,\ L\in\Lambda\setminus\{L_i\}\quad\Longrightarrow\quad
 \widetilde\psi_L(\alpha_i)=0.\tag{SD8}
\]

**hergeleitet (Prosa)** — Insbesondere markiert jeder aktive Partner außerhalb S beide α_i. Dies ist eine neue Zielkopplung, keine Behauptung, dass alle sieben Λ-Geraden diese Werte markieren. Der volle MR1-Schritt ist weiterhin nicht verfügbar: K₂(α_i) ist an den drei Markierungen von L_i nichtnullig.

**hergeleitet (Prosa)** — Minimaler noch nicht ausgeschlossener Kostentyp: d_{H_1}=d_{H_2}=d_{H_3}=2. Pro i müssen die drei Q_{ij} mindestens zwei verschiedene Punkte sein: Sonst gingen drei H, L_i und der einzige Markierungspartner durch denselben Punkt. An verschiedenen Punkten sind die aktiven Partner verschieden, auch über beide i hinweg: Hat ein Partner zwei verschiedene Markierungen auf der Defektvereinigung, kann er nach SD4 in keiner der beiden zugehörigen Einheitsrelationen aktiv sein. Die Punkte der beiden i-Gruppen sind disjunkt; ein gemeinsamer Punkt wäre L₁∩L₂, und auf einer dort durchgehenden H würden die beiden Paarpunkte zusammenfallen. Somit sind vier oder fünf verschiedene Partner erforderlich (sechs sind wegen |Λ\S|=5 ausgeschlossen). Bei vier Partnern liegt je eine Doppelkonkurrenz in jeder i-Gruppe vor, die beteiligten H-Paare sind verschieden. Bis auf Umnummerierung ist der Typ Q_{11}=Q_{12}, Q_{21}=Q_{23}, mit den beiden übrigen Punkten Q_{13},Q_{22} verschieden. Die Defektvereinigung kostet darin vier Einerblockdimensionen, bei fünf Partnern fünf. K liegt außerhalb und |K|≥6; allein diese Kosten übersteigen 17 nicht. Das ist nur der kleinste durch die obigen Bedingungen nicht ausgeschlossene Inzidenztyp, keine Realisierungsbehauptung. Insbesondere wird aus dem Rang acht auf *vollen* Rahmenfasern in AS nicht Rang acht auf beliebig eingeschränkten tatsächlichen Fasern von K gefolgert.

**offen** — Genau fehlender Satz: Im Typ SD6 mit zwei festen Fernvektoren in D⁺ und den gemeinsamen Parametern SD7 kann die α₁/α₂-markierende Partnerfamilie SD8 die drei rationalen Kompensationspolynome aus SD1 nicht gleichzeitig auf K realisieren. Schon für den angegebenen Vierpartner-Kostentyp mit d_H=2 fehlt diese Unverträglichkeit. Das ist gegenüber RE11 eine strukturelle Reduktion, nicht bloß eine erneute Forderung dim R≤2. Die Kontrolle muss insbesondere an den Markierungen der beiden L_i erfolgen, an denen die rechte Seite der lokalen Spezialisierung nicht verschwindet. Die Quartikunabhängigkeit allein liefert in SD6 keinen Widerspruch, da beide doppelt belegten Punkte echte Blockpartner besitzen.

**hergeleitet (Prosa)** — Abgegrenztes Gleichungssystem für eine spätere Prüfung, ohne es auszuwerten: Wähle die direkte Blockzerlegung und zehn kubisch unisolvente Normalen mit der beschriebenen Geometrie, Rohrahmen mit FE, gemeinsame blocktreue T,N, k mit ker B=Fk und ρ=3. Verlange alle Rohpfadidentitäten M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, A_{n_j}z_{H_j}=s_jk mit s_j≠0, A_{n_L}z_L=0 auf Λ, sowie die volle Begleiteigenbasis. Bilde w_L wie LR/SZ. Setze K₂(α_i)=η_i w_{L_i} mit η_i≠0, α₁≠α₂, und fordere die Zielpunkte Q_{ij} bei α_i, die sechs Partnerinzidenzen samt den beiden Doppelkonkurrenzen. Für jede j verwende sieben konstante unbekannte Λ-Koeffizienten c_L^j und ein lineares d_j. Verlange SD1 koeffizientenweise auf allen Blöcken mit den echten F-Faktoren aus RE1, insbesondere auf K mit dem gemeinsamen k_P und dem festen Defektskalaren s_j. Ergänze SD8 durch c_L^j·ψ̃_L(α_i)=0 für L≠L_i. Die Nenner sind nach FE bzw. K∩H=∅ nichtnullig und können skalar beseitigt werden. Für ein festes Blockmuster ist dies ein endliches symbolisches System; es werden keine freien Ersatzfehlerskalare pro Block eingeführt. Die Paarbasisbedingung aus LR10 und die Operatorfortsetzung bleiben Eingänge. Keine Rechnung durchgeführt.

**offen** — Gegenlesepunkte: Surjektivität der H-Blockprojektion in §1.1; SD3 und die Koordinatenunterscheidung; der projektive Kernelvergleich und die duale Quadrik in §1.3; SD4 bei gemeinsamen Schnittblöcken; die Fallreduktion §1.4 und die Spezialisierungen SD7/SD8. Die Herleitung schließt Teilfrage 1 noch nicht vollständig. Gemäß der strengeren Abbruchregel wird Teilfrage 2 nicht begonnen; keine Folgerung für (7,2,1) oder einen anderen Tripeltyp beansprucht. Kein Statuswechsel, keine Profilarbeit, keine Repository-Änderung.
