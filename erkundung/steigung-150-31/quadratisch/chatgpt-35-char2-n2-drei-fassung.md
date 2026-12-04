Außerhalb der Stufen, ungeprüft, kein Status.

# C35 — Zweite Lesung der zusammengeführten Fassung A7, Charakteristik 2, N₂ = 3

## §0 Lesestand und Ergebnis

**hergeleitet (Prosa)** — A7 ist gegenüber A4–A6 erheblich verbessert, aber in §9.3(b) übernimmt die Fassung noch falsche Ordnungen aus A4 §2.1 und C33 §5.2; unten steht eine Ersatzrechnung, die den Teilfall mit Schranke 8 schließt.

**hergeleitet (Prosa)** — Die ergänzte Teilerklassifikation, Frobenius-Skalierung und die drei Abweichungen in §12 tragen; bei der Übertragung der Geradenschranke in A7 §6.5 auf den nichtkollinearen Jordanfall fehlt allerdings ein Schluss, den eine schwächere, erneut enumerierte Schranke ersetzt.

**hergeleitet (Prosa)** — Im Skript Teil E fehlt jeweils der maximal mögliche GCD-Grad, doch die ergänzte Aufzählung bleibt in allen sieben Unterfällen unter den Schwellen; die Voraussetzungen der drei Regeln T, E1, E2 sind in der untersuchten Implementierung zutreffend kodiert.

**offen** — Die Originaldatei des Skripts ist über die Repository-Schnittstelle lesbar und ihr SHA-256 stimmt, konnte jedoch nicht unverändert in die lokale Python-Umgebung übertragen werden; die eigene ergänzende Zählrechnung lief mit Exitcode 0, und für die vollständig konsolidierte Kette samt älteren Eingängen wird noch keine uneingeschränkte Freigabe beansprucht.

**übernommen (Quelle)** — Lesestand: `Justus42/matmul-rank-n2m`, Main-SHA `8e625ca278080b1a2dec43fde646e0c893d0805a` (Stand nach PR 471, für diese Lesung festgehalten). A7 = `claudecode-char2-r0-sieben-7.md`, A1 = `antigravity-char2-r0-sieben.md`, A2–A6 = entsprechende Dateien mit Suffix `-2` bis `-6`, C33 = `chatgpt-33-char2-n2-drei-lesung.md`; alle liegen unter `erkundung/steigung-150-31/quadratisch/`.

## §1 Zuerst die Fehler und die Reparatur von A7 §9.3(b)

### §1.1 Falsche Ordnungen (auch in der eigenen C33-Lesung)

**hergeleitet (Prosa)** — In diesem Abschnitt lasse ich die Striche an den Diagonalkoordinaten weg, also Z = Z′, X = X′, Y = Y′, und schreibe c = c₃. Die Ordnungen stehen stets in der Reihenfolge q₁ = [1:0:0], q₂ = [0:1:0], q₃ = [0:0:1].

**übernommen (Quelle)** — A4 §2, §2.1 Punkt 2, A7 §§4, 9.1 und 9.3: Im kollinearen Fall ist Y auf S nirgends null. C_{v₁} = YM₁, C_{v₂} = YM₂, C_{v₃} = YQ₃, C_{w₃} = YQ̃₃. M₁(q₂) = M₁(q₃) = 0, M₂(q₁) = M₂(q₃) = 0. Die beiden Grad-5-Minoren haben Ordnungen mindestens (3,2,2) und (2,3,2). Die Proportionalitätsrelation lautet c₁ M̃₁ + c₂ M̃₂ = 0; die beiden Minoren sind nicht gleichzeitig null.

**hergeleitet (Prosa)** — Für D = Z und Y | L₃ gilt Q₃ = YZ bis auf Skalar, den man in der Basiswahl absorbieren kann. Setze Q̃₃ = Z L̃₃, L̃₃ = uX + vY, u ≠ 0 wegen der Unabhängigkeit. Die beiden Quartiken sind

$$F=cM_1^2+\alpha Z^3Y,\qquad G=cM_2^2+\beta XYZ^2.\tag{35.1}$$

**hergeleitet (Prosa)** — A4 §2.1 nennt hier die Ordnungen (1,2,2) und (2,1,2); C33 §5.2 und A7 §9.3(b) verwenden sie weiter. Das ist nicht gerechtfertigt: M₁ kann einen Z²-Term, M₂ einen X²-Term haben. Bei q₁ ist F(q₁) = cM₁(q₁)², bei q₂ ist G(q₂) = cM₂(q₂)². Aus den zuvor genannten Nullstellen folgt lediglich

$$m(F)\ge (0,2,2),\qquad m(G)\ge (2,0,2).\tag{35.2}$$

**hergeleitet (Prosa)** — Die Zahl 16−2−2−4 = 8 der bisherigen teilerfremden Rechnung darf daher nicht unverändert verwendet werden. Bei (35.2) wäre die reine Schnittzahlgrenze 12; die Proportionalität muss zusätzlich eingehen. Dass ein bestimmter Koeffizient in einer Zufallsinstanz null ist, ersetzt diese zusätzliche Herleitung nicht.

### §1.2 Reparatur: die gekürzten Minoren

**hergeleitet (Prosa)** — Aus den Definitionen in A4 §2 erhält man exakt

$$\widetilde M_1=ZY N_1,\qquad \widetilde M_2=ZY N_2,$$
$$N_1=M_2\widetilde L_3+C_{w_2},\qquad N_2=M_1\widetilde L_3+C_{w_1}.\tag{35.3}$$

**hergeleitet (Prosa)** — Beide Nᵢ sind homogene Kubiken (gegebenenfalls null); c₁N₁+c₂N₂ = 0 und mindestens eine ist nicht null. Auf S außerhalb Z = 0 verschwinden beide. Insbesondere gelten N₂(q₂) = 0, weil M̃₂ in q₂ mindestens Ordnung 3 hat und ZY dort Ordnung 2. Da C_{w₂}(q₂) = 0 und L̃₃(q₂) = u ≠ 0, gilt N₁(q₂) = uM₂(q₂).

**hergeleitet (Prosa)** — Fall A: c₁ ≠ 0. Die Relation erzwingt N₁(q₂) = 0 (auch wenn c₂ = 0). Somit M₂(q₂) = 0 und

$$m(F)\ge(0,2,2),\qquad m(G)\ge(2,2,2).\tag{35.4}$$

**hergeleitet (Prosa)** — Die gemeinsame Teilerliste von F,G ist jetzt ohne die fehlerhaften Ordnungen zugänglich: ∂_X F = ∂_Z G = 0, ∂_Y F = αZ³, ∂_Z F = αZ²Y, ∂_X G = βYZ², ∂_Y G = βXZ². Ein gemeinsamer irreduzibler Faktor mit nichtverschwindender X-Ableitung müsste nach dem Ableitungslemma F mindestens doppelt teilen und daher Z teilen, Widerspruch. Bei nichtverschwindender Z-Ableitung muss er entsprechend Z teilen. Sind beide Ableitungen null, ist er Y (homogene Irreduzibilität über dem algebraischen Abschluss). Die Y-Potenz im GCD ist 0 oder 1, da die gemischten Terme Y genau einfach enthalten. Die Z-Potenz im GCD ist 0 oder 2: in G ist sie, falls positiv, genau 2, denn nach Abzug von Z² ist βXY plus ein Quadrat auf Z=0 nicht identisch null; in F ist sie dann mindestens 2. Folglich

$$\gcd(F,G)=Y^aZ^b,\quad a\in\{0,1\},\quad b\in\{0,2\}.\tag{35.5}$$

**hergeleitet (Prosa)** — Bézout wird erst nach Entfernung dieses GCD angewandt. Auf Y liegen keine Punkte von S; auf Z liegen höchstens 2 (A7 §6.2). Für a=b=0 gibt (35.4) die Schranke 16−4−4=8. Bei (a,b)=(1,0) haben die Kubiken F/Y, G/Y in q₂ jeweils mindestens Ordnung 1, in q₃ jeweils mindestens Ordnung 2: 9−1−4=4. Bei (0,2) gibt es höchstens 2+4=6, bei (1,2) höchstens 2+1=3. Die korrigierte Liste für diesen Unterfall lautet daher 8,4,6,3 (nicht 8,5,4,3); ihre Höchstzahl ist 8.

**hergeleitet (Prosa)** — Fall B: c₁ = 0, also c₂ ≠ 0. Hier ist N₂ identisch null, N₁ nicht null. C_{w₁} = M₁ L̃₃ hat in q₂ Ordnung mindestens 2, L̃₃(q₂) ≠ 0. Folglich hat M₁ dort mindestens Ordnung 2. Zusammen mit M₁(q₃)=0 gibt dies M₁ = Z(aZ+bY), denn die einzigen zulässigen quadratischen Monome sind Z² und ZY. Somit

$$F=Z^2\left(c(aZ+bY)^2+\alpha ZY\right).\tag{35.6}$$

**hergeleitet (Prosa)** — Der Klammerausdruck ist eine nichtnullige binäre Quadrik, deren gemischter Koeffizient α ≠ 0 ist. Außerhalb Z=0 und Y=0 liegen die Punkte von S auf höchstens zwei Geraden Z=sY mit s≠0. Für eine solche Gerade L gilt: Ist L kein Teiler von N₁, sind L,N₁ teilerfremd und tragen höchstens 3 gemeinsame Punkte. Ist L ein Teiler, gilt in der Karte Y=1 die Identität C_{w₂}(s,x,1)=M₂(s,x,1)(ux+v). Da C_{w₂}∈I₃* keinen X³-Term besitzt und u≠0 ist, hat M₂(s,x,1) Grad höchstens 1 in x. Die Gleichung G=0 wird dann zu c( a′x+b′ )²+βs²x=0, einer nichtnulligen Quadrik (linearer Koeffizient βs²≠0). Auf L liegen in diesem Fall höchstens 2 Punkte. In beiden Fällen höchstens 3 je Gerade.

**hergeleitet (Prosa)** — Zusammen mit der Koordinatenseitenschranke erhält man

$$|S|\le 2+2\cdot3=8<10\le |S|.\tag{35.7}$$

**hergeleitet (Prosa)** — Ergebnis §1: Der Unterfall Y′ | L₃ in A7 §9.3(b) hat eine eigenständige Reparatur für sämtliche Koeffizientenlagen. Der symmetrische Fall D=X′ folgt durch Vertauschung. Die vier alten Zahlen in Teil D des Skripts sollten nicht weiter als Ordnungsrechnung verwendet werden; stattdessen (35.4)–(35.7) eintragen. Das korrigiert ausdrücklich auch die eigene Rechnung in C33 §5.2.

## §2 Die sechs Befunde aus C33 §11

### §2.1 (i) Semilinearität und Hilfssatz 14b

**hergeleitet (Prosa)** — Über dem algebraischen Abschluss ist der Frobenius ein Automorphismus. Aus D(aw+bv)=aD(w)+bD(v) folgt E(aw+bv)=√aE(w)+√bE(v). Daher C_{aw+bv}=√a C_w+√b C_v. Dies ist semilinear, nicht linear. Die Relation c₁M̃₁+c₂M̃₂=0 ergibt deshalb die Richtung ℓ=c₂²ℓ₁+c₁²ℓ₂. A7 §3.3 verwendet diese Skalierung durchgehend richtig, insbesondere im Zähler L von ℓ und in K.

**hergeleitet (Prosa)** — Ist gcd(Q₃,Q̃₃)=1, erhält man aus C_v Q̃₃=Q₃ C_w die Gleichungen C_v=P Q₃ und C_w=P Q̃₃ mit einer Linearform P. P ist nicht null und nicht proportional zu L₁₂: Andernfalls wäre eine nichttriviale Kombination der sechs unabhängigen Kubiken des H₇/⟨w*⟩-Raums null. Die beiden unabhängigen Richtungen P und L₁₂ liefern Funktionale aus span{λ₀,λ₁,λ₂}, die beide den zweidimensionalen Raum span{h_{Q₃},h_{Q̃₃}} annullieren. Der Annullator hat Dimension 1. Wegen des Frobenius bleiben die beiden Richtungsklassen unabhängig; das widerspricht r_λ=3. Nachgerechnet, (i) eingearbeitet.

