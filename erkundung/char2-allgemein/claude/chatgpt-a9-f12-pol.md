Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: kurze Paarrelationen und F12-pol außerhalb von Λ

**hergeleitet (Prosa)** — Urteil: Im übernommenen Rahmen sind bei ρ≤2 sämtliche Mengen von höchstens acht Paaren aus Λ unabhängig, sodass r=|Λ|≤7 gilt und bei r=7 die Basisannahme von (DET) automatisch erfüllt ist. Für reguläre defekte Geraden erhält man statt der skalaren Kubik aus (FL) das gemeinsame Defektwurzelpolynom mal einem Vektorpolynom vom Grad ρ; für Ausnahmegeraden gibt es eine exakte blockweise Formel mit dem Produkt ihrer tatsächlichen Markierungsparameter. **offen** — Der verbleibende Schritt ist der Ausschluss der gemischten Paarrelationen mit mindestens einer defekten oder außergewöhnlichen Geraden; hierfür werden unten die konkreten Blockgleichungen angegeben, ohne Profile zu untersuchen oder ρ=3 anzugreifen.

## 0. Lesestand, Rahmen und Grenzen

**übernommen (Quelle)** — Gelesener Commit von `main` im Repo `Justus42/matmul-rank-n2m`: [`51fccfa13f86faeb7717f9d4de6cc99bef14d710`](https://github.com/Justus42/matmul-rank-n2m/commit/51fccfa13f86faeb7717f9d4de6cc99bef14d710). Leseliste (Pfade relativ zu `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-f12-pol.md` | ganz |
| — | `CLAUDE.md` | ganz, Repo-Wurzel |
| F | `claude/fable-a9-einheitlicher-hebel.md` | ganz |
| G | `claude/chatgpt-gegenlesung-fable-a9-hebel.md` | ganz |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§3–6 |
| KV | `claude/chatgpt-a9-korang-vier.md` | §1 |
| OKV | `claude/opus-gegenlesung-a9-korang-vier.md` | §§1–2 |

**hergeleitet (Prosa)** — Die gemeinsame erste Ausgabe war teilweise abgeschnitten; die mathematischen Abschnitte wurden gezielt erneut abgerufen. Keine gesperrte Datei geöffnet, keine Repository-Änderung, keine externe Recherche, kein Fremdmodell, kein Subagent, kein Lean und keine Computersuche. Automatisch eingeblendeter früherer Gesprächskontext ist vorhanden, aber kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) hat Vorrang vor den allgemeinen Commit-/PR-Anweisungen in CLAUDE.md. Alle folgenden Aussagen sind konditional auf den SC/FE-Rahmen und die in G übernommenen Spektraleingänge.

**übernommen (Quelle)** — G §§0–1, DQ (C12)–(C21), KV (KV2)/(KV5): Über F mit Charakteristik 2 gilt

\[
 V=\bigoplus_P X_P,\quad X_P=P^2\otimes G_P,\quad P_0=1,
 \quad 1\le\dim G_P\le2,\quad \dim V=17,
\]
\[
 B=(\pi_0,\pi_0T,\pi_0N),\quad D=\ker B=Fk\ne0,
 \quad V_\infty=\ker\pi_0,\quad\dim V_\infty=8.
\]

T,N sind blocktreu. Für eine Ω-Gerade L mit Rahmen a,b, a₀=1, seien n ihre Normale, ν=n^[2], q=λa⊗ν, p=λb⊗ν, λ≠0. Tensorquadrat bedeutet P²=P⊗P. Die zehn Normalen sind kubisch unisolvent, die Geraden verschieden; höchstens vier gehen durch einen Punkt. Es gilt

\[
 h_L(x)=M(x)z_L=\lambda_L(xa_L+b_L)^2\otimes\nu_L,
 \quad M(x)=x^2I+xT+N,\quad K_2(x)=M(x)k.
\]

Für die Lifts gelten Bv_L=(0,q_L,p_L), Bẑ_L=(q_L,p_L,0), Ψ_L=M(x)(xv_L+ẑ_L), dim U′=7 für U′=span(q_L,p_L). Setze K=supp k, ρ=dim span(k,Tk,Nk), Λ={nichtdefekte reguläre Geraden}, r=|Λ| und t=Zahl der defekten Geraden. DQ liefert t≥1; K meidet jede defekte Gerade. Der FE-Eingang [a_L] ist kein Y-Punkt wird wie in G §1 übernommen. Nur Aussagen für ρ≤2 werden als neue Ausschlüsse benutzt.

## 1. Teilfrage 1: Relationsträger ganz in Λ

### 1.1 Was die Dimension erzwingt und was nicht

**hergeleitet (Prosa)** — Sei R=ker(F^Ω→U′), e_L↦(q_L,p_L). Dann dim R=3. Für R_Λ=R∩F^Λ und h=Rang der Paare aus Λ gilt exakt dim R_Λ=r−h≥max(0,r−7). Schreibt man e für die Zahl der **nichtdefekten** Ausnahmegeraden, ist r+t+e=10 (defekte Ausnahmegeraden sind bereits in t gezählt). Die folgende Tabelle betrifft zunächst nur diese Dimensionen:

| r | t nach r+t≤10, t≥1 | garantierte Dimension von R_Λ | garantierte Trägerobergrenze, falls positiv |
|---:|---|---:|---:|
| 0–6 | 1 bis 10−r | 0 | keine |
| 7 | 1–3 | 0 | keine |
| 8 | 1–2 | 1 | 8 |
| 9 | 1 | 2 | 8 |

**hergeleitet (Prosa)** — Die letzte 8 folgt, indem man in einem mindestens zweidimensionalen Relationsraum eine Koordinate null setzt. Allgemein liefert h<r einen Träger von höchstens h+1; für die gewünschte Grenze sechs wäre h≤5 hinreichend, aber keineswegs aus den Dimensionen gegeben. Über einem unendlichen Körper der Charakteristik 2 haben z.B. zehn Vandermonde-Spalten (1,u,…,u^6) mit verschiedenen u Rang sieben und jede Siebenerauswahl ist unabhängig. Das ist nur eine Gegenprobe zur Dimensionsfolgerung, kein A₉-Modell. Allein aus r,t gibt es somit keinen Fall, in dem die Grenze sechs per Rang-Nullität erzwungen wird. DQ §5 schließt t=1 bei ρ=1 bereits aus; die Tabelle behauptet keine geometrische Realisierbarkeit ihrer Zeilen.

### 1.2 Neue Inzidenzbedingung aus (FK)

**übernommen (Quelle)** — F (FL), (EI), (FK), G §§1,2,5: Jede Gerade aus Λ hat genau drei markierte affine Punkte mit verschiedenen endlichen Parametern. Mit diesen Parametern β_{L,j} und

\[
 d_L=\prod_{j=1}^3(b_{L,0}+\beta_{L,j})\ne0,\qquad
 \omega_L=h_L(b_{L,0}),\qquad w_L=\omega_L/d_L
\]

gilt Ψ_L=ψ̃_L w_L+ℓ_L K₂ mit ψ̃_L=∏_j(x+β_{L,j}) monisch, deg ℓ_L≤1 und v_L≡w_L mod D. Alle drei Blockkomponenten von w_L sind nichtnullig und jeweils Vielfache von P²⊗ν_L. Am markierten Punkt mit Parameter τ wirkt M_P(x) auf dieser Richtung durch das Produkt der beiden **anderen** Markierungsfaktoren (EI). Je bis zu sechs Fernvektoren sind unabhängig. Für sieben gibt es den Fano-Vorbehalt; bei acht ist in G keine Unabhängigkeit hergeleitet.

**hergeleitet (Prosa)** — Sei c eine nichttriviale Paarrelation mit Träger S⊂Λ, s=|S|. F12-pol und FL ergeben

\[
 \sum_{L\in S} c_L\widetilde\psi_L(x)w_L
       =\ell(x)K_2(x),\qquad \deg\ell\le1.\tag{FP1}
\]

Seien zuerst die w_L in S unabhängig. Wie G §5 liefert der Leitkoeffizient deg ℓ=1 und ℓ=A(x+β₀), A≠0. Vergleich der Koordinaten zeigt, dass β₀ gemeinsamer Markierungswert aller L∈S ist. Dies ist genau FK, hier in der Form, die bei jeder unabhängigen Auswahl gilt (nicht nur bis sechs). Setze a_L'=c_L/A≠0 und bezeichne die anderen beiden Parameter auf L mit u_L,v_L' (v_L' ist hier ein Skalar, nicht der Lift v_L). Dann

\[
 k=\sum_{L\in S} a'_Lw_L,\qquad
 K_2(x)=\sum_{L\in S}a'_L(x+u_L)(x+v_L')w_L.\tag{FP2}
\]

**hergeleitet (Prosa)** — Auf jeder L nenne den Punkt zu β₀ Ziel und die beiden anderen markierten Punkte Nebenziele. Wende M(x) auf die erste Gleichung in (FP2) an und vergleiche mit der zweiten. Am Ziel stimmt der Faktor nach (EI) bereits überein. An einem Nebenziel P mit Parameter τ_{L,P} ist der andere Nebenzielparameter σ_{L,P}. Dort ist die Differenz der Faktoren

\[
 (x+\tau_{L,P})(x+\sigma_{L,P})
 +(x+\beta_0)(x+\sigma_{L,P})
 =(\tau_{L,P}+\beta_0)(x+\sigma_{L,P}).
\]

**Charakteristik 2:** Die Differenz wird zur Summe und die x-Terme heben sich auf. Blockweise folgt somit

\[
 \sum_{L:\,P\text{ Nebenziel auf }L}
 a'_L(\tau_{L,P}+\beta_0)(x+\sigma_{L,P})(w_L)_P=0.
 \tag{FP3}
\]

Alle skalaren Vorfaktoren sind nichtnullig. Der x-Koeffizient zeigt: Jeder beteiligte Nebenzielpunkt gehört zu mindestens drei beteiligten Nebenzielinzidenzen. Eine Richtung allein kann nicht verschwinden, zwei verschiedene sind wegen der Frobeniusinjektivität unabhängig. Zielinzidenzen sind in (FP3) nicht mitzuzählen.

