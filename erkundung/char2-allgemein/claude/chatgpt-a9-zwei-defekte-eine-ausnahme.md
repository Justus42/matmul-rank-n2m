Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ bei ρ = 3: sieben Λ-Geraden, zwei Defektgeraden und eine Ausnahme

**hergeleitet (Prosa)** — Urteil: Teilfrage 1 schließt im übernommenen Rahmen, denn die Ausnahmegerade erzwingt außerhalb ihrer Blöcke einen K₄ mit einer zusätzlichen Kante zu einem Einerblock, während der Sieben-Richtungen-Transfer aus SZD auch mit der Ausnahme unverändert gilt. Ein Doppelpaar zweier K₄-Kanten erzwingt eine unzulässig kurze Paarrelation; die danach allein möglichen zwei Sechserkerne haben ein festes Doppelpaar, das entweder die Defektgeraden gleichsetzt oder erneut eine zu kurze Paarrelation erzwingt. Damit entfällt (7,2,1) ohne die Zwischenreduktion auf zwei einzelne Fernvektoren SD6/SD7; Teilfrage 2 benennt die bei r≤6 weiter gültigen Teilaussagen und ihre zusätzlichen Voraussetzungen.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`bd36140507bb15ee1614beaf2618aef5551f0ca7`](https://github.com/Justus42/matmul-rank-n2m/commit/bd36140507bb15ee1614beaf2618aef5551f0ca7). Positivliste (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-zwei-defekte-eine-ausnahme.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz |
| GS | `claude/chatgpt-gegenlesung-a9-sd6.md` | ganz, `442adcde` |
| SZD | `claude/chatgpt-a9-sieben-zwei-defekte.md` | ganz, `d13a057f` |
| CC | `claude/claudecode-a9-sd6-system.md` | §2.2, `b466f2b6` |
| OS | `claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` | Übersicht, §§1,5, `5d53e03e` |
| SZ | `claude/chatgpt-a9-sieben-eins-zwei.md` | §1, `c04f9ae8` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | §§1–3, `9ce2f048` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, `d4f2451e` |

**hergeleitet (Prosa)** — Eine gemeinsame Ausgabe von GS und SZD war abgeschnitten; die betreffenden Stellen wurden separat abgerufen. Bei SZ war auch der Beginn von §2 sichtbar, ohne ihn zu verwenden. Keine gesperrte oder weitere Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Keine Rechnung, kein Rechenblock, keine Feldsuche, kein Lean, keine externe Recherche, kein Subagent, kein Fremdmodell und keine Repo-Änderung. SC/FE einschließlich [a_L] kein Y-Punkt, FL/EI und LR10 werden wie in den zugelassenen Gegenlesungen übernommen, nicht erneut aus Brent hergeleitet.

**übernommen (Quelle)** — Notation aus SZD §0, GS §0 und DQ C7–C15: F hat Charakteristik 2, V=⊕_P X_P ist die innere direkte Blocksumme im symmetrischen Tensorraum, dim V=17, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, d_P∈{1,2}. V ist der Kern der Diagonalkontraktion. T,N sind blocktreu, M(x)=x²I+xT+N, D=ker(π₀,π₀T,π₀N)=Fk, K=supp k, D⁺=⟨k,Tk,Nk⟩⊆V∞=ker π₀, dim D⁺=3, dim V∞=8. Für L mit Normaler n_L sei ν_L=n_L^[2], A_n=Σ_P n(P)pr_P und h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, a_{L,0}=1, λ_L≠0. Die zehn Normalen sind kubisch unisolvent. Die sieben Λ-Geraden besitzen je drei verschiedene Markierungen; z_L,w_L haben genau dort nichtnullige Komponenten der Richtung P²⊗ν_L. Die w_L liegen in V∞. Die beiden defekten Geraden H₁,H₂ meiden K, tragen nur unmarkierte Einerblöcke und erfüllen A_{n_H}h_H=s_H K₂ mit K₂=M(x)k, s_H≠0. E ist nichtdefekt und außergewöhnlich, d_E=8. Nach LR10 in SZD §0 gilt V∞=Fk⊕W mit W=⟨w_L:L∈Λ⟩ von Dimension sieben, und die Projektion des Paarrelationsraums R auf die drei äußeren Koeffizienten ist ein Isomorphismus.

## 1. Teilfrage 1: Reduktion und Ausschluss

### 1.1 Sieben Richtungen trotz E

**hergeleitet (Prosa)** — Für jede Gerade H bezeichne X_H die Summe ihrer tatsächlichen Blöcke und W_H=(Γ²(ker n_H)⊗F³)∩V. Wie OS §1: dim W_H=8 (die Diagonalkontraktion hat Rang eins auf dem neundimensionalen symmetrischen Tensorraum), W_H=ker π_{n_H}. Aus π₀A_n=π_n folgt die exakte Folge

\[
 0\longrightarrow X_H\longrightarrow W_H\xrightarrow{A_{n_H}}
 V_\infty\cap X_{P\notin H}\longrightarrow0.\tag{ZA1}
\]

Für die Surjektivität invertiert man A_n ausschließlich auf den Blöcken außerhalb H; π_n des Urbilds ist null. Somit hat die Blockprojektion V∞→X_H Rang d_H und ist surjektiv. Dies gilt auch für E.

**hergeleitet (Prosa)** — Für eine defekte H verschwindet k auf H. Weil (k,(w_L)_L) eine Basis von V∞ ist, decken allein die w_L alle Blöcke von H. Ein Einerblock kann höchstens eine Λ-Markierung tragen (**Charakteristik 2:** verschiedene Normalen haben verschiedene quadrierte Richtungen). Also ist jeder Block auf H von genau einer Λ-Gerade markiert, auch ein etwaiger Schnittblock H∩E. Die Ausnahme kann dort nicht *anstelle* einer Λ-Markierung stehen. Sie kann eine unmarkierte Pfadkomponente tragen, aber diese ist für die genannte Basisprojektion unerheblich. Damit ist die in GS §2 und im Auftrag befürchtete Lücke in SZD §1.1 bereits durch ZA1 und die Paarbasis geschlossen; e=0 ist für diesen Schluss nicht erforderlich.

**hergeleitet (Prosa)** — Schreibe D_H für die Λ-Geraden, die auf H markieren. Für L∈D_H setze u_{H,L}=(w_L)_{L∩H}; für L∉D_H setze u_{H,L}=A_{n_H}^{−1}w_L auf der Blocksumme außerhalb H. Die sieben u sind unabhängig: A_n bildet die zweite Sorte auf unabhängige w_L ab und tötet die erste, welche eine Basis von X_H bildet. Wie SD2/OS §1 liegen sie in W_H und

\[
 u_{H,L}\in F^\times Q_{H,L}^2\otimes\nu_L,\qquad [Q_{H,L}]=L\cap H.\tag{ZA2}
\]

Bei der zweiten Sorte bleibt der Tensor in U_L=Γ²(ker n_L)⊗Fν_L; π_n des Urbilds ist null, daher liegen die beiden ersten Faktoren zugleich in ker n_H. Die Schnittformel für die symmetrischen Quadraträume liefert ZA2, einschließlich möglicher Fernpunkte. Es liegen höchstens zwei u an einem Schnittpunkt (Dimension der vollen Faser zwei). Bei einem tatsächlichen Blockpunkt auf H gehört genau eines der u zur ersten Sorte. Der Spann der sieben u heißt W_H⁰.

### 1.2 Kernvergleich und Aktivität

**hergeleitet (Prosa)** — Sei J=D⁺∩W, dim J=2, und S die Menge der nichtidentisch verschwindenden w-Koordinaten auf J. Es gilt S∩D_H=∅, denn D⁺ ist auf H null und die dortigen Markierungsrichtungen sind unabhängig. A_n:U_H→D⁺ ist ein Isomorphismus (DQ C13); ZA1 und die Basis von X_H zeigen wie SD3

\[
 A_{n_H}:U_H\cap W_H^0\xrightarrow{\sim}J.\tag{ZA3}
\]

Tatsächlich liegt das Urbild eines j∈J in der Summe der inversen unmarkierten Spalten und X_H; die Umkehrung folgt aus den A_n-Bildern. Die Projektion modulo Fν_H hat auf W_H⁰ genau U_H∩W_H⁰ als Kern, also Rang fünf. Die sieben Spalten projizieren auf nichtnullige Quartikrichtungen an p_H verschiedenen Schnittpunkten; nach DQ C10 ist p_H∈{5,6,7}. **Charakteristik 2:** ⟨ν_L,Q^[2]⟩=n_L(Q)² und ν_L∉Fν_H rechtfertigen die Quartikrichtung und Nichtnulligkeit. Für L∉D_H ist das Kernkoordinatenfunktional dasselbe wie auf J, für L∈D_H ist es der Blockkoeffizient des Urbilds.

**übernommen (Quelle)** — Die Kerntypen aus SZD §1.2 und OS Übersicht, Punkt 2, gelten unverändert: Bei p=5 zwei Doppelpaare und drei einfache Spalten; die beiden Paarrelationen erzeugen den Kern. Bei p=6 ein Doppelpaar und fünf einfache Spalten; alle sieben Kernkoordinaten sind nichtnullig, die fünf einfachen proportional und die beiden des Doppelpaares projektiv verschieden voneinander und von der einfachen Richtung. Bei p=7 sind alle sieben paarweise projektiv verschieden, mit einer Projektivität zwischen den Kernkoordinatenrichtungen und den Schnittpunkten (Lagrangeformel aus SZD §1.2). Diese Aussagen betreffen nur die sieben Spalten von ZA2, nicht eine achte Spalte für E.

**hergeleitet (Prosa)** — Für die Einheitsrelation c^H mit c_H=1, c_{H'}=c_E=0 gilt SD1 unverändert. Setze C_P(x)=Σ_{L∈Λ}c_L^H F_{L,P}(x)z_{L,P}. Auf K gilt C_P=(d_H^c(x)+s_H F_{H,P}/n_H(P))k_P; auf H gilt C_P=F_{H,P}z_{H,P}; sonst C_P=0. Hier d_H^c ist das Liftpolynom (nicht die Blockdimension d_H). **Charakteristik 2:** Die Pluszeichen beim Umstellen stammen aus RE1. Nach RE8 sind die Kompensationspolynome auf K paarweise verschieden. Der Aktivitätsfilter SD4 bleibt gültig: Ist ein Kernkoeffizient an einem tatsächlichen Block auf H nichtidentisch null, ist z_{H,P}≠0 (sonst wäre auch jeder h_{H,P} null), mithin c_L^H≠0 für den einzigen Λ-Partner. Eine weitere Markierung desselben aktiven L auf H′\H ist unmöglich, weil dort C_P=0 mit einem einzigen nichtnulligen Λ-Beitrag wäre. Beiträge der Ausnahme spielen hier wegen c_E=0 keine Rolle. Sind beide H vom Typ p≥6, so gilt deshalb

\[
 D_{H_1}=D_{H_2}=\Lambda\setminus S,\qquad |S|\ge6,\tag{ZA4}
\]

wie SD5: Jeder Index in D_H ist aktiv und muss am gemeinsamen Schnittblock markieren; davon gibt es höchstens einen.

### 1.3 Das Außenbudget von E: ein K₄ und eine Blattkante

**hergeleitet (Prosa)** — Für E ist X_E=W_E, da beide Dimension acht haben und X_E⊆W_E. Nach ZA1 ist V∞∩X_{P∉E}=0, also ist die Projektion V∞→X_E ein Isomorphismus. Insbesondere hat jedes w_L einen nichtnulligen Blockanteil auf E. Jede L∈Λ markiert folglich genau einmal auf E, zweimal außerhalb E. Die sieben w_L-Bilder auf E sind unabhängig; dies benutzt nicht die tatsächlichen Markierungen von E selbst. Das Außenbudget beträgt genau neun Dimensionen und muss vierzehn Λ-Markierungsinzidenzen tragen.

**hergeleitet (Prosa)** — Bilde einen einfachen Graphen der beiden Außenmarkierungen jeder L als Endpunkte. Einfachheit folgt aus der Eindeutigkeit der Verbindungsgeraden. Jeder Einerblock hat Grad höchstens eins, jeder Zweierblock höchstens vier. Sei b die Anzahl aller Zweierblöcke außerhalb E, auch wenn sie nicht markiert wären. Aus 14≤9+2b folgt b≥3, aus 2b≤9 folgt b≤4. Für b=3 wären höchstens drei Kanten zwischen den drei Zweierblöcken möglich und höchstens drei weitere mit einem Einerblock als Endpunkt (es gibt nur drei Einerblöcke). Das reicht nicht für sieben Kanten. Also b=4. Es gibt genau vier Zweierblöcke A,B,C,D und einen Einerblock Z außerhalb E. Die sieben Kanten sind zwangsläufig sämtliche sechs K₄-Kanten und eine zusätzliche Kante zwischen Z und einem Knoten, den wir A nennen. Diese letzte Λ-Gerade heiße L₀. Keine drei der vier Knoten sind kollinear, denn sonst wären zwei ihrer Verbindungslinien identisch. Jede defekte H meidet sämtliche vier Zweierblöcke. Somit

\[
 \boxed{\Lambda=\{AB,AC,AD,BC,BD,CD,L_0=AZ\}\quad\text{(Außenmarkierungen)}.}\tag{ZA5}
\]

**hergeleitet (Prosa)** — An jedem der vier Knoten liegen mindestens drei verschiedene Λ-Eigenrichtungen, weshalb T_P,N_P skalar sind (GS2, DQ §5.1). Ihre monischen quadratischen Eigenpolynome r_P haben je zwei verschiedene endliche Wurzeln. Für jede Kante PQ sind r_P,r_Q verschieden und besitzen genau eine gemeinsame Wurzel, nämlich den Markierungsparameter der Kante auf E: Die anderen Wurzeln sind die verschiedenen Parameter der beiden Endpunkte. Vier verschiedene Zweiermengen, die sich paarweise schneiden, besitzen eine gemeinsame Wurzel. Denn ohne gemeinsame Wurzel bilden bereits zwei Mengen {u,v},{u,w} und eine dritte ohne u die drei Seiten {u,v},{u,w},{v,w}; keine vierte verschiedene Zweiermenge schneidet alle drei. Es gibt also einen Parameter α und paarweise verschiedene γ_A,γ_B,γ_C,γ_D, alle ≠α, mit

\[
 M_P(x)=(x+\alpha)(x+\gamma_P) I_{X_P},\qquad
 \tau_{PQ,E\cap PQ}=\alpha,\quad \tau_{PQ,P}=\gamma_Q,\quad \tau_{PQ,Q}=\gamma_P.\tag{ZA6}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Die Faktoren sind mit Plus geschrieben. ZA6 gilt an den vier Knoten, nicht auf beliebigen Blöcken. Aus der Skalarität am Knoten A folgt auch, dass die beiden anderen Markierungsparameter von L₀ (auf E und an Z) als ungeordnete Menge {α,γ_A} sind. ZA5–ZA6 benutzen das Kostenbudget und die Operatorinterpolation, aber keine Annahme eines gemeinsamen Defektnullwerts.

### 1.4 Eine einzelne Paarauswertung genügt (Ersatz für SD7/SD8)

**hergeleitet (Prosa)** — Fixiere auf H ein Doppelpaar L,M von ZA2 am Schnittpunkt Q. Da die Quartikbilder proportional und nichtnullig sind, gibt es eine Paarrelation dieser zwei Spalten mit beiden Koeffizienten nichtnullig; ihr Vektor u in W_H⁰ ist nichtnullig und liegt in U_H. Beide Spalten haben denselben ersten Quadrattensor Q², daher ist u ein Vielfaches von Q²⊗ν_H. Unter A_n entspricht u einem Punkt K₂(β) der Parameterkonik wie in SD7/OS §5. β ist endlich, weil A_nu∈J⊂W und k∉W, und [β a_H+b_H]=Q. Bezeichne mit I die Indizes des Paars, die nicht auf H markieren. A_n tötet die tatsächliche Blockrichtung, also ist I nichtleer und

\[
 K_2(\beta)\in\langle w_L:L\in I\rangle,\quad\text{mit jedem der Koeffizienten nichtnullig}.\tag{ZA7}
\]

**hergeleitet (Prosa)** — Setze Φ_L(x)=Σ_P F_{L,P}(x)h_{L,P}(x). Nach OS §5 gilt π₀Φ_L(x)=0; die dort hergeleitete zweivariable Identität ergibt auf der Diagonalen x=y wegen **Charakteristik 2** den Faktor x+x=0. Für Λ gilt Φ_L=ψ̃_L w_L mit nichtnulligem kubischem Faktor, dessen Wurzeln genau die drei verschiedenen Markierungsparameter sind. Dies ist FL in OS §5. Bei x=β hat h_H nur die durch ZA7 bestimmten nichtinzidenten Komponenten auf K sowie eventuell den tatsächlichen Block am Doppelpaar Q. Letzterer verschwindet in Φ_H(β), weil sein F-Faktor dort null ist. Die übrigen Blockkomponenten werden nur skalar multipliziert. Auf E liegen somit die Φ_H(β)-Komponenten im Spann der w_L-Projektionen für L∈I (diese sind ihre jeweiligen markierten Richtungen auf E). Da Φ_H(β)∈V∞ und die Projektion auf X_E injektiv ist, folgt Φ_H(β)∈⟨w_L:L∈I⟩. Aus RE2 auf der Diagonalen für c^H und der Unabhängigkeit der sieben w_L folgt

\[
 c_L^H\ne0,\ L\notin I,\ L\in\Lambda\quad\Longrightarrow\quad \widetilde\psi_L(\beta)=0.\tag{ZA8}
\]

**hergeleitet (Prosa)** — Das ist SD8 für ein einzelnes Paar, auch wenn sein Bild in J zwei Fernvektoren enthält. Wesentlich ist die volle Projektion auf die Ausnahmegerade E. Sie ersetzt die eindimensionale Fernrichtung in SZD §2. Die Ausnahme-Einheitsrelation wird nicht benötigt (vgl. GS7).

**hergeleitet (Prosa)** — Hilfssatz: Jede Auswahl von höchstens drei verschiedenen Ω-Paarzeilen (q_L,p_L) ist unabhängig. Schreibe sie als λ_L(a_L,b_L)⊗ν_L mit erstem Faktor in F⁶. Zwei letzte Faktoren sind nie proportional. Sind drei letzte Faktoren unabhängig, ist die Aussage klar. Haben sie Rang zwei, ist ihr Relationsraum eindimensional mit allen drei Koeffizienten nichtnullig. Eine Paarrelation mit drei aktiven Koeffizienten erzwingt dann, durch Anwenden sämtlicher Funktionale auf den ersten Faktor, proportionale erste Faktoren. Damit wären die Rahmenpaare proportional und die Rohgeraden gleich, Widerspruch. Der Satz benutzt die Paarzeilen, nicht eine Unabhängigkeit bloßer q-Zeilen. Wir verwenden ihn unten für c^H mit höchstens zwei aktiven Λ-Geraden.

### 1.5 Kein Doppelpaar zweier K₄-Kanten

**hergeleitet (Prosa)** — Zwei K₄-Kanten, die sich auf H treffen, müssen disjunkt als Graphkanten sein, denn H meidet alle vier Knoten. Ihr Schnittpunkt kann nicht auf E liegen: Dort würden beide Kanten markieren (ZA5 und die je eine E-Markierung), was einen Zweierblock auf H erforderte. Außerhalb E markieren die Kanten nur an ihren Endknoten. Das Doppelpaar besteht folglich aus zwei unmarkierten Spalten auf H. Sei etwa I={AB,CD}. Aus ZA7 folgt K₂(β)=u w_AB+v w_CD mit uv≠0. An jedem der vier Knoten ist genau einer der beiden Summanden nichtnullig. Folglich liegen alle vier Knoten in K, k_P ist jeweils proportional zur dortigen Richtung der betreffenden Paarkante, und ZA6 ergibt β∉{α,γ_A,γ_B,γ_C,γ_D}. Keine der sechs K₄-Kanten hat β als Markierungsparameter. Nach ZA8 können daher nur die beiden Paarkanten und eventuell L₀ aktiv sein. Am Knoten A liegt k_A in der Paarkantenrichtung; SD1 fordert C_A(x)∈Fk_A[x]. Die L₀-Richtung ist von der Paarkantenrichtung unabhängig. Damit ist c^H_{L₀}=0. Es bleiben höchstens zwei aktive Λ-Geraden und H, im Widerspruch zum Hilfssatz in §1.4.

**hergeleitet (Prosa)** — Also gibt es auf keiner H ein Doppelpaar zweier K₄-Kanten. Bei p_H=5 wären zwei Doppelpaare erforderlich, von denen mindestens eines keine L₀-Spalte enthält. Somit p_{H_j}≥6 für beide j. Dies ist ein direkter Ersatz für den Fünfertyp-Teil von SZD §1.4; SD6 muss nicht erst erreicht werden.

### 1.6 Zwei große Kerne: nur (p₁,p₂)=(6,6) bleibt

**hergeleitet (Prosa)** — Wegen ZA4 stehen auf dem gemeinsamen J mindestens sechs nichtnullige Koordinaten zur Verfügung. Die Fälle (6,7) und (7,6) sind wie in SZD §1.3 unmöglich: Beim Sechsertyp sind darunter mindestens vier proportionale einfache Kernkoordinaten, beim Siebenertyp je zwei unabhängig. Bei (7,7) ordnet eine Projektivität die Schnittpunkte der beiden H mit allen L∈S einander zu. Im dualen Normalenraum ergibt das durch Gleichsetzen der projektiven Ausgaben zweier Rang-zwei-Projektionen eine nichtnullige Quadrik. Die beiden Projektionen haben verschiedene Kerne Fn_{H₁}, Fn_{H₂}; wären ihre Ausgaben nach der Projektivität überall proportional, wären die Abbildungen proportional und hätten gleiche Kerne. Die Quadrik verschwindet an beiden Zentren und mindestens sechs Λ-Normalen. Ihre Produkte mit den drei unabhängigen Linearformen ergeben drei unabhängige Kubiken, die an mindestens acht der zehn Normalen verschwinden. Das widerspricht kubischer Unisolvenz. Dies übernimmt exakt den Zweigeraden-Teil von SZD §1.3 (OS Übersicht, Punkt 3); ein drittes H ist dafür nicht nötig.

**hergeleitet (Prosa)** — Beide p_H=6. Die beiden H haben dasselbe Doppelpaar, wie man an den Koordinaten auf S abliest: Bei |S|=7 ist es das Komplement der fünfgliedrigen Proportionalitätsgruppe; bei |S|=6 entweder das Komplement der viergliedrigen Gruppe (der fehlende Index ist einfach) oder die eine Ausnahme der fünfgliedrigen Gruppe zusammen mit dem fehlenden Index. Das fehlende D_H ist nach ZA4 dasselbe für beide H. Also schneiden sich die zwei festen Paargeraden L,M auf beiden H am selben Punkt Q=H₁∩H₂=L∩M. §1.5 zeigt, dass eine der beiden Paargeraden L₀ sein muss.

### 1.7 Gemeinsames Doppelpaar ohne tatsächliche Blockrichtung

**hergeleitet (Prosa)** — Seien beide Paargeraden auf beiden H unmarkiert. In J gibt es dieselbe eindimensionale Richtung mit Träger genau {L,M}: In jedem Sechserkern ist sie das Bild der Doppelpaarrelation; alle anderen unmarkierten Koordinaten sind auf dieser Richtung null, und eine nichtnullige einfache Koordinate bestimmt die zweite Kernrichtung. Wähle einen festen Vertreter v=c_L w_L+c_M w_M, c_L c_M≠0. Fixiere Normalen n_L,n_M und einen Vertreter Q. Für jede H schreibe n_H=a n_L+b n_M, ab≠0. Auf den Markierungsblöcken von L gilt n_H(P)=b n_M(P), und auf denen von M gilt n_H(P)=a n_L(P). Keiner dieser Blöcke ist Q, also sind die Nenner nichtnullig.

**hergeleitet (Prosa)** — Wie bei ZA2 ist die inverse Multiplikation von w_L mit n_M auf seinem Träger ein fester nichtnulliger Tensor η_L Q²⊗ν_L, analog η_M für w_M und n_L. (Die Schnittformel benutzt nur die Invertierbarkeit auf dem jeweiligen Träger, keine Defekteigenschaft von L oder M.) Das Urbild von v im Doppelpaar ist daher

\[
 u_H=\frac{c_L\eta_L}{b}Q^2\otimes\nu_L+
     \frac{c_M\eta_M}{a}Q^2\otimes\nu_M\in U_H.\tag{ZA9}
\]

Die letzte Richtung von u_H muss ν_H sein. **Charakteristik 2:** ν_H=a²ν_L+b²ν_M. Da ν_L,ν_M unabhängig sind, erzwingt der Richtungsvergleich

\[
 \frac{c_L\eta_L}{c_M\eta_M}=\frac{a}{b}.\tag{ZA10}
\]

**hergeleitet (Prosa)** — Links stehen ausschließlich feste Daten des gemeinsamen v und der beiden Paargeraden. Also haben H₁ und H₂ dasselbe Normalenverhältnis und sind dieselbe Gerade. Widerspruch. Das ersetzt hier den Schluss auf eine verbotene Fünferkonkurrenz, der in SZD drei Defektgeraden benötigte. Entscheidend ist die inverse, nicht die vorwärts gerichtete Blockmultiplikation.

### 1.8 Gemeinsames Doppelpaar mit einer tatsächlichen Blockrichtung

**hergeleitet (Prosa)** — Bleibt eine markierende Paargerade (der einzige Index in D_H, für beide H derselbe). Q liegt nicht auf E: Beide Paargeraden markieren auf E, weshalb dort ihr gemeinsamer Schnittpunkt zweidimensional wäre. Weil H alle vier K₄-Knoten meidet, kann eine K₄-Kante Q außerhalb E nicht markieren. Also ist die markierende Paargerade L₀, und Q=Z, der einzige Einerblock außerhalb E. Die andere Paargerade ist eine K₄-Kante ohne Endpunkt A, denn L₀ geht durch A und Q≠A. Nach Umnummerierung heiße sie BC. Das Doppelpaar liefert nach ZA7 K₂(β)∈F^×w_BC. Auf Z hat h_H(β) eine nichtnullige Komponente (die tatsächliche Blockspalte im Paar); daher z_{H,Z}≠0. SD1 am Einerblock Z gibt c^H_{L₀}≠0 und durch Vergleich der linearen Faktoren τ_{L₀,Z}=τ_{H,Z}=β. Bei diesem Vergleich wird das ganze lineare Polynom benutzt, nicht nur seine Auswertung. Nach ZA6 am Knoten A gilt β∈{α,γ_A}. Andererseits sind die Komponenten von K₂(β) an B,C nichtnullig, mithin β≠α,γ_B,γ_C und k_B,k_C liegen in den BC-Richtungen. Also β=γ_A.

**hergeleitet (Prosa)** — Nach ZA8 kann außer BC unter den sechs K₄-Kanten nur eine Kante aktiv sein, die β=γ_A markiert, also eine der Kanten AB,AC,AD. Am Knoten B erlaubt SD1 aber neben der BC-Richtung keinen unabhängigen AB-Beitrag; somit c^H_AB=0. Entsprechend c^H_AC=0 am Knoten C. Am Knoten D ist K₂(β)_D=0, und M_D(β) ist ein nichtnulliger Skalar (γ_D≠γ_A, α≠γ_A), also k_D=0. Weil H keinen Zweierblock enthält, verlangt SD1 dort C_D=0; der einzige mögliche AD-Beitrag muss verschwinden. Es bleiben nur BC und L₀ als mögliche aktive Λ-Geraden. Zusammen mit H sind es wieder höchstens drei verschiedene Paarzeilen, unmöglich nach §1.4.

**hergeleitet (Prosa)** — Damit sind alle Kerntypen ausgeschlossen. Es wird nicht erst J=⟨w₁,w₂⟩ mit zwei reinen Auswertungen gefolgert: Die stärker spezialisierte Geometrie ZA5 ermöglicht den Widerspruch bereits über einzelne Paarauswertungen und ZA8–ZA10. Der Sonderblock-Satz GS1–GS6 bleibt unberührt und würde unter seiner algebraischen Voraussetzung ebenfalls greifen. Teilfrage 1 schließt im übernommenen Rahmen, einschließlich leerer H und beliebiger Schnittlage zu E. Weder die Ausnahme-Einheitsrelation noch eine Trägerschranke aus AS wird gebraucht.

## 2. Teilfrage 2: Reichweite für r≤6

**hergeleitet (Prosa)** — Folgende Teile bleiben verfügbar; eine neue Tripelliste wird nicht untersucht.

- **Übertrag:** ZA1 und die Surjektivität V∞→X_H gelten unabhängig von r. Für die vorhandenen unabhängigen w_L (LR10) gelten ZA2 und ihre Unabhängigkeit weiter, auch wenn nicht jeder Einerblock auf H markiert ist. Die markierenden Spalten erzeugen dann nur den Λ-markierten Teil von X_H. Die Projektion auf eine nichtdefekte Ausnahmegerade der Kosten acht bleibt ein Isomorphismus; jede vorhandene Λ-Gerade markiert dort genau einmal. Das Außenbudget ist aber nicht mehr mit sieben Kanten belastet, sodass ZA5 nicht folgt.
- **Kern:** Mit W=⟨w_L⟩ gilt max(0,r−5)≤dim J≤2. Der Schnitt U_H∩W_H⁰ bildet sich injektiv nach J ab; Gleichheit wie ZA3 folgt, wenn die Λ-Markierungen alle H-Blöcke decken. Ohne diese Zusatzannahme kann der Urbildanteil auf H eine fehlende Blockrichtung benötigen. Für die r vorhandenen übertragenen Spalten gilt weiterhin dim(U_H∩W_H⁰)=r−min(5,p_H), nach DQ C10. Ein Doppelpaar liefert daher auch jetzt eine reine Paarauswertung ZA7; die besonderen siebenstelligen Kerntypen und ZA4 gelten nicht automatisch.
- **Relationen:** Die Projektion R→F^{Ω∖Λ} bleibt injektiv, ist bei r≤6 aber kein Isomorphismus auf den ganzen äußeren Koeffizientenraum. Eine Defekt-Einheitsrelation muss gesondert verfügbar sein. SD1, SD4, RE8 und (bei vorhandenem E) ZA8 gelten für eine solche Relation. Der inverse Verhältnisvergleich ZA9–ZA10 bleibt für zwei unmarkierte Doppelpaare mit demselben J-Bild gültig. Ebenso bleibt der Hilfssatz zu höchstens drei Paarzeilen gültig.
- **GS1–GS6:** Der lokale Ausschluss braucht nicht r=7. Er braucht k,w₁,w₂ unabhängig, D⁺=⟨k,w₁,w₂⟩, zwei verschiedene endliche Auswertungen K₂(α_i)∈F^×w_i und eine Relation mit genau einem aktiven äußeren Defektkoeffizienten (auf eins normierbar). LR10 liefert die Unabhängigkeit der vorhandenen w_L modulo Fk; die übrigen Voraussetzungen müssen neu hergeleitet werden. Eine Ausnahme-Einheitsrelation ersetzt den rationalen Defektterm nicht (GS7).

**offen** — Neue Gegenlesung erforderlich, vor allem (i) ZA5 aus dem Isomorphismus der E-Projektion und dem einfachen Außengraphen, (ii) die gemeinsame Wurzel der vier skalaren Zweierpolynome in ZA6, (iii) der Paar-Spezialisierungsfilter ZA8 über die injektive E-Projektion, (iv) die festen Skalare im Normalenverhältnis ZA9–ZA10, (v) die Richtungsargumente an A bzw. B,C,D, welche die Einheitsrelation auf höchstens drei Paarzeilen beschränken. Die früher gegengelesenen Eingänge werden nicht als neue unabhängige Prüfung ausgegeben. Kein Statuswechsel. Teilfragen 1 und 2 beendet, keine Profilarbeit, keine Rechnung und keine Repository-Änderung.