### §2.2 (ii) Die vollständige Teilerliste, A7 §§3.6–3.7, 5

**hergeleitet (Prosa)** — Für einen irreduziblen homogenen Faktor F einer Kurve Φ mit ∂_xΦ=0 gilt: Ist ∂_xF≠0, muss die F-Ordnung von Φ gerade sein, sonst ergäbe die Ableitung einen Widerspruch modulo F. Daher F² | Φ. Ist außerdem ∂_yΦ nicht null, folgt F² | ∂_yΦ. Ist ∂_xF=∂_yF=0, enthält F nur gerade Exponenten von x,y. Bei geradem Gesamtgrad ist es ein Quadrat, bei ungeradem enthält es die dritte Variable als Faktor. Ein irreduzibler Faktor mit zwei verschwindenden partiellen Ableitungen ist somit die dritte Koordinatenvariable. Diese Folgerung verlangt den algebraischen Abschluss (Perfektheit), der im ganzen Argument bereits benutzt wird.

**hergeleitet (Prosa)** — Diagonal: Eine reduzible Quadrik in I₂*=span{XY,YZ,XZ} hat zwei lineare Faktoren mit disjunkten Variablenträgern, da die drei Quadratkoeffizienten verschwinden. Einer der Faktoren ist eine Koordinatenvariable. Der andere liegt in der Spanne der übrigen beiden. Das liefert exakt die drei Seiten und die drei Scharen L_{qᵢ}. Insbesondere Q₃=Y(aX+bZ), ab≠0, ist möglich; die Gerade durch q₃ ist kein neuer unabhängiger höhergradiger Typ. Jordan: Für Q=pXY+qYZ+rX² ergibt q=0 die Faktoren X und pY+rX; für q≠0,r=0 ergeben sich Y und pX+qZ; bei qr≠0 ist die Z-lineare Quadrik irreduzibel, da Y den konstanten Term pXY+rX² nicht teilt. Damit ist auch L_{q₂}=Z (s=0) eingeschlossen.

**hergeleitet (Prosa)** — Für Φ̂₂ im diagonalen Fall: Wenn ∂_X F≠0, dann F² | Φ̂₂ und F | Q₃ (sowie F | M₁ im kollinearen Fall). Bei ∂_X F=0 ist der X-Grad wegen m₂(Φ̂₂)≥3 und Gesamtgrad 5 höchstens 2; bei Φ̃₂ wegen m₂≥4 und Gesamtgrad 6 ebenfalls. Also F = X²A(Z,Y)+B(Z,Y). Für A=0 erhält man nur binäre Linearformen, für A≠0 den Typ F₂ und m₂(F)=deg F−2. Ein solcher irreduzibler F₂ kann Φ̂₃ bzw. Φ̃₃ nicht teilen: ∂_Z F₂≠0 (sonst wäre F₂=Y), also müsste F₂ die Quadrik Q₃ teilen. Der X²-Anteil ist aber in I₂* nicht vorhanden. Dasselbe mit vertauschten X,Z ergibt F₃.

**hergeleitet (Prosa)** — Jordan: Für Φ₂ ist die Y-Ableitung null; m₂≥3 bzw.4 beschränkt den Y-Grad auf 2. Für Φ₃ ist die Z-Ableitung null. In der Karte Z=1 erzwingen w₁≥5 bzw.6 die gewöhnliche Ordnung mindestens 3; daraus folgt Z-Grad ≤2, unter Benutzung des geraden Z-Exponenten. Die Klassen A=Y²A′(Z,X)+B′(Z,X) und B=Z²A′(X,Y)+B′(X,Y) haben daher die angegebenen Ordnungen m₂=k−2 bzw. w₁∈[k−2,2(k−2)]. Die Gegenkurve ist jeweils teilerfremd zum irreduziblen Faktor: Sonst würde die nichtverschwindende andere Ableitung einen Faktor von Q₃ liefern, dessen Y- bzw. Z-Grad höchstens 1 ist. Bei Typ B ist diese Aussage für Y als mögliche weitere verschwindende Ableitung ebenso durch §3.6 abgesichert; die einzige Variable, die bei zwei verschwindenden Ableitungen verbleibt, widerspricht dem nichtnulligen quadratischen Variablenanteil.

**hergeleitet (Prosa)** — Gerade durch q₃, Q₃=YL: Teilte L beide Vergleichskurven, ergäbe sich im kollinearen Fall L | M₁,M₂ und damit Q₃ als gemeinsamer Teiler der drei Kubiken. Im nichtkollinearen Fall teilen L die beiden Kubiken C_{v₁}, C_{v₂}; ihre quadratischen Quotienten haben am jeweils anderen Eigenpunkt eine doppelte und am ersten eine einfache Nullstelle. Da L weder q₁ noch q₂ trifft, muss Y jeden Quotienten teilen (Schnittzahl mindestens 3 gegen Grad 2 auf Y=0, falls nicht teilbar). Auch hier greift der gemeinsame Quadrikteiler. Diese Begründung aus A7 §5 trägt für die diagonale Schar q₃. Die Aussage „genau eine Klasse“ ist als Klassifikation mit Vorrang der allgemeinen, teilerfremden Klasse zu lesen; eine grobe Überdeckung der Klassen bei der Aufzählung ist unschädlich.

**hergeleitet (Prosa)** — Ergebnis (ii): Die Liste in A7 §5 ist vollständig hinsichtlich möglicher Faktoren der beiden Vergleichskurven, und die neuen Klassen sind in build_atoms vorhanden. Davon zu unterscheiden sind die jeweiligen Punktschranken; eine fehlende Begründung zu L_{q₁} im nichtkollinearen Jordanfall folgt in §4 dieses Berichts.

### §2.3 (iii) Irreduzible gemeinsame Kubiken und die Wahl der Gegenkurve

**hergeleitet (Prosa)** — Diagonal D=Z′, P=Y′L_P: K₃=c₃Y′L_P²+LZ′². Ist K₃ irreduzibel, hat er in q₃ mindestens Ordnung 2, an q₁,q₂ jeweils höchstens 1 (sonst schneidet eine Verbindungsgerade mit q₃ mindestens viermal). Bei K₃ | N=M̃ᵢ/Z′ scheidet der Ordnungsvektor (3,1,1) aus; (2,2,1) erzwingt den Kofaktor Y′ und q₁,q₂∈K₃. Dann ist L proportional zu X′ und ∂_{X′}K₃≠0. Weil ∂_{X′}Φ̂₂=0, würde Teilbarkeit K₃² | Φ̂₂ erzwingen, unmöglich bei Grad 6>5. Daher Schnittzahl 15−1−3−4=7. A7 §9.3(a) hat die in A4 fehlerhafte Wahl Φ̂₃ durch Φ̂₂ ersetzt. Auf Z′=0 ist K₃=c₃Y′L_P², dessen Nullstellen für irreduzibles K₃ außerhalb der Eigenpunkte nicht auftreten; auch dieser nötige Randpunktabzug ist in A7 ergänzt.

**hergeleitet (Prosa)** — Bei K₃ reduzibel, L=aL_P und Z′∤L_P: K₃=L_P(c₃Y′L_P+aZ′²). Der Kegelschnitt ist irreduzibel (nichtnulliger X′-Koeffizient von L_P; die beiden nichtverschwindenden partiellen Ableitungen des Kegelschnitts können nicht gemeinsam an einem seiner Punkte verschwinden). Wegen seiner X′-Ableitung und Q₃=Z′L₃ teilt er Φ̂₂ nicht. Bézout gibt 10−3−2=5. Für L_P≤3 Punkte folgt ≤8. Falls Z′|L_P, verbleiben eine Seite (≤2) und eine Gerade (≤5): falls diese beide Vergleichskurven teilt, ist sie ein Faktor von Q₃ mit noch besserer Geradenschranke; sonst ist die andere Vergleichskurve zulässig. Dies prüft die in C33 genannte Reparatur, nicht die ursprüngliche pauschale Wahl von N.

**hergeleitet (Prosa)** — Jordan D=Y, X|P: K₃=XL_P²+(aZ+bY)Y². Bei irreduziblem K₃|N und b≠0 verhindert ∂_Y K₃=bY²≠0 die Teilbarkeit von Φ̂₂ (Grad 6>5 für das Quadrat). Bei b=0 verhindert ∂_Z K₃≠0 die Teilbarkeit von Φ̂₃. Gewichtete Schnittzahlabzüge ≥⌈3·3/2⌉ bzw. ⌈3·5/2⌉ geben 10 bzw. 7. A7 §9.4 hat die beiden Fälle mit richtigen Gegenkurven eingetragen. Bei Y|L_P liegt eine wiederholte Seite vor, deren Punkte separat gezählt werden; sie ist nicht als teilerfremder Faktor zu behandeln.

**hergeleitet (Prosa)** — Die K₂-Rechnung in A7 §9.2 verwendet für einen irreduziblen Kegelschnitt ebenfalls eine passende verschwindende Ableitung. Hier reicht die Gradschranke alleine nicht (2·2=4); zusätzlich ist die betreffende Quartik kein Quadrat wegen ihrer nichtnulligen gemischten Ableitung α oder β mal dem Quadrat von L₃. Teilbarkeit durch den Kegelschnitt müsste sein Quadrat vom Grad 4 ergeben und damit alle Ableitungen verschwinden lassen. Bei einer reduzierten Geraden≠Y′, die beide Quartiken teilt, folgt sie als Faktor von Q₃ und teilt die Quotienten M₁,M₂; der gemeinsame Quadrikteiler ist ausgeschlossen. Damit trägt auch diese Auslegung der kurzen Begründung in §9.2.

**hergeleitet (Prosa)** — Ergebnis (iii): Die zwei ursprünglichen Kubiklücken sind repariert. Eine pauschale Aussage „vor jeder Bézout-Anwendung“ ist erst mit der Korrektur von §9.3(b), der Vervollständigung der Skript-GCD-Grade und dem unten genannten nichtkollinearen Jordan-Zusatz gerechtfertigt. In den übrigen nachgerechneten Kubikzweigen verwende ich ausschließlich das jeweils teilerfremde Paar.

### §2.4 (iv) Reduzible binäre Kubik

**hergeleitet (Prosa)** — Jordan, a=0: K₃=XL_P(X,Y)²+bY³ ist eine binäre Kubik; über dem algebraischen Abschluss ist sie ein Produkt von höchstens drei verschiedenen Geraden durch q₁, mit Vielfachheiten. X trägt 0 Punkte, Y≤2, jede übrige Gerade≤3 im kollinearen Fall. Also ≤9<11, auch wenn ein Faktor mehrfach vorkommt. Ist a≠0, ist K₃ linear in Z und reduzibel genau wenn Y|L_P, weil der Z-Koeffizient aY² lautet; dann K₃=Y²(aZ+bY+c²X), mit höchstens 2+5=7 Punkten. Bei Teilbarkeit der letzten Geraden in beiden Vergleichskurven kann man die L_{q₂}-Schranke verwenden. A7 §9.4 enthält beide Fälle. Nachgerechnet, (iv) korrekt eingearbeitet.

### §2.5 (v) Mehrfachfaktoren und Reservebuchhaltung

**hergeleitet (Prosa)** — Für G=gcd(M̃₁,M̃₂) sind die Restkurven A=M̃₁/G und B=M̃₂/G teilerfremd. Bei den gegebenen unteren Ordnungen a_q,b_q gilt für Punkte außerhalb von G

$$\mathrm{off}_G\le (5-d)^2-\sum_q I_q,
\quad I_q\ge (a_q-m_q(G))_+(b_q-m_q(G))_+,$$

