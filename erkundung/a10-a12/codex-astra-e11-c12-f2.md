Außerhalb der Stufen, ungeprüft, kein Status.

# E₁₁ und C₁₂ über F₂ – Kubiken und die Einschränkung auf Y

**Hergeleitet und nachgerechnet, bedingt auf §1.** Beide Profile bleiben offen. Für E₁₁ erhalte ich nur noch
\[
 (k_H,L,u,d_\Omega,q_\Omega)=(11,21,1,1,1).
\]
Der Annullator braucht vier bis sechs verschiedene linke Faktoren auf **derselben** Fano-Geraden. Für C₁₂ bleiben die Paare (11,20), (11,21), (12,23). Die gemeinsame Schranke und der Ausschluss von (10,18) stehen in §§2–3. Dies sind notwendige Bedingungen. Ich ziehe keinen Schluss auf die drei Gesamtränge.

**Nachgerechnet.** Lesestand [6263d8ffb4c2bcf5cea6588212a556adc147a152](https://github.com/Justus42/matmul-rank-n2m/commit/6263d8ffb4c2bcf5cea6588212a556adc147a152), erster Commit auf der ersten Elternlinie von main mit dem [Auftrag](auftrag-codex-astra-e11-c12-f2.md). Die Kennzeichnung gilt bis zur nächsten Kennzeichnung einschließlich Formeln und Tabellen.

## 1. Übernommene Eingänge, vollständig

**Übernommen.** Aus [Restprofile](../char2-allgemein/chatgpt-restprofile-9-11.md) §0 (1)–(3), §3, [Defektreduktion](../chatgpt-m12-defektreduktion.md) §§2–3 und [Opus](opus-binaerer-schritt-m10-12.md) §1 benutze ich für die beiden vorgegebenen Profile die folgenden Rahmenaussagen. Alle Räume sind über dem bewegten Körper der Charakteristik zwei. Die innere erste Richtung ist generisch, in ursprünglichen Koordinaten projektiv (1,z) mit transzendentem z. Äußere Punkte und Geraden dürfen in der ursprünglichen binären Basis beschriftet werden.

* Links stehen die Spalten a,b mit a₀=1, rechts die Zeilen p,q. J ist der m-dimensionale Spaltenraum der q-Matrix, π bildet q-Spalten auf die entsprechenden p-Spalten ab. Γ ist die Ausgabematrix. Die r=5m−1 Produkte erfüllen Brent. Ω bezeichnet die linken Rang-zwei-Stellen, Y die übrigen, auf Y gilt b=b₀a.
* Mit den ausgewerteten homogenen Formen Pᵢ in a gilt S=JP₁=ker Γ, dim S=2m−1, C=SP₁, dim C=3m+1. H besteht aus den h in J mit P₁h⊆J, dim H=4. Für jedes nichtverschwindende j in J sind die drei aᵢj unabhängig (K35a). Kein nichtverschwindendes h in H erfüllt P₁h⊆H.
* Auf dem Kern T der Summation J³→S mit a ist Θ, die Summation mit b, injektiv. Z=Θ(T) liegt in C auf Ω und schneidet S trivial. Es gilt qΩ=dim((F^Ω+C)/C)≤1 und dim {x∈S:b₀x∈C}=1.

**Übernommen.** Ideen aus [Dot](chatgpt-e11-f2-fano-gram-filtern.md) §§2–3 sind Kubik, Momentmatrix und Farbschnitte. Aus [Gram-2](../char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md) §2 stammt der Paarraum, aus Restprofile §5.2 die Präsentation für das Annullatorverbot. Die benutzten Schlüsse dazu leite ich unten neu ab. Die Tupelfilter, der Kreuzverhältnistest und die früheren Gram-Ausschlüsse sind keine Voraussetzungen. Programmteile sind die HK-Kontrolle aus [A₁₁/A₁₂](codex-astra-a11-a12-f2/test.py) mit [Eingabe](../../verfahren/3x2x5-r25-hk71.json) und die Körper-, Rang- und Flachrechnung aus [Dot](chatgpt-e11-f2-fano-gram-filtern/e11-fano-gram.py).

## 2. Gemeinsames Kubikbudget

**Hergeleitet.** Schreibe U=S∩F^Ω, u=dim U, ρ=dim T=m+1, dΩ=dim(C∩F^Ω)−ρ−u. Wegen S⊕Z⊆C ist dΩ null oder eins. Es gilt
\[
 |Ω|=ρ+u+dΩ+qΩ,\quad \dim C_Y=2m-1-u+1-dΩ.
\]
Brent gibt Fʳ=S⊕Θ(J³), da ΓΘ die 3m Eingabekoordinaten isomorph auf die Ausgabe abbildet. Auf Y folgt F^Y=S_Y+b₀S_Y. Damit hat der Raum der Paare (x,y) in S² mit y_Y=b₀x_Y erste Projektion ℒ der Dimension dΩ+qΩ≤2. Tatsächlich hat der Raum der möglichen x_Y Dimension ℓ₀=2 dim S_Y−|Y|=dΩ+qΩ−u und jeder Lift hat Freiheit U. Insbesondere u≤2 und J→J_Y ist injektiv nach K35a. Bei dΩ=1 ist S_Y=C_Y unter a invariant, zerfällt also nach Punkten (Interpolation). Dasselbe gilt für ℒ_Y.

**Hergeleitet.** Das Kreuzprodukt a× auf H³ hat Kern null, denn ein Kerntripel wäre a h mit P₁h⊆H. Sein Bild liegt in T. Daher haben die zwölf Spalten (a×b)ᵢH Rang zwölf. Nenne ihren Spann Z₄. In binären Außenkoordinaten sei X=A_t(1,z)ᵀ und λ die Normalisierung mit a=X/λ, bis auf gemeinsamen Basiswechsel. Dann ist a×b proportional zur binären Normalen N_t mal λ⁻² mit gemeinsamem Faktor. Aus
\[
 (p'+zq')×(p'+zq')^{[2]}=z(1+z)(p'×q')
\]
für binäre Spalten folgt λ⁻¹Z₄⊆HP₃. Die Kubiken verschwinden auf Y. Dies liefert zwölf zusätzliche Dimensionen **über dem Rang der Einschränkung auf Y**. Ein trivialer Schnitt mit S wird für diese skalierten Spalten nicht unterstellt.

**Hergeleitet.** Setze k=dim HP₁, L=dim HP₂, G=m−k, t=3k−L−12. Der Kern auf (HP₁)³ enthält a×H³ und liegt in T, also 0≤t≤m−11. Die formalen quadratischen Relationen von J sind durch lineare Vielfache von T erzeugt. Denn der Kern der Multiplikation T⊗P₁→J⊗P₂ besteht aus alternierenden Matrizen mit Zeilen in T, also Kreuzproduktmatrizen eines Tripels a h mit h∈H. Sein Rangverlust ist vier. Das Bild hat Dimension 3ρ−4=6m−dim C. Bei Projektion auf ein G-dimensionales Komplement von HP₁ können nur die Vielfachen der übrigen ρ−12−t Relationen beitragen. Somit
\[
 3m+1\ge\dim HP₃+6G-3(m-11-t)
 \ge L-u+12+6G-3(m-11-t).
\]
Hier und bei formalen Produkten sind Pᵢ vor Auswertung die vollen Polynomräume.

**Nachgerechnet.** [Programm](codex-astra-e11-c12-f2/test.py), Funktion budgets, mit den zusätzlichen trivialen Bedingungen L≤2m−1 und Gleichheit bei G=0.

| Profil | k,L | u |
|---|---|---|
| beide | 10,18 | 2 |
| E₁₁ | 11,21 | 0,1,2 |
| C₁₂ | 11,20 | 1,2 |
| C₁₂ | 11,21 oder 12,23 | 0,1,2 |

## 3. Warum k=10 entfällt

**Hergeleitet.** Hier herrscht durchgehend Gleichheit, also U⊆HP₂, dim HP₃=28 und dim(HP₂)_Y=dim(HP₃)_Y=16. Für jeden der sieben binären Punkte P sei D_P⊆F⁴ der Spann der dortigen Auswertungszeilen einer H-Basis. Kubiken trennen die sieben Punkte linear (die sieben nichtleeren quadratfreien Monome lassen sich auf Grad drei bringen und bilden die invertierbare Teilmengenmatrix). Die Quadriken haben als einzige Zeilenrelation die Summe aller sieben Zeilen, wie an den drei Einheitsvektoren und ihren drei Paarsummen sichtbar. Nach Rücknahme der Skalierungen folgt
\[
 \sum\dim D_P=16,\qquad \bigcap D_P=0.
\]
Seien R₁,R₂ die zwei unabhängigen linearen H-Relationen, aufgefasst als Abbildungen von Außenvektoren in den vierdimensionalen Koeffizientenraum. Jede nichttriviale Kombination hat Rang mindestens zwei nach K35a. D_P annihiliert beide Werte bei P. Die Summe der lokalen Rangverluste gegenüber Rang zwei ist also mindestens zwei.

**Hergeleitet.** Zwei unabhängige Kombinationen mit binärem Nullpunkt lassen sich wählen. Sonst gäbe es höchstens einen Verlust von eins, denn eine Kombination hat höchstens einen projektiven Nullpunkt. Nimm sie als neue R₁,R₂. Ihre Bildebenen müssen zusammen alle vier Dimensionen spannen, falls die D_P die vollen lokalen Annullatoren sind. Um dies auch ohne diese Zusatzannahme zu sehen, sei b die Summe der Rangverluste. Dann fehlen b−2 Dimensionen in den D_P gegenüber diesen Annullatoren. Tatsächlich ist b≤2. Bei b>2 gibt es nichttriviale Paare von quadratischen Polynomen Q₁,Q₂ mit Q₁(P)R₁(P)+Q₂(P)R₂(P)=0 an allen sieben Punkten. Man wählt dazu in den lokalen Kernen Werte mit beiden Summen null. Das sind nur zwei Bedingungen. Die kubische Spalte Q₁R₁+Q₂R₂ ist formal nicht null, da zwei unabhängige primitive lineare Spalten auch rational unabhängig sind (Nenner kürzen, gemeinsamer Faktor wäre Rang eins). Sie läge im Spann der drei Fano-Kubiken je Koordinate, denn diese sind unabhängig und der skalare Kern hat Dimension 10−7=3. Das widerspricht der Injektivität auf diesen zwölf Kubiken aus §2. Somit b=2, alle lokalen Annullatoren sind voll ausgeschöpft und die Bildebenen direkt.

**Hergeleitet und nachgerechnet.** Für ein Tripel j∈(HP₁)³ mit (a×j)_Y=0 folgt jetzt a×j=0. Schreibe j als lineare Matrix in a auf den vier H-Koordinaten. Teste jede der beiden getrennten Ebenen einzeln. Nach binärem Außenwechsel und Basiswahl ist ihre Relation (X₀,X₁). Die 18 Koeffizienten der Matrix auf dieser Ebene erfüllen Rang 13 an den Paaren (P,h) mit (P₀,P₁)·h=0, getestet durch alle P annullierenden Formen. Der Fünferkern besteht schon aus P mal einer festen Form in h und den drei beliebigen Vielfachen der Relation. Diese fünf sind formal unabhängig und ergeben an allen Stellen parallele Werte. Der binäre Test gilt über F durch Skalarerweiterung.

**Hergeleitet.** Für h∈H setze p(h)=(π(aᵢh))ᵢ. Die beiden Fehlertripel
\[
 u(h)=a×p(h)+(a×b)h,\qquad w(h)=b×p(h)
\]
liegen komponentenweise in S nach Brent (gemischte Summe und zweite Nebendiagonale) und bilden Paare wie in §2. Weil ℓ₀=0, liegen beide in U³. Für u(h) gilt a·u(h)=0. Jede solche Syzygie in S³ ist a×j für j∈J³. Der Bildrang ist 3m−4 (Kern aH), gleich 3 dim S−dim C. Liegt a×j in (HP₂)³, so gehört j schon zu (HP₁)³. Sonst hätten die drei Kreuzproduktzeilen modulo HP₁ mindestens zwei unabhängige formale Projektionen (mit einer Komplementkoordinate kontrahieren). Durch Abziehen von Darstellungen in HP₂ werden diese zu Relationen in T, dort gibt es höchstens eine unabhängige Projektion. Damit verschwindet u(h) nach dem vorigen Absatz. Aus a·w(h)=b·u(h) folgt ebenso w(h)=0.

**Hergeleitet.** Auf Ω folgt p(h)=b h, da die Differenz parallel zu a und zu b ist. Für jede lineare Relation a·j=0 mit j∈H³ ergibt Anwendung von π damit b·j=0 auf Ω, auf Y gilt dies ohnehin. Die Injektivität von Θ auf T verbietet die Relation. Das schließt k=10 aus.

## 4. E₁₁ mit k=11 und u=2

**Hergeleitet.** Nun ist J=HP₁ mit einer einzigen linearen Relation R. Die formalen Kerne in Grad zwei und drei auf H sind genau die linearen und quadratischen Vielfachen von R, durch Dimensionsvergleich (24−21=3 und 40−34=6). Insbesondere wird kein Nichtnullvektor in S durch eine nichttriviale Linearform D(a) annulliert. Aus DQ=BR für die quadratische Darstellung Q folgt modulo D zunächst D|B, da R Rang mindestens zwei hat, dann Q∈(R). Dies rechnet Restprofile (25) im benötigten Fall nach.

**Hergeleitet.** Bei u=2 sind die Räume der rechten Y-Zeilen je Punkt nach Skalierung über F₂ definiert und unabhängig vom bewegten Parameter. Hier ist die Begründung wichtig. Die drei Koeffizienten von
\[
 (sa+tb)⊗(sq+tp)
\]
haben Spalten in S nach Brent. Damit sind die beiden weiteren Zeilenwerte feste lineare Bilder des ersten Werts in den **Umgebungsraum**. Auf Y zerlege den Spann V_Y der ersten Werte nach den drei Gruppen mit gleicher linker binärer Kernrichtung. Ihre Teilräume Wᵢ haben Dimensionssumme 2 dim V_Y, denn die Paare (a⊗q,b₀a⊗q) sind unabhängig nach §2 und ℓ₀=0. Die drei Auswertungen an den ursprünglichen binären Argumenten bestimmen den Pfad und annullieren jeweils Wᵢ. Der Dreifachschnitt ist null, die drei paarweisen Schnitte sind direkt in Summe und haben zusammen mindestens 2Σ dim Wᵢ−3 dim V_Y=dim V_Y Dimensionen. Auf jedem Schnitt ist nur eine Auswertung möglich und durch Interpolation ein festes Nichtnullvielfaches der Identität. Somit ist V_Y der Spann sämtlicher Y-Auswertungen. Dieselbe Aussage gilt punktweise, weil die ersten Werte nach Punkten direkt sind (dΩ=1) und die Paarbasis daher auch punktweise vollständig ist. Der Rückzug auf die binären Argumente benutzt für den inneren Wechsel B die Identität B J₂ Bᵀ=det(B)J₂ mit der Vertauschungsmatrix J₂. In ursprünglichen Außen- und rechten Koordinaten bleiben nur Zeilenskalare. Das ergibt die behaupteten festen rechten Räume W_P an P.

**Hergeleitet.** Schreibe W für den m-dimensionalen Raum der rechten Zeilen. Die W_P spannen W wegen J∩F^Ω=0. Betrachte den festen Raum D von Abbildungen W→F³, die W_P nach FP schicken. Er enthält die vier Abbildungen zu h∈H mit Koordinaten aᵢh∈J (über J mit linearen Formen auf W identifiziert). Er ist größer als vierdimensional. Sonst wäre jedes a×j mit j∈J³ und Träger in Ω null. Das Argument mit u(h),w(h) am Ende von §3 ergäbe wieder einen Widerspruch.

**Hergeleitet.** Tatsächlich ist dim D=5. Ein Tripel j in D außerhalb H liefert a×j mit Komponenten in U. Diese spannen U, denn bei Rang eins würde a·(a×j)=0 dem Annullatorverbot widersprechen. Die eine konstante Relation zwischen den drei Komponenten sei d·(a×j)=0. Hier bedeutet konstant stellenunabhängig. Nur endlich viele projektive d sind möglich. Dazu wähle Außenkoordinaten mit d als erstem Basisvektor, schreibe die beiden anderen Koordinatenformen als X,Y. Dann gilt Xj₂+Yj₁=0. Das Tripel (0,j₂,j₁) liegt in T=a×H³ (in dual angepassten Koordinaten). In seiner Kreuzproduktdarstellung verschwindet die erste Komponente. Falls R(d)≠0, gibt es keine lineare H-Relation nur mit X,Y, also j₁=Xh, j₂=Yh für ein h∈H. Damit ist j=a h+d f für f∈J. Auf Y kann f nur am Punkt d tragen. Also ist d ein binärer Punkt oder R(d)=0, denn J→J_Y ist injektiv. Da R Rang mindestens zwei hat, ist die Liste endlich.

**Hergeleitet.** Bei zwei unabhängigen Klassen in D/H müssten wegen des unendlichen Körpers alle ihre Kombinationen dieselbe Richtung d haben (endliche Vereinigung linearer Unterräume). Die zwei verbleibenden Komponenten jedes Kreuzprodukts sind Basen von U mit derselben linearen Syzygie Xv₁+Yv₂=0. Auf dem Träger von U außerhalb d ist daher das Verhältnis fest vorgegeben. Dort treten mindestens drei verschiedene Verhältnisse auf, falls der Träger nicht auf zwei Geraden durch d liegt. Auch im letzteren Fall ist Vorsicht nötig. Bei genau zwei Verhältnissen könnte eine Kombination der beiden Basisvektoren auf einer Geraden und zusätzlich d tragen, was das Annullatorverbot ausschließt. Bei nur einem gilt dasselbe. Ein Basiswechsel mit mindestens drei Eigenrichtungen ist skalar. Also gibt es nur eine Klasse bis auf Skalierung.

**Hergeleitet.** Es gibt eine nichtverschwindende feste symmetrische Matrix M von linearen Formen auf W mit Spalten in D. Die drei antisymmetrischen Differenzen eines Tripels in D geben auf Y ein Tripel senkrecht zu a. Der Raum solcher Tripel in J_Y³ hat Dimension 33−19=14, die Quelle Dimension 15. Die Bedingungen sind in ursprünglichen Koordinaten konstant. Auf W_P ist M ein Vielfaches von PPᵀ.

**Hergeleitet.** Hat die Abbildung x↦Mx Rang zwei, trifft ihr Bild H nichttrivial. Alle ihre Werte sind auf Y auf einer Geraden getragen (senkrecht zum Kern). Für das entsprechende h≠0 in H verschwindet dann ein lineares Vielfaches in J auf Y, unmöglich. Bei Rang eins gibt es ein nichtverschwindendes j∈J, das auf Y nur an einem Punkt trägt, denn die nichtverschwindenden P liegen im eindimensionalen Bild der ausgewerteten Matrizen. Dies ist der verbleibende Sonderfall.

**Hergeleitet.** Bei Rang drei hat die Urbildmenge von H Dimension mindestens zwei. Für unabhängige x,y darin gibt Symmetrie (x·a)h_y=(y·a)h_x. Also hat R Rang zwei und sein Nullpunkt d ist der gemeinsame Nullpunkt von x,y. Die Urbildmenge ist genau zweidimensional wegen Eindeutigkeit von R. Ist d binär, sind x,y fest wählbar. Auf einer Ω-Stelle mit Rohgerade nicht durch d ist M am ursprünglichen rechten Pfadwert eine Matrix linear in (s,t). Auf dem Zweiraum d⊥ hat sie die Form c A(s,t) (A(s,t)|_{d⊥})ᵀ, da die beiden Spalten parallel zu A(s,t) sind und die Matrix symmetrisch ist (A(s,t) bezeichnet hier den linken Wert, die Einschränkung dessen Paarungen). Die beiden eingeschränkten Koordinaten sind unabhängig. Die drei quadratischen Produkte haben keinen gemeinsamen Teiler, also muss der rationale homogene Faktor c vom Grad −1 null sein. Damit trägt h_x auf Ω nur auf Geraden durch d, im Widerspruch zur Unabhängigkeit der zwölf Normalenspalten.

**Hergeleitet.** Bleibt ein nichtbinärer Nullpunkt d. Mit R=(X,Y,0,0) in passender H-Basis haben die D_P höchstens Dimension drei. Ihre Summe der Dimensionen ist 19 und ihr Schnitt null, weil S=HP₂, C=HP₃ und S_Y=C_Y. Die zwei fehlenden Dimensionen gegenüber 21 müssen schon auf der gemeinsamen freien Ebene der letzten zwei Koordinaten wirksam sein. Genauer, die Abbildung dieser Ebene in die direkte Summe der sieben lokalen Quotienten der vollen Annullatoren nach D_P ist injektiv, also bijektiv. Wähle eine Basis der Ebene, deren jeder Vektor an mindestens sechs Punkten in D_P liegt. Für jedes Element von D ist die Wirkung auf diesen freien Koordinaten skalar je Koordinate, da eine lineare Abbildung mit sechs festen Fano-Punkten skalar ist (Rangtest in budgets). Nach Abziehen von H bleibt eine Matrix L(a) auf den ersten beiden Koordinaten. Die Projektion von D_P auf diese ist überall voll im lokalen Kern. Somit verschwindet
\[
 a×L(a)(Y(a),X(a))^T
\]
an allen sieben Punkten. In binären Koordinaten ist dies B(a×a^[2]) für eine konstante Matrix B. Die Identität aᵀB(a×a^[2])=0 zwingt B skalar (Koeffizienten von Xᵢ³Xⱼ und Xᵢ²XⱼXₖ in den drei binären Variablen). Bei d ist das linke Kreuzprodukt null und d×d^[2]≠0. Also ist die kubische Spalte identisch null. Der quadratische Vektor im Kreuzprodukt ist folglich a mal einer Linearform, die bei d verschwindet, also einer Kombination von X,Y. Nach Abziehen der entsprechenden H-Anteile bleiben nur Zeilen proportional zu R. Dies widerspricht dim D=5.

## 5. Der Sonderfall bei u=2

**Hergeleitet.** Sei j wie oben auf Y nur bei P getragen und A seine lineare Darstellung auf H. Dann gilt an den sechs übrigen Punkten Q die zusätzliche Bedingung A(Q)·D_Q=0. Setze r=Rang R, b=Dimension des gemeinsamen Bildspanns von A,R. Gegenüber den lokalen Annullatoren von R und (außer bei P) A müssen mindestens 4−b Dimensionen fehlen, weil der Schnitt null ist. Bezeichne mit l die Summe der lokalen Ränge der vorgeschriebenen Spalten. Also l≤5+b wegen 19≤28−l−(4−b).

**Hergeleitet.** Bei r=3 ist l mindestens sieben. Liegt A außerhalb des Bildraums von R, steigt l an mindestens drei weiteren Punkten (eine nichtverschwindende Linearform trifft vier, P ausgenommen). Das übersteigt neun. Sonst ist b=3 und A entspricht einem nichtskalaren Endomorphismus auf dem dreidimensionalen Bild. Seine Eigenpunkte unter den sieben sind höchstens vier (eine Ebene und eine Gerade oder drei eindimensionale Räume). Also l≥9>8.

**Hergeleitet.** Bei r=2 und A mit Projektion von Rang eins oder zwei modulo Bild R ist l mindestens 6+3 bzw. 6+5. Hier addiert man die Projektionsränge punktweise auch am eventuellen Nullpunkt von R. Das übersteigt 5+b. Also b=2 und l≤7. Ohne binären Nullpunkt von R müsste die Determinante von R,A an sechs Punkten verschwinden, damit identisch (Quadrikauswertung in §3). Das wäre Proportionalität. Mit binärem Nullpunkt C muss A(C)=0 gelten. Sonst erzwingen die sechs übrigen Punkte bei C≠P mindestens fünf Determinantennullen außerhalb C, zusätzlich C selbst. Bei C=P gilt dasselbe. Auf dem Quotienten nach C wirken jetzt R und A als Isomorphismus bzw. Endomorphismus nach Identifikation durch R. Mindestens eine der drei binären Richtungen ist keine Eigenrichtung. Jede hat zwei Urbilder. Also muss genau eine fehlen, mit P unter ihren Urbildern, und l=7.

**Hergeleitet.** Damit hat der Sonderfall bis auf Koordinatenwechsel R=(X,Y,0,0), j=Xh₁=Yh₂ mit X,Y binären Formen durch C und X(P)=Y(P)=1 (Eigenwerte abziehen und skalieren). Am zweiten Punkt mit X=Y=1 fehlen beide ersten Koordinaten. Die zwei weiteren Dimensionsverluste betreffen die freie Ebene wie in §4. Diesen Fall teste ich im Folgenden.

### 5.1 Projektion auf fünf rechte Koordinaten

**Hergeleitet.** Wähle binäre Koordinaten mit C=(0,0,1), P=(1,1,0). Der Raum der Formen j auf W mit Y-Träger nur P ist eindimensional. Für jedes solche j spannen die beiden Multiplikate mit P annullierenden Formen ganz U nach K35a. Bei zwei solchen j wirkt der Übergang auf U an jeder Ω-Zeile durch einen Skalar, und wie in §4 gibt es mindestens drei verschiedene Richtungen der Zeilen (sonst hätte U einen auf einer Geraden getragenen Vektor). Der Übergang ist also skalar und K35a gibt Proportionalität. Da die W_P fest und binär sind, wähle j binär und skaliere h₁,h₂ gemeinsam nach.

**Hergeleitet.** Bezeichne die H-Abbildungen zu h₁,h₂ mit T₁,T₂. Dann ist T₁+Pj auf Y nur auf X=0 getragen. Der Teilraum solcher Abbildungen in D ist höchstens eindimensional, denn er schneidet H trivial nach K35a und Injektivität auf Y. Er ist konstant und die genannte Abbildung ist nicht null. Ebenso für Y=0 (hier bezeichnet Y in den Formeln die zweite Außenkoordinate). Daher
\[
 T₁=Pj+f B₁,\qquad T₂=Pj+g B₂
\]
mit festen binären Abbildungen B₁,B₂ und nichtverschwindenden Skalaren f,g. B₁ hat erste, B₂ zweite Koordinate null. Die fünf Formen j, die letzten zwei Einträge von B₁ und der erste und letzte von B₂ sind unabhängig. Auf P prüft man j, auf X=0 außerhalb C die zwei verbleibenden Koordinaten von B₁, entsprechend auf Y=0 die von B₂. Dort sind die betreffenden H-Werte tatsächlich verfügbar, da die beiden freien Verluste schon auf der freien Ebene ausgeschöpft sind.

**Hergeleitet.** An Ω sei (x,y,z') der binäre linke Pfadwert in homogenen inneren Variablen und J' der rechte lineare Wert von j. Die beiden T-Werte sind parallel zum linken Wert. Für xy≠0 sind daher die fünf rechten Pfadkoordinaten
\[
 (J', (x+y)J'/(xf), z'J'/(xf), (x+y)J'/(yg), z'J'/(yg)).
\]
Alle müssen binäre lineare Formen sein. Ist x=0, so ist J'=0, B₂ verschwindet und B₁ hat als mögliche Werte null oder (0,y,z'), da die beiden linearen Formen unabhängig sind. Analog für y=0. Die Normalenspalten zu h₁,h₂ verlangen Rang sechs der Zeilen N⊗(J'/x,J'/y), wobei bei x=0 die Richtung N⊗(1,0) zugelassen wird, analog bei y=0. Der Übergang auf rohe Werte ändert beide Komponenten um denselben Stellenfaktor. Die drei Typen x=0, y=0, x=y liefern zusammen höchstens drei Dimensionen. Also kommt ein Typ mit x,y verschieden und nicht null und J'≠0 vor. Er bestimmt f und g bis auf je drei Möglichkeiten durch Division eines nichtverschwindenden Zählereintrags nach Kürzung durch x bzw. y durch eine der drei binären Formen.

**Hergeleitet.** Projiziere zusätzlich außen modulo P und rechts auf j. Alle Y-Produkte verschwinden. Die verketteten Pfade ((x+y)J',z'J') haben Rang höchstens zwei, denn die ursprünglichen Pfadzeilen haben Rang dim S und die Y-Zeilen schon dim S−2. Sie haben Rang mindestens zwei durch Auswertung am generischen Argument und K35a für j. Die Produkte in dieser Projektion brauchen somit Rang vier (zwei Ausgaben im Kern des Pfades). Für jede mögliche Pfadebene lassen wir sämtliche passenden Ω-Produkte gleichzeitig zu. Auf Y lassen wir für jede der sieben lokalen Richtungen der fünf Koordinaten alle vier inneren Basisprodukte zu, also an P die j-Richtung, auf jeder der beiden Geraden die drei jeweiligen B-Richtungen, beide am Schnitt. Jeder wirkliche Algorithmus müsste im resultierenden Produktraum die 15 Ausgaben enthalten, da die fünf Formen unabhängig sind.

**Nachgerechnet.** exceptional und project liefern 117 Paare, 33 nach dem ersten Normalentest und 48 Pfadebenen über diese Paare nach Produkt- und erneutem Normalentest. Bei 6, 12, 30 Ebenen fehlen jeweils 2, 3, 4 Ausgabedimensionen. Direktes Reduzieren der Zielvektoren ergibt ebenfalls jedes Mal einen Fehlschlag. Damit fällt der Sonderfall und insgesamt u=2 bei E₁₁.

## 6. E₁₁ mit u≤1

**Hergeleitet.** Mindestens ein erstes Fehlertripel aus §3 ist nicht null. Sonst liegen alle zweiten in U³ und sind senkrecht zu a, also null nach dem Annullatorverbot, wieder im Widerspruch zu R. Ein nichtverschwindendes erstes Tripel hat Komponentenrang mindestens zwei nach demselben Verbot. Somit dim ℒ=2, dΩ=qΩ=1. Auf Y spannen die Komponenten ℒ_Y, das wegen Punktinvarianz auf höchstens 2−u Punkten sitzt.

**Hergeleitet.** Sogar der Raum der ersten Fehlertripel hat Dimension eins. Die Argumentation mit d in §4 gilt für ℒ statt U. Bei R(d)≠0 wäre das Tripel a×d f mit f∈J. Außer am Punkt d trägt f auf Y nur an den höchstens 2−u Punkten. Ist d kein Y-Punkt, annullieren daher mindestens 1+u unabhängige Linearformen den Y-Teil und liefern nach K35a zu viele Vektoren in U. Damit bleibt wieder nur eine endliche Liste von d, und derselbe Basiswechselbeweis greift. Erste Nullfehler erzwingen zweite Nullfehler wie oben. Für h im gemeinsamen dreidimensionalen Kern gilt also p(h)=b h auf Ω. Im Sprachgebrauch von Restprofile ist B=1, denn bei B=0 wäre w(h)=b₀u(h) für alle h (auf Ω direkt aus π(h)=b₀h und a₀=1, auf Y ohnehin), also ℒ im eindimensionalen Kern von x↦b₀x mod C. Damit ist der erste Fehler auf E=ker ψ null.

**Hergeleitet.** Sei F≠0 ein Annullator von C∩F^Ω innerhalb der Ω-Koordinaten. Wie bei Dot liegen F/λ und die drei aᵢF in K=Z^⊥ auf Ω, dim K=u+2. Für aᵢZ⊆C genügt folgende direkte Rechnung. Bei j∈T liegt Θ(j)+Σ aᵢπ(jᵢ) in S durch Brent. Multiplikation mit aₖ führt nach C, denn π(jᵢ) muss dabei nicht in J liegen, aber aₖπ(jᵢ)+bₖjᵢ liegt in S durch Brent und Σ aᵢjᵢ=0. Für F/λ gilt §2.

**Hergeleitet.** Auf den verschiedenen Faktoren im Träger haben also die Spalten (1,X) Rang höchstens u+2. Die Spalten N⊗(1,X) müssen abhängig sein. Andernfalls folgt durch Paarung mit Z für jede Faktorgruppe einzeln Σ F_t h_t/λ_t³=0 für alle h∈H. Da J=HP₁ und a auf der Gruppe fest ist, gilt dies für J. Eine Abhängigkeit der q-Zeilen bei festem linken Faktor ist unmöglich. Sie wäre auch eine Abhängigkeit der ersten Pfadwerte, daher der übrigen Koeffizienten und damit der p-Zeilen. Die Produkte sind unabhängig, weil ihr Pfadrang dim S ist und sie zusätzlich alle 3m Zielvektoren enthalten. Gemeinsame Normierungsfaktoren einer Gruppe kann man hier zurücknehmen.

**Nachgerechnet und hergeleitet.** geometry findet unter den 651 von zwei Spalten erzeugten Flachs keinen mit abhängigen Momentspalten. Dies schließt u=0 aus. Bei u=1 hat (1,X) also Rang drei. Die X allein haben höchstens Rang zwei. Sonst spannen aᵢF schon K, aber alle drei annullieren U wegen P₁U⊆C∩F^Ω. Das gäbe U⊆Z. Unter 1834 von drei Spalten erzeugten Flachs haben nur sieben Sechsergruppen und 21 Zwölfergruppen abhängige Momentspalten. Die Zwölfergruppen haben X-Rang drei, der bei einer erzeugenden Teilmenge gleich bleibt. Die Sechsergruppen sind jeweils die sechs Rahmen einer einzigen Geraden. Jede Dreiermenge darauf hat unabhängige (1,X). Also bleiben vier bis sechs Faktoren. Da K ganz auf diesem Träger sitzt, sind die übrigen Ω-Zeilen der zwölf Normalenspalten unabhängig auch modulo die Trägerzeilen. Auf der Geraden ist der Zeilenrang höchstens vier. Somit umfasst die ganze Gerade höchstens sieben Ω-Stellen (Nullität drei).

## 7. Restdaten und fehlender Test

**Hergeleitet.** Für E₁₁ bleiben 15 Ω- und 39 Y-Stellen, ℓ₀=1, dim S_Y=20. Der erste Fehler sitzt auf Y an genau einem Punkt. Die sieben D_P aus §3 haben Dimensionssumme 20 und trivialen Schnitt. Eine lineare Relation R vom Rang zwei oder drei bestimmt die formalen Kerne bis Grad drei. Hinzu kommen der gemeinsame Fehlerkern und der Geradentest aus §6. Offen ist die gleichzeitige Realisierung der Zeilen auf dieser Geraden mit den übrigen Normalenzeilen und den farbigen Y-Pfaden. Insbesondere beweist die Momentabhängigkeit keine Ergänzbarkeit.

**Hergeleitet.** Für C₁₂ gilt die Tabelle aus §2 ohne k=10. Zu jedem u wähle dΩ,qΩ∈{0,1} mit Summe mindestens u, |Ω|=13+u+dΩ+qΩ, |Y|=59−|Ω|. Bei (11,20) liegt die dreizehnte Syzygie bereits auf HP₁, bei (11,21) hat sie eine Komplementkomponente, bei (12,23) gilt J=HP₁ mit einer quadratischen H-Relation. Für die H-Zeilen gilt in allen Fällen
\[
 L-u\le\sum_P\dim D_P-\dim\bigcap_P D_P\le L,\qquad
 \sum_P\dim D_P\le 37-6G+3(1-t)-12.
\]
Dies folgt aus der Quadrik- und Kubikauswertung in §§2–3. Hier fehlt insbesondere die Kopplung der dreizehnten Syzygie mit den zwölf Normalenspalten. Der Schluss über die Faktorgruppen aus §6 benötigt J=HP₁ und die dortige kleine Kodimension.

**Hergeleitet.** Ein exakter gemeinsamer Resttest lässt sich ohne Ausgabevariablen formulieren. Wähle je Stelle eine binäre 3-mal-2-Matrix (auf Y einer der 21 Rang-eins-Typen, auf Ω einer der 42 Rahmen) und zwei binäre rechte Zeilen der Länge m. Verlange die genannten Ränge und Bedingungen im bewegten Rahmen. Bilde binär die Produktzeilen vec(α)⊗vec(β) und daneben die drei verketteten Pfadauswertungen wie in §4. Erforderlich und für die Ausgabeergänzung hinreichend sind gleichzeitig Produktrang 5m−1 und Pfadrang 2m−1. Denn der lineare Übergang zum Pfad hat als gesamten Kern die 3m Zielrichtungen (Nebendiagonalen null und gleiche Diagonalen). Die fehlende Rechnung ist die Existenz solcher **gemeinsamen** binären Eingabezeilen für die genannten Reste. Der Test in §5.1 entscheidet nur eine Projektion für den dortigen Sonderfall.

## 8. Lauf und Positivkontrolle

**Nachgerechnet.** [run.sh](codex-astra-e11-c12-f2/run.sh) mit Python 3.10+ und Standardbibliothek, Abbruch nach 1700 Sekunden, [run.log](codex-astra-e11-c12-f2/run.log). Zuerst ergibt die Kontrolle aus den HK-Eingaben bei 7776 Neubelegungen der fünf Rahmen genau eine mit Pfadrang höchstens zehn und vollständiger Ausgabeergänzung. Zwei Kopien haben Produktrang 50 und Pfadrang 20. Alle 3600 Ausgabegleichungen stimmen. Dies kontrolliert die lineare Ergänzung. Der HK-Fall erfüllt die speziellen Profilannahmen nicht.

**Hergeleitet.** Bits kodieren binäre Vektoren ab dem niederwertigsten Bit. In project stehen die rechten Pfadkoeffizienten in der Reihenfolge q,p, daher prüft der Code die beiden gekreuzten Einträge pro Ziel. Der Vergleich mit dem Rangverlust erfolgt unabhängig durch Abbildung aller zugelassenen Produkte auf die drei Polynomkoeffizienten. Für die generischen Rechnungen genügt ein Element vom Grad zehn. Die Potenztabelle zu T¹⁰+T³+1 durchläuft alle 1023 Nichtnullwerte. Die Momentminoren haben Grad höchstens neun (drei konstante und neun lineare Zeilen). In §5.1 haben die Normalenminoren nach Zeilenmultiplikation mit xy Grad höchstens sechs, die Vergleiche der Quotienten nach Kreuzmultiplikation höchstens vier. Binäre lineare Formen sind 0,1,T,1+T. Die eigentlichen Pfad- und Produkttests rechnen über F₂. Kein Lean-Lauf.

**Hergeleitet.** Zum verworfenen Ansatz siehe [Versuchsnotiz](../../versuche/V-E11-C12-pfadraeume.md).