**hergeleitet (Prosa)** — Bildet man einen einfachen Graphen aus den Nebenzielpunkten als Knoten und je einer Kante pro Gerade (ihre beiden Nebenziele), erhält man s Kanten, Knotengrade 3 oder 4 und höchstens ⌊2s/3⌋ Knoten. Einfachheit folgt aus der Eindeutigkeit der Verbindungsgeraden zweier Punkte. Insbesondere

\[
 s\le \binom{\lfloor2s/3\rfloor}{2}.\tag{FP4}
\]

Für 1≤s≤5 ist dies unmöglich; s=6 verlangt genau vier Knoten und den vollständigen Graphen K₄, s=7 ist wieder unmöglich (höchstens vier Knoten, sechs Kanten). Bei s=8 erhält man genau fünf Knoten mit Graden (4,3,3,3,3), also K₅ ohne zwei disjunkte Kanten. Diese beiden letzten Graphen sind die einzigen Fälle, die im nächsten Schritt benötigt werden; s>8 wird nicht untersucht.

### 1.3 Ausschluss der beiden kleinen Graphen bei ρ≤2

**hergeleitet (Prosa)** — In K₄ und K₅ minus zwei disjunkten Kanten können keine drei der Nebenzielpunkte kollinear liegen: Unter je drei Knoten existieren mindestens zwei Kanten, deren Geraden dann zusammenfielen. Jeder Nebenzielpunkt P besitzt mindestens drei verschiedene markierte Richtungen ν_L. Sie liegen in einem höchstens zweidimensionalen G_P, sind paarweise nicht proportional und nach (EI) gemeinsame rechte Eigenrichtungen von T_P,N_P. Beide Operatoren müssen deshalb an P skalar sein (drei verschiedene Eigenlinien in Dimension zwei). Ihr gemeinsames monisches Eigenpolynom hat die Form

\[
 M_P(x)=(x+\beta_0)(x+\gamma_P)I_{X_P},\qquad \gamma_P\ne\beta_0.\tag{FP5}
\]

Denn an P ist β₀ jeweils der Parameter des Zielpunkts, und der zweite Eigenwert ist der Parameter des anderen Nebenziels. Auf einer Kante PQ hat P den Markierungsparameter γ_Q, Q den Markierungsparameter γ_P. Diese sind verschieden. Folglich γ_P≠γ_Q auf jeder Kante. Das ist eine Gleichheit lokaler Operatoren, keine Annahme allgemeiner Kommutativität.

**hergeleitet (Prosa)** — Sei P ein Knoten vom Grad drei. Er kann auf keiner weiteren Kante des Graphen liegen, weil keine drei Knoten kollinear sind. Schreibe u_Q=a'_L(w_L)_P für L=PQ. Die drei u_Q sind nichtnullig und paarweise richtungsverschieden, ihr Relationsraum ist eindimensional. (FP3) reduziert an P nach (FP5) zu

\[
 \sum_{Q\sim P}(\gamma_Q+\beta_0)u_Q=0,
 \qquad k_P=\sum_{Q\sim P}u_Q.\tag{FP6}
\]

Im K₄ sind die drei Nachbarn untereinander verbunden und ihre γ-Werte verschieden. Im K₅ minus Matching gehört der Grad-vier-Knoten zu den Nachbarn jedes Grad-drei-Knotens und ist mit beiden anderen Nachbarn verbunden; jedenfalls sind die drei γ-Werte nicht alle gleich. Wäre k_P=0, hätten die drei u_Q zwei nichtproportionale Relationskoeffizienten: (1,1,1) und (γ_Q+β₀)_Q. Das widerspricht der Eindimensionalität. Somit ist k_P≠0 an **jedem Grad-drei-Knoten**. In beiden Graphen gibt es zwei benachbarte Grad-drei-Knoten P,Q. Die zugehörigen γ_P,γ_Q sind verschieden.

**hergeleitet (Prosa)** — Betrachte den Raum der skalaren Komponentenpolynome

\[
 \mathcal C=\{f(K_2(x)):f\in V^*\}\subseteq F[x]_{\le2},\qquad
 \dim\mathcal C=\rho.
\]

Die Gleichheit ist der Zeilenrang der drei Koeffizienten k,Tk,Nk. Wegen k_P,k_Q≠0 und (FP5) enthält C die beiden unabhängigen Polynome (x+β₀)(x+γ_P) und (x+β₀)(x+γ_Q): Man wählt je eine Linearform auf dem betreffenden Block, die k_P bzw. k_Q auf eins abbildet, und setzt sie auf den anderen Blöcken null. Bei ρ≤2 ist C somit vollständig durch diese zwei Polynome aufgespannt. Insbesondere muss K₂(β₀)=0 gelten (und ρ=1 ist schon mit den beiden unabhängigen Polynomen unverträglich).