$$|S|\le \mathrm{off}_G+\sum_{F\ \mathrm{verschieden}}\mathrm{on}(F).\tag{35.8}$$

**hergeleitet (Prosa)** — In der gewichteten Jordan-Karte ist der entsprechende Term ⌈(a_q−w_q(G))₊(b_q−w_q(G))₊/2⌉. Bei der Faktorsumme zählen Vielfachheiten nur in den Ordnungen von G, nicht erneut als Punkte. Verschiedene Komponenten können natürlich denselben S-Punkt enthalten, also ist die Summe eine obere Schranke, keine exakte disjunkte Zerlegung. Diese geringfügige sprachliche Präzisierung zu A7 §7.1 ändert die Rechnung nicht.

**hergeleitet (Prosa)** — Die Reserven in p* sind sauber getrennt: p* liegt nicht in S′; seine Multiplizität im GCD verringert Restordnungen in den Restschnittzahlen, und auf einer Komponente liefert p* eine eigene, zulässige Schnittzahl mit der Vergleichskurve. Insbesondere ist kein globaler Zuschlag 2m_p(G)−1 ein zweites Mal abzuziehen. Die neue Summenrechnung ist in dieser Hinsicht sicherer als die ursprüngliche Mittelwertrechnung in C33 §8.2. Bei einem allgemeinen Produkt G_a gilt Σ_F min(B₂(F),B₃(F))≤min(B₂(G_a),B₃(G_a)) mit additiver, vor der abschließenden Ganzzahlrundung rationaler gewichteter Schnittzahl. Auch dies ist korrekt.

**hergeleitet (Prosa)** — Ergebnis (v): korrekt eingearbeitet. Für Teil E muss der maximale GCD-Grad getrennt behandelt werden; das ist keine doppelte Reserve, sondern eine Vollständigkeitsfrage der Aufzählung (§5).

### §2.6 (vi) Restquotienten an aktiven Seiten

**hergeleitet (Prosa)** — Eine aktive Seite Z′ trägt mindestens einen Punkt von S zusätzlich zu q₂,q₃. Die Schnittzahl 3+2=5 (kollinear) bzw.4+2=6 (nichtkollinear) schöpft bereits den gesamten Grad der ersten Vergleichskurve aus. Damit muss Z′ diese Kurve teilen. Analog X′ die zweite und im Jordanfall Y die zweite, weil die gewichtete Schnittzahl mit Y mindestens 5 bzw.6 ist. Es darf danach auf jeder anderen Komponente, die nicht zu den entfernten Seiten gehört, die Quotientenkurve benutzt werden, sofern diese Komponente die Vergleichskurve nicht teilt. Für F₂,F₃ (bzw. A,B) ist die jeweils andere Kurve die richtige; für allgemeine Faktoren sind beide zulässig. Für die alten linearen Faktoren und Q₃ bleiben die separat hergeleiteten Punktschranken bestehen. A7 §§6.2, 8.5–8.6, 11.2 und evaluate setzen diese Trennung um.

**hergeleitet (Prosa)** — Ergebnis (vi): Die frühere Lücke einer pauschalen Quotienten-Anwendung ist damit in den Sonderregeln beseitigt. Die Einschränkung bei Jordan L_{q₁} außerhalb der kollinearen Lage ist in §4 separat behandelt.

## §3 Die drei Abweichungen in A7 §12

### §3.1 Kollinearer Zweiseitenfall: 4 statt 3

**hergeleitet (Prosa)** — Die Rechnung aus A7 §8.6 ist richtig. G=X′Z′G″, deg G″=2; beide Seiten sind aktiv. Im Entartungszweig Z′² | Φ̂₂ hat Φ̂₂/Z′² Grad 3 und garantierte Ordnungen (1,1,0), nicht (1,2,0). Der Rest hat m₁,m₂≥1, sodass der zulässige Vergleich (bei Teilerfremdheit) 3·2−1−1=4 liefert. Die von C33 §6.3 genannte Zahl 3 folgt daraus nicht. Alternativ hat Φ̂₃/(X′Z′²) Grad 2 und in q₁ mindestens Ordnung 2, daher 2·2−2=2, soweit dieser Vergleich teilerfremd ist.

**hergeleitet (Prosa)** — Die Restgeraden und nichtallgemeinen Quadriken müssen weiterhin einzeln nach ihren Klassen gezählt werden (A7 §8.5). Es reicht im Zweiseitenfall der Wert 4; der gesamte Grenzfall hat dann höchstens 1+2+2+4=9<10. Die Zahl 4 ist also die richtige garantierte Zwischenzahl aus dem angegebenen ersten Quotienten. Die alternative Zahl 2 ist kein pauschaler Vergleich für alle Komponenten.

### §3.2 Satz 17, D=Z′, c₁c₂≠0, Z′∤P: Schwelle 8

**hergeleitet (Prosa)** — Nach der korrigierten semilinearen Skalierung und der Zusatznullstelle aus 16a ist D(p*)≠0. K=c₃P²+LY′Z′², N₃=M̃₁/(Z′Y′) haben mindestens Ordnungen (0,2,2,1) und (2,1,1,1). Für N₃ ist der gemeinsame Nullstellenabzug in q₂ wichtig: Proportionalität liefert vor dem Kürzen mindestens (3,3,2,1), und Z′Y′ hat Ordnungen (1,2,1,0). Damit erhält man tatsächlich (2,1,1,1). Auf Z′ liegen höchstens 1 Punkt, weil diese Seite beide Q-Quadriken teilt. Sie liegt außerhalb des GCD(K,N₃), wenn Z′∤P.

**hergeleitet (Prosa)** — Bei teilerfremdem K,N₃ ergibt sich für den außerhalb der Seite gezählten Anteil 4·3−2−2−1=7, zuzüglich des einen möglichen Punktes auf Z′ also 8. Das ist bereits bei GCD-Grad 0 die von A7 genannte Höchstzahl. Die 7 in C33 §7.3 ist eine Grenze für die außerhalb der Seite gezählten Punkte, keine hinreichend dokumentierte Gesamtschranke. Die eigene ergänzte Aufzählung in §5 liefert für die beiden möglichen Lagen von p* dieselbe Höchstzahl 8. Damit ist der zulässige Maximalwert 8 erreicht (bei erforderlicher Mindestzahl 9); „scharf“ bedeutet hier lediglich, dass die verwendeten Zahlenfilter keine kleinere obere Schranke liefern, nicht dass ein tatsächliches geometrisches Modell mit acht Punkten existiert.

### §3.3 Nichtkollineare Gerade durch q₃

**hergeleitet (Prosa)** — Sei L=aX′+bZ′, ab≠0. Wenn L∤Q₃, verhindert die nichtnullige X′- bzw. Z′-Ableitung die Teilbarkeit beider Vergleichskurven. Die beiden Kurven haben Grad 6, Ordnung mindestens 2 in q₃ und mindestens 2 in p*; L trifft q₁,q₂ nicht. Also on(L)≤6−2−2m_p(L)=4−2m_p(L). Bei L | Q₃ muss Q₃=Y′L gelten, und Q₃(p*)=0, Y′(p*)≠0 liefert p*∈L. L kann nicht beide Kurven teilen (§2.2), sodass in diesem Fall ≤2 gilt. A7 §§5,6.4,12 unterscheidet zu Recht diese beiden Fälle. C33s 2 bezog sich auf den tatsächlichen Faktor von Q₃, nicht auf eine beliebige Gerade durch q₃. In build_atoms ist die allgemeine Gerade mit m_p=0 und Grenze 4 und die Verbindungsgerade q₃p* mit m_p=1 und Grenze 2 vorhanden.

## §4 Die Geradenrechnung, inklusive einer Präzisierung im nichtkollinearen Jordanfall

### §4.1 Seiten und L_{q₂}, L_{q₁} (diagonal)

**hergeleitet (Prosa)** — Auf Z′=0 ist Q* proportional zum ersten Einheitsvektor und C_u=(μ+1)X′Y′(e′₀₁X′+e′₀₂Y′). Die Faserrelation zwischen Richtung 2 und 3 führt nach Entfernung der nichtnulligen Faktoren zu c₃(e′₀₁X′+e′₀₂Y′)²+βe′₀₂(v₃)² X′Y′=0. Für beide Basisvektoren v^(1),v^(2) können diese Quadriken nicht identisch verschwinden, falls die Seite einen S-Punkt trägt: Sonst sind die Kubiken der Richtungen 2 und 3 dort null, die der Richtung 1 ebenfalls wegen ℓ₁=0, entgegen Satz 8(3). Eine nichtnullige homogene binäre Quadrik trägt höchstens 2 projektive Punkte. In nichtkollinearer Lage mit p* auf der Seite ist dieser eine der Nullstellen (Hilfssatz 16a); also höchstens 1 weiterer S′-Punkt. Bei gemeinsamer Teilbarkeit beider Q-Quadriken entfällt der gemischte Term, und die binäre Form ist ein Quadrat einer Linearform, also höchstens eine Nullstelle. Für X′=0 symmetrisch. Im Jordanfall auf Y=0 erhält man C_u=X²(e₂₀Z+e₂₁X), entsprechend dieselbe Rechnung mit αZX als gemischtem Term. A7 §§3.5,6.2: nachgerechnet.

**hergeleitet (Prosa)** — Für eine Gerade L=Z′+sY′, s≠0, durch q₂ ist in der Karte Y′=1 die Einschränkung jeder Q-Quadrik höchstens linear in x=X′/Y′. Falls eine der beiden ersten Vergleichskurven L nicht enthält, folgt ≤2−m_p aus ihren Ordnungen in q₂,p*. Sonst liefern die Minoren die Identität C_{v₂}|L·Q̃₃|L=Q₃|L·C_{w₂}|L; dabei ist im kollinearen Fall Y′=1. Sind die beiden eingeschränkten Q-Polynome nicht proportional, sind sie teilerfremd, mindestens eines hat Grad 1 und beide sind nicht null. Die gemeinsamen Quotienten haben Grad≤1, denn die eingeschränkten Kubiken haben wegen fehlenden X′³-Terms Grad≤2. Die Gleichung für Richtung 2 wird zu c₃(ax+b)²+βx=0, die wegen β≠0 nicht identisch null ist. Wenn p*∈L, ist p* aufgrund Q̃₃(p*)≠0 ebenfalls eine Lösung, daher höchstens 2−m_p(L). Nullpolynome und zwei nichtnullige konstante Q-Einschränkungen sind im proportionalen, nicht im unabhängigen Zweig zu behandeln. Dies ist die Korrektur aus C33 §8.1.

**hergeleitet (Prosa)** — Im proportionalen Zweig existiert ein nichtnulliger v₀ mit Q₀=cX′L und L | C_{v₀,1},C_{v₀,3}. Falls C_{v₀,2} nicht durch L teilbar ist, liefert seine Restriktion Grad≤2, bei p*∈L zusätzlich eine Nullstelle p* (Q₀(p*)=0 und die Faserrelation). Falls alle drei Kubiken L enthalten, hat man C_{v₀,2}=LX′(aX′+bY′), C_{v₀,1}=L(uX′Y′+vY′Z′+wX′Z′). Die beiden Gleichungen außerhalb L∪{X′=0} lauten nach Division durch L²X′²:

$$c_3(aX'+bY')^2+\beta c^2 X'Y'=0,$$
$$c_3((vt+w)Z'+utX')^2+\alpha c^2t Z'X'=0\quad (Y'=tX').\tag{35.9}$$

