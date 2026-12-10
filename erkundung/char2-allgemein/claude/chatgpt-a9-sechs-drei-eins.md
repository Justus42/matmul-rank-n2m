Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: sechs Λ-Geraden, drei Defektgeraden und eine Ausnahme

**hergeleitet (Prosa)** — Urteil: Das Außenbudget von E reduziert die sechs Λ-Geraden auf sechs einfache Graphformen; die Projektion auf E liefert außerdem eine exakte, blockweise Alternative für die drei Restkoordinaten. Im Zweipunktfall des Defektrests sind alle g_H notwendig von null verschieden, doch die rein defekten Relationen erzwingen dann einen gemeinsamen endlichen Schnittparameter β auf E, an dem K₂(β) vollständig auf E getragen ist; dasselbe gilt im verbleibenden Nichteinheitsfall mit nur einem Defektrestpunkt. **offen** — Die Kompensation bei dieser gemeinsamen Auswertung (und die Einheitsfälle) ist damit noch nicht vollständig ausgeschlossen; Abbruch nach Teilfrage 1, ohne Untersuchung von (6,4,0).

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`1c66485fb7b0f12cfe661531917008929beb6639`](https://github.com/Justus42/matmul-rank-n2m/commit/1c66485fb7b0f12cfe661531917008929beb6639). Lesebasis (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-sechs-drei-eins.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, `1152cc52` |
| RS | `claude/chatgpt-a9-r-hoechstens-sechs.md` | ganz, `c569d3fe` |
| ZA | `claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` | ganz, `bffbc6aa` |
| OZ | `claude/opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md` | Übersicht, `923fa0aa` |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | §§1–3, `9ce2f048` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, `d4f2451e` |

**hergeleitet (Prosa)** — Keine weitere oder gesperrte Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen Commit-/PR-Anweisung vor. Keine Rechnung, kein Rechenblock, keine Feldsuche, externe Recherche, Profilarbeit, Lean, Subagent, Fremdmodell oder Repo-Änderung. RS wird als Eingang nach dem Auftrag benutzt; die angekündigte Gegenlesung von RS wird nicht vorausgesetzt. Insbesondere gelten alle folgenden Schlüsse konditional auf SC/FE, FL/EI, LR10, RS und die übernommenen DQ-/RE-/ZA-Zeilen. Die Trägerschranken aus AS sind nicht nötig.

**übernommen (Quelle)** — Notation aus RS §0, ZA §0, DQ C7–C15: F hat Charakteristik 2, V=⊕_P X_P ist die innere direkte Blocksumme im symmetrischen Tensorraum, dim V=17, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, dim X_P∈{1,2}. V∞=ker π₀ hat Dimension acht, B=(π₀,π₀T,π₀N), ker B=Fk, D⁺=⟨k,Tk,Nk⟩⊆V∞, dim D⁺=3, K=supp k. T,N sind blocktreu, M(x)=x²I+xT+N. Die Rohgeraden sind verschieden, ihre zehn Normalen kubisch unisolvent, ν_L=n_L^[2]. Es gilt h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, a₀=1, λ_L≠0; FE: [a_L] ist kein Y-Punkt. Jede Λ-Gerade hat drei verschiedene tatsächliche Markierungen; z_L,w_L haben genau dort nichtnullige Komponenten der jeweiligen Markierungsrichtung. W=⟨w_L:L∈Λ⟩ hat Dimension sechs, W∩Fk=0 (RS2). Die drei defekten Geraden H meiden K, tragen nur unmarkierte Einerblöcke, und A_n h_H=s_H K₂ mit K₂=M(x)k, s_H≠0. E ist nichtdefekt und außergewöhnlich, d_E=8, höchstens zwei eigene Markierungen. A_n multipliziert den P-Block mit n(P). Für die vier äußeren Spalten g_H,g_E in V∞/(Fk+W) (Dimension eins) gilt R≅ker G, dim R=3 (RS3). Der rein defekte Teil C_Δ hat Dimension mindestens zwei (RS5), bei einem g_H≠0 genau zwei. Eine Defekt-Einheit für H existiert genau dann, wenn g_H=0. Jede nichttriviale Paarrelation benötigt mindestens fünf aktive Ω-Geraden (RS6).

## 1. Teilfrage 1: Geometrie und Restkoordinate

### 1.1 Außenbudget und Graphen

**hergeleitet (Prosa)** — ZA1 gilt unabhängig von r: Für W_L=(Γ²(ker n_L)⊗F³)∩V ist dim W_L=8, und A_n bildet W_L mit Kern X_L auf V∞∩X_{P∉L} ab. Für E folgt X_E=W_E und pr_E:V∞→X_E ist ein Isomorphismus. Daher markiert jede der sechs Λ-Geraden genau einmal auf E, zweimal außerhalb E. Ihre sechs projizierten Fernvektoren sind unabhängig. Der Außengraph hat die tatsächlichen Außenblöcke als Knoten, je Λ-Gerade eine Kante zwischen ihren beiden Außenmarkierungen. Er ist einfach, weil zwei Punkte nur eine Verbindungsgerade haben. Einerblöcke haben Grad höchstens eins, Zweierblöcke Grad höchstens vier (DQ §2, Frobeniusinjektivität in **Charakteristik 2** und kubische Unisolvenz).

**hergeleitet (Prosa)** — Sei b die Zahl aller Zweierblöcke außerhalb E, auch der nicht markierten. Die neun Dimensionen dort bedeuten b Zweier- und 9−2b Einerblöcke. Bei b≤1 reicht die Zahl möglicher Kanten nicht: ohne Zweierblock sind nur disjunkte Paare möglich, mit einem Zweierblock höchstens vier Blattkanten zu ihm und ein weiteres disjunktes Paar. Bei b=2 braucht man die Verbindung der beiden Zweierblöcke und alle fünf Einerblöcke als Blätter; jede Einer-Einer-Kante würde die Höchstzahl sechs unterschreiten. Die fünf Blätter verteilen sich wegen der Gradgrenze als drei und zwei. Bei b=3 sind drei Kanten unter den Zweierblöcken und drei weitere mit einem Einerblock als Blatt zwingend. Bei b=4 gibt es einen Einerblock; entweder bilden die vier Zweierblöcke K₄ und der Einerblock ist isoliert, oder es fehlt genau eine K₄-Kante und der Einerblock hängt an einem Zweierblock. Damit ergibt sich die folgende vollständige Liste für das **reine Außenbudget**, bis auf Umnummerierung (keine Realisierungsbehauptung):

| b | Graph der Zweierblöcke | Einerblöcke / Blätter | Grade der Zweierblöcke |
|---:|---|---|---|
| 2 | K₂ | 3+2 Blätter | 4,3 |
| 3 | K₃ | 1+1+1 Blätter | 3,3,3 |
| 3 | K₃ | 2+1+0 Blätter | 4,3,2 |
| 4 | K₄ | ein isolierter Einerblock Z | 3,3,3,3 |
| 4 | K₄ minus eine Kante | Blatt an einem Grad-3-Knoten | 4,3,2,2 |
| 4 | K₄ minus eine Kante | Blatt an einem Grad-2-Knoten | 3,3,3,2 |

**hergeleitet (Prosa)** — (SE1) Dies sind die sechs Außenformen. Ein Defekt H meidet sämtliche b Zweierblöcke, und kann außer den Einerblöcken außerhalb E nur den Schnittpunkt mit E als tatsächlichen Block tragen. Also d_H≤min(5,10−2b). Bei Grad mindestens drei am Zweierblock sind T_P,N_P skalar, da drei verschiedene Λ-Eigenlinien vorliegen (ZA6, DQ §5.1). Für die Form K₄ gilt unverändert die gemeinsame lokale Wurzel α und die vier verschiedenen γ_P aus ZA6; für K₃ allein darf man den gemeinsamen Wurzeltyp nicht erzwingen (drei Zweiermengen können ein Dreieck bilden). Für Grad zwei liegt zwar eine gemeinsame Eigenbasis der zwei konkreten Markierungsrichtungen vor, nicht notwendigerweise Skalarität.

### 1.2 Die genau zwei fehlenden Richtungen auf E

**hergeleitet (Prosa)** — Für P∈E sei S_P der Spann der Λ-Markierungsrichtungen in X_P, S_E=⊕_{P∈E} S_P. Dann S_E=pr_E(W), denn jeder w_L besitzt auf E genau eine nichtnullige Komponente; Unabhängigkeit garantiert insbesondere Unabhängigkeit der beteiligten Richtungen je Block. Setze Q_P^E=X_P/S_P und Q^E=⊕_{P∈E}Q_P^E=X_E/S_E. Dieser Quotient hat Dimension zwei. Schreibe κ_P=[k_P], κ=[pr_E k]∈Q^E. κ≠0, weil pr_E ein Isomorphismus und k∉W. Der äußere Quotient aus RS ist kanonisch Q^E/Fκ. Er ist eindimensional. Das ist die lokale Form der Restkoordinate, ohne eine Wahl freier Ersatzparameter pro Block.

**hergeleitet (Prosa)** — Wähle wie RS1 für jedes H einen festen Liftindex i und setze l_H(P)=(P_i+a_{H,i})/(b_{H,i}+a_{H,i}b_{H,0}); also v_{H,P}=l_H(P)z_{H,P} und F_{H,P}(x)=1+(x+b_{H,0})l_H(P). Auf P∈E außerhalb H gilt z_{H,P}=s_Hk_P/n_H(P) (auch wenn k_P=0); auf H gilt k_P=0. Somit ist das Bild η_H des Lifts v_H in Q^E blockweise

\[
 (\eta_H)_P=\begin{cases}s_H\,l_H(P)\kappa_P/n_H(P),&P\notin H,\\
 l_H(P)[z_{H,P}],&P\in H.
 \end{cases}\qquad g_H=[\eta_H]\in Q^E/F\kappa.\tag{SE2}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Die Liftform und die Pluszeichen stammen aus RS1/RE1. Gleichheit in Q^E/Fκ bedeutet Gleichheit modulo einem *gemeinsamen* Vielfachen von κ. Die zwei fehlenden Richtungen können auf einem einzigen Zweierblock sitzen oder auf zwei verschiedenen Blöcken je eine Richtung bilden. Im zweiten Fall bezeichnet „fehlend“ einen Quotienten, nicht notwendigerweise einen gänzlich unmarkierten Punkt. Aus SE2 folgt die exakte Alternative:

- Sitzt Q^E auf einem einzigen Block P, dann κ_P≠0, P∈K, P∉H für alle H. Somit η_H∈Fκ und alle drei g_H=0.
- Sitzen die fehlenden Richtungen auf P,Q und ist nur κ_P≠0, dann g_H≠0 genau dann, wenn H durch Q geht und [z_{H,Q}]≠0. Der Faktor l_H(Q) ist dann nicht null: Auf H verschwindet er nur am Punkt [a_H], der nach FE kein Blockpunkt ist. Weil H nur Einerblöcke enthält, ist Q in diesem Nichteinheitsfall ein Einerblock ohne Λ-Markierung. Sind alle drei g_H≠0, konkurrieren die drei H mit E in Q; keine weitere Ω-Gerade kann dort durchgehen.
- Sitzen die fehlenden Richtungen auf P,Q mit κ_P,κ_Q beide nichtnullig, so meiden alle H beide Punkte. Nach Normierung der zwei Quotientenkoordinaten durch κ_P und κ_Q lautet die Restkoordinate

\[
 g_H=s_H\left(\frac{l_H(P)}{n_H(P)}+\frac{l_H(Q)}{n_H(Q)}\right).\tag{SE3}
\]

**hergeleitet (Prosa)** — Im letzten Fall ist g_H für jedes H nichtnullig; dazu benötigt man nicht RE8 für das ganze lineare Polynom. Die homogenisierte Linearform l_H hat l_H(a_H)=0 und l_H(b_H)=1, ihr gemeinsamer projektiver Nullpunkt mit n_H ist [a_H]. Gleichheit der beiden Quotienten l_H/n_H an verschiedenen Punkten P,Q von E würde bedeuten, dass l_H und n_H auf dem zweidimensionalen Richtungsraum von E proportional sind: P,Q bilden dort eine Basis, und n_H(P),n_H(Q) sind nichtnullig. Dies erzwingt [a_H]∈E. Dann liegt aber z_H=λ_H a_H²⊗ν_H in W_E=X_E, denn a_H liegt auf E und n_H(a_H)=0 (Diagonalkontraktion null). A_{n_H}z_H=s_H k zeigt k∈X_E. Das würde K auf E konzentrieren, im Widerspruch zur Nichtkollinearität bei ρ=3 aus DQ C18. Also [a_H]∉E und (SE3)≠0. Das gleiche Argument liefert [a_H]∉E **für jedes H**, unabhängig von der Restverteilung.

**hergeleitet (Prosa)** — Damit ist die Nullspaltenfrage genauer beantwortet als in RS: Die Einheiten sind im ersten Typ zwingend; im zweiten Typ sind sie bis auf H durch Q mit nichtnulligem Pfadanteil zwingend; im dritten Typ sind sie gerade unmöglich. Diese Aussagen sind notwendige Folgerungen für hypothetische Daten, keine Existenz solcher Daten. Insbesondere kann man nicht allgemein auf eine Einheit hoffen, ohne den Zweipunktfall zuerst auszuschließen.

### 1.3 Drei rein defekte Koeffizienten: eine gemeinsame Paarspezialisierung ohne Paar

**hergeleitet (Prosa)** — Für jedes H sei R_H=H∩E (projektiv, nicht notwendig Y-Punkt). Nach dem letzten Argument ist R_H≠[a_H]; es gibt also einen eindeutigen endlichen β_H mit R_H=[β_H a_H+b_H]. Der reine Tensor h_H(β_H) liegt in W_E=X_E. Wegen Blocktreue von A_n folgt K₂(β_H)∈X_E und K₂(β_H)≠0. Auch ohne einen Transfer oder eine Relation gibt es höchstens zwei verschiedene β_H: Die Projektion von K₂ auf die Außenblöcke von E ist eine Vektorquadrik mit Leitvektor pr_{außen} k≠0; sie kann höchstens zwei verschiedene endliche Nullstellen haben.

**hergeleitet (Prosa)** — Im Nichteinheitsfall des dritten Typs aus SE3 verbessert RS5 dies auf einen einzigen β. Sei c eine beliebige Relation mit ausschließlich defekten äußeren Koeffizienten. Projiziere RE1 auf Q_P^E und Q_Q^E. Dort sind keine Λ-Beiträge sichtbar, und kein H enthält P oder Q. Division durch die jeweiligen nichtnulligen κ-Komponenten und Vergleich der beiden linearen Polynome ergibt

\[
 \sum_H c_H D_H(x)=0,\qquad
 D_H(x)=s_H\left(\frac{F_{H,P}(x)}{n_H(P)}+\frac{F_{H,Q}(x)}{n_H(Q)}\right).\tag{SE4}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Plus beim Vergleich der beiden Quotienten. D_H hat Leitkoeffizienten g_H aus SE3. Bei x=β_H ist die homogenisierte Form F_H(x) auf E proportional zu n_H|_E: Beide verschwinden bei R_H, und n_H|_E ist nichtnullig. Das gilt auch, wenn R_H ein Fernpunkt ist, da die homogenisierte Formel F=e₀+(x+b₀)l_H benutzt wird. Also D_H(β_H)=0, mithin D_H(x)=g_H(x+β_H). Da C_Δ=ker(g_{H₁},g_{H₂},g_{H₃}) und dieser Raum Dimension zwei hat, muss auch die Zeile (g_H β_H)_H im eindimensionalen Annihilator von C_Δ liegen. Alle g_H sind nichtnullig. Folglich β_{H₁}=β_{H₂}=β_{H₃}.

**hergeleitet (Prosa)** — Im Nichteinheitsfall des zweiten Typs aus SE2 (gemeinsamer fehlender Einerblock Q) folgt dasselbe direkt an Q. Dort gibt es keinen Λ-Beitrag, k_Q=0 und c_E=0. RE1 lautet Σ_H c_H F_{H,Q}(x)z_{H,Q}=0. Die drei Leitkoeffizienten sind, in einer einzigen festen Basis von X_Q, die g_H bis auf denselben nichtnulligen Skalaren; jeder Faktor hat die endliche Nullstelle β_H, weil Q=H∩E. Dieselbe Annihilatorüberlegung liefert die Gleichheit der drei β_H. Es gilt daher in beiden Nichteinheitsfällen

\[
 \boxed{\beta_{H_1}=\beta_{H_2}=\beta_{H_3}=\beta,\quad
 0\ne K_2(\beta)\in D^+\cap X_E.}\tag{SE5}
\]

**hergeleitet (Prosa)** — Dieser Schluss benötigt weder eine Einheitsrelation noch das Vorliegen eines Doppelpaars auf H. Er ist stärker als die bloße Existenz eines gemeinsamen Parameters für zwei H. Er darf nicht als gemeinsame Nullstelle von K₂ gelesen werden: Nur die Außenblöcke von E verschwinden. Insbesondere liegt K₂(β) in X_E∩V∞, einem zweidimensionalen Raum (die ersten zwei Faktoren liegen auf der gemeinsamen Richtung E∩{P₀=0}; der letzte Faktor hat die entsprechende Orthogonalität). Eine Einschränkung auf eine einzige Fernrichtung folgt daraus noch nicht.

### 1.4 Spezialisierungsfilter für die ganze rein defekte Relationsfamilie

**hergeleitet (Prosa)** — Setze Φ_L(x)=Σ_P F_{L,P}(x)h_{L,P}(x), wie ZA §1.4. Nach dort übernommener π₀-Identität liegt Φ_L in V∞, für Λ gilt Φ_L=ψ̃_L w_L mit nichtnulligem kubischem Faktor, dessen Nullstellen die drei Markierungsparameter sind. Bei SE5 liegt h_H(β) in X_E. Auf E ist F_H(β)|_E ein skalares Vielfaches µ_H n_H|_E, wie in SE4. Daher gilt Φ_H(β)=µ_H s_H K₂(β), einschließlich µ_H=0. Anwenden von RE2 auf die Diagonale ergibt für jedes c mit c_E=0

\[
 \sum_{L\in\Lambda}c_L\widetilde\psi_L(\beta)w_L
  =\left(d_c(\beta)+\sum_H c_H\mu_Hs_H\right)K_2(\beta).\tag{SE6}
\]

**hergeleitet (Prosa)** — **Charakteristik 2:** Beim Umstellen der H-Beiträge erscheint Plus. Ist K₂(β)∉W, so verschwinden beide Seiten; unabhängige w_L erzwingen c_L=0 für jede bei β nichtmarkierende Λ-Gerade, gleichzeitig für den ganzen zweidimensionalen rein defekten Relationsraum. Sind die drei g_H≠0, trägt jede Auswahl zweier H eine Relation mit beiden äußeren Koeffizienten nichtnullig; RS6 verlangt in jeder solchen Relation mindestens drei aktive Λ-Geraden. Unter K₂(β)∉W müssen diese drei bei β markieren. Dies ist ein Ersatz für ZA8, jedoch nur unter der gemeinsamen Schnittparametervoraussetzung SE5.

**hergeleitet (Prosa)** — Das Hindernis K₂(β)∈W ist auf genau eine Außenform beschränkt. Ein nichtnulliger Vektor w∈W∩X_E hat außerhalb E an jedem Block die Nullsumme seiner aktiven Λ-Richtungen. Wegen paarweiser Richtungsunabhängigkeit verlangt das an jedem aktiven Zweierblock mindestens drei aktive Kanten; an Einerblöcken sind keine aktiven Kanten möglich. Nur K₄ aus SE1 enthält einen Teilgraphen mit Mindestgrad drei; dort müssen alle sechs Kanten aktiv sein. Die lokalen Relationen am K₄-Knoten sind eindimensional, und da der Graph zusammenhängend ist, ist der globale Raum höchstens eindimensional: Fixiert man den nichtnulligen Koeffizienten einer Kante, bestimmen die lokalen Relationen die übrigen entlang des Graphen eindeutig. Also

\[
 W\cap X_E=0\quad\text{außer in der K₄-Form};\qquad
 \dim(W\cap X_E)\le1\quad\text{in der K₄-Form}.\tag{SE7}
\]

**hergeleitet (Prosa)** — Falls in der K₄-Form K₂(β)∉W gilt, folgt sogar β=α aus ZA6: Für β außerhalb {α,γ_A,γ_B,γ_C,γ_D} markiert keine Kante β; für β=γ_P markieren nur die drei Kanten an P, jeweils am anderen Endknoten. An diesen drei verschiedenen Knoten liefert RE2 mit y=β und x formal jeweils die homogene Gleichung mit einem einzigen möglichen Λ-Beitrag (K₂(β) und alle h_H(β) liegen auf E). Der Beitrag muss null sein. In beiden Fällen widerspricht die damit leere Λ-Aktivität RS6 für eine Zweier-Defektrelation. Bei β=α dagegen markieren alle sechs auf E; SE6 erzwingt dann keinen weiteren Λ-Koeffizienten. Falls K₂(β)∈W, ist es nach SE7 die voll getragene K₄-Fernrelation; ein reiner einzelner Fernvektor wie SD7 folgt nicht.

### 1.5 Was der Transfer ZA1/ZA2 bei sechs Spalten noch liefert

**hergeleitet (Prosa)** — Für jedes H setze D_H^Λ={L∈Λ:L markiert auf H}. Die sechs Spalten u_{H,L} aus ZA2 (Blockrichtung bei Markierung, inverser Transfer sonst) bleiben unabhängig und liegen in F^×Q_{H,L}²⊗ν_L. Der Beweis benötigt nur RS2, nicht r=7. Ihr Spann W_H⁰ hat Dimension sechs; A_n bildet U_H∩W_H⁰ injektiv nach J=D⁺∩W ab, 1≤dim J≤2. Der projizierte Quartikrang ist min(5,p_H), wobei p_H die Anzahl verschiedener Schnittpunkte mit Λ ist. Daher dim(U_H∩W_H⁰)=6−min(5,p_H), insbesondere p_H≥4. Es gibt höchstens zwei Spalten an einem Punkt. Für p=4 gibt es zwei Doppelpaare, für p=5 eines, für p=6 eine Relation der sechs verschiedenen Quartikrichtungen. Die letzte Relation hat alle sechs Koeffizienten nichtnullig; sie muss nicht einer reinen Quadratrichtung entsprechen.

**hergeleitet (Prosa)** — Die Blockprojektion von V∞ auf X_H ist surjektiv (ZA1). W+Fk hat Kodimension eins, k verschwindet auf H. Damit fehlt den auf H markierenden Λ-Spalten höchstens eine tatsächliche Blockrichtung. Ergänzt man W_H⁰ um X_H, gilt die genaue Version von ZA3:

\[
 A_{n_H}:U_H\cap(W_H^0+X_H)\xrightarrow{\sim}J.\tag{SE8}
\]

**hergeleitet (Prosa)** — Denn J verschwindet auf H, also benutzt seine Darstellung in unabhängigen w_L keine dort markierende Spalte (jeder H-Block hat höchstens eine Λ-Markierung). Das inverse Urbild unterscheidet sich vom eindeutigen U_H-Urbild nur um X_H. Die zusätzliche Richtung ist nicht einfach eine siebte Λ-Spalte. Jeder Doppelpunkt liefert wie ZA7 eine reine endliche Auswertung K₂(β') mit höchstens zwei nichtnulligen w-Koeffizienten; β' braucht nicht der Parameter β aus SE5 zu sein. Insbesondere darf ZA8 nicht für eine willkürliche reine Defektrelation übernommen werden, weil die anderen Defektpfade bei β' nicht im Paarsupport liegen müssen.

**hergeleitet (Prosa)** — Bei drei leeren H (d_H=0) gilt ZA3 ohne Ergänzung, auch für r=6. Dann sind sämtliche übertragenen Spalten invers übertragen. Ist dim J=2, muss p_H=4 für alle H gelten. Die beiden Doppelpaare sind aus den beiden proportionalen Koordinatengruppen auf J eindeutig bestimmt, weil in diesem Fall keine markierende Spalte gelöscht wird. Zwei H durch dieselben zwei verschiedenen Doppelpunkte sind gleich. Ist dim J=1 und p_H=5 für ein H, hat J genau zwei nichtnullige Koordinaten, also muss jedes H p_H=5 haben, mit demselben Paar. ZA9/ZA10 erzwingt dann bei zwei H dasselbe Normalenverhältnis, Widerspruch. Bei drei leeren H verbleibt folglich nur dim J=1 und p_H=6 für alle drei; J hat vollen Sechserträger. Das ist eine weitere Reduktion auch im kleinsten Kostenfall, nicht sein Ausschluss.

## 2. Zwischenbilanz, genau fehlender Satz und Abbruch

**offen** — Der kleinste vom bisherigen Filter nicht ausgeschlossene Kostenteilfall ist d_{H₁}=d_{H₂}=d_{H₃}=0. Als konkreten strukturell engsten Test innerhalb dieses Kostenfalls wähle ich die K₄-Außenform mit isoliertem Einerblock, zwei verschiedenen fehlenden Richtungen auf E mit κ_P,κ_Q≠0, dim J=1, p_{H_j}=6. Hier sind alle g_H≠0, die H schneiden E bei demselben Parameter β, aber nicht notwendig demselben geometrischen Punkt, und J hat vollen Sechserträger. Das ist die kleinste Kostenzahl, nicht ein Nachweis, dass dieser Typ realisierbar ist, oder eine vollständige Reduktion aller anderen Außenformen. Beispielsweise ist bei K₂(β)∉W nach SE6/SE7 β=α notwendig, und sämtliche Λ-Geraden markieren dort auf E. Bei K₂(β)∈W fehlt gerade die Richtungstrennung des Einzel-Fernvektor-Satzes. Die Einheitsfälle aus SE2 sind ebenfalls noch nicht vollständig ausgeschlossen; der bisherige Ausschluss von (7,2,1) darf nicht einfach angewandt werden.

**offen** — Genau fehlender Satz für den Nichteinheitszweig: Im Rahmen SE1–SE8 (alle g_H≠0) können die drei Defektlifts mit gemeinsamem Schnittparameter β die zweidimensionale Relationsebene C_Δ=ker(g_{H₁},g_{H₂},g_{H₃}) nicht mit denselben blocktreuen T,N, demselben k und den sechs tatsächlichen Λ-Markierungspfaden realisieren. Schon für den angegebenen leeren K₄-Kostenteilfall fehlt der Widerspruch. Insbesondere genügen die homogenen Gleichungen bei β nicht: Bei β=α verschwinden die sechs Λ-Restvektoren auf der Diagonale, und wenn K₂(β)∈W ist die rechte Seite in SE6 nicht von ihnen unabhängig. Es fehlt ein Konsistenzsatz für die **vollen** linearen Polynome aus RS7 oder eine zusätzliche Operator-/Transferbedingung, die diesen Rest verwirft. Die alternative Behauptung, eine Einheit sei immer vorhanden, ist nach SE3 nicht der richtige lineare Hebel.

**hergeleitet (Prosa)** — Abgrenzbares symbolisches System für diesen Kostenteilfall (nicht ausgewertet): Verwende die SC/FE-Blockdaten, sechs K₄-Kanten mit je einer E-Markierung, E mit X_E=W_E, die drei H ohne tatsächliche Blöcke, die zehn kubisch unisolventen Normalen. Verlange ker B=Fk, dim⟨k,Tk,Nk⟩=3, die zehn Rohpfadidentitäten, A_{n_H}z_H=s_Hk mit s_H≠0 und A_{n_L}z_L=0 auf Λ∪{E}, die volle Begleiteigenbasis und FL/EI. Setze S_E, Q^E und κ wie in SE2, zwei verschiedene Restblöcke P,Q mit κ_Pκ_Q≠0, g_H über SE3. Verlange K₂(β)∈X_E, [β a_H+b_H]=H∩E für alle H, sowie J=D⁺∩W eindimensional mit vollen sechs Koordinaten und p_{H_j}=6. Für H₁,H₂ und H₁,H₃ wähle je den äußeren Koeffizientenvektor mit c_{H₁}=g_{H_j}, c_{H_j}=g_{H₁}, allen anderen äußeren Koeffizienten null (**Charakteristik 2**). Ergänze eindeutige Λ-Koeffizienten und je ein lineares d_c(x). Fordere für diese zwei Basisrelationen an jedem Block P′:

\[
 \sum_{L\in\Lambda}c_L F_{L,P'}(x)z_{L,P'}=
 \begin{cases}
 \displaystyle\left(d_c(x)+\sum_{H}c_Hs_H\frac{F_{H,P'}(x)}{n_H(P')}\right)k_{P'},&P'\in K,\\
 0,&P'\notin K.
 \end{cases}\tag{SE9}
\]

**hergeleitet (Prosa)** — Hier sind alle F-Faktoren die echten RE1-Faktoren, keine freien Polynome pro Block. Die fehlenden Nenner auf K sind nichtnullig, und die Gleichungen sind koeffizientenweise zu verstehen. Für die vollständige Paarrelationsdimension ergänzt man eine dritte Basisrelation mit c_E=1, etwa c_{H₁}=g_E/g_{H₁} und den übrigen H-Koeffizienten null; dafür ist die volle RE1 mit E-Beitrag zu verwenden. Genaue Quotientenlage, Transfer- und Operatorbedingungen bleiben Eingänge. Keine Auswertung des Systems, keine Profilauflistung.

**offen** — Gegenlesung insbesondere zu SE2–SE5 (Projektivierung und Restkoordinaten bei Fernschnitt), SE6/SE7 (gemeinsame Spezialisation, vollständiger Außenblockträger) und zum leeren Teilfall in SE8. Die linearen und geometrischen Reduktionen sind ein Zwischenstand, kein Ausschluss des Tripels (6,3,1). Gemäß Abbruchregel wird Teilfrage 2 zu (6,4,0) nicht begonnen. Kein Statuswechsel, keine Rechnung, keine Profilarbeit und keine Repository-Änderung.