**hergeleitet (Prosa)** — Andererseits liegt jeder Zielpunkt R einer Kante außerhalb der Nebenzielknoten. Ein solcher Punkt gehört zu höchstens zwei Kanten, da sich die an R schneidenden Kanten keine Endpunkte teilen können, und es höchstens fünf Endpunkte gibt. Auf den betreffenden Zielrichtungen wirkt M_R(β₀) nach (EI) durch (β₀+u_L)(β₀+v_L')≠0. Die Komponenten von k_R aus (FP2) sind nichtnullig; bei zwei Beiträgen sind die Richtungen verschieden. Somit ist

\[
 (K_2(\beta_0))_R
 =\sum_{L:\,R\text{ Ziel auf }L}a'_L(\beta_0+u_L)(\beta_0+v_L')(w_L)_R\ne0.\tag{FP7}
\]

Widerspruch zu K₂(β₀)=0. Hier wird weder eine Defektwurzel für β₀ vorausgesetzt noch aus FK allein gefolgert; die Nullstelle entsteht erst aus der lokalen Skalarität und der Schranke ρ≤2. Damit sind die beiden unabhängigen Fernvektor-Fälle s=6 und s=8 ausgeschlossen. Für s≤6 beantwortet dies die gewünschte FK-Frage vollständig im Bereich ρ≤2; der Achtfall wird nur benötigt, um die bei r≥8 dimensionsbedingt vorhandene Relation zu erfassen.

### 1.4 Abhängige Fernvektoren: kein Fano-Schlupf für minimale Paarrelationen bis acht

**hergeleitet (Prosa)** — Es bleibt für s=7,8 die Möglichkeit abhängiger Fernvektoren, die G ausdrücklich nicht generell ausschließt. Wähle die Paarrelation minimal bezüglich ihres Trägers S. Dann haben die Paare auf S Rang s−1. Da v_L≡w_L mod D und Bv_L=(0,q_L,p_L), hat der Spann der w_L modulo Fk ebenfalls Rang s−1. Wenn die s Fernvektoren abhängig sind, hat ihr Spann folglich exakt Rang s−1 und enthält k nicht. Der Kern ihrer konstanten Spaltenmatrix ist eindimensional.

**hergeleitet (Prosa)** — In (FP1) projiziere auf den Quotienten nach diesem Fernvektorspann. Das Bild von K₂(x) ist wegen seines Leitkoeffizienten k nicht das Nullpolynom. Die Identität impliziert daher ℓ=0 (Multiplikation mit einem nichtnulligen Skalarpolynom ist injektiv auf Vektorpolynomen). Die Monizität der ψ̃_L und der eindimensionale Relationsraum liefern anschließend

\[
 \sum_{L\in S}c_Lw_L=0,\qquad
 \widetilde\psi_L(x)=p_*(x)\quad\text{für alle }L\in S,\tag{FP8}
\]

mit derselben monischen Kubik p_*: Jeder Koeffizientenvektor der Relation muss ein skalares Vielfaches des Leitkoeffizientenvektors c sein, dessen Einträge auf S sämtlich nichtnullig sind. Also haben alle Geraden auf S dieselben drei verschiedenen Markierungsparameter. Dies ist eine Folgerung der **Paarrelation**, nicht eine Behauptung über beliebige Fano-Fernvektorrelationen.

**hergeleitet (Prosa)** — Die Relation der Fernvektoren in (FP8) verlangt nach G §2, dass jeder beteiligte markierte Punkt Grad drei oder vier hat, wobei hier **alle drei** Markierungen jeder Geraden gezählt werden. Mit A Punkten vom Grad drei, B Punkten vom Grad vier gilt 3A+4B=3s und 3A+6B≤binom(s,2). Für s=7 folgt B=0,A=7, für s=8 folgt B=0,A=8: B muss ein Vielfaches von drei sein, während 2B≤binom(s,2)−3s gleich 0 bzw. 4 ist. Jeder Punkt trägt also genau drei verschiedene markierte Richtungen. An ihm sind T_P,N_P wiederum skalar, und ihr Eigenpolynom besteht nach EI aus den zweien Faktoren von p_*, die **nicht** zum Parameter dieses Punktes auf der betreffenden Geraden gehören. Daher ist der Parameter des Punktes auf allen drei inzidenten Geraden derselbe (die drei Faktoren sind verschieden). Für jeden der drei Parameter muss die Gesamtzahl seiner Inzidenzen gleichzeitig s (eine je Gerade) und ein Vielfaches von drei (drei je Punkt) sein. Dies ist für s=7 und s=8 unmöglich.

**hergeleitet (Prosa)** — Das Argument schließt nur die betreffende minimale Paarrelation aus. Insbesondere bleibt die Aussage von G §2 intakt, dass kubische Unisolvenz allein eine Fano-Konfiguration der Normalen nicht ausschließt. Es wird keine generelle Fernvektor-Unabhängigkeit bis acht behauptet. Der entscheidende Zusatzeingang ist F12-pol, durch den die Markierungskubiken in (FP8) identisch werden. Der Fall s≤6 mit abhängigen Fernvektoren ist bereits durch G §2 ausgeschlossen.

### 1.5 Ergebnis für die Trägerfrage

**hergeleitet (Prosa)** — Bei ρ≤2 existiert keine Paarrelation mit Träger ganz in Λ von Größe höchstens acht (FP1–FP8). Wäre r≥8, wären schon beliebige acht Paare in dem siebendimensionalen U′ abhängig, Widerspruch. Daher r≤7 und die Paare aus Λ sind unabhängig. Im betrachteten Bereich ist folglich