**hergeleitet (Prosa)** — Die erste ist eine nichtnullige binäre Quadrik, also höchstens zwei Geraden mit t≠0; die zweite ist auf jeder nichtnullig (gemischter Koeffizient αc²t≠0), daher höchstens zwei Punkte. Das ergibt ≤4 außerhalb L und der Seite, ≤2 auf der Seite, ≤4 auf L über die nichtteilbare Vergleichskurve derjenigen Basisquadrik, die L nicht enthält. Kollinear bei |S|=11: 4+2+4=10. Nichtkollinear bei |S′|≥10: je nach Lage von p* geht eine Nullstelle auf einer der drei Teilmengen verloren, also 3+2+4, 4+2+3 oder 4+1+4, jeweils 9. Wenn p* auf L liegt, ist Q₀(p*)=0, also v₀ proportional v^(2), sodass Q̃₃ nicht durch L teilbar ist. Diese Unterscheidung vermeidet das Abziehen einer Nullstelle, die in der betreffenden Vergleichskurve nicht vorhanden wäre.

**hergeleitet (Prosa)** — Bei q₃∈P₁ gilt die Faserbedingung ν₀ e′₀₂(v₀,2)²+ν₁ e′₁₂(v₀,2)²=0 mit (ν₀,ν₁)≠(0,0). Koeffizientenvergleich liefert e′₀₂=s b/(μ+1), e′₁₂=0. Also b=0 oder ν₀=0. Bei b=0 bleibt außerhalb X′=0 nur eine Gerade der ersten Quadrik: 2+2+4=8. Bei ν₀=0 erzwingt die Richtung 1 e′₁₂=s v/μ=0, daher X′|uX′Y′+vY′Z′+wX′Z′. Dann ist Q₀=cX′L gemeinsamer Quadrikteiler der drei Kubiken; §2.1 liefert den r_λ-Widerspruch. Hier ist die Quadrierung der Koeffizienten wesentlich, ändert aber nicht die Alternative b=0 oder ν₀=0. Die spiegelbildliche Gerade L_{q₁} folgt durch Vertauschung. A7 §6.3: der zuvor nur übernommene Restriktionsschritt ist in diesen Lagen nachgerechnet.

### §4.2 Jordan, L_{q₂}

**hergeleitet (Prosa)** — Für L=Z+sX gilt die gleiche Restriktionsrechnung in der Karte X=1, ausdrücklich auch s=0. Im proportionalen Zweig ist Q₀=cYL, C_{v₀,2}=LY L₂(X,Y), C_{v₀,1}=L(uXY+vYZ+wX²), mit den Ordnungen aus A7 §4. Die erste Restgleichung ist L₂²+γc²XY=0, die zweite auf Y=tX ist (vtZ+(ut+w)X)²+αc²t²ZX=0. Beide nichtnullig durch den gemischten Koeffizienten. Also höchstens 4 außerhalb L∪Y, 2 auf Y und 4 auf L im kollinearen Fall; nichtkollinear 9 statt 10 durch p*. Der Fall nicht identisch verschwindender Restkubik auf L gibt direkt 2−m_p(L). Keine neue Einschränkung für s=0 nötig. Nachgerechnet.

### §4.3 Jordan, L_{q₁}: die nichtkollineare Übertragung ist nicht wörtlich zulässig

**hergeleitet (Prosa)** — Sei L=aY+bX, ab≠0. Im kollinearen Fall hat L Gewicht 1, Q₃=X·L falls L die erste Kurve teilt, und gemeinsames Teilen beider Vergleichskurven würde L|M₁,M₂ ergeben. Weil C_{v₁}=XM₁ und C_{v₂}=XM₂, wäre Q₃ der gemeinsame Quadrikteiler aller drei Kubiken. Somit trägt die Schranke max(5−⌈3/2⌉,5−⌈5/2⌉)=3 in A7 §6.5 (kollinear).

**hergeleitet (Prosa)** — Nichtkollinear ist diese Begründung aus A5 §2.1 nicht automatisch übertragbar: Dort sind C_{v₁}, C_{v₂} nicht von vornherein durch X teilbar. Aus L | Φ̃₂,Φ̃₃ erhält man L | C_{v₁},C_{v₂}, Q₃=X L, aber die zweite Teilbarkeit durch X ist für C_{v₂} nicht bereits aus den Ordnungen ersichtlich. Ein Beispiel auf Polynomebene ist L=X+Y, Q₃=XL, C_{v₁}=XZL, C_{v₂}=YZL, C_{v₃}=X²L. Diese Kubiken liegen in I₃*, haben die erforderlichen Eigenpunktordnungen, beide Vergleichskurven haben den Faktor L², aber Q₃ teilt C_{v₂} nicht. Wähle p*=[1:1:1], dann verschwinden alle diese Kubiken in p* und Q₃(p*)=0. Dies ist nur ein Gegenbeispiel zur unmittelbaren Teilbarkeitsfolgerung aus den Polynomformen und Ordnungen; keine Konfiguration von U₀ oder eines vollständigen Tensorverfahrens. A6 §3.3 und C33 §8.1 hatten an dieser Stelle zu knapp auf die kollineare Rechnung verwiesen.

**hergeleitet (Prosa)** — Für die Zählung genügt folgende sichere Ersatzschranke. Falls L∤Q₃, folgt L∤Φ̃₂ aus ∂_Y L≠0 und dem Ableitungslemma; also ≤4−2m_p(L) durch gewichtete Schnittzahl. Falls L|Q₃, dann p*∈L, denn X(p*)≠0. Q̃₃(p*)≠0, somit L∤Q̃₃. Für die Vergleichskurve des anderen Basisvektors Φ̃₂^(1)=C_{w₁}²+αZX Q̃₃² gilt ∂_YΦ̃₂^(1)=0. L kann sie nicht teilen, weil dann L² | Φ̃₂^(1) und L|Q̃₃ folgten. In q₁ hat diese Kurve Gewicht mindestens 4; in p* hat sie eine Nullstelle nach Hilfssatz 16a. Deshalb

$$\mathrm{on}(L)\le6-\lceil4\cdot1/2\rceil-1=3\qquad(L=q_1p^*).\tag{35.10}$$

**hergeleitet (Prosa)** — Die Ersatzschranke 3 betrifft nur die eindeutige Gerade q₁p* (sofern sie nicht Y ist). Alle übrigen Schranken in A7 bleiben unverändert. Damit kann die problematische Behauptung des gemeinsamen Quadrikteiler-Widerspruchs im nichtkollinearen Fall für die vorliegende Zählung entfallen. In der eigenen Aufzählung von Teil C für beide nichtkollinearen Jordan-Lagen ändern sich die Maxima [8,8,7,8,9] bei Erhöhung dieser einzigen Punktzahl von 2 auf 3 nicht (§5.4). Auch die sieben Teil-E-Fälle bleiben unter der jeweiligen Grenze. Es handelt sich somit um eine lokale Reparatur ohne neue geometrische Voraussetzung.

## §5 Skript, Vollständigkeit und Sonderregeln

### §5.1 Originalskript und Hash

**übernommen (Quelle)** — A7 §13 meldet für `claudecode-char2-r0-sieben-7-pruefung.py` den Befehl `python3 -I -B claudecode-char2-r0-sieben-7-pruefung.py`, Exitcode 0, Python 3.13.18, Laufzeit 0,2 s und insgesamt 4010 Konfigurationen in Teil C. Diese Angaben stammen aus der Quelle, nicht aus meinem Originallauf.

**hergeleitet (Prosa)** — Das Originalskript wurde am genannten Commit über die GitHub-Dateischnittstelle gelesen, einschließlich build_atoms, off_bound, residual_lines_ok, generic_blocks, evaluate, enumerate_case, special_rules und part_e. Die unabhängig aus den Base64-dekodierten GitHub-Bytes berechnete SHA-256 ist `c7abcf129e8c24c73e6349bc484c4a1e26f34a8680a9423ae6db9a7904cc3a15` (37 301 Bytes; Git-Blob `073eb44df818ff6c62fb2e4fc3dad96843ec689e`), identisch mit A7. Der Hashalgorithmus wurde zusätzlich am bekannten SHA-256-Vektor für `abc` kontrolliert. Für die unveränderte Übertragung des Originalskripts in die lokale Umgebung schlug der direkte Abruf fehl (DNS/Netzwerkzugriff; auch der Abruf der exakten Raw-URL war nicht zugänglich). Kein eigener Exitcode des Originals liegt vor. Ich habe stattdessen die unten vollständig dokumentierte ergänzende Rechnung ausgeführt.

### §5.2 Stichproben der drei Regeln T, E1, E2

**hergeleitet (Prosa)** — Regel T in special_rules: Zunächst werden RAW, kind≠diag, q3_in_P1=false und d≠4 ausgeschlossen. Keine aktive Seite und (m₁,m₂,m₃)=(2,2,1) erzwingen bei Restgrad 1 A=X′, B=Z′, denn die erforderlichen Restordnungen sind A(q₁)≥1,A(q₃)≥1 und B(q₂)≥1,B(q₃)≥1. Diese beiden Geraden sind eindeutig. In q₃ ist G glatt. Schreibe C_u in der Karte Y′=1: der lineare Teil ist (μ+1)e′₀₂ X′+μ e′₁₂ Z′. Die Faserbedingung ν₀ e′₀₂²+ν₁ e′₁₂²=0 macht ihn proportional zu L_ν=(μ+1)√ν₁ X′+μ√ν₀ Z′. Da Q₃,Q̃₃ in q₃ verschwinden, sind die führenden Quadriken der beiden Minoren durch L_ν teilbar. Weil X′ und Z′ teilerfremd sind, hat G den linearen Teil proportional zu L_ν. Die lokale erste Vergleichskurve hat Tangentialkegel L_ν² oder Ordnung≥3; der gemischte Term enthält Q₃² und Z′ (mindestens Ordnung 3). Für die zweite gilt das symmetrisch. Der einzige durch q₃ gehende Faktor des GCD hat daher lokale Schnittzahl mindestens 3 statt 2, sofern die gewählte Vergleichskurve teilerfremd ist. evaluate(tangent=True) zieht eine Einheit nur beim allgemeinen Block oder beim F₂/F₃-Typ mit q₃-Ordnung 1 ab; bei keiner passenden Komponente liefert es None. Wegen m₃(G)=1 gibt es höchstens eine solche Komponente. Damit wird kein zweiter Tangentenabzug fingiert. Regel T trägt, auch bei Anwendung in nichtkollinearer Lage, wenn ihre Voraussetzungen tatsächlich erfüllt sind.

**hergeleitet (Prosa)** — E1: Genau eine aktive Seite; für Z′ fordert der Code m₃=1 und m₂=2. Die Restgerade B muss durch q₂,q₃ gehen, also B=Z′; M̃₂=Z′²G′ mit G′(q₃)≠0. Aus der führenden Quadrik folgt L_ν∥Z′, also ν₁=0 und e′₀₂(v₂)=0. Die Seitenquadrik wird zu X′(c₃e′₀₁(v₂)²X′+βe′₀₂(v₃)²Y′)=0. Da X′≠0 auf der betrachteten Seite außerhalb der Eigenpunkte, ist entweder der lineare Faktor nicht null (≤1 Punkt; bei p* auf der Seite ist dieser bereits eine Nullstelle, also 0 weitere) oder beide Koeffizienten sind null, was Z′|C_{v₂},Q₃ ergibt. Die aktive Seite liefert Z′|C_{v₁} (bzw. Z′|M₁), somit Z′² teilt beide Vergleichskurven. Der Code berechnet beide Alternativen, nimmt deren Maximum, und verwendet im zweiten Zweig die jeweiligen Gegenkurven mit abgezogenen Seitenpotenzen. Andere alte Faktoren behalten ihre eigene Grenze. Die spiegelbildliche Bedingung m₁=2 für X′ ist richtig. E1 verwendet m_p(G) nicht als zusätzliche, unzulässige Nullstellenannahme.

