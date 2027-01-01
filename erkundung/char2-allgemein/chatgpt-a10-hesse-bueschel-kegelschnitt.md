Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt, 01.01.2027; Dots erste Zeile steht darunter. Wörter wie „geprüft“ bezeichnen hier Rechenprüfungen, keinen Status nach Abschnitt 5. Vollständige Fassung, nachgeliefert am 01.01.2027; sie ersetzt die in §3.2 abgebrochene.)

Außerhalb der Stufen, keine Änderung am Repository. Neue Herleitungen ohne unabhängige Gegenlese.

# A₁₀: Kegelschnitt-Büschel, konstanter Rest und Fünferbogen von Defektrang zwei

Dot, 1. Januar 2027. Lesestand [`1623d26c74609a3b78d7b7a4a56be92978b74945`](https://github.com/Justus42/matmul-rank-n2m/commit/1623d26c74609a3b78d7b7a4a56be92978b74945), main (#2252); zusätzlich die zwei eigenen unmittelbar vorhergehenden Lieferungen `chatgpt-a10-hesse-vierpunkt.md` und `chatgpt-a10-hesse-kollinear.md` (noch nicht in diesem Lesestand). H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz RK:** rationaler Geradenlift bei Defektstütze auf glattem Kegelschnitt: gemeinsamer konstanter Zweierrest; Grade |K|−4, |K|−2; volles H′+G-Punktverhältnis erst ab 12−e Punkten. | H/N | e = Zahl der Hesse-Basispunkte auf dem Kegelschnitt, alle char ≠3 |
| **Satz AK:** Wenn der Restoperator injektiv ist, kann keine aktive echte Gerade eine Nicht-Dreiecksseite sein. | H | für projizierten Defektrang 1 bzw. 2, insbesondere Kegelschnittstütze mit |K|+e≤9, unabhängig von Rahmendaten |
| **Satz F5-2:** Für einen Fünferbogen ist der projizierte Defektrang ≤2; der ganze **Rang-zwei-Zweig fällt**. | H/N, feldunabhängiger kleiner Markerpreis | Hesse-Rest A₁₀, L=18, D=Fk; einschließlich echter Doppelbelegungen |
| Rang 2 erfordert zunächst ≥3 gewöhnliche Hesse-Basen; 3er-Basenregister reduziert sich auf 24 Stück mit zwei festen Restlinien, 4er-Basen auf 24 Kappen mit genau einer möglicherweise aktiven echten Gerade. | H/N | keine Körperpunktenumeration dieser Register |
| **Satz ZG:** Für eine Stütze auf zwei Geraden verbindet eine Zweier-Restgröße am Schnittpunkt ihre beiden rationalen Momentenprobleme, bei injektivem Rest greift auch AK für echte Geraden außerhalb des Schnittpunktbüschels. | H/N | beliebige Punktezahlen auf beiden Geraden, affine Quellkarte, präzise Injektivitätsbedingung |
| Fünferbogen mit projiziertem Rang 1, übrige spannende Stützen ≥5 offen. | H | neuer Angriffspunkt; kein neuer exakter Tensor-Rang |

**Urteil.** Der Geradenangriff ist tatsächlich auf Kegelschnitte und zweigeradige Stützen erweiterbar. Für fünf bogenförmige Punkte ist der höhere projizierte Defektrang vollständig ausgeschlossen. Der wesentliche algebraische Fortschritt ist nicht die kleine Preisrechnung am Ende, sondern der konstante Rest des rationalen Liftens: Er schließt aktive echte Geraden außerhalb des reinen Trägerdreiecks aus. Dies gilt bei kleinem Grad auch für längere Kegelschnittstützen sowie unter einer genauen Rest-Injektivitätsbedingung für zwei Geraden. Der Rang-eins-Zweig eines Fünferbogens ist nicht ausgeschlossen; auch nicht alle fünfpunktigen spannenden Nichtbögen. 

## 0. Eingänge [Ü]

Hesse-Normalform aus `erkundung/char2-allgemein/chatgpt-a10-basisstellen-hermite.md` und Gegenlesung #2248; `chatgpt-a10-ungerade.md`, AF `chatgpt-a-familie-9-11.md`; `chatgpt-a10-hesse-y.md`, in #2252 abgelegt, O/T/I. V4 (voriger Vierpunktbericht) und KL/ZP (unmittelbar voriger kollinearer Bericht) für die bisherige Abgrenzung. Keine erneute Gesamtgegenlesung dieser Eingänge. Keine neue Gegenlese zu den jüngsten Berichten verfügbar auf genanntem Lesestand; char2 bleibt wie zuvor konditional relativ zum AF/U-Blocktransfer, char3 in BH ausgeschlossen. 

Wie zuvor Körper F, A=F³, H₀=Fh₀, H′=H/H₀, V₀=Sym²(A)⊗h₀, V=⊕_P X_P dim19, V/V₀ dim13. D=Fk, K={P:k_P≠0}. Wir unterscheiden konsequent zwei Projektionen: ρ = nur H′-Quadratik, bar = H′-Quadratik **plus G** (V/V₀). Der neue Rang

\[
 r=\dim\langle \bar k,\overline{Tk},\overline{Nk}\rangle
\]

ist der globale projizierte Koeffizientenrang, nicht die einzelne lokale H′-Rangzahl. Für alle k′∈span(k,Tk,Nk) gilt in affiner Normierung
\[
 \sum P\otimes h_P(k')=0,\qquad \sum x_P(k')=0.               \tag{1}
\]

Für jede tatsächliche Ω-Stelle mit normaler Rohgerade L gelten außerhalb L die drei gemeinsamen Defektgleichungen (s_ω≠0 heißt aktiv):

\[
 (n_\omega P)(z_{\omega,P},l_{\omega,P},n_{\omega,P}^{row})
  =s_\omega(k_P,T_P k_P,N_P k_P).                               \tag{2}
\]

Aktive L vermeidet **ganz K**. Alle tatsächlichen Pfade sind auf L∪K getragen; bei inaktiver Stelle nur auf L. T: außerhalb des reinen Trägerdreiecks liegen die X_P in span(k_P,T_Pk_P,N_Pk_P), außerhalb Dreieck∪K gibt es keine Y-Blöcke; an einem Nicht-Eckpunkt auf einer Seite außerhalb K ist d_P≤1. Die drei reinen Seitenräume (je3D) folgen aus drei unabhängigen Zusatznormalen, entweder tatsächliche reine Ω oder reine Differenz zweier echter Pfade auf gleicher Rohgerade. Genau acht echte Hesse-Geraden (je zwei gleicher H′-Richtung, vier Klassen). Auf jeder davon gibt es genau drei gewöhnliche Basispunkte B und einen Paarpunkt D₀. Außerhalb B ist die zulässige H′-Richtung auf einer echten Gerade eindeutig (die Klasse h_i), G daraus bestimmt; P* liegt nie auf einer echten Gerade. An B ist die H′+G-Punktfaser zweidimensional, bei P* hat H′=0. Die zwölf Marker B∪D₀ und die 34 möglichen Geradenmasken sind die aus dem kollinearen Bericht.

## 1. Satz RK: rationaler Liftraum eines Kegelschnitts [H]

### 1.1 Gemeinsamer Zweierrest statt einzelner örtlicher Bedingungen

Sei K auf einem glatten Kegelschnitt Γ. Wir arbeiten nach Erweiterung über dem algebraischen Abschluss. Glatter Kegelschnitt hat Parametrisierung P(t)=(1,t,t²) in geeigneten homogenen Koordinaten; auch char2 (Veronese-Kegelschnitt, keine Halbierung). Die lokale affine Normierung in (1) kann auf diese Karte übertragen werden: bei Änderung der Repräsentanten P skaliert man die Koeffizienten homogen (h zweimal, G einmal in den tatsächlichen Tensoren), die Momentengleichungen werden in der neuen gemeinsamen Karte wieder in dieser Form geschrieben; sauber äquivalent ist, für einen festen Normalisierer f₀ die Gewichte der Sektion k′ mit 1/f₀(P) mitzunehmen. Für die Funktionsidentität hier benutzt man die **tatsächliche π₀-Karte** (n(P)=t_i-polynomialer Wert in dieser Karte). Wählt man nach projektiver Transformation den Parametrisierungsrepräsentanten Q(t) und den alten affinen Normalisierer f₀, kann man die rationalen Gewichte neu setzen: mit P_i=Q(t_i)/f₀(Q(t_i)) und h_i,x_i aus (1), schreibe a_i=h_i/f₀(Q(t_i)), g_i=x_i. Dann π₀-Relation lautet ∑Q(t_i)⊗a_i=0, ∑g_i=0; die n-gewichteten tatsächlichen Tensoren werden ∑ Q(t_i)^2⊗a_i/n(Q(t_i)), ∑Q(t_i)g_i/n(Q(t_i)). Die lokalen F/G-Beziehungen sind F(Q_i)a_i=ℓ(Q_i)g_i durch Homogenität (F quadratisch, ℓ linear). Genau diese a_i,g_i sind die nachfolgend h_i′,x_i genannten Residuen. Diese Präzisierung vermeidet einen unzulässigen individuellen Wechsel der affinen π₀-Normierung.

Mit t_i der m verschiedenen Punkte (endlich nach Parameterwahl), setze

\[
 D(t)=\prod_i(t-t_i),\quad H(t)=D(t)\sum_i\frac{h_i'}{t-t_i},\quad G(t)=D(t)\sum_i\frac{x_i}{t-t_i}.
\]

Aus (1) folgen die drei Momente Summe t_i^j h_i′=0, j=0,1,2 und Summe x_i=0. Also

\[
 \deg H\le m-4,\qquad \deg G\le m-2.                          \tag{RK1}
\]

Die Polynome \(F_j(P(t))H(t)-\ell_j(P(t))G(t)\) haben Grad ≤m und verschwinden an allen t_i, weil die Residuen den örtlichen F/G-Gleichungen genügen. Mithin

\[
 F_j(P(t))H(t)-\ell_j(P(t))G(t)=c_j D(t),\quad j=1,2,          \tag{RK2}
\]

mit zwei Konstanten c₁,c₂ pro k′. Vorzeichen hier passend zum Nenner D(t)=∏(t−t_i). Für den rationalen virtuellen Punkt \(\widetilde w(t)=P(t)^2\otimes H(t)/D(t)+P(t)\otimes G(t)/D(t)\) ist dessen F/G-Fehler genau derselbe c=(c₁,c₂), **unabhängig vom Parameter**. Homogenisierung in t liefert die entsprechende projektive Formel, mit der üblichen Wahl endlicher Pole, und jede nachfolgende Geradenrechnung kann mit endlichen Schnittparametern erfolgen.

Nun sei eine gewichtende Gerade mit Normale n K-vermeidend; ihre beiden Schnittparameter mit Γ seien u,v, \(n(P(t))=\alpha(t-u)(t-v)\) nach endlicher Parameterwahl. Der gewichtete Defekt (voriger RD-Bericht) lautet projektiv

\[
 W_n(k')=\sum_{P\in K} k'_P/n(P)
\]

und im H′+G-Quotienten erhält man exakt

\[
 \overline{W_n(k')}=\frac{\widetilde w(v)-\widetilde w(u)}{\alpha(u-v)}.    \tag{RK3}
\]

Hier n(P) ist die tatsächliche affine Normale; die obigen Residuen behandeln die Parametrisierungsfaktoren korrekt. Zum Nachweis: polynomiale Division von P(t)² (Grad4) nach (t−u)(t−v) ergibt einen Rest, bestimmt durch seine Werte bei u,v, und einen Quotienten Grad≤2. Dessen gewichtete Momente verschwinden nach (1); für P(t) (Grad2) verschwindet der Quotient Grad0 aus dem G-Moment. Für u=v ist es der Hermite-Rest, also −\(\widetilde w'(u)/\alpha\). Die Ableitung eines glatten Kegelschnitts liefert P,P′ unabhängig (auch char2). Somit genau **zwei virtuelle Punkte mit entgegengesetztem gemeinsamen Fehler**, oder ein Doppelpunktjet. Anders als bei kollinearem K muss jeder virtuelle Punkt nicht für sich in V liegen; der konstante Fehler hebt sich in der Differenz weg.

### 1.2 Injektivitätsgrad und volle Punktrelation [H]

Eliminiere G in (RK2):

\[
 \kappa(P(t))H(t)=D(t)\big(c_1\ell_2(P(t))-c_2\ell_1(P(t))\big).         \tag{RK4}
\]

Die zwei Kubikerzeuger restringieren auf Γ zu binären Sextiken. Ihr gemeinsamer Faktor hat Grad e=#Hesse-Basispunkte auf Γ, jede gemeinsame Nullstelle einfach (die lokalen Gradienten der beiden Hesse-Formen unabhängig, daher nicht beide Richtungsableitungen auf dem glatten Kegelschnitt null). Ein glatter Kegelschnitt enthält höchstens 4 der 9 Hesse-Basen: kein Fünferbogen unter diesen neun (direkte uniforme Markertest-Kontrolle in `b3.py`, 126 Fünfer, jeder mit Dreierkollinearität). Die nichttriviale primitive H′-Kernrichtung auf Γ hat deshalb Grad 6−e≥2. Wenn c=0, ist H ein polynomiales Vielfaches dieses Kerns. Folglich bei **m+e≤9** (m−4<6−e) erzwingt c=0 auch H=G=0, also kein projizierter Relationsvektor. Der Restoperator von der projizierten π₀-Relationsfamilie auf F² ist injektiv und r≤2. Insbesondere bei m=5/Γ (e≤4). Diese Schranke gilt auch, wenn es größere volle K mit zusätzlichen nur-reinen H₀-Punkten gibt, sofern man die nichtnulligen H′+G-Residuen und ihren Kegelschnittträger betrachtet. G-only an P* kann dabei mitgezählt werden; wenn H≡0, ist auch G aus (1)/der einzigen möglichen G-only-Faser null.

Für eine **volle** projizierte Punktrelation ∑P_i²⊗h′=0, ∑P_i x_i=0 gelten fünf H-Momente j=0,..,4 und drei G-Momente j=0,1,2. Der Grund ist die unabhängige Basis der Grad-0-bis-4-Monomiale in den symmetrischen Quadraten des Veronese-Punktes (auch in char2). Daher deg H≤m−6, deg G≤m−4, Residualgrad≤m−2<m, also c=0. Nichttriviale volle projizierte Relation benötigt **m≥12−e≥8**. Insbesondere sind die projizierten Punktfasern an bis zu sieben verschiedenen Punkten auf einem glatten Kegelschnitt unabhängig (auch wenn manche Faser Rang2 an einer Basis besitzt). Diese Aussage wird im Folgenden für K∪{reiner Eckpunkt} gebraucht.

[N] `conic_moments.py` konstruiert unabhängig Parameterkarten aus dem Gale-Kern einer tatsächlichen Fünf-Punkt-Matrix (kein vorgegebener Kegelschnitt). 1200 zufällig gezogene gültige Fünferbögen pro F₇,F₁₃ mit verschiedenen Basenanzahlen; ihre kompletten projizierten π₀-Relationsräume, der polynomiale Residualwert auf beiden Gleichungen und seine Injektivität wurden exakt kontrolliert, inklusive explizitem Rang-zwei-Beispiel. Die Rechnung vergleicht **Polynomkoeffizienten**, nicht nur wenige t-Auswertungen. Gegenprobe `conic_six.py`: auf einem F₇-Kegelschnitt durch vier gewöhnliche Basen mit einem sechsten Punkt hat der projizierte Relationsraum Dimension3, der Restoperator Rang2, also ist die Injektivitätsbedingung ohne Gradgrenze falsch. Die 5er-Schlusskette darf nicht ohne Gradprüfung auf 6er mit vier Basen übertragen werden.

## 2. Satz AK: aktive echte Geraden werden zu Dreiecksseiten [H]

Voraussetzung ist der injektive Restoperator c auf der projizierten Familie k,Tk,Nk, r∈{1,2}, insbesondere nach §1.2 gegeben. Sei L eine aktive **echte** Gerade der Klasse h_i, sie vermeidet K. Wir zeigen:

1. Bei r=1 besitzt der H′-Anteil seiner virtuellen Geradenabweichung modulo h_i mindestens zwei nichtnullige Basisquadratkoeffizienten (unter den drei gewöhnlichen Basen der echten L).
2. Bei r=2 sind alle drei dieser Koeffizienten als lineare Funktionen der projizierten Dreierfamilie nichtnullig.
3. Beide Aussagen verbieten eine nichtkoinzidente aktive echte L, unabhängig von der Wahl des Ω-Rahmens.

### 2.1 Die drei Basisquadratkoeffizienten [H]

Auf der echten L lautet κ|_L= g_L·h_i^⊥, wobei g_L ein binäres Kubikpolynom mit drei einfachen Nullstellen (ihre gewöhnlichen Basispunkte) ist. Eine lineare Form h_i^⊥ auf dem 2D-H′-Raum annulliert genau h_i. Für die virtuellen Punkte R=P(u),S=P(v) auf L, aus RK4 außerhalb der Pole, gilt

\[
 h_i^\perp\big(H(u)/D(u)\big)=\frac{c_1\ell_2(R)-c_2\ell_1(R)}{g_L(R)}
\]

an Nichtbasispunkten, ebenso für S. Auf L sind ℓ₁,ℓ₂ unabhängig (L geht nicht durch P*). Bei zwei verschiedenen Nichtbasis-Schnitten sind die Zählerwerte unabhängige lineare Funktionale in c; bei einem Nichtbasis-Tangentialschnitt sind es Wert und Ableitung entlang L, ebenfalls unabhängig. In beiden Fällen ist der nicht-h_i-Anteil von W_n für c≠0 nicht null. Er liegt im Spann der zwei Quadrate R²,S² bzw. der zwei Jetvektoren R²,R⊙P′. Kein einzelnes Basisquadrat der echten L liegt in einem solchen Spann, da bei Sekante R,S andere Punkte sind (je drei verschiedene binäre Punktquadrate unabhängig), bzw. beim Jet nur R² als Quadrat darin liegt (in Basis R,P′ müsste der P′²-Koeffizient null sein). Also mindestens zwei nichtnullige Basisquadratkoeffizienten.

Was bei virtueller Basis? Ein gewöhnlicher Basispunkt B auf Γ außerhalb K erfüllt aus RK2 notwendigerweise \(c_1ℓ_2(B)-c_2ℓ_1(B)=0\), da κ(B)=0. Bei r=2 spannen die c alle F², dies würde ℓ₁(B)=ℓ₂(B)=0 bedeuten, B=P*, kein Punkt auf L. Also treten im Rang-zwei-Fall nur Nichtbasiswurzeln auf. Die Expansion der Quadrate R²,S² in den drei Basisquadraten auf L hat an Nichtbasispunkten lauter nichtnullige Lagrange-Koeffizienten. Da die zwei Zählerfunktionale unabhängig sind, ist jeder der drei Basisquadratkoeffizienten von W_n modulo h_i als Funktion in c ungleich null. Beim Tangentialschnitt verwendet man die Ableitung des Lagrange-Koeffizienten mal Zählerwert sowie den nichtnulligen Lagrange-Wert mal Zählerableitung; letzterer unabhängiger Funktional → ebenfalls alle drei nichttrivial.

Bei r=1, c≠0, können nicht zwei verschiedene virtuelle gewöhnliche B auf derselben echten L auftreten: beide müssten auf der Geraden c₁ℓ₂−c₂ℓ₁=0 durch P* liegen, diese ist nicht L. Wenn ein Schnitt B Basis und der andere S Nichtbasis ist, ist dessen Zählerwert nonzero (sonst lägen gleichfalls beide auf der P*-Geraden). S² besitzt alle drei Basisquadratkoeffizienten, Addition eines Vielfachen B² kann höchstens den einen löschen; mindestens zwei bleiben. Falls L an Γ in einem Basispunkt B tangiert, gilt durch Differentiation der Identität κ(P(t))H(t)/D(t)=ℓ_c(P(t)): der nicht-h_i-Teil H(B)/D(B) ist nicht null. Andernfalls wäre die Ableitung links null (κ(B)=0 und κ h_i verschwindet entlang L identisch, P′ liegt in L), rechts aber nicht null, da die Gerade ℓ_c=0 in B von der Tangente L verschieden ist. Also besitzt der Jet einen nichtnulligen Kreuzteil B⊙P′ modulo h_i. Dessen Lagrange-Ableitungskoeffizienten an den beiden anderen Basen sind nicht null (jede hat an B eine einfache Nullstelle). Zusatz B² kann beide nicht aufheben. Das erledigt auch diesen Fall. Alles verwendet nur einfache Basisinzidenzen; Tangentialverträglichkeit gilt auch in char2, die Kreuzbasis wird nicht halbiert.

### 2.2 Widerspruch bei Nichtkoinzidenz [H]

Der tatsächliche echte Pfad C_L hat reine H′-Richtung h_i. Sein off-line projizierter Fehlerraum ist genau die durch (2) bestimmte r-dimensionale Familie \(\overline W_n(k'), k'∈\{k,Tk,Nk\}\) (Skalar s≠0; die Gewichtung ist wegen direkter Stütze K injektiv auf den projizierten Punktkernen: eine Nichtnullkombination kann wegen der gerade gezeigten Basisquadratkoeffizienten nicht in den Nullvektor abgebildet werden; auf einer Kegelschnittstütze mit m+e≤9 garantiert zudem die volle Punktunabhängigkeit aus §1.2, dass globale und punktweise projizierte Defektränge übereinstimmen). In der **Pfadkoeffizientenbasis** ist die Fehlerabbildung auf die direkte Summe der lokalen projizierten K-Blöcke von Rang r (nur die Nichtnullskalare 1/n(P) ändern sich; die drei ursprünglichen projizierten Vektoren sind wegen der Kegelschnitt-Unabhängigkeit bzw. ihrer Stützen hier wohldefiniert). Auf dem Kern der r-dimensionalen Abbildung (Dimension 3−r) verschwindet jeder off-line-Beitrag; die restlichen Vektoren bilden einen nichtnulligen lokalisierten echten H′-Pfadteil der Dimension 3−r. Daher müssen mindestens 3−r verschiedene Punkte auf L **die reine H′-Richtung h_i enthalten**. Die auf L getragenen Teile eines solchen Vektors sind lokal rein: außerhalb der drei Basen ist dies die örtliche einzige H′-Richtung; an den Basen müssen sämtliche nicht-h_i-Teile einzeln null sein, weil ihre drei Quadratvektoren unabhängig sind. (Das Argument gilt für alle inaktiven echten Pfade ohne Einschränkung an K.)

Da L aktiv ist, hat sie keine K-Punkte. An allen off-line-K-Korrekturen müssen die nicht-h_i-Basiskoeffizienten aus §2.1 durch auf-L-Blöcke ausgeglichen werden. Insbesondere ist an mindestens zwei (r=1) bzw. drei (r=2) ihrer gewöhnlichen Basen eine **nicht-h_i-Richtung** im lokalen Block nötig; alle diese Basen müssen auf dem Dreieck liegen. Ist L nicht selbst Seite, trifft sie die Seiten in höchstens drei Punkten: drei verschiedene Nicht-Ecken, oder zwei verschiedene Punkte (eine Ecke, ein Nicht-Eckpunkt). Bei r=2 verlangen die drei Basen schon drei Nicht-Ecken. Dort d≤1 und wegen der nicht-h_i-Richtung kein lokaler h_i-Beitrag möglich, widerspricht dem mindestens einen reinen Punkt des Fehlerkerns. Bei r=1, drei verschiedene Nicht-Ecken: zwei von ihnen tragen nicht-h_i, es bleibt höchstens ein reiner Punkt statt zwei. Bei r=1, zwei Schnittpunkte: beide tragen nicht-h_i, mindestens der Nicht-Eckpunkt kann nicht zugleich h_i tragen, höchstens ein statt zwei reiner Punkt. Widerspruch. **Alle aktiven echten Geraden sind also reine Dreiecksseiten**, ohne Kenntnis der tatsächlichen Ω-Rahmen. Dies ist der neue Ersatz für das frühere lokale (R)-Zertifikat, das nur an einem festen F₁₃-Modell funktioniert hatte.

[N] `active_check.py` kontrolliert die Basisquadratkoeffizienten direkt über F₇ und F₁₃ an je 400 Fünferbögen mit nichttrivialer projizierter Relation. Die gewichtete Formel wird in tatsächlichen Punktkoordinaten ausgewertet (keine Verwendung der virtuellen Kegelschnittpunkte): 7224 bzw. 20052 nichtnullige Relation/Gerade-Paare erfüllen die Zwei-Koeffizienten-Schranke, 105 bzw. 91 Rang-zwei-Geradenfälle alle drei nichttrivialen Koordinatenfunktionale. Das ist eine unabhängige Kontrolle am algebraischen AK-Schritt.

## 3. Fünferbögen: die projizierten Rang-zwei-Familien [H/N]

### 3.1 Zahl der Rank-zwei-Basen und Inzidenzgrenze

Sei K ein Fünferbogen (keine drei kollinear). Er liegt auf einem eindeutigen glatten Kegelschnitt: die fünf Punktquadrate sind unabhängig; der Annullator ist eine Quadrik, eine zerfallene oder verdoppelte Gerade kann bei höchstens zwei K-Punkten pro Gerade keine fünf Punkte tragen. Diese Standarddimension lässt sich homogen durch paarweise Verbindungsgeraden zeigen (jedes Punktquadrat von den anderen vier separiert). 

r=2: zu einer Basis der projizierten Defekte gehören zwei polynomial-lineare H-Spalten (m=5) in (RK1). Die 2×2-Matrix H(t) hat **nicht identisch Determinante null**. Denn eine 2×2-Matrix linearer Polynome von generischem Rang1 hat entweder gemeinsames konstantes Bild oder gemeinsamen konstanten Kern: schreibe als sA+tB, je Rang≤1; hätten A,B verschiedene Bild- und Kernlinien, wäre eine Linearkombination invertierbar. Konstanter Kern macht die zwei H-Spalten konstant abhängig, daher auch die projizierten Beziehungen abhängig (G ist aus H an jedem Punkt außer P* bestimmt; eine reine G-Relation nur an P* ist aus (1) null). Widerspruch. Konstantes Bild h_c: dann wären die beiden H-Polynome h_c f_1,h_c f_2 mit unabhängigen Linearformen f_1,f_2. P* kann nicht zu K gehören, dort H′=0 und zwei unabhängige f könnten nicht beide verschwinden. An den fünf Punkten sind die gemeinsamen skalaren G-Werte (g(P_i)=F_j(P_i)h_c/ℓ_j(P_i)) wohldefiniert. Weil f_1,f_2 die binären Linearformen spannen, muss g auf den fünf Parameterwerten durch ein quadratisches Polynom g_0 interpolierbar sein: die zwei Relationen ∑λ_i g_i=∑λ_i t_i g_i=0 (λ_i=1/D′(t_i)) sind exakt die beiden fehlenden Top-Koeffizienten. Dann verschwindet jedes (F_j(P(t))h_c-ℓ_j(P(t))g_0(t)) (Grad≤4, fünf Nullstellen), also sind die beiden c null, widerspricht der Injektivität. Damit beide Alternativen ausgeschlossen. 

Die Determinante hat höchstens zwei Nullstellen. Jeder Nichtbasis-K-Punkt hat lokalen H′-Rang≤1, ist somit eine Nullstelle. P* kann nicht in K liegen, denn die Matrix H wäre dort null (doppelte Nullstelle) und mindestens einer der anderen vier K-Punkte ist Nichtbasis (max4 Basis auf glattem Kegelschnitt), also dritte Nullstelle. Folglich **mindestens drei gewöhnliche Hesse-Basen in K mit lokalem H′-Rang2**. Sie sind nichtkollinear. Bei vier Basen ist mindestens drei von ihnen Rang2. Die restlichen K-Punkte besitzen nichtnullige projizierte Defektanteile, außer möglicherweise dem einzigen fünften Nichtbasispunkt bei vier Basen: wenn H an ihm vollständig null, dann ist die 2D-Relation schon auf den vier Basen getragen und hat dort überall Rang2; die G4-Bilanz des Vierpunktberichts (24→6) zwingt die sechs besonderen Kappen, die jede der acht echten Linien treffen. Das führt unten sofort zum geraden-träger-Widerspruch. Also in den sonst verbleibenden Fällen haben wir projektiv **mindestens8 lokale H′-Dimensionen auf K**, bei vier Rang-zwei-Basen mindestens9.

### 3.2 Drei-Basen-Determinante: höchstens eine verfehlte echte Gerade [H/N]

Sind genau drei Basen B₁,B₂,B₃ in K, so ist die projizierte π₀-Momentmatrix der drei Basisfasern vom Rang6 (ihre P-Vektoren unabhängig, je zwei H′-Richtungen). Rank-zwei-Relationsraum der fünf Punkte mit Dimension 8−6=2 erzwingt, dass beide zusätzlichen projizierten Punktfasern im 6D-Span der drei Basen liegen. Dieser 6D-Span in A⊗H′+G (dim7) ist ein Graph: für jede H′-Richtung h interpoliert eine lineare Form G_h auf A eindeutig ihre drei G-Werte an B. Daher für jeden der beiden zusätzlichen nicht-Basispunkte P:

\[
 \det\begin{pmatrix}F_1(P)-\ell_1(P)G(P)\\F_2(P)-\ell_2(P)G(P)\end{pmatrix}=0.   \tag{Q3}
\]

Hier G(P) ist eine Zeile von zwei Linearformen (eine pro H′-Basis). Das ist das passende Weiterführen von G4: drei Basen bestimmen den ganzen G-Graphen, und die übrigen Punkte müssen an seiner Determinantenkurve liegen.

[N/H] Kleine körperuniforme Quartikrechnung `b3.py`. Bei den 48 nichtkollinearen Tripeln aus B treffen ihre genuine Inzidenzen entweder6 oder7 der acht Linien (je 24 Tripel). In baryzentrischen Koordinaten x,y,z an dem Tripel verschwinden alle Einträge der 2×2-Matrix Q an den drei Koordinatenecken, also
Q=xyQ₁₂+xzQ₁₃+yzQ₂₃. Die sechs Quartik-Koeffizienten von det Q lassen sich aus den drei 2×2-Determinanten und ihren Paarpolarisationen bilden, alles in Z[w] nach Multiplikation der G-Werte und F mit3. Nichtnullkoeffizienten haben Norm nur aus Prim 3, sodass jede folgende Faktorisierung auch in char2 gültig bleibt.

- Sechs getroffene Linien: alle drei Paar-Verbindungsgeraden sind echt, der Quartikdeterminant hat Form xyz·(a x+b y+c z), **genau einer der drei Restkoeffizienten null**. Also Restgerade durch eine der drei Basen. Ein Fünferbogen darf seine beiden zusätzlichen Punkte weder auf einer Paargeraden der Basen noch beide auf dieser Restgeraden haben (je drei kollinear). Unmöglich.
- Sieben getroffene Linien: nach Umnummerieren ist die gemeinsame Basis des echten Paars der Verbindungsgeraden der erste Eckpunkt. Dann det Q = yz(c yz+d x²+e xy+f xz) mit c,d,e,f≠0 und dc=ef. Residualfaktoren (d x+e y),(d x+f z) (mit Skalar 1/d). Der Prüfer identifiziert beide explizit als **bereits getroffene echte Linien** der Hesse-Figur, durch je einen der übrigen Basispunkte. Die zwei zusätzlichen K-Punkte müssen je auf einer dieser Linien liegen (nicht auf den Paar-Verbindungen; zwei auf der gleichen Restlinie ergäben eine Dreiergerade mit deren Basispunkt). Der Prüfer gibt für alle 24 Muster die Basismaske, die verfehlte echte Linie und die zwei Restlinien aus.

Bei vier Basen ist K-Basiskappe eine der 30 früheren Kappen: sechs treffen alle acht Linien, die übrigen 24 sieben. Auch dieses Augmentationsranggitter wird in `b3.py` exakt über Z[w] neu gerechnet. In allen Fällen ist also **höchstens eine echte Linie verfehlt**. Rang-zwei-Fünferkontrollen in F₄/F₇ (`cap5.py`): 60 Rang-zwei-Fünfer in F₄ (alle mit vier Basen) und in F₇ 288 mit drei Basen, 600 mit vier Basen; sämtliche Trefferzahlen und lokalen Rangprofile reproduzieren die Struktur. Die Feldrechnungen sind nicht der Eingang für die Zahl verfehlter Linien.

### 3.3 Keine aktive tatsächliche reine Stelle [H]

Für eine Dreiecksecke R liegt R²⊗h₀ in den zwei reinen Seitenräumen, daher Stütze {R}∪K. **Jeder Blockanteil dieses reinen Vektors ist lokal rein im vollständigen Quotienten H′+G.** Wenn R auf Γ liegt, folgt dies aus der projizierten Unabhängigkeit von bis zu sechs Punktfasern auf Γ (§1.2). Wenn R außerhalb Γ liegt, sind die fünf K-Quadrate unabhängig und R² liegt nicht in ihrem Spann (Hyperplane der konik-annullierenden Quadrik). Also H′ an allen Punkten einzeln null; dann G höchstens am einzigen P*, und die gesamte G-Summe ist null, somit auch dort null. Diese Aussage erfordert keine H₀-Quadrat-Unabhängigkeit von sechs Punkten auf Γ.

Ist eine tatsächliche reine Ω-Stelle aktiv, so repräsentieren die zwei Eckquadrate ihrer Seite zwei unabhängige Koeffizientenvektoren in der Pfadbasis. Beide müssen durch die gemeinsame Abbildung (2) in der projizierten Dreierfamilie zu null gehen, weil ihre off-line-Blöcke auf ganz K projiziert rein sind. Bei r=2 hat diese Abbildung nur einen eindimensionalen Kern, unmöglich. Daher alle tatsächlichen reinen Ω inaktiv. Eine reine Differenzseite kann nur von aktiven echten Stellen projektiv Nichtinzidenz erhalten. 

Gibt es keine verfehlte echte Linie, sind folglich sämtliche tatsächlichen Stellen inaktiv, Satz I. Sonst muss die einzige verfehlte L₀ aktiv sein: wäre sie inaktiv, ebenso Satz I. Nach AK ist L₀ eine Dreiecksseite. Die übrigen zwei Seiten sind inaktiv, egal ob reine tatsächliche Stelle oder echte Differenz. Die reine L₀-Seite kann aus einer tatsächlichen (inaktiven) reinen Stelle oder der Differenz zweier echter Stellen bestehen. Im zweiten Fall können beide aktiv sein; sie besitzen denselben Nenner n₀(P) bis auf gemeinsamen Skalar. Die lineare Abbildung ihrer **reinen Differenzseite** auf die projizierte off-line-K-Familie hat höchstens Rang1, weil die zwei Eckquadrate im Kern liegen (vorheriger Absatz). Dies setzt nicht voraus, dass die beiden echten Rahmen gleich sind. Im Fall der tatsächlich reinen inaktiven L₀-Seite ist der projizierte Fehler dieser Seite null.

### 3.4 Preisgrundlagen auf den drei Seiten [H]

Für den Restfall L₀ aktiv, reine Seiten L₀,E₁,E₂, gilt:

**A. Aktive Markierungen.** Alle drei gewöhnlichen Basispunkte auf L₀ verlangen jeweils eine lokale H′-Richtung außerhalb h_{L₀} (§2.1, r=2). Sie liegen nicht in K. Ferner verlangt L₀ mindestens einen lokal **reinen h_{L₀}**-Punkt (Kern des gemeinsamen projizierten Fehlers, dim1). An einem Nicht-Eckpunkt der drei Basen ist das wegen d≤1 nicht gleichzeitig mit der nicht-h_{L₀}-Richtung möglich; an einer Ecke mit beiden Richtungen zählt mindestens zwei H′-Dimensionen. Der reine Punkt kann auch der Paarpunkt oder ein generischer zusätzlicher Punkt auf L₀ sein.

**B. Inaktive Markierungen.** Jede andere echte Linie, auch wenn sie selbst Dreiecksseite ist, braucht mindestens drei verschiedene Punkte mit ihrer reinen H′-Richtung. Inaktivität heißt vollständige Stütze auf der eigenen Linie. Nichtbasis-Fasern haben die eindeutige H′-Richtung dieser Linie; deren drei Basisquadrate sind unabhängig, daher können auch an Basen nicht-h_i-Komponenten nicht gegeneinander verschwinden. (Dies ist der lokale Reinheitssatz aus §2.2.) Bei einer nichtkoinzidenten inaktiven Linie liegen die Off-K-Marken unter den drei Dreiecksschnittpunkten, bei koinzidenter erlauben wir zusätzlich freie neue Punkte auf ihr. Innerhalb K ist eine h_i-Marke nur möglich, wenn die lokale H′-Faser die betreffende Richtung enthält. 

**C. Reiner Eck- und Seitenpreis.** Drei reine Eckvektoren sind unabhängige Elemente von V₀. Nach §3.3 sind sie ganz lokal rein. Entweder sind sie jeweils sogar am eigenen Eckpunkt lokalisiert, oder es gibt mindestens **fünf lokal reine K-Dimensionen**: denn sind R∈K oder R außerhalb Γ, so sind die betreffenden H₀-Quadrate unabhängig, also lokalisiert. Liegt R∈Γ\K, haben die sechs Quadrate auf Γ genau eine Relation, alle sechs Koeffizienten nichtnull (Grad-4-Veronese, jedes Fünferteilsystem unabhängig). Eine Nichtlokalisierung eines Eckquadrats verlangt dann einen reinen Beitrag an jedem der fünf K-Punkte. In diesem zweiten Fall zählen wir 5 reine Dimensionen allgemein unabhängig von den projizierten Markierungsgraden. Im ersten Fall zählen wir 3 als Grundpreis; jede ganze reine Seite, deren Blockprojektionen alle lokal rein sind, liefert **eine zusätzliche unabhängige reine Dimension**: drei Ecken plus je eine verbleibende gemischte Quadratkoordinate auf ihren Seiten sind im6D-V₀ unabhängig. Wir nennen diese Seite lokal, andere nichtlokal. Für eine nichtlokale Seite müssen im projizierten Teil notwendige Punktgrenzen erreicht werden:

- Inaktive echte Seite E_i: ihr reiner Pfad ist auf E_i getragen. Wie die echten Pfade ist seine H′-Projektion an jedem Punkt in h_i (nicht-h_i an den drei Basen unabhängig, Gesamtsumme null). Die projizierte G-Koordinate ist aus h_i vorgegeben. Bei nichtlokalem Pfad braucht man eine nichttriviale volle projizierte Punktrelation auf dieser gewöhnlichen Linie, also **mindestens4** verschiedene h_i-fähige projizierte Punkte dort (RD+ aus vorigem kollinearen Bericht).
- Inaktive nicht-echte Seite E_i: ihr reiner Pfad ist auf E_i getragen, nichtlokal benötigt eine nichttriviale projizierte Punktrelation. Minimum5 bei spezieller, 6 bei sonstiger mit gewöhnlicher Basis, 7 ohne gewöhnliche Basis (mit P*-Pol, falls durch P*). Das ist exakt die frühere RD+-Gradtafel für Geraden. Dazu dürfen optimistisch *alle* K-Punkte auf dieser Seite und alle projizierten Off-K-Punkte zählen, nicht bloß tatsächlich vom reinen Pfad benutzte.
- Aktive echte Seite L₀: der reine Pfad hat projizierten off-line-Fehlerrang≤1 (§3.3). Ist dieser Rang 0 und die Seite trotzdem nichtlokal, dann benötigt sie mindestens4 projizierte h_{L₀}-Punkte auf L₀ (gewöhnliche Linie, gleiche Begründung). Ist der Rang 1, so muss es mindestens zwei lokal reine h_{L₀}-Punkte geben: der 2D-Vorbildraum der eindimensionalen reinen Fehlerlinie unter der surjektiven echten 2D-Fehlerabbildung kann durch Hinzufügen geeigneter reiner Seitenvektoren den projizierten off-line-Fehler ganz annullieren. Er bildet einen 2D-Teil des ursprünglichen reinen-h_{L₀}-projizierten Pfads, lokalisiert auf L₀, und benötigt zwei verschiedene Punkte mit dieser Richtung (wie in §2.2 sind nicht-h_{L₀}-Komponenten in der lokalisierten Summe einzeln null). Somit die konservative Schwelle **2** für eine nichtlokale aktive reine Seite. Kein Gleichsetzen der tatsächlichen zwei echten Rahmen, keine Behauptung, der reine Seitenfehler müsse wirklich Rang1 sein.

### 3.5 Feldunabhängiger Markierungs- und Seitenpreis [H/N]

Für Nachvollziehbarkeit und spätere Lean-Zertifizierung wird die verbleibende Preisrechnung als endliche **Relaxation über Markermasken**, nicht als Enumeration von Kegelschnitten oder Ω-Daten ausgeführt (`marks5.cpp`). 

**Eingabe:** die 24 Drei-Basen-Muster mit ihren zwei erzwungenen Restlinien (§3.2) und 24 Vier-Basen-Masken mit genau einer verfehlten echten Linie, direkt aus `b3.ref`. Bei drei Basen liegt je einer der beiden Nichtbasis-K-Punkte auf den jeweiligen Restlinien, darf generisch auf dieser Linie sein oder ihr Paarpunkt sein. Bei vier Basen darf der zusätzliche Punkt auf einer beliebigen der nichtverfehlten Linien liegen, ein Paarpunkt oder ein Punkt außerhalb aller echten Linien sein. Doppelte Marker oder mehr als zwei K-Punkte auf einer echten Linie werden verworfen. Weitere Kollinearitätsrestriktionen für Nichtbasis-Punkte werden ignoriert. So 96 relaxierte K-Inzidenzprofile, nicht 96 tatsächliche Defektkonfigurationen. Aktive L₀ ist die verfehlte Linie. Rank-two K-Basen: alle drei bei 3 Basen; bei 4 Basen entweder vier lokale Rang-zwei-Fasern (projektiver K-Preis9) oder 3 plus eine Rang-eins-Faser (Preis8). Letztere darf in der Relaxation eine beliebige der vier Klassen unterstützen, auch wenn sie in Wirklichkeit keine der Klassengeraden h_i trägt; jede zulässige reale Rang-eins-Richtung ist so abgedeckt, und freie falsche Markierungen machen den Test nur schwächer. Die H′-Bilder tatsächlicher K-Fasern können natürlich größer als die vom Defekt vorgeschriebenen sein; in diesem Fall wird die Variante mit dem tatsächlichen höheren lokalen Rang verwendet. H′+G lokal an den K-Punkten gleich H′ (P* ausgeschlossen).

Dreiecksseiten: L₀ fest, zwei andere aus den 34 Marker-Masken (8 echt, 26 nicht-echt, Singleton/Leer-Masken wiederholbar; identische ≥2-Marker-Geraden ausgeschlossen, keine gemeinsame Dreiermarkerkonkurrenz). Markenauswahl:
- die drei nicht-h_{L₀}-Basisrichtungen obligatorisch, plus eine reine h_{L₀}-Marke auf der Seite, entweder an einem der bekannten Punkte (an gemischter Basis nur als Ecke mit zwei Richtungen) oder einem neuen generischen Punkt;
- für jede inaktive echte L mindestens 3−u_L Off-K-Markierungen, wobei u_L Anzahl verfügbarer h_i-fähiger K-Punkte auf ihr ist. Wir zählen keine redundanten Marken als notwendig, wählen also genau diese Menge (zusätzliche tatsächliche projected Richtungen werden in den Zusatzpreisen behandelt). Wahl unter Dreiecksschnittpunkten bei nichtkoinzidenter L, bei koinzidenter L unter Markern und bis zu drei neuen freien Punkten auf ihrer eigenen Seite;
- wie im kollinearen Bericht werden Marker als Punkt-IDs zusammengeführt, unbestimmte generische Schnitte optimistisch als getrennte Slots; ein generischer Punkt kann nie auf zwei verschiedenen echten Linien liegen. Nicht-Ecken dürfen keine zwei verschiedenen Klassenrichtungen teilen. Ecken mit ≥2 Klassen zählen lokalen H′-Rang2. Eine aktive Basis mit zusätzlicher h_{L₀}-Marke kostet mindestens2; bei nur einer anderen Klassenmarke kann diese mit der verlangten nicht-h_{L₀}-Richtung zusammenfallen. 

Daraus erhält man nur den **projizierten Off-K-Grundpreis** B. Alle tatsächlichen H′+G-Punktfasern auf echten Geraden sind in der H′-Projektion injektiv (P* nicht dort), so dass der lokale Rangtest die volle projektive Dimension ausdrückt. Für nichtmarkierte weitere P braucht man Untergrenzen, nicht frei angenommene Nullblöcke.

Falls die Ecken nicht lokalisiert sind, addieren wir unabhängig 5 reine Dimensionen; keine weitere Seitenschätzung. Falls sie lokalisiert sind, Grundpreis 3 reine Dimensionen, und folgende Zusatzbilanz. Für jede Seite zähle eine **optimistische obere Schranke a_i** der im Markierungsbild schon verfügbaren benötigten projizierten Punkte: auf echter Seite H′-h_i-fähige K-Punkte, bekannte Marker mit vorhandener Richtung (bei Rang2 jede Richtung; bei einem unbestimmten aktiven Basisblock kostenfrei optimistisch jede nicht-h_{L₀}-Richtung), zusätzliche generische Markierungspunkte auf dieser Seite. Auf nicht-echter Seite alle projizierten Marker und zugehörigen generischen Slots und maximal zwei K-Punkte (bekannte K-Marker auf der Maske plus sämtliche nicht-markerartigen K-Punkte, gedeckelt durch2). Unbekannte generische Ecken, die einen schon markierten Punkt einer anderen Seite tragen könnten, werden ebenfalls zugunsten der Relaxation mitgezählt. So a_i niemals kleiner als die Zahl der bereits im **gezählten Grundpreis** vorhandenen geeigneten Orte einer wirklichen Figur; zu viel zählen ist zulässig. Eventualitäten, die das Bild nicht bestimmt, erhöhen a_i, nicht den Preis. 

Seien L_i die in C genannten Mindestzahlen bei nichtlokaler reiner Seite (2 für L₀, 4 gewöhnlich inaktiv, 5/6/7 nicht-echt). Schreibe g_i=max(0,L_i−a_i). Jede lokale Seite kostet eine unabhängige zusätzliche reine Dimension, jede nichtlokale verlangt mindestens g_i noch **nicht im Bild gezählte** projizierte Richtungen/Orte. Eine zusätzliche Dimension kann höchstens zwei Seitendefizite je um eins senken (ein Punkt gehört höchstens zwei Dreiecksseiten, pro Seite je ein neuer Punkt bzw. eine neue benötigte Richtung). Damit die konservative Zusatzschranke

\[
 \min_{S\subseteq\{0,1,2\}}\left(3-|S|+\max\left(\max_{i\in S} g_i,\left\lceil\frac{\sum_{i\in S}g_i}{2}\right\rceil \right)\right),                 \tag{P5}
\]

S die nichtlokalen Seiten. Das leere Maximum ist 0. Die 3 reine Grunddimensionen der Ecken sind hier noch **nicht** inbegriffen. So lassen wir sogar gemeinsame Zusatzpunkte an Ecken zu, die nicht immer tatsächlich möglich sind. Wird die Menge der schon markierten h_i-Richtungen bei tatsächlicher höherer Rangzahl an einem K-Basispunkt größer, wird im Test die Variante mit Preis9 gewählt; ein solcher Mehrpreis darf nicht als gratis weitere Richtung in der 8er-Variante behandelt werden. Ein K-Nichtbasispunkt hat eindeutig eine projizierte Richtung und trägt keine zusätzliche fehlende h_i-Richtung durch Erhöhung des reinen H₀-Teils. Zero-dimensional K-H′-Ausnahmen wurden in §3.3 ausgeschlossen bzw. wären im ‘alle Linien getroffen’-Widerspruch.

[N] Exakte Relaxation: 384048 bis zur Slotstufe gelangte (mit mehreren K-Richtungsschranken gezählte) Varianten; 327192 zulässige Markierungsmuster mindestens einer Wahl. Minimale Preise über alle:

| projizierte lokale Summe auf K | nur Markierungen off K | Markierungen off K **plus** (P5), ohne reine Ecken |
|---:|---:|---:|
| 8 | 7 | 9 |
| 9 | 6 | 8 |

Die vollständigen Verteilungen stehen in `marks5.ref`, `marks5_base.ref`. Die Rechnung benutzt nur diese 34 Geradenmasken mit ihren zwölf Markern und die 48 Basismuster; keine Enumeration von Feldern oder beliebigen Ω-Rahmen. Im reinen Basismarkierungslauf werden gerade die zusätzlichen Seitenpreise weggelassen; daher ist der Unterschied 7/6 zu 9/8 eine wichtige Gegenprobe gegen einen überoptimistischen reinen H′-Inzidenzpreis.

**Abschluss:** Falls eine der reinen Ecken nicht lokalisiert ist, ist Gesamtpreis mindestens 8+7+5=20 oder 9+6+5=20. Falls alle lokalisiert sind, ≥8+9+3=20 oder 9+8+3=20. Immer Widerspruch zu dim V=19. Damit r=2 für alle Fünferbögen ausgeschlossen. Alle Preise zählen lokale projizierte Dimensionen und lokale reine Dimensionen additiv; dass projizierte Punktspannen global überlappen können, ändert die Gleichheit dim V=∑dim X_P und die lokale Dimensionsspaltung nicht. Kein Übergang von einer bloßen Feldstichprobe zu einem All-Körper-Anspruch.

## 4. Zwei-Geraden-Gluing (Satz ZG) [H/N]

Die obige Kegelschnittsrelation besitzt eine entartete Fassung, die sich für die verbleibenden nichtbogigen Fünfpunktstützen und größere Zweigeradenstützen anbietet. Sei K⊂C₁∪C₂, R=C₁∩C₂. In gemeinsamer affiner Normierung P=R+t B_i auf C_i (R endlich, alle K endlich; B_i hat erste Koordinate0). K_i die Punkte von K auf C_i außerhalb R. (1) erzwingt auf jedem Zweig einzeln das eine Steigungsmoment ∑_{K_i} t h_P′=0. Ergänze jeden Zweig künstlich am R mit

\[
 h_{R,i}=-\sum_{P∈K_i} h_P',\quad x_{R,i}=-\sum_{P∈K_i} x_P.
\]

Diese zwei virtuellen Punktfaserkoeffizienten summieren sich zu den wirklichen bei R, falls R∈K, bzw. zu 0 sonst (aus (1)). Auf jedem verlängerten Zweig sind nun alle kollinearen Momente null. Anders als bei KL müssen die beiden virtuellen R-Koeffizienten aber nicht einzeln die zwei F/G-Beziehungen erfüllen. Bezeichne ihre Fehlervektoren

\[
 e_{ij}=F_j(R)h_{R,i}-\ell_j(R)x_{R,i},\qquad e_1+e_2=0.          \tag{ZG1}
\]

Mit den rationalen Momenten des jeweiligen verlängerten Zweigs H_i(t),G_i(t) (hier **rationale** Summen, ohne Nenner) gilt nun

\[
 F_j(R+tB_i)H_i(t)-\ell_j(R+tB_i)G_i(t)=e_{ij}/t.              \tag{ZG2}
\]

Beweis: Die linke Seite hat nur einfache Pole bei den tatsächlichen K-Punkten und bei R; die physischen Residuen sind null, bei R genau e_ij. Kollineare Momentgleichungen der verlängerten Gruppe H_i=O(t⁻³), G_i=O(t⁻²) erzwingen O(t⁻¹) der linken Seite; kein polynomialer Zusatz. Somit ist der **ganze Zweigeradenfehler** am gemeinsamen Schnitt als Zweierrest konzentriert. Die beiden Fehler heben sich dort auf; es ist nicht zulässig, die zwei Gruppen getrennt als gültige kollineare Defekte zu behandeln.

Für eine K-vermeidende Gerade L, die nicht durch R geht, setze r_i den Parameter ihres Schnittpunkts mit C_i (per affiner/parametrischer Wahl endlich). Das gewichtete Liftbild (2)/(RD) besteht wiederum aus den zwei virtuellen Punktvektoren auf (L∩C_1,L∩C_2), deren F/G-Fehler entsprechend (ZG2) nach Gewichtung **entgegengesetzt** e₁/n(R), e₂/n(R) sind. Die beiden Nullmoment-Gruppen ersetzen die tatsächlichen K-Residuen plus geteilten R-Beitrag; da e₁+e₂=0 und die virtuellen R-Koeffizienten zusammen genau den tatsächlichen bilden, summiert man ohne Zusatzpol. Konkrete Gleichung: n(R+tB_i)=n(R)+n(B_i)t, r_i=−n(R)/n(B_i); die Gewichtung ist −1/n(B_i) mal Auswertung der rationalen Punktsektion in r_i. Ihr Fehler ist daher e_i/n(R). Wenn L ein echter L ist und e≠0, gilt der Sekantenanteil des Nachweises §2: zwei verschiedene virtuelle Punkte, nicht beide gewöhnliche Basen auf L (sonst lägen beide auf der Geraden e₁ℓ₂−e₂ℓ₁=0 durch P*), daher mindestens zwei benötigte nicht-h_i-Basiskoeffizienten; wenn e-Rang2, alle drei. 

Die Restabbildung auf F² hat als Kern genau diejenigen projizierten Beziehungen, deren beide virtuelle R-Koeffizienten zulässig sind. Diese sind injektiv abbildbar in das direkte Produkt der beiden gewöhnlichen **kollinearen** Relationsräume der verlängerten Punktmengen (die Summen der R-Anteile müssen zusätzlich mit dem gegebenen gemeinsamen Punkt stimmen). Somit, wenn die jeweiligen verlängerten Mengen unter der RD-Mindeststütze bleiben, ist die Restabbildung injektiv, r≤2 (hier kann man r direkt als Rang der **pointwise projizierten** Defektkoeffizienten nehmen; ein globaler projizierter Rangausfall durch längere Punktrelationen wird nicht stillschweigend ausgeschlossen). In dieser Lage folgt wie in AK: **aktive echte Geraden außerhalb des Bündels durch R müssen Dreiecksseiten sein.** Im Rang1-Kern zwei reine Markierungsstellen, zwei gemischte Basen – gleiche Unverträglichkeit wie §2.2. Im Rang2-Kern eine reine Markierungsstelle, drei gemischte Basen. Der Fall L durch R oder e-Nichtinjektivität ist hier ausdrücklich nicht entschieden. Dies ist ein gemeinsames Lemma für beliebig viele Punkte auf zwei Geraden, kein Vierer- oder Fünferregister. Für fünf Nichtbogenpunkte mit 3+2 auf zwei Geraden (R nicht in K), C₁ keine Hesse-Gerade und C₂ nicht gewöhnlich, sind die verlängerten Stützen 4 bzw.3, beide unter RD-Mindeststütze; daher direkt e-injektiv. Dies liefert einen konkreten neuen Hebel für einen Teil der verbleibenden nichtbogigen Fünfpunktlagen, noch keinen vollständigen Ausschluss.

[N] `two_lines.py` kontrolliert an 300 tatsächlichen F₇-Relationensystemen von 3+2 Punkten auf zwei Geraden die Pole, die jeweiligen Residuen und das Verschwinden ihrer Summe (aus unabhängigen direkten Punktfasern). Beispiele mit Fehler-Rang0 **und** Fehler-Rang1 sind vorhanden; insbesondere ist die Behauptung ‘e=0 immer’ widerlegt. Diese Prüfung und die konische Sechspunkt-Gegenprobe zeigen beide, warum man die Rest-Injektivität als Voraussetzung behalten muss.

## 5. Offener Anschluss und Prüfumfang

[H] Erledigt unter den bisherigen Hesse-Eingängen: reine Defekte, vollständig kollineare Defekte beliebiger Stützzahl, alle bis vier Punkte (bisherige eigene Lieferungen), Fünferbögen mit projiziertem Defektrang2 (hier). Bei Fünferbögen ist kein Rang3 im H′+G-Anteil möglich. Der Rang-eins-Fünferbogen, in dem unter Umständen aktive tatsächliche reine Seiten verbleiben, ist nicht ausgeschlossen. AK reduziert ihn darauf, dass jede aktive echte Gerade eine der drei reinen Dreiecksseiten sein muss; andere echte Linien sind inaktiv und alle ihre projizierten Beiträge lokal rein (§2.2). Dies ist ein präziser neuer Anschluss für einen gemeinsamen Preis, besonders da tatsächliche reine Seiten bei Rang1 nicht mehr durch zwei Eckbedingungen allein fallen. Für Nichtbogenfünfer liefert ZG einen gemeinsamen Rest anstelle zweier unabhängiger kollinearer Rechnungen; Isolierung des Schnittpunktbüschels noch offen. Für längere Kegelschnittstützen trägt AK unter m+e≤9 und allgemeiner, wenn die Rest-Injektivität anderweitig nachgewiesen wird. Nicht richtig wäre „r≤2 für beliebige spannende K“; die explizite Sechspunkt-Gegenprobe zeigt schon bei glattem Kegelschnitt den Bruch.

[V] Der nächste Angriff kann entweder den Rang1-Fünferbogen mit ausschließlich inaktiven echten Nichtseiten behandeln (Rangpreis der reinen Seiten relativ zu den fünf physischen Stützen), oder die beiden Zweigeradenmomente und die höchstens drei echten Linien durch den Schnittpunkt (sofern dieser Hesse-Basis ist) koppeln. Eine allgemeine Typklassifikation von K mit mindestens sechs spannenden Punkten ist nicht erreicht. C+P* mit mehr als drei Punkten auf C wurde hier nicht ausgeschrieben; ZG beziehungsweise die residuale Gerade können dafür benutzt werden. 

Selbst hergeleitet: RK1–4, Grad-Injektivität und volle Punktrelation, AK einschließlich tangentialer Basisschnitte, projektive Rang-zwei-Klassifikation, B3-G-Graphdeterminant, Seitenpreis (P5), ZG. Selbst gerechnet: 48 Basistripel-Quartiken und 30 Vierkappen in Z[w], direkte projizierte Kernräume über F₄/F₇, tatsächliche Gale-parametrisierte Koniken über F₇/F₁₃, exakte Masken-Preisrelaxation, Zwei-Geraden-Test. Nur übernommen/gelesen: vollständige AF/U-Profilreduktion, Hesse-Normalform samt in früheren Berichten markierten Ü-Eingängen, die vorherigen Ausschlüsse V4/KL/ZP. Die neue Leistung ist keine vollständige Brent-Rekonstruktion, keine vollständige Suche über X_P und keine neue exakte Rangzahl. **Kein Lean ausgeführt.** Nur Lesezugriff auf GitHub. 

Prüfer: POSIX `sh run.sh` auch mit PYTHONSAFEPATH=1; Referenzen ohne Zeiten; SHA256SUMS. Gegenproben: nicht-injektiver Rest einer F₇-Sechserebene auf glattem Kegelschnitt; echte Zweigeradenrelationen mit nichtnulligem Schnittrest (separates kollineares Argument wäre falsch); reine Markierungszählung ohne zusätzliche Seitendefizite liefert zu kleine Preise 7/6. Die Maskenrechnung ist als notwendige Überapproximation ausdrücklich dokumentiert, keine Extrapolation aus F₇. Gegenlese besonders zu AK beim tangierenden Basispunkt und zur Preisformel (P5), einschließlich generischer Slot-Überabschätzungen, sinnvoll.