\[
 \boxed{r\le7,\quad R\cap F^\Lambda=0,\quad
 \operatorname{rk}U'_\Lambda=r,\quad r+t+e=10.}\tag{FP9}
\]

Damit entfallen die Zahlensituationen (r,t)=(9,1),(8,1),(8,2) für ρ≤2, unabhängig von Spektralprofilen. Für r=7 ist U′_Λ=U′, sodass (DET) ohne zusätzliche Basisannahme anwendbar ist. Für r≤6 bleibt seine Basisannahme unerfüllt. Die Projektion R→F^{Ω\Λ} ist injektiv und bei r=7 ein Isomorphismus (beide Seiten Dimension drei). Jede der drei außerhalb Λ liegenden Geraden hat dann genau eine Relation, die ihren Koeffizienten auf eins setzt und die anderen beiden äußeren Koeffizienten auf null. Die drei Relationsträger können nicht sämtlich innerhalb Λ liegen; im Gegenteil muss **jede** nichttriviale Relation Λ verlassen.

**offen** — Teilfrage 1 schließt die Gesamtlücke nicht: r≤7 ist mit den bisher verbliebenen DQ-Zweigen vereinbar. Für ρ=3 wird keine neue Trägeraussage untersucht. Es werden keine Spektralprofile abgearbeitet. Deshalb folgt Teilfrage 2 gemäß Abbruchregel.

## 2. Teilfrage 2: die genaue Ersatzform für (FL)

### 2.1 Einheitliche Wahl der Lifts, auch außerhalb Λ

**hergeleitet (Prosa)** — Fixiere L, unterdrücke L in den Indizes. Setze c_i=b_i+a_i b₀ und wähle i∈{1,2} mit c_i≠0; ein solcher Index existiert wegen der Unabhängigkeit von a,b. Es sei A_i=∑_P P_i pr_P. Nach KV5 und OKV §2 kann man die Lifts ausdrücklich wählen als

\[
 v^0=c_i^{-1}(A_i+a_i I)z,\qquad
 \hat z^0=z+b_0v^0.
\]

Ihre B-Bilder sind die verlangten; andere Lifts unterscheiden sich um Vielfache von k. Setze

\[
 F_{L,P}(x)=1+(x+b_0)(P_i+a_i)/c_i,
 \qquad \Phi_L(x)=M(x)(z+(x+b_0)v^0).
\]

**Charakteristik 2:** Die Pluszeichen in den Liftgleichungen und in F_{L,P} beruhen auf KV5. Aus Blocktreue folgt die allgemeine, von Regularität unabhängige Ersatzform

\[
 \boxed{\Psi_L(x)=\Phi_L(x)+\ell_L(x)K_2(x),\quad
 (\Phi_L(x))_P=F_{L,P}(x)(h_L(x))_P,\quad
 \deg\ell_L\le1.}\tag{FP10}
\]

Hier ist Φ_L∈V_∞[x], weil es Ψ_L für die angegebenen Lifts ist. Sein Grad ist genau drei: Der Leitkoeffizient v^0 ist wegen seines nichtnulligen B-Bildes nicht null. Andere zulässige Wahlen des Index i ändern Φ_L nur um ein lineares Vielfaches von K₂; die Formel benötigt keine Division durch einen möglicherweise verschwindenden c_i. Alle Aussagen beziehen sich auf die festen Rahmen, nicht auf separat für einzelne Spektralwerte gewählte Lifts.

**hergeleitet (Prosa)** — Für jeden Y-Punkt P auf L existiert wegen FE ([a] kein Y-Punkt) ein eindeutiger endlicher Parameter τ_{L,P} mit P=(τ_{L,P}a+b)/(τ_{L,P}+b₀), τ_{L,P}+b₀≠0. Genau wie in FL gilt dann

\[
 F_{L,P}(x)=\frac{x+\tau_{L,P}}{\tau_{L,P}+b_0}.
 \tag{FP11}
\]

Außerhalb L ist diese Parameterform nicht zulässig. DQ (C21) gibt stattdessen, für jede defekte Gerade und P∈K,

\[
 (h_L(x))_P=\frac{s_L}{n_L(P)}(K_2(x))_P,\qquad
 (\Phi_L(x))_P=\frac{s_L F_{L,P}(x)}{n_L(P)}(K_2(x))_P.
 \tag{FP12}
\]

Alle Nenner sind nichtnullig, weil K die defekte Gerade meidet. Außerhalb L∪K sind die Komponenten null. Bei nichtdefekten Geraden ist h_L vollständig in X_L (auch wenn P∈K auf L liegt). (FP12) ist deshalb **nicht** für nichtdefekte Geraden an Punkten von K∩L zu verwenden. Es ist im Allgemeinen auch kein einziges skalares Vielfaches von K₂: Der Vorfaktor hängt von P ab.

### 2.2 Reguläre defekte Geraden bei ρ≤2

**übernommen (Quelle)** — DQ §3.1, §4 und §5: Bei ρ=1 hat K₂ zwei verschiedene gemeinsame Nullstellen α₁,α₂; bei ρ=2 besitzt K₂ im verbleibenden Zweig genau eine gemeinsame Nullstelle α₁. Die Eigenwertargumente aus DQ liefern in beiden Fällen eine reguläre defekte Gerade. Auf jeder solchen Geraden sind genau die gemeinsamen Nullstellen die Markierungsparameter. Diese Aussage benutzt den regulären Schnitt in (C13) und die Pure-Tensor-Aussage aus §3.1. Die Nullstellen liegen im Grundkörper, sind endlich (das Leitglied von K₂ ist k≠0) und keine ist b_{L,0} auf einer regulären defekten Geraden (deren Markierungspunkte sind affin).

**hergeleitet (Prosa)** — Setze

\[
 D_\rho(x)=\prod_{j=1}^{3-\rho}(x+\alpha_j),\qquad
 J_\rho(x)=K_2(x)/D_\rho(x).
\]

Die Division erfolgt koeffizientenweise und exakt, deg J_ρ=ρ−1. Für ρ=1 ist J₁=k, für ρ=2 hat J₂ Grad eins mit Leitkoeffizient k. An x=α_j ist h_L(x) genau der nichtnullige pure Tensor im entsprechenden markierten Block. Dort verschwindet F_{L,P}(α_j) nach FP11, und in allen anderen Blöcken verschwindet h_L(α_j). Also Φ_L(α_j)=0. Weil die α_j verschieden sind, gilt

\[
 \boxed{\Psi_L(x)=D_\rho(x)\bigl(R_L(x)+\ell_L(x)J_\rho(x)\bigr),\quad
 R_L(x)=\Phi_L(x)/D_\rho(x),\quad\deg R_L=\rho.}\tag{FP13}
\]

Dies ist das gesuchte Gegenstück zu FL: bei ρ=1 ein linearer, bei ρ=2 ein quadratischer Vektorrest, nicht eine skalare Kubik mal einem festen Fernvektor. Der Rest R_L liegt in V_∞[x]; seine Komponenten auf K sind explizit s_L F_{L,P}(x)(J_ρ(x))_P/n_L(P), also durch dasselbe J_ρ und die Geradenparameter festgelegt. Auf L sind die Komponenten über FP11 bestimmt. Genauer: Für einen markierten Block P_j ist h_{L,P_j} durch D_ρ/(x+α_j) teilbar, für jeden unmarkierten Block auf L durch D_ρ. Damit sind sämtliche Quotientenpolynome in FP13 aus den Rohpfadkoeffizienten z_{L,P},T_Pz_{L,P},N_Pz_{L,P} durch skalare Faktorisierung bestimmbar.

**hergeleitet (Prosa)** — Die Normierung am Fernwert bleibt gültig: Φ_L(b₀)=ω_L=h_L(b₀), daher R_L(b₀)=ω_L/D_ρ(b₀). Anders als bei Λ ist dadurch ein Polynom vom Grad eins bzw. zwei noch nicht vollständig festgelegt. Bei ρ=1 liefert z+(x+b₀)v^0 als Rohvektor einen zweiten Koeffizienten; man darf den unbekannten Rest nicht als konstante Richtung ω_L ansetzen.

### 2.3 Ausnahmegeraden

**hergeleitet (Prosa)** — Für eine beliebige Gerade L sei A_L die Menge der Parameter **tatsächlich markierter** Y-Punkte und D_L^mark(x)=∏_{τ∈A_L}(x+τ), leeres Produkt eins. Für jeden τ∈A_L ist h_L(τ) ein Tensor in genau dem markierten Block (Definition der Markierung und direkte Blockzerlegung). Wie eben folgt Φ_L(τ)=0. Daher gilt unabhängig von der Anzahl der Markierungen

\[
 \boxed{\Phi_L=D_L^{\rm mark} R_L^{\rm mark},\quad
 \Psi_L=D_L^{\rm mark}R_L^{\rm mark}+\ell_L K_2,
 \quad \deg R_L^{\rm mark}=3-|A_L|.}\tag{FP14}
\]

Alle Markierungsparameter sind endlich und verschieden, und D_L^mark(b₀)≠0. Bei einer nichtdefekten Ausnahmegeraden liegt der Rest ganz in X_L∩V_∞[x] (d.h. jeder Koeffizient in X_L∩V_∞), bei einer defekten gilt FP12. Nach der Tabelle DQ §3 haben nichtdefekte Ausnahmegeraden höchstens zwei Markierungen, defekte bei ρ=1 höchstens eine, bei ρ=2 keine. Bei einer defekten Gerade teilt D_L^mark das gemeinsame Wurzelpolynom von K₂; dann kann auch K₂ in FP14 durch D_L^mark geteilt werden. Bei nichtdefekten Geraden gibt es diese Teilbarkeitsbehauptung für K₂ nicht.

**hergeleitet (Prosa)** — Auf L kann man aus FP11 auch die umgekehrte Aussage ablesen: Ist h_L(β)∈X_L und Φ_L(β)=0, muss der nichtnullige Tensor h_L(β) im einzigen Block mit Parameter β liegen, also ist β tatsächlich ein Markierungsparameter. Bei β=b₀ ist Φ_L(b₀)=ω_L≠0. Dies zeigt, warum bei einer defekten Ausnahmegeraden ein gemeinsamer Nullwert von K₂ zwar h_L nach X_L bringt, aber nicht automatisch einen weiteren Faktor von Φ_L liefert: Ohne tatsächlichen Markierungsblock kann h_L über mehrere Blöcke von X_L verteilt sein. Für nichtdefekte Ausnahmegeraden gilt die Umkehrung für jeden β. Die Extrapolation von FL mit drei Wurzeln oder nur einer Fernvektorrichtung ist daher nicht gerechtfertigt.

## 3. F12-pol für gemischte Träger

**hergeleitet (Prosa)** — Mit der expliziten Liftwahl gilt für jede konstante Paarrelation c, ohne Trägerbeschränkung,

\[
 \sum_L c_L\Phi_L(x)=(d_1x+d_0)K_2(x)\tag{FP15}
\]

für feste d₀,d₁. Das ist F12-pol in dieser Wahl (oder nach Absorption der ℓ_L in die rechte Seite). Man kann in FP15 auf Λ die Form ψ̃_L w_L, auf regulären defekten Geraden FP13 und auf Ausnahmegeraden FP14 einsetzen. Insbesondere erlaubt es eine gemeinsame Spezialisierung an jedem α_j, ohne für die verschiedenen Geraden unterschiedliche Relationen zu wählen.

**hergeleitet (Prosa)** — Für r=7 und ρ≤2 erhält man bereits eine konkrete Kopplung: Nach FP9 bilden die sieben Paare aus Λ eine Basis, also auch ihre sieben w_L zusammen mit k eine Basis von V_∞. Sei L₀ eine der drei äußeren Geraden und c ihre eindeutige Paarrelation mit c_{L₀}=1 und allen anderen äußeren Koeffizienten null. Falls L₀ regulär defekt ist, verschwinden bei jeder gemeinsamen Defektwurzel α_j sowohl Φ_{L₀}(α_j) als auch K₂(α_j). FP15 und die Unabhängigkeit der w_L liefern

\[
 c_L\ne0,\ L\in\Lambda\quad\Longrightarrow\quad
 \widetilde\psi_L(\alpha_j)=0\quad\text{für alle }j.
 \tag{FP16}
\]

Die Basisgeraden, die in dieser Relation vorkommen, markieren also alle gemeinsamen Defektwurzeln, bei ρ=1 beide, bei ρ=2 die einzige. Für eine defekte Ausnahmegerade gilt derselbe Schluss nur an ihren tatsächlich markierten gemeinsamen Wurzeln. Bei einer nichtdefekten Ausnahmegeraden ist K₂(τ)=0 für einen Markierungsparameter τ nicht vorausgesetzt. Auch für eine Relation mit mehreren äußeren Geraden können sich deren Beiträge gegenseitig aufheben; FP16 setzt deshalb die angegebene Relation mit nur einer äußeren Gerade voraus. Dies ist ein konkreter Nutzen des neuen FL-Gegenstücks, keine vollständige Auswertung der drei Relationen.

### 3.1 Exakte Blockbedingungen für den verbleibenden gemischten Fall

**hergeleitet (Prosa)** — Schreibe z_{L,P}=pr_P z_L, k_P=pr_P k. Für einen nichtdefekten L ist z_{L,P}=0 außerhalb L; für einen defekten L gilt z_{L,P}=s_L k_P/n_L(P) auf K und null außerhalb K∪L (DQ C21, Leitkoeffizient). Setze

\[
 A_P(x)=\sum_{L\ni P} c_L\frac{x+\tau_{L,P}}{\tau_{L,P}+b_{L,0}}z_{L,P},
 \quad
 B_P(x)=\sum_{L:\,s_L\ne0}\frac{c_Ls_L F_{L,P}(x)}{n_L(P)}\quad(P\in K).
\]

A_P ist ein X_P-wertiges lineares Polynom, B_P ein skalares lineares Polynom; B_P wird nur für P∈K definiert. Aus FP10–FP12 und FP15 folgen exakt die Gleichungen

\[
 \begin{array}{ll}
 M_P(x)A_P(x)=0,&P\notin K,\\
 M_P(x)A_P(x)=(d_1x+d_0+B_P(x))(K_2(x))_P,&P\in K.
 \end{array}\tag{FP17}
\]

**Charakteristik 2:** Das Umstellen erfolgt mit Plus. Da M_P monisch quadratisch mit Einheitsleitmatrix ist, ist es über F(x) invertierbar (Determinante monisch vom Grad 2 dim X_P). Somit kann man hier den Operator ohne Annahme der Invertierbarkeit an irgendeinem Spektralwert kürzen und erhält das kleine exakte lineare Relationssystem in den konstanten c_L,d₀,d₁:

\[
 \boxed{\begin{array}{ll}
 A_P(x)=0,&P\notin K,\\
 A_P(x)=(d_1x+d_0+B_P(x))k_P,&P\in K.
 \end{array}}\tag{FP18}
\]

Es sind je Block zwei Koeffizientengleichungen (konstant und linear). Die P-spezifischen Faktoren und s_L/n_L(P) dürfen nicht zu freien Fehlerskalaren ersetzt werden. In FP18 sind gerade die Kopplungen zwischen verschiedenen defekten Geraden und den auf K liegenden Markierungen nichtdefekter Geraden sichtbar.

**hergeleitet (Prosa)** — Beispielsweise verlangt FP18 außerhalb K an einem Punkt mit nur einer nichtnulligen inzidenten Komponente, dass deren Relationskoeffizient null ist. Bei genau zwei nichtnulligen inzidenten Beiträgen mit c_L≠0 erzwingen die zwei Koeffizientengleichungen proportionale z_{L,P}-Richtungen und gleiche τ_{L,P}, da die beiden linearen Faktoren monisch bis auf feste nichtnullige Nenner sind. Insbesondere ist eine solche Konstellation unmöglich, wenn beide Richtungen tatsächliche Markierungsrichtungen verschiedener Geraden aus Λ sind. Bei unmarkierten Komponenten einer defekten oder außergewöhnlichen Geraden darf man die Proportionalität jedoch nicht allein aus der Verschiedenheit der Normalen verwerfen: Die Komponenten sind im Allgemeinen nicht proportional zu ν_L.

**hergeleitet (Prosa)** — FP18 ist bei gegebenen Rahmendaten sogar äquivalent zur Paarrelation: Es ist die blockweise Gleichheit ∑_L c_L(z_L+(x+b₀)v_L^0)=(d₁x+d₀)k. Anwenden von B auf den x-Koeffizienten liefert ∑ c_L(q_L,p_L)=0. Umgekehrt folgt die Gleichheit aus den beiden B-Liftbildern. F12-pol selbst ist damit kein zusätzlicher unabhängiger Rangzwang, sofern das volle Eingabesystem einschließlich der Paarrelationen bereits implementiert ist. Die neuen Einschränkungen FP3–FP9 und FP13–FP16 nutzen zusätzlich die lokalen Eigenrichtungen und Markierungen, die in einer reinen Paarmatrix nicht sichtbar sind.

## 4. Genau fehlender Satz; Abbruch

**offen** — Der noch fehlende Satz ist ein **Mischrelations-Ranglemma**: Unter den gemeinsamen Block-, Rohpfad-, FE-, Kubik- und Eigenbasisbedingungen für ρ≤2 und r≤7 muss das System FP18, mit z_{L,P} aus der tatsächlichen gemeinsamen Blockzerlegung und mit den Teilbarkeitsbedingungen FP13/FP14, einen Relationsraum in den c_L von Dimension höchstens zwei haben (oder eine andere mit dim R=3 unverträgliche notwendige Bedingung liefern). Äquivalent als hinreichende Arbeitsaufgabe: Nach der Injektivität R→F^{Ω\Λ} aus FP9 zeige, dass der Raum zulässiger äußerer Koeffiziententupel in FP18 Dimension kleiner als drei besitzt. Bei r=7 genügt es, einen der drei einzeln äußeren Einheitsvektoren auszuschließen; FP16 gibt für einen regulären defekten Einheitsvektor die zwingende Auswahl der Basisgeraden an. Bei r<7 ist eine solche Einheitsvektor-Relation nicht gesichert, dann ist die gemeinsame Dimension der zulässigen äußeren Tupel zu kontrollieren.

**hergeleitet (Prosa)** — Die konkrete Lücke gegenüber dem Beweis von FP9 ist die fehlende Steuerung der unmarkierten inzidenten Komponenten z_{L,P} auf defekten bzw. außergewöhnlichen Geraden und ihrer Kopplung an K in FP18. Bei Λ waren alle drei Richtungen explizite Markierungen und (EI) lieferte FP3; für die restlichen Vektorreste ist die gleiche Schlussregel nicht vorhanden. Das Ranglemma wird hier nicht als wahr vorausgesetzt. Insbesondere ist die bloße Faktorisierung durch D_ρ(x) keine Herleitung eines gemeinsamen Zielwertes für alle Geraden einer gemischten Relation.

**hergeleitet (Prosa)** — Bilanz: Teilfrage 1 liefert den profilunabhängigen Ausschluss r≥8 bei ρ≤2 und die Unabhängigkeit sämtlicher Λ-Paare. Teilfrage 2 liefert die einheitliche Ersatzform FP10, den Defektfaktor FP13, den Ausnahmefaktor FP14 und die exakten gemischten Relationsgleichungen FP18. Der offene Teil ist nicht die Existenz einer dritten Relation im abstrakten Zahlenraum, sondern ihre Unverträglichkeit mit den konkreten gemeinsamen Blockdaten. Keine Profil-für-Profil-Arbeit, kein Angriff auf das Referenzprofil, kein Angriff auf ρ=3, keine Statusänderung. Die neuen Schlüsse, besonders FP3–FP8 (die beiden Graphen, Skalarität und abhängige Fernvektoren), benötigen unabhängige Gegenlesung; die übernommenen SC/FE-Eingänge wurden nicht erneut aus Brent hergeleitet.