**hergeleitet (Prosa)** — E2: Bei beiden aktiven Seiten folgen Z′|M₁, X′|M₂ im kollinearen Fall bzw. die entsprechenden Kubikteilbarkeiten im nichtkollinearen. Die Einschränkungen auf die Seiten haben die Koeffizienten s₁ L_ν bzw. s₂ L_ν; L_ν kann nicht gleichzeitig zu Z′ und X′ proportional sein. Also s₁=0 oder s₂=0. Der entsprechende Koeffizient e′₀₂(v₂) bzw. e′₁₂(v₁) verschwindet, und E1s Seitenentartung gilt, ohne dass m₃=1 gefordert wird. In special_rules werden beide möglichen Seiten und beide Alternativen per Maximum abgedeckt. Im deg_side='ii'-Zweig von evaluate werden die Exponenten der entfernten Seiten mit 2 in beiden Vergleichskurven eingesetzt (nicht versehentlich als 1+2 auf derselben Seite), die lokalen Ordnungen werden abgeschnitten bei 0. Es wird nur für allgemeine/typisierte Faktoren mit feststehender Gegenkurve neu gerechnet. E2-Voraussetzungen in der Stichprobe korrekt. Die drei Regeln liefern Schranken, keine unabhängigen Existenzbehauptungen für alle Aktivitätsoptionen.

### §5.3 Teil E: maximaler GCD-Grad fehlt in enumerate_case

**hergeleitet (Prosa)** — Im Original steht `dmax = min(c.pair) - 1`. Für Teil C mit zwei unabhängigen Grad-5-Minoren ist das richtig. Teil E verwendet aber K,N unterschiedlichen oder gleichen Grades und nicht immer einen Nachweis, dass N∤K (bzw. dass sie nicht proportional sind). Allgemein kann H=gcd(K,N) den Grad min(deg K,deg N) haben. Bei (4,3) ist Grad 3 möglich; bei (4,4) muss Grad 4 entweder ausdrücklich ausgeschlossen oder mitgezählt werden. Im ursprünglichen Teil E fehlen diese Fälle als Klassen, auch wenn manche nach zusätzlichen Ordnungsgrenzen unmöglich sind. Besonders das Maximum 8 von Satz 17 darf nicht mit einer nur bis h=2 laufenden Aufzählung als vollständig bezeichnet werden. Die Reparatur ist die getrennte Wahl `dmax=4` für C bzw. `dmax=min(c.pair)` für E; Konstanten als Restkurven sind dabei erlaubt, ihre Ordnung ist 0.

**hergeleitet (Prosa)** — Die Ordnungstabelle von A7 §10 habe ich für Teil E wie folgt neu nachvollzogen. Diagonal D=Z′, c₁c₂≠0: (0,2,2,1) und (2,1,1,1), siehe §3.2. D=Y′, beide Koeffizienten: L₃,L̃₃∈span{Z′,X′}, daraus P(q₁)=P(q₂)=0, K dort Ordnung≥2; in q₃ hat der Term LY′³ einen nichtnulligen linearen Term, den das Quadrat nicht aufheben kann, sodass m₃(K)≤1. N=M̃₁/Y′ hat mindestens (2,2,2,1). D=Z′, c₂=0: P(q₁)=0 folgt aus den doppelten Nullstellen von C_{v₂},C_{w₂} in q₁, da L₃,L̃₃ dort beide einfach verschwinden; P liegt in I₂*, K hat (2,2,2,1), N=M̃₂/Z′ hat (2,2,1,1). Jordan D=Y, beide: L₃,L̃₃∈span{Z,X}, einer ist in q₁ Einheit; w₁(P)≥2, somit w₁(K)≥4. N=M̃₁/(XY) hat (w₁,m₂,m_p)≥(2,2,1). Jordan D=X, beide: L₃,L̃₃∈span{X,Y}, eines mit Gewicht 1, daher w₁(P)≥1. K hat mindestens (2,2,1), w₁(K)≤3 wegen des X³-Terms von LX³ (a≠0); N=M̃₁/X hat (4,2,1). D=Y,c₁=0 bzw. D=X,c₂=0: P∈I₂*, K jeweils mindestens (4,2,1), N mindestens (3,2,1), wie aus den entsprechenden Minoren nach Abzug der Seite folgt. In allen sieben Zeilen ist m_p(K),m_p(N)≥1 durch 16a und D(p*)≠0. Der Zusatzpunkt auf D wird nur bei den durch Kürzen von einer nichtausgeschlossenen Seite betroffenen Zeilen addiert und ist ≤1 wegen gemeinsamer Q-Teilbarkeit. Für Z′∤P bzw. Y∤P ist die betreffende Seite kein Faktor von K und folglich nicht von H. Diese Ordnungsangaben sind unter den Eingängen von A6 §2 nachgerechnet.

### §5.4 Eigene ergänzende Aufzählung

**hergeleitet (Prosa)** — Ich habe die Klassen, Ordnungen, Aktivitätsoptionen und Restgradfilter aus A7 erneut als kleine unabhängige Python-Routine notiert, einschließlich h=min(deg K,deg N) und der schwächeren Schranke on(q₁p*)≤3 in der nichtkollinearen Jordanlage. Sie berechnet nur obere Schranken notwendiger Profile, keine Realisierbarkeit. Sie reproduziert die fünf Maxima von Teil C für die beiden nichtkollinearen Jordan-Lagen sowohl mit der ursprünglichen Schranke 2 als auch mit 3. In Teil E treten die vorher ausgelassenen Grade tatsächlich als zulässige Zahlenprofile auf; insbesondere steigt D=Z′,c₂=0 bei Grad 4 auf 8 (vorherige Gesamtangabe 7), bleibt aber zulässig. Der diagonale Satz-17-Fall D=Z′, beide Koeffizienten, bleibt genau bei 8. Der Quotient D=X im Jordanfall und D=Y′ im Diagonalfall mit Ordnungsobergrenzen schließen den maximalen Grad von selbst aus (kein Profil). Die Rohwerte, der vollständige Code und die Rohausgabe stehen im Anhang. Der eigene Lauf hat Exitcode 0 und ist von der Originalskript-Angabe strikt getrennt.

**hergeleitet (Prosa)** — Für die drei in A7 §8.2/§11.1 benannten Sonderregeln gilt die vorherige Stichprobe der Implementierung; ich habe nicht Teil A, B oder den gesamten Teil C des Originals ausgeführt. Die bisherigen, dort gemeldeten Maxima für die Diagonalfälle werden in dieser Lesung unter der korrekten Klassenliste und den hergeleiteten geometrischen Regeln als Quellrechnung benutzt. Die beiden von mir korrigierten Zählbereiche sind hingegen separat ausgeführt.

## §6 Nachrechnung der übernommenen Eingänge aus A7 §14

### §6.1 Satz 5, Satz 7, Normalformen, H₇

**übernommen (Quelle)** — A1 §1.1 gibt den R1–R9-Rahmen: W=⊕ W_P von Dimension 17, dim W_P∈{1,2}, ev₂,Y mit genau einer Relation R, T kommutiert mit A_i, T_P≠0; W_even=ker L mit Dimension 8 und L=MT, rk M=10, J₀ hat Dimension 2, dim(J₀P₁)=6. Diese Eingänge reichen für die folgenden Rechnungen; ich führe keine neue Lesung der dort vorausgesetzten fremden R1–R9-Herleitung durch. A1 §2 begründet rk M=10 über den zusätzlichen Monomvektor λc₁c₂Δ; dieser Schritt ist unter den in A1 §1.1 angegebenen Ω-Daten nachvollziehbar (Einsetzen der Relation R eliminiert b₀).

**hergeleitet (Prosa)** — Hilfssatz 0a (A1 §1.2): Für u∈W_P∩HP₁ liegt (X−p₁)u in der einzigen formalen quadratischen Relation R. Deren h₀-Koeffizient ist 1, während (X−p₁)u dort entweder 0 oder einen nichtkonstanten Koeffizienten hat. Also ist die formale Relation null und u=0. In 0c folgt die Teilerfremdheit der beiden g₁,g₂ des reinen Faserträgers: Jeder gemeinsame lineare Faktor führt zur Darstellung w*=ℓ(A)²h, weil der gemeinsame quadratische Leitteil von g₁,g₂ die Form U(α₁U+α₂V), V(α₁U+α₂V) hat. Im Fall eines gemeinsamen quadratischen Faktors müssten die beiden g proportional sein und die quadratischen Leitterme verschwinden. Ist nur eines der g null, führt das ebenso auf ℓ(A)²h. Diese Darstellung ergibt ℓ(A)h∈W_{p*}∩HP₁, nicht null, im Widerspruch zu 0a. Die beiden teilerfremden Quadriken haben im Unendlichen die gemeinsame Nullstelle [α₂:α₁:0] (sofern quadratische Leitterme vorhanden); daher höchstens drei affine gemeinsame Nullstellen. Wenn beide linear sind, höchstens eine. Der Frobenius ist injektiv und erhält die Anzahl der Punkte. A1 Hilfssatz 0c: nachgerechnet.

**hergeleitet (Prosa)** — A2 Satz 7: Ein Rang-eins-Vertreter E*+λI=u vᵀ hätte eine affine Eigengerade, es sei denn v ist proportional zu (1,0,0). Im Ausnahmefall ist w*∈H_Y, im Widerspruch zu 0a. Ein skalarer E*-Vertreter würde w*=0 ergeben. Daher bleiben über dem algebraischen Abschluss genau die drei Normalformen diag₃, jordan₂₊₁, jordan₃. Die Projektivkoordinaten der Normalformen sind zulässig; zwei verschiedene Eigenpunkte q₁,q₂ sind durch N₂=3 vorhanden, weshalb jordan₃ mit nur einem Eigenpunkt nicht vorkommt. Für diag und Jordan2+1 sind die drei Quadriken Q* unabhängig; die Dimension von I₃* ist 7 (jeweils drei fehlende Monome). Der Kern der Abbildung E↦(EP)·Q* ist genau span{I,E*}, da der Zielraum Dimension 7 und die Abbildung aus dem neundimensionalen Matrizenraum surjektiv ist. Im Raum W_even/⟨w*⟩ ergibt sich somit die semilineare Isomorphie, nicht eine gewöhnliche F̄-lineare Abbildung ohne Frobenius. A7 §3.1 berücksichtigt diese Unterscheidung. Nachgerechnet für die beiden benötigten Normalformen.

**hergeleitet (Prosa)** — Satz 5 in A1 §4 mit Ergänzung A2 §2.2: Bei zwei unabhängigen Kernvektoren w₁*,w₂* auf verschiedenen zweidimensionalen Fasern erhält man teilerfremde Q-Paare und eine nichtnullige Kubik C=det(P,E₁P,E₂P). Wäre sie null, wären die g-Paare proportional, entgegen den disjunkten Trägern. Der lineare Kern K der Abbildung Φ modulo C·I₃ hat Dimension≥17−(19−7)=5. Die beiden Zahlen sind die Dimensionen der Gradanteile (I²)₆ und I₃: diagonal fehlen aus den 28 Monomen in Grad 6 die neun mit einem Exponenten≥5; für Jordan2+1 fehlen genau die neun in A1 §4 aufgeführten Monome. Für Jordan3 kann die dortige Hilbertfunktionsrechnung verwendet werden; in diesem Beweiszweig von N₂=3 hat bereits E₂ mindestens zwei verschiedene affine Eigenpunkte (p₁* und die dritte zweidimensionale Faser), sodass Jordan3 hier nicht nötig ist. Die Normalformenfrage ist damit für den konkreten N₂=3-Fall abgedeckt.

**hergeleitet (Prosa)** — Aus Q×Q̃=CP und gcd(Q_i)=1 folgt für jedes w∈K auch C | w(Q̃^[2]); für jeden irreduziblen Faktor von C darf ein Q_i gewählt werden, der von ihm nicht geteilt wird, sodass die Aussage für die ganze Vielfachheit gilt. Daher verschwindet K auf allen Fasern außerhalb der gemeinsamen Eigenpunkte und der beiden besonderen pᵢ*. Auf pᵢ* gibt die jeweils andere Q-Quadrik ein nichtnulliges Funktional, also Auswertungsrang≤1. Die gemeinsame Eigenpunktmenge S₁₂ hat höchstens zwei Punkte. Bei 0,1 Punkten ist der Gesamtrang höchstens 2 bzw.4. Bei zwei gemeinsamen Punkten (einschließlich der möglichen eindimensionalen Faser) kann E₂ diagonalisiert werden in der projektiven Basis p₁*,q₁,q₂; die gemeinsame Gerade hat Gleichung Z′=0 und wird von E₁,E₂ erhalten. Also Z′|C. Aus Φ(w)∈C I₃ ergibt Einsetzen Z′=0 die Identität f′₀(0,X′,Y′)(μ+1)²X′²Y′²=0 und folglich f′₀(q₁)=f′₀(q₂)=0. Auf jeder der beiden Fasern verbleibt höchstens ein Freiheitsgrad, also Gesamtrang≤4<5. Das ist die in A2 §2.2 ergänzte Vollständigkeit für N₂=3; sie trägt, insbesondere muss S₁₂ auch die gemeinsamen eindimensionalen Eigenfasern enthalten. Ich habe keine Ausschlüsse für die anderen Faserzahlen neu untersucht.

**hergeleitet (Prosa)** — Aus dim ker T=1, ker L=W_even, rk M=10 folgt T(W_even)=ker M (Dimension 7). Mit J₀⊂ker M und dim J₀P₁=6 ergibt U₀=T⁻¹(J₀)⊂W_even von Dimension 3. Die Kommutation T A_i=A_i T und J₀P₁⊂ker M erzwingen U₀P₁⊂W_even; T(U₀P₁)=J₀P₁ und der eindimensionale Kern liefern dim H₇=7. Der Kernvektor w* ist auf einer einzigen zweidimensionalen Faser p* getragen. Nachgerechnet aus A1 Korollar 5b und den genannten Eingangsdaten.

### §6.2 Satz 8 und Satz 9

**hergeleitet (Prosa)** — A2 §3.1 (8a): Weil R ausschließlich die Paritätsmonome 1,X²,Y² enthält, kann Xf_i oder Yf_i für f_i linear nur dann ausschließlich gerade Monome besitzen, wenn bei allen f_i sämtliche drei Koeffizienten verschwinden. Modulo R ändern sich die ungeraden Monome nicht. Dies ergibt V_inv∩(HP₁+W_{p*})=⟨w*⟩. (8b): Die Laplace-Identitäten der 3×2-Matrix führen auf zwei Identitäten zwischen drei Quadraten linearer Formen. Bei drei unabhängigen Wurzeln sind die neun Monome paarweise verschieden; bei zwei unabhängigen Wurzeln sind die beiden Quadrate teilerfremd, und die linearen Koeffizienten müssen verschwinden. Dann wäre der Minor δ null. Bei nur einer Wurzel wäre der Laplace-Vektor eine Darstellung ℓ(A)²h eines nichtnulligen Faserträgers oder ein nichtnulliger formal rank-eins Ausdruck proportional zu R; beides widerspricht 0a bzw. der Rang-drei-Koeffizientenmatrix von R. Der Schritt gilt, wenn der Laplace-Vektor in ⟨w*⟩ liegt, weil dann die Paritätsmonome der Minoren erzwungen sind. Nachgerechnet.

**hergeleitet (Prosa)** — A2 §3.2 (Satz 8): Unter L(A)²H⊂H₇ ist δ≠0; bei proportionalen Zeilen der 3×2-Matrix ergibt sich direkt ein nichtnulliger ℓ(A)²h-Faserträger (oder eine unmögliche formale Relation), bei gemeinsamer konstanter Zeilenrichtung ergibt sich L(A)²u∈⟨w*⟩ für u∈HP₁. Für L(p*)=0 wird daraus eine nichttriviale quadratische Relation L u=0 mit h₀-Koeffizient 0; für L(p*)≠0 ergibt sich L u∈W_{p*}∩W_even und Parität verlangt, dass L jeden der linearen Koeffizienten von u teilt. Damit wiederum ℓ(A)²h=w* bis auf Skalar, ausgeschlossen. Die Laplace-Kombination liefert L(A)²Z∈⟨w*⟩. Bei λ₀=0 ist L=1 wählbar und 8b gibt den Widerspruch. Bei r_λ=1 bilden die L(A)² ein Büschel, dessen Laplace-Vektor quadratisch in einem Parameter ist; außerhalb p* und des gemeinsamen Nullpunkts s verschwindet er. Auf p* liegt er, wenn s≠p*, in ⟨w*⟩. Wenn s=p* oder s eine eindimensionale Faser ist, erlaubt die projektive quadratische Gleichung über F̄ eine Nullstelle im eindimensionalen Quotienten; wenn s eine andere zweidimensionale Faser ist, verschwinden dort alle Minoren durch Rang≤1 der Auswertungsmatrix. Bei r_λ=2 bleibt eine L-Richtung; kein H₇-Faserbild außerhalb p* kann null sein (sonst ist λ ein reines Auswertungsfunktional und r_λ=1). An den L-Nullstellen außerhalb p* folgt Rang≤1 der 3×2-Matrix und damit Z=0 auf diesen Fasern. Auf p* hat man entweder L(p*)≠0 oder die erste Spalte der Matrix verschwindet in der verwendeten Basis (v^(2)|p*=0, v^(1),w* spannen W_{p*}); in beiden Fällen liegt Z in ⟨w*⟩. Dies widerspricht 8b. In den drei Zweigen ist also die benötigte Folgerung r_λ=3 nachvollziehbar. Damit H₇ ohne Nullfaser außerhalb p*, U₀|p*=W_{p*}. Diese Aussagen wurden an den jeweils tragenden Stellen nachgerechnet, unter den älteren Eingangsdaten.

**hergeleitet (Prosa)** — A2 §4.1 (Satz 9): Für koprime C₀,C₁,C₂ sind xC₀²+C₁² und yC₀²+C₂² teilerfremd; ein gemeinsamer irreduzibler Faktor hat mindestens eine nichtverschwindende Ableitung und würde das andere Polynom doppelt teilen, danach über die Ableitung auch C₀ und schließlich alle C_i. Falls alle 2×2-Minoren der zwei Kubiktripel verschwinden, haben diese die Form A(P₀,P₁,P₂), B(P₀,P₁,P₂) mit A,B koprime vom gleichen Grad, die P_i unabhängig. Bei deg P_i=1 gibt es höchstens 4 affine Punkte (P₀ konstant) bzw. 9−2=7 (P₀ nichtkonstant, gemeinsamer Punkt im Unendlichen mit Schnittzahl≥2). Der Unendlichkeitsabzug folgt aus YΨ̃₁+XΨ̃₂=Z(YP₁²+XP₂²), lokal bei Y≠0; auch wenn die Klammer dort verschwindet, ist die Schnittzahl mindestens so groß. Bei deg P_i=2 liefert die Dimension von K₂(A,B)≤4, dass span{P_i} mindestens zweidimensionalen Schnitt mit I₂* hat. Die unabhängigen λ_A,λ_B können dann nicht beide diesen zweidimensionalen Raum annullieren. Für diagonal: an einem Eigenpunkt ist K₂=I₂* plus das Quadrat der nichtverschwindenden Koordinate; sonst K₂=I₂*. Für Jordan2+1 sind die in A3 §0.1 korrigierten beiden K₂-Räume bei q₁,q₂ (dim 4) direkt aus den Koeffizienten [Z³], [XZ²], [Y³] ableitbar; außerhalb dim 3. Damit trägt der für N₂=3 benötigte Teil von Satz 9. Die zwei Minoren M̃₁,M̃₂ können nicht beide null sein, weil Q₃,Q̃₃ nicht null sind und dann auch der dritte Minor verschwände. Nachgerechnet.

**hergeleitet (Prosa)** — A3 §0.2: R=c₀Q*_0+c₁Q*_1+c₂Q*_2 entspricht h_R=c₀²h₀+c₁²h₁₁+c₂²h₂₂. Für L=a·P hat L(A)²h_R die Koeffizientenmatrix (c_i²)(a_j²), deren eintragsweise Wurzel (c_i)(a_j) ist. Damit C_{L(A)²h_R}=LR. Diese Zuordnung ist direkt nachvollziehbar; sie rechtfertigt den gemeinsamen Quadrikteiler-Widerspruch und die Richtungskombination in §2, sofern tatsächlich der ganze Q-Teiler und nicht nur ein linearer Faktor vorliegt.

### §6.3 Satz 13, Satz 16 und Ordnungstabelle

**hergeleitet (Prosa)** — Kollinear (A4 §1.1): Nach affiner Normierung p*=(0,0),q₁=(1,0),q₂=(t,0), t≠0,1, hat die Auswertung W_even auf den drei zweidimensionalen Fasern Rang 3+2=5 (Vandermonde in x² mit drei verschiedenen Werten; die h₁₁-Koeffizienten sind quadratisch, die h₂₂-Koeffizienten linear in x²). Der Kern ist A₂²H_Y, Dimension 3. Der w*-Träger ergibt auf der Geraden w*=c(x²+1)(x²+t²)h₁₁, c≠0. Für v∈U₀ hat die h₂₂-Komponente von v und A₁v affine Linearität in x², und die drei Auswertungen liefern nach Normierung bei nichtverschwindender h₂₂-Komponente t+x² und (1+t)x². Auf einer weiteren eindimensionalen Faser dieser Geraden erzwingt w*=0 zunächst h₀=h₁₁=0, h₂₂≠0; die A₁-Beziehung liefert x(x+1)(x+t)=0, unmöglich. Daher P₁∩L₁₂=∅. Die beiden Vektoren A₂v^(i) sind im Kern der Dreifaserauswertung und unabhängig, weil die sechs Elemente v^(i),A₁v^(i),A₂v^(i) mod w* eine Basis bilden. Also haben ihre Kubiken unabhängige Q-Quotienten in I₂*, und für v^(2)|p*=0 verschwinden auch die anderen beiden Kubiken auf L₁₂. Das ist Satz 13 in der benötigten Form. Nachgerechnet.

**hergeleitet (Prosa)** — Nichtkollinear (A4 §4.1): Auf Y′=0 diagonal ergeben sich C_{v₁}=a X′Z′², C_{v₂}=b X′²Z′, C_{v₃}=0. Die Faserrelation kürzt zur binären Linearform βa² Z′+αb² X′. Beide v-Basisvektoren können nicht identisch verschwindende Linearformen liefern, falls es dort einen S-Punkt gibt, wegen Satz 8(3). Daher höchstens ein Punkt. Jordan auf X=0 ergibt C_{v₁}=aYZ²,C_{v₂}=bY²Z,C_{v₃}=0 und entsprechend γa²Z+αb²Y. Damit stimmen die Schwellen 9 bzw.10 für S′. Die Faktoren Q₃,Q̃₃ sind wie zuvor unabhängig. Alle drei Kubiken zu v^(2) verschwinden in p*; L₁₂(p*)≠0 gibt Q₃(p*)=0. Nachgerechnet.

**hergeleitet (Prosa)** — Ordnungstabelle A7 §4: Diagonal C_{v₁},C_{w₁} haben mindestens (1,2,1), die zweiten Richtungen (2,1,1); jede Q-Quadrik (1,1,1). Damit M̃₁ mindestens (3,2,2), M̃₂ (2,3,2). Im kollinearen Fall kürzt man Y′ aus C_{v₁},C_{v₂}, also haben M₁,M₂ mindestens (0,1,1),(1,0,1). Einsetzen in Φ̂₂,Φ̂₃ ergibt (1,3,2),(3,1,2); in Φ̃₂,Φ̃₃ ohne Kürzung (2,4,2),(4,2,2). Die zusätzliche Ordnung p* ist in den Minoren mindestens 1 und den Vergleichspolynomen zu v^(2) mindestens 2. Diese Ordnungen tragen; bei zusätzlichem Kürzen um Y′ im Sonderfall §1 sind sie jedoch neu zu bestimmen.

**hergeleitet (Prosa)** — Jordan I₃* besteht aus den sieben Monomen mit gewichteter q₁-Ordnung≥2 und ohne die drei ausgeschlossenen Monome Z³,XZ²,Y³. C_{v₂},C_{w₂} verschwinden auf der zweidimensionalen Faser q₁, was zusätzlich den Term YZ² (Gewicht 2) ausschließt; also Gewicht≥3. C_{v₁},C_{w₁} haben in q₂ Ordnung≥2, C_{v₂},C_{w₂} mindestens 1; Q-Quadriken haben Gewicht≥2 und m₂≥1. Damit sind die Minorenordnungen (5,2),(4,3). Im kollinearen Fall entfernt X aus C₁,C₂ in q₁ Gewicht 1 und in q₂ Ordnung 1, sodass für M₁,M₂ mindestens (1,1),(2,0) gilt. Φ̂₂,Φ̂₃ haben deshalb (3,3),(5,1) und die nichtkollinearen Grad-6-Polynome (4,4),(6,2). Die p*-Ordnungen wie diagonal. Alle acht Ordnungszeilen des §4 sind so nachgerechnet; die Grundtabelle selbst ist nicht die fehlerhafte Quartiktabelle von §9.3(b).

### §6.4 Hilfssatz 16a und die gewichtete Schnittzahl

**hergeleitet (Prosa)** — Der Frobenius in der Vektorauswertung darf nicht mit der Fasermultiplikation verwechselt werden. A_i ist die Diagonalmultiplikation durch a_i und wirkt auf W_{p*} als p_i*·id, nicht als (p_i*)²·id. Die Darstellung W_{p*}≅F̄³/⟨p*^[2]⟩ stammt dagegen aus der quadratischen Relation R. Bei geeigneter affiner Normierung (in den projektiven Koordinaten gegebenenfalls L∞=1) ist φ([v])=v·Q*(p*)^[2] wohldefiniert, weil p*·Q*(p*)=0. Es ist nichtnullig, da p* kein Eigenpunkt ist. Für w_D ergibt sich φ(w_D|p*)=((Ep*)·Q*(p*))²=C_w(p*)². Weil U₀ auf p* den ganzen Faserraum spannt, w* und v^(2) im Kern liegen und v^(1) die andere Richtung trägt, ist φ(v^(1)|p*)≠0. Daher Q̃₃(p*)≠0. Anwendung von φ auf ℓ₃(p*)u_i=ℓ_i(p*)u₃ liefert mit dem nicht quadrierten Skalar die beiden Vergleichsgleichungen in p*. So entsteht genau die zusätzliche Nullstelle der Grad-6-Kurven zu v^(1); keine doppelte Nullstelle wird für diese Kurven beansprucht. A6 §1, A7 §3.5: nachgerechnet, C33s frühere Lesung bestätigt.

**hergeleitet (Prosa)** — Die gewichtete Schnittzahl (A4 14a, A7 §3.2) ist über die freie lokale Erweiterung F̄[[X,Y]]→F̄[[u,v]], X↦u,Y↦v², vom Rang 2 gerechtfertigt. Bei teilerfremden lokalen Kurven verdoppelt sich die Länge des Artinquotienten; die gewöhnlichen Ordnungen nach Substitution sind die gewichteten. Gewöhnliche lokale Schnittzahl ≥ Produkt der Ordnungen liefert nach Division durch 2 und Ganzzahlrundung die angegebene Ungleichung. Die rein inseparable Erweiterung ist zulässig, Separabilität wird nicht benötigt. Nachgerechnet.

### §6.5 Satz 17, verbleibende übernommene Unterfälle

**hergeleitet (Prosa)** — Die Ordnungsangaben der sieben Skript-E-Zeilen wurden oben (§5.3) ausdrücklich nachgerechnet. Für D|P ergibt sich ein Restkegelschnitt K₂=c₃L_P²+LY′ (diagonal) bzw. L_P²+LX (Jordan), mit gemischtem Term und daher nichtnullig; die entfernte Seite trägt höchstens einen Punkt (gemeinsamer Q-Teiler) bzw. null auf L₁₂. Bei einem irreduziblen K₂, der N₃ teilt, folgt aus dessen Ordnungen die erforderliche Nullstelle in q₁ (diagonal) bzw. q₂ (Jordan), und die nichtverschwindende Z′- bzw. Z-Ableitung liefert die Gegenkurve Φ̃₃ (die Quadratteilbarkeit würde Q₃ als Faktor erzwingen; wegen c₁c₂≠0 kann der K₂ keine Quadrik Q₃ mit dem erforderlichen Seitenfaktor sein). Der Vergleich gibt 1+12−4−2=7 bzw. 1+12−2−2=9. Bei teilerfremdem K₂,N₃ gibt es 1+6−1=6. Die reduziblen K₂ haben binäre Faktoren in der jeweiligen Schar, mit getrennt zu zählender Seite und p*. Für die Randfälle D=Y′, c₂=0 bzw. D=Z′,c₁=0 ergibt die Nullauswertung P durch D teilbar; die verbleibende binäre Quadrik hat höchstens zwei Geraden, mit mindestens einem p*-Abzug. Die in C33 §7.3/7.4 genannten Grenzen 6 bzw.7 folgen, wenn der lineare Faktor auf der entfernten Seite separat gezählt und die richtige nichtteilbare Gegenkurve gewählt wird. Für L_P=aL+bY′ tritt Y′ als Faktor bei a=0 auf, nicht b=0.

**offen** — Die feinere Falltrennung der reduzierten K₂ in A6 §2.2/2.3, insbesondere der diagonale Unterfall mit einem Restkegelschnitt des Minors proportional zu X′Y′ und die letzte Quotientenkurve bei p* auf X′, ist in dieser Fortsetzung mit C33 §7.3–7.4 verglichen und in der Arithmetik nachvollzogen, aber nicht als vollständig eigenständige neue Restriktionsherleitung beansprucht. Dasselbe gilt für die älteren R1–R9-Eingänge außerhalb der ausdrücklich erlaubten und benutzten Quellen. A7 §14 Punkt 6 ist daher bis auf diese bezeichneten älteren Unterfälle nachgerechnet, nicht unterschiedslos freigegeben. Keine neue geometrische Lücke wird für diese Teilrechnung behauptet.

## §7 Status und empfohlene Änderungen

**hergeleitet (Prosa)** — Die in A7 übernommenen Reparaturen (i), (ii), (iv), (v), (vi) sind in den bezeichneten Schritten korrekt; (iii) ist für die beiden ursprünglichen irreduziblen Kubikfälle repariert. Die jetzt konkret nötigen Änderungen sind: (1) A7 §9.3(b) und die zugehörigen D-Zeilen durch (35.3)–(35.7) ersetzen; (2) die nichtkollineare Jordan-Geradenrechnung in §6.5 durch die sichere Schranke (35.10) ergänzen und den entsprechenden Atomwert auf 3 erhöhen; (3) in Teil E die maximalen GCD-Grade zulassen, dann in §10 den Wert für diag D=Z′,c₂=0 auf 8 statt 7 anheben (andere Gesamtschwellen bleiben unverletzt); (4) die Zwischenzahl 4 im Zweiseitenfall und die Gesamtschranke 8 im ersten Satz-17-Unterfall beibehalten. Die ersten drei Änderungen sind mit dem angegebenen lokalen algebraischen Ersatz und der ergänzten eigenen Zählrechnung konkret nachvollzogen. Es wird weder eine neue Ausnahme für N₂=1,2 untersucht noch ein Gegenmodell zum Ziel N₂=3 behauptet.

**offen** — Ich empfehle eine konsolidierte Fassung mit diesen Korrekturen und nochmaligem Originallauf. Die mathematische Ausschlussstrategie bleibt nach den hier erhaltenen Grenzen tragfähig; die aktuelle Text-/Skriptfassung ist dennoch nicht unverändert vollständig. Eine unabhängige Gesamtlesung der weiter zurückliegenden R1–R9-Grundlage ist ausdrücklich nicht Teil dieser Lieferung.

**übernommen (Quelle)** — Fundstellen am Main-SHA in §0: A7 §§2–15 und Prüfskript, C33 §§2–11, A4 §§1.1–1.2,2–4.1, A5 §§1–3, A6 §§1–4, A1 §§1–4/Korollar 5b, A2 §§2–4.1, A3 §0.1–0.2. Insbesondere keine Aufrufe von `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `stand.md` oder `README.md`. Keine Repository-Änderung, kein Lean. Die Referenz auf C33 bezeichnet die dortige Lesung am hier festgehaltenen Repository-Stand; die korrigierten Stellen der eigenen früheren Rechnung sind ausdrücklich benannt.

## Anhang A — Ausgeführte ergänzende Standardbibliothek-Aufzählung

**hergeleitet (Prosa)** — Lokale Datei `/tmp/c35_enum.py`, Befehl `python3 -I -B /tmp/c35_enum.py`, Exitcode 0. SHA-256 `361200fb389083d89a509c824d04f88b7a2f40bc115a4e45c450fe5d0bb1782c`. Der Code bildet die erforderlichen numerischen Klassen für die nichtkollinearen Teil-E- und Jordan-C-Fälle nach A7 §§4–7 ab. Er zählt Aktivitätsoptionen, nicht dieselbe Zählgröße wie der Originalbericht. In der Ergebnisliste bezeichnet −1 einen Grad, bei dem kein Profil übrig bleibt; `relax=True` setzt (35.10) ein. Für Teil E wird der maximale GCD-Grad bewusst zugelassen. Diese Rechnung ist keine unveränderte Ausführung des Originalskripts und keine Feldsuche.

```python
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import ceil, floor

def run(kind,ppos,pair,orders,exclude=(),caps=None,extra=0,relax=False):
    diag=kind=='diag'; pts=['q1','q2','q3','p'] if diag else ['q1','q2','p']
    phis=([2,4,2,2],[4,2,2,2]) if diag else ([4,4,2],[6,2,2])
    def o(**kw): return tuple(kw.get(q,0) for q in pts)
    def I(q,a,b):return F(a*b,2) if not diag and q=='q1' else a*b
    def bez(v,k,j):return 6*k-sum(I(q,a,b) for q,a,b in zip(pts,v,phis[j]))
    if diag:
        lines=[o(q1=1,q2=1),o(q2=1,q3=1,p=int(ppos=='Z')),o(q1=1,q3=1,p=int(ppos=='X'))]
        if ppos!='X':lines.append(o(q1=1,p=1))
        if ppos!='Z':lines.append(o(q2=1,p=1))
        if ppos is None:lines.append(o(q3=1,p=1))
    else:
        lines=[o(q1=1,q2=1),o(q1=2,p=int(ppos=='Y')),o(q2=1,p=1)]
        if ppos!='Y':lines.append(o(q1=1,p=1))
    def lineok(v,k):return all(sum(I(q,a,b) for q,a,b in zip(pts,v,L))<=k for L in lines)
    atoms=[]
    def add(name,k,v,n,unique=False,j=None):
        if name not in exclude:atoms.append((name,k,v,n,unique,j))
    if diag:
        add("Y'",1,lines[0],0,True);add("Z'",1,lines[1],2-int(ppos=='Z'),True);add("X'",1,lines[2],2-int(ppos=='X'),True)
        add('Lq1',1,o(q1=1),2);add('Lq2',1,o(q2=1),2);add('Lq3',1,o(q3=1),4)
        if ppos!='X':add('Lq1p',1,o(q1=1,p=1),1,True)
        if ppos!='Z':add('Lq2p',1,o(q2=1,p=1),1,True)
        if ppos is None:add('Lq3p',1,o(q3=1,p=1),2,True)
        add('Q3irr',2,o(q1=1,q2=1,q3=1,p=1),2,True)
    else:
        add('X',1,lines[0],0,True);add('Y',1,lines[1],2-int(ppos=='Y'),True)
        add('Lq1',1,o(q1=1),4);add('Lq2',1,o(q2=1),2)
        if ppos!='Y':add('Lq1p',1,o(q1=1,p=1),3 if relax else 2,True)
        add('Lq2p',1,o(q2=1,p=1),1,True);add('Q3irr',2,o(q1=2,q2=1,p=1),2,True)
    for k in range(2,5):
        if diag:
            for ma,m3,mp in product(range(k),repeat=3):
                for name,v,j in [('F2',o(q1=ma,q2=k-2,q3=m3,p=mp),1),('F3',o(q1=k-2,q2=ma,q3=m3,p=mp),0)]:
                    if lineok(v,k) and sum(x*(x-1)//2 for x in v)<=(k-1)*(k-2)//2 and bez(v,k,j)>=0:add(name,k,v,bez(v,k,j),j=j)
        else:
            for w,m2,mp in product(range(2*k+1),range(k),range(k)):
                v=o(q1=w,q2=m2,p=mp)
                if not lineok(v,k):continue
                if m2==k-2 and bez(v,k,1)>=0:add('A',k,v,bez(v,k,1),j=1)
                if k-2<=w<=2*(k-2) and bez(v,k,0)>=0:add('B',k,v,bez(v,k,0),j=0)
    maximum=min(pair) if pair!=(5,5) else 4; nmax=[-1]*(maximum+1); counts=[0]*(maximum+1)
    candidates=lines+[o(**{q:1}) for q in pts]+[o()]
    def gen(k):
        for v in product(*(range((2 if q=='q1' and not diag else 1)*k+1) for q in pts)):
            if lineok(v,k) and min(bez(v,k,0),bez(v,k,1))>=0:yield v
    gen_cache=[list(gen(k)) for k in range(maximum+1)]
    def rec(start,left,selected):
        yield selected
        for i in range(start,len(atoms)):
            if atoms[i][1]<=left:yield from rec(i,left-atoms[i][1],selected+[atoms[i]])
    for selected in rec(0,maximum,[]):
        d0=sum(a[1] for a in selected)
        for e in range(maximum-d0+1):
            d=d0+e
            for v in gen_cache[e]:
                m=tuple(x+sum(a[2][i] for a in selected) for i,x in enumerate(v))
                if any(m[pts.index(q)]>cap for q,cap in (caps or {}).items()):continue
                r=[tuple(max(0,x-y) for x,y in zip(o(**od),m)) for od in orders]
                if any(any(x>(2 if q=='q1' and not diag else 1)*(n-d) for q,x in zip(pts,rr)) for rr,n in zip(r,pair)):continue
                if any(n-d==1 and not any(all(x>=y for x,y in zip(L,rr)) for L in candidates) for rr,n in zip(r,pair)):continue
                off=(pair[0]-d)*(pair[1]-d)-sum(ceil(I(q,x,y)) for q,x,y in zip(pts,*r))
                if off<0:continue
                side=[a for a in selected if a[0] in (["Z'","X'"] if diag else ['Y'])]
                side=list(dict((a[0],a) for a in side).values())
                for active in product((False,True),repeat=len(side)):
                    D=[6,6]; O=[list(x) for x in phis]
                    for a,b in zip(side,active):
                        if b:
                            j=0 if a[0]=="Z'" else 1;D[j]-=1;O[j]=[max(0,x-y) for x,y in zip(O[j],a[2])]
                    def bp(k,v,j):return D[j]*k-sum(I(q,x,y) for q,x,y in zip(pts,v,O[j]))
                    on=off+min(bp(e,v,0),bp(e,v,1)); seen=set()
                    for a in selected:
                        name,k,vv,n,unique,j=a
                        if unique and name in seen:continue
                        seen.add(name)
                        if name in [x[0] for x in side]:on+=n if active[[x[0] for x in side].index(name)] else 0
                        elif j is not None:on+=bp(k,vv,j)
                        else:on+=n
                    counts[d]+=1;nmax[d]=max(nmax[d],floor(on)+extra)
    return nmax, counts

specs=[
('diag Z beide','diag',(None,'X'),(4,3),({'q1':0,'q2':2,'q3':2,'p':1},{'q1':2,'q2':1,'q3':1,'p':1}),("Z'",),{},1),
('diag Y beide','diag',(None,'Z','X'),(4,4),({'q1':2,'q2':2,'q3':0,'p':1},{'q1':2,'q2':2,'q3':2,'p':1}),(),{'q3':1},0),
('diag Z c2=0','diag',(None,'X'),(4,4),({'q1':2,'q2':2,'q3':2,'p':1},{'q1':2,'q2':2,'q3':1,'p':1}),("Z'",),{},1),
('jord Y beide','jord',(None,),(4,3),({'q1':4,'q2':0,'p':1},{'q1':2,'q2':2,'p':1}),('Y',),{},1),
('jord X beide','jord',(None,'Y'),(4,4),({'q1':2,'q2':2,'p':1},{'q1':4,'q2':2,'p':1}),(),{'q1':3},0),
('jord Y c1=0','jord',(None,),(4,4),({'q1':4,'q2':2,'p':1},{'q1':3,'q2':2,'p':1}),('Y',),{},1),
('jord X c2=0','jord',(None,'Y'),(4,4),({'q1':4,'q2':2,'p':1},{'q1':3,'q2':2,'p':1}),(),{},0)]
if __name__=='__main__':
    for label,kind,ps,pair,orders,ex,caps,extra in specs:
        for p in ps:
            mx,cnt=run(kind,p,pair,orders,ex,caps,extra,relax=True)
            print(label, p, 'Maxima je Grad:',mx,'Aktivitätsoptionen:',cnt,flush=True)
    for p in (None,'Y'):
        for relax in (False,True):
            print('Jordan C',p,relax,run('jord',p,(5,5),({'q1':5,'q2':2,'p':1},{'q1':4,'q2':3,'p':1}),relax=relax))
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
diag Z beide None Maxima je Grad: [8, 8, 6, 6] Aktivitätsoptionen: [1, 14, 36, 44]
diag Z beide X Maxima je Grad: [8, 8, 7, 7] Aktivitätsoptionen: [1, 12, 31, 49]
diag Y beide None Maxima je Grad: [7, 6, 7, 5, -1] Aktivitätsoptionen: [1, 16, 51, 96, 0]
diag Y beide Z Maxima je Grad: [7, 6, 7, 6, -1] Aktivitätsoptionen: [1, 14, 42, 74, 0]
diag Y beide X Maxima je Grad: [7, 6, 7, 6, -1] Aktivitätsoptionen: [1, 14, 42, 74, 0]
diag Z c2=0 None Maxima je Grad: [6, 6, 6, 6, 8] Aktivitätsoptionen: [1, 12, 30, 74, 63]
diag Z c2=0 X Maxima je Grad: [6, 6, 6, 7, 8] Aktivitätsoptionen: [1, 10, 28, 74, 68]
jord Y beide None Maxima je Grad: [8, 8, 6, 6] Aktivitätsoptionen: [1, 9, 15, 19]
jord X beide None Maxima je Grad: [7, 6, 7, 7, -1] Aktivitätsoptionen: [1, 11, 42, 62, 0]
jord X beide Y Maxima je Grad: [7, 6, 6, 7, -1] Aktivitätsoptionen: [1, 10, 36, 64, 0]
jord Y c1=0 None Maxima je Grad: [6, 6, 6, 8, 8] Aktivitätsoptionen: [1, 7, 17, 36, 25]
jord X c2=0 None Maxima je Grad: [5, 5, 5, 7, 7] Aktivitätsoptionen: [1, 9, 27, 72, 71]
jord X c2=0 Y Maxima je Grad: [5, 5, 5, 7, 7] Aktivitätsoptionen: [1, 8, 26, 72, 77]
Jordan C None False ([8, 8, 7, 8, 9], [1, 10, 45, 117, 259])
Jordan C None True ([8, 8, 7, 8, 9], [1, 10, 45, 117, 259])
Jordan C Y False ([8, 8, 7, 8, 9], [1, 9, 35, 89, 193])
Jordan C Y True ([8, 8, 7, 8, 9], [1, 9, 35, 89, 193])
```

## Abschließende Tabelle der Lesung

| Abschnitt | Ergebnis der Lesung | Marke |
|---|---|---|
| A7 §§2–3.3, C33 (i), 14a/14b | nachgerechnet, semilineare Skalierung richtig | hergeleitet (Prosa) |
| A7 §§3.4–3.5, 16a | nachgerechnet, Faseroperator mit p_i, nicht p_i² | hergeleitet (Prosa) |
| A7 §§3.6–3.7, 5, C33 (ii) | nachgerechnet, vollständige Teilerliste, einschließlich q₃-Schar und s=0 | hergeleitet (Prosa) |
| A7 §4 | nachgerechnet, Grundordnungen richtig | hergeleitet (Prosa) |
| A7 §6.2–6.4 | nachgerechnet, Seitenquotienten, Restriktionen, 4−2m_p richtig | hergeleitet (Prosa) |
| A7 §6.5 | Lücke im nichtkollinearen Jordan-Teilerargument; Ersatz 3 für q₁p*, numerisch ohne neue Überlebende | hergeleitet (Prosa) |
| A7 §§6.6–7, C33 (v) | nachgerechnet, Komponentenbuchung und Reserven | hergeleitet (Prosa) |
| A7 §8.2–8.3 | Maxima diagonal/kollinear aus Quelllauf übernommen; Original nicht ausgeführt | übernommen (Quelle: A7 §13) |
| A7 §§8.4–8.6, 11.2, C33 (vi) | nachgerechnet, T/E1/E2, Zwischenzahl 4, passende Gegenkurven | hergeleitet (Prosa) |
| A7 §§9.1–9.3(a), C33 (iii) | nachgerechnet, irreduzible Kubiken mit richtiger Gegenkurve | hergeleitet (Prosa) |
| A7 §9.3(b), A4 §2.1, C33 §5.2 | Fehler in Quartikordnungen; vollständige Ersatzrechnung (35.3)–(35.7), ≤8 | hergeleitet (Prosa) |
| A7 §9.4, C33 (iv) | nachgerechnet, reduzible binäre Kubik und Kubikteiler | hergeleitet (Prosa) |
| A7 §10, Satz 17, Teil E | Ordnungen nachgerechnet; fehlende maximale GCD-Grade ergänzt, alle Maxima unter Schwelle, erster diag-Fall genau 8 | hergeleitet (Prosa) |
| A7 §10, D|P, feinere reduzible K₂-Unterfälle | aus A6/C33 nachvollzogen, nicht sämtlich neu hergeleitet | offen |
| A7 §11.1, nichtkollinear Jordan | eigene Aufzählung mit gelockerter Geradenschranke [8,8,7,8,9] | hergeleitet (Prosa) |
| A7 §12, Abweichungen | 4 statt 3, 8 inklusive Seite, 4−2m_p für allgemeine q₃-Gerade: richtig | hergeleitet (Prosa) |
| A7 §13, Originalskript | Hash stimmt, Code stichprobenhaft gelesen; eigener Originallauf nicht möglich | offen |
| A7 §13, eigene Ergänzung Teil E/Jordan C | ausgeführt, Exitcode 0; Code und Rohausgabe vollständig | hergeleitet (Prosa) |
| A7 §14, Eingänge 1–2 | Satz 5–9 und Satz 13 im benötigten N₂=3-Rahmen nachgerechnet; R1–R9-Grundlage übernommen | hergeleitet (Prosa) |
| A7 §14, Eingänge 3–5,7 | Restriktionen, Seiten, 16a, ν-Faser, führende Quadriken nachgerechnet | hergeleitet (Prosa) |
| A7 §14, Eingang 6 | Ordnungen und Teil-E-Aufzählung nachgerechnet; ältere feine Randfälle teilweise nur gelesen | offen |
| N₂=3 insgesamt | konkrete Reparaturen ohne Schwellenüberschreitung; konsolidierte Fassung und erneuter Originallauf noch erforderlich | offen |
