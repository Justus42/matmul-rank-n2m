Außerhalb der Stufen, ungeprüft, kein Status.

# Globale Operatorstarrheit III — A₁₁: Ausschluss des Frobenius-Zweigs mit Ergänzungsrang eins

**hergeleitet (Prosa)** — Ergebnis: Unter dem gemeinsamen A-Rahmen ist in Charakteristik 2 der gesamte A₁₁-Zweig mit L=17 und rationalem Rang eins der Ergänzungsmatrix ℓ unverträglich, nicht nur sein voll gesättigter Teil u_Ω=8. Der neue Hebel ist eine Frobenius-Tangentenstarrheit an vierfachen (und höheren) Schnittpunkten, die die alte Quintikrechnung AF (33)–(34) von einfachen zu doppelten Nullstellen verschärft. Im gesättigten Zweig u=8 folgen zusätzlich neue Projektions- und Aktivitätsfilter für den noch offenen Rang-zwei-Typ. Kein Ausschluss von A₁₁ insgesamt, keine neue asymptotische Untergrenze.

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`2e7f59e06668887665b30ab167cecfcb837cf619`](https://github.com/Justus42/matmul-rank-n2m/commit/2e7f59e06668887665b30ab167cecfcb837cf619). Lesebasis: `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (AF §§0–3,6.3,7), `claude/chatgpt-globale-operatorstarrheit.md` (GO, auch die im Chat zuvor erstellte Datei, Q1–Q5, Q9–Q13), `claude/pruefung-chatgpt-globale-operatorstarrheit.md` (Lesenotiz, Q2 nachgerechnet, Q6–Q13 nicht), `claude/chatgpt-a10-a11-profile.md` (Kontext zur Sättigung), `claude/fable-a9-interpolation.md` (gezielt zum Hopf-Argument). AF (10)–(15) und (6) sind mathematische Eingänge, nicht neu unabhängig gegengelesen. Kein vollständiger Neuheitsabgleich, kein Lean, keine numerische Suche, keine Fremdmodelle/Subagenten, kein Repo-Eingriff. Selbst gewählter Folgeangriff der Forschungslinie auf Wunsch von Justus.

**übernommen (Quelle)** — Sei F ein Körper der Charakteristik 2, bei Bedarf Übergang zum algebraischen Abschluss nur für lineare Algebra und homogene Polynomargumente; Rang und Inzidenzen der vorhandenen Punkte/Geraden bleiben erhalten. A=F³, H-Koordinatenraum F³, W=(A⊗F³)⊕G mit dim G=2. A₁₁: r=54, dim V=21, zwölf Ω-Stellen, 42 Y-Stellen. Die geometrische Zeilenraumdarstellung V⊂A⊗W aus AF §§2–3 hat die neun Koszul- und drei Relationsgleichungen (insgesamt zwölf). L=17 bedeutet eine reine Frobeniusrelation R₀(X)=(X₀²,X₁²,X₂²) sowie zwei gemischte quadratische Relationen (F_j,ℓ_j), j=1,2, mit F_j H-wertige Quadriken und ℓ_j G*-wertige Linearformen. Die beiden gemischten ℓ-Spalten sind konstant unabhängig; alle linearen Vielfachen der drei Relationsspalten sind formal unabhängig (AF (6)). Auf Ω: a,b unabhängig, n=a×b, ν=n^[2], h=λν, q=(a⊗h,x), p=(b⊗h,y) in Char 2. Die binären Identitäten (AF (13)) sind

    F_j(sa+tb)·h = ℓ_j(sa+tb)·(s x+t y).

p,q sind unabhängig (AF (12)). Die zwölf Klassen [b⊗q] bilden eine Basis von E/V, E=A⊗W; [a⊗p] sind dieselben Klassen. Die Θ-Matrix auf Ω hat zwölf unabhängige Zeilen, ihre zehn reinen H-Spalten sind λ mal sämtliche ternären Kubikmonome in n (AF §2.3). Somit haben die aktiven Normalen (h≠0) zusammen Kubikrang zehn. Der volle Quotientenoperator Q6/Q7, Spektralbudget, Einzigkeit der Y-Operatoren und die A₉-Endaussage werden für den Ausschluss in §§1–3 nicht benötigt.

## 1. Rang eins: alle zwölf Ω-Normalen sind aktiv und verschieden

**hergeleitet (Prosa)** — Ist die rationale ℓ-Matrix von Rang eins, so lässt sich nach konstantem Kanalwechsel ℓ_j(X)=l_j(X)g_1^* schreiben, mit zwei unabhängigen Linearformen l₁,l₂ und einem unbenutzten Kanal Fg₀=ker g₁*. Das ist AF §1.2. Wäre h=0 an einer Ω-Stelle, so ergäben die binären Gleichungen

    l_j(sa+tb)(s x_1+t y_1)=0,  j=1,2.

Mindestens eine der beiden l_j ist auf der Rohgeraden nicht identisch null: zwei unabhängige Linearformen können nicht beide eine zweidimensionale Ebene annihilieren. Nullteilerfreiheit liefert x₁=y₁=0. Dann liegen q,p beide in Fg₀, widersprechend ihrer Unabhängigkeit. Also h≠0 an jeder der zwölf Stellen.

Für eine feste Rohgerade L mit Normale n ist h=λn^[2] bis auf Skalar fest. Die binäre Ergänzungsform g₁(v) (v∈ker n) im benutzten Kanal ist für gegebenes h eindeutig, weil wenigstens eines der l_j|L nichtnull ist: F_j(v)·h=l_j(v)g₁(v). Damit sind die effektiven rechten Zeilen q(v)=(v⊗h,g₁(v)) auf L als lineare Funktion von v bestimmt; der unbenutzte Kanal ist für die zwölf Quotientengleichungen unsichtbar. Schreibe Q_h(v) für diese Funktion, in W mit unbenutzter Komponente null fortgesetzt. Für jedes v∈ker n gilt v⊗Q_h(v)∈V: Die Koszul-Gleichungen sind durch die symmetrische H-Form erfüllt, die Frobeniusrelation durch n(v)=0, die gemischten durch die binären Identitäten. Äquivalent: der ganze binäre Pfad liegt in V, und das Entfernen der unbenutzten Komponente ändert keine Relationsgleichung. Für jedes ξ∈V^⊥ ist daher die bilineare Form

    (v,w) ↦ ξ(v⊗Q_h(w))

auf ker n alternierend, denn ihr Diagonalwert ist null. Auf einer zweidimensionalen Ebene ändert sich ihr Wert an (b,a) beim Rahmenwechsel nur um den gemeinsamen Determinantenfaktor. Die Änderung h↦μh skaliert zusätzlich alle Werte mit μ. Also haben zwei Ω-Stellen auf derselben Rohgeraden proportionale Vektoren der zwölf Quotientenkoordinaten [b⊗q], unabhängig von ihrer freien unbenutzten Komponente. Das ist mit der Quotientenbasis unverträglich.

**Ergebnis (A11-1):** Die zwölf Ω-Geraden sind in diesem Typ verschieden und sämtlich H-aktiv. Ihre zwölf Normalen haben Kubik-Auswertungsrang zehn. Keine Annahme u=8.

## 2. Frobenius-Tangentenstarrheit — der neue Satz

**hergeleitet (Prosa)** — AF §1.2 und §6.3 geben die zusätzliche reine H-Kubik

    κ=l₂F₁+l₁F₂,       κ∉F[X]_1 R₀.

Die Nichtmitgliedschaft folgt direkt aus der Injektivität der linearen Relationsvielfachen in AF (6), denn sonst wäre l₂R₁+l₁R₂+gR₀=0 eine nichttriviale formale lineare Syzygie. Die binären Relationen zeigen für jede aktive L:

    ν_L·κ(X)=0 auf L,   ν_L=n_L^[2].

Zugleich ν_L·X^[2]=(n_L·X)²=0 auf L. Setze wie AF (33)

    Δ(X)=κ(X)×X^[2],                         (A11-2)

 eine Vektorquintik. Auf jeder aktiven L liegt Δ(X) in Fν_L: beide Kreuzproduktfaktoren liegen in der von ν_L annihilierten Ebene. Das gilt auch bei verschwindendem Kreuzprodukt. An jedem Schnittpunkt P zweier verschiedener aktiver L ist daher Δ(P)=0, denn ihre quadrierten Normalen sind unabhängig.

**Neuer Tangentensatz (A11-3).** An jedem Schnittpunkt von mindestens vier verschiedenen aktiven Geraden ist die gesamte erste Ableitung dΔ_P null.

Nachrechnung: Wegen Homogenität und Δ(P)=0 ist die radiale Ableitung null (Euler). Daher induziert dΔ_P eine lineare Abbildung auf A/FP. Ihr Bild liegt in (P^[2])^⊥, weil Δ·X^[2]=0 identisch und d(X^[2])=0 in Char 2. Zu jeder aktiven L durch P mit Normalenrichtung [n] gehört eine Tangentenrichtung [v mod FP] des zweidimensionalen Quotienten; die lineare Isomorphie v mod FP ↦ P×v identifiziert diese Richtung mit [n] in P^⊥. (Alle Kreuzprodukte in festen Koordinaten; P×v≠0 für v∉FP.) Da Δ auf L in F n^[2] liegt, bildet die Ableitung in dieser Tangentenrichtung ebenfalls nach F n^[2] ab.

Ist die induzierte Ableitung von Rang eins, so kann sie höchstens eine der mindestens vier Tangentenrichtungen annihilieren. Die übrigen mindestens drei Richtungen müssten auf dieselbe Bildgerade fallen, obwohl ihre quadrierten Normalen projektiv verschieden sind. Unmöglich.

Ist sie von Rang zwei, so ist sie eine lineare Isomorphie P^⊥→(P^[2])^⊥, nachdem man die Tangenten wie oben identifiziert. Wähle eine Basis von P^⊥ und die koordinatenweise quadrierte Basis des Zielraums. In diesen Koordinaten müsste eine invertierbare 2×2-Matrix M mindestens vier verschiedene projektive Punkte [z] auf [z^[2]] abbilden. Das ist unmöglich: Wähle drei dieser Punkte; die projektive Kreuzrelation der ersten drei und eines vierten (Kreuzverhältnis) bleibt unter M gleich, wird unter Frobenius aber quadriert. Das Kreuzverhältnis c vier verschiedener Punkte wäre also c²=c, mithin c∈{0,1}, was bei vier verschiedenen Punkten ausgeschlossen ist. Alternativ: Die semilineare Abbildung M⁻¹∘Frob hat höchstens drei projektive Fixpunkte. Über dem algebraischen Abschluss kann man jeden nichtnulligen Projektivfixvektor zu einem tatsächlichen Fixvektor skalieren. Zwei unabhängige solche Fixvektoren bilden eine Basis; sämtliche Fixvektoren haben darin F₂-Koeffizienten. Das liefert höchstens drei nichtnullige Fixvektoren. Beide Begründungen vermeiden eine Annahme der Perfektheit des ursprünglichen Körpers.

Rang null ist folglich zwingend. Insbesondere besitzt jede Komponente von Δ|L an einem mindestens vierfachen Schnittpunkt eine Nullstelle mindestens zweiter Ordnung (falls die Komponente nicht identisch null ist). Auf einer affinen Karte um P folgt dies aus dem Verschwinden von Wert und erstem Differential. Eine Stelle im Unendlichen wird in einer anderen projektiven Karte genauso behandelt.

Dieser Satz ist die gesuchte zusätzliche lokale Starrheit, aber sie stammt nicht aus einem neuen freien Operator auf jedem Schnittpunkt: Es ist die Ableitung der **einen** globalen Vektorquintik Δ. Genau dadurch stehen die Vielfachheiten für alle Geraden gleichzeitig zur Verfügung.

## 3. Globaler Widerspruch aus zwölf Geraden

**hergeleitet (Prosa)** — Zunächst zwei Folgerungen aus A11-1 und Kubikrang zehn, im dualen Normalenraum:

- Auf einer projektiven Geraden liegen höchstens sechs der zwölf Normalen. Bei mindestens sieben wäre der Rang der Kubikauswertung auf dieser Geraden höchstens vier, die übrigen höchstens fünf Punkte gäben insgesamt Rang höchstens neun.
- Es gibt höchstens eine projektive Gerade mit genau sechs Normalen. Zwei solche Geraden enthielten mindestens elf der zwölf verschiedenen Normalen. Die Kubiken, die auf ihrer Vereinigung verschwinden, enthalten das Produkt der beiden Geradengleichungen mal alle Linearformen (Dimension drei). Auf dieser Vereinigung beträgt der Rang also höchstens sieben, außerhalb liegt höchstens ein Punkt. Gesamtrang höchstens acht, Widerspruch.

Primal: Es gibt höchstens einen sechsfachem Ω-Schnittpunkt (gegebenenfalls im Unendlichen), und keinen höheren. Daher existieren mindestens sechs Ω-Geraden L, die keinen sechsfachen Schnittpunkt enthalten. Fixiere eine davon. Für jeden Schnittpunkt P auf L bezeichne μ_P die Zahl der dort zusammenlaufenden zwölf Geraden. Dann

    Σ_{P auf L} (μ_P−1)=11,   2≤μ_P≤5.

Setze w_P=1 für μ=2,3 und w_P=2 für μ=4,5. A11-2/A11-3 zeigen, dass jede Komponente von Δ|L an P mindestens die Nullstellenvielfachheit w_P besitzt. Weil μ−1≤2w_P für alle vier möglichen Werte von μ,

    Σ_{P auf L} w_P ≥ ceil(11/2)=6.          (A11-4)

Eine binäre homogene Quintik kann nicht sechs Nullstellen mit Vielfachheit besitzen, wenn sie nicht identisch null ist. Also ist Δ|L=0 auf jeder der mindestens sechs genannten verschiedenen Geraden. Deren verschiedene lineare Gleichungen teilen jede Komponente von Δ im Polynomring. Da deren Grad fünf ist, folgt Δ=0 identisch. Im Bruchkörper ist daher κ ein Vielfaches von X^[2]. Weil die drei Koordinaten X_i² keinen gemeinsamen nichtkonstanten Teiler besitzen, ist dieses Vielfache eine polynomiale Linearform (Nenner eines gekürzten Bruchs müsste alle drei X_i² teilen). Widerspruch zu κ∉F[X]_1R₀.

**hergeleitet (Prosa)** — Satz A11-R1: Im A₁₁-Frobeniusrahmen (L=17, Char 2) ist rationaler Ergänzungsrang eins ausgeschlossen. Das Argument schließt **alle u_Ω** ein und braucht weder eine Spektralprofilrechnung noch Q0/Q7, D=2, A₉-Endsatz oder Rangquantisierung Q11. Es verschärft AF (34), indem vier- und fünffache Schnittpunkte doppelt statt einfach abgerechnet werden. Das Ergebnis ist ein ganzer Präsentationszweig, keine Streichung einzelner numerischer Eigenwertprofile. Die Rahmenherleitung von AF und der neue Tangentensatz bleiben Gegenleseaufgabe.

## 4. Der noch offene Rang-zwei-Typ im voll gesättigten Zweig u=8

**übernommen (Quelle)** — Nun zusätzlich u=8 und die Quotientenbasis. GO (Q1)–(Q2): S_sl=(A⊗U′)∩V²=0, weil 3u=24=2|Ω|. Das braucht noch nicht Q0 oder den Intertwiner. G=F² sind die zwei Ergänzungskanäle. Der reine Ergänzungskern K_G=V∩(A⊗G) ist der Kern der beiden linearen Bedingungen ℓ_j(P)·g auf P⊗g, fortgesetzt linear auf A⊗G (AF §§2–3,7.1). Dim K_G=4, weil die ℓ-Spalten konstant unabhängig sind.

**hergeleitet (Prosa)** — (A11-5) Kein nichtnulliges Paar in U′∩G² darf als 2×2-Matrix Rang eins haben. Sei sonst (x,y)=(c g,d g) mit g≠0 und (c,d)≠(0,0). Die zwei linearen Bedingungen ℓ_j(P)·g=0 besitzen einen gemeinsamen nichtnulligen Lösungsvektor P∈A (zwei Gleichungen in drei Unbekannten, auch bei Abhängigkeit). Dann liegt P⊗g∈K_G, und P⊗(x,y) ist ein nichtnulliger Vektor in S_sl. Widerspruch. Über dem algebraischen Abschluss enthält jeder mindestens zweidimensionale lineare Unterraum von 2×2-Matrizen eine nichtnullige singuläre Matrix: Auf einer projektiven Geraden hat die homogene Determinantenquadrik eine Nullstelle, oder sie ist identisch null. Daher

    dim(U′∩G²)≤1,
    rk(pr_H^pair U′)∈{7,8}.

Falls der Rang sieben beträgt, ist der eindimensionale reine Paarraum von einem invertierbaren 2×2-Paar (x,y) aufgespannt. Dann müssen die vier skalaren Koeffizientenformen der zwei ℓ-Spalten gemeinsam den ganzen A*-Raum aufspannen; andernfalls gäbe es P≠0, das alle vier annihiliert, und wieder P⊗(x,y)∈S_sl. Diese letzte Folgerung liefert insbesondere im Rang-eins-Typ den Rang acht ohne A₉ (der Typ wurde oben allerdings vollständig ausgeschlossen).

**hergeleitet (Prosa)** — (A11-6) Es gibt höchstens eine H-inaktive Ω-Stelle. Denn h=0 ⇒ (q,p)∈G², mit Rang zwei wegen AF (12). Zwei solche Paare lägen nach A11-5 auf derselben Paarlinie. Ihre zwei Ω-Stellen verletzten GO (Q3): 2·2≤3·rk der beiden Paare wäre 4≤3. Eine inaktive Stelle erzwingt ferner, dass det ℓ(X) einen linearen Faktor besitzt. In der Basis x,y der Ergänzung ist die jeweilige binäre Gleichung

    s ℓ_j(sa+tb)(x)+t ℓ_j(sa+tb)(y)=0.

Koeffizientenvergleich liefert ℓ_j(a)(x)=ℓ_j(b)(y)=0 und ℓ_j(b)(x)=ℓ_j(a)(y). Beide ℓ-Spalten sind auf der Geraden L also konstante Vielfache derselben G*-wertigen binären Linearform (t,s) in dieser Basis. Damit verschwindet det ℓ auf L. Da im Rang-zwei-Typ det ℓ nicht identisch null ist, ist n_L(X) ein Faktor. Zusätzlich muss eine nichttriviale konstante Linearkombination der zwei ℓ-Spalten auf L verschwinden, also n_L(X) mal einem konstanten G*-Vektor entsprechen; der Vektor ist wegen konstanter Unabhängigkeit nichtnull.

**hergeleitet (Prosa)** — (A11-7) Ist det ℓ eine über dem algebraischen Abschluss irreduzible Quadrik, so sind alle zwölf Ω-Stellen H-aktiv und ihre Rohgeraden paarweise verschieden. Aktivität folgt aus A11-6. Auf jeder Geraden L ist det ℓ|L nicht identisch null (sonst hätte die Quadrik den Linearfaktor L); deshalb ist der lineare Ergänzungspfad bei vorgegebenem h=λν eindeutig: die zwei binären Gleichungen haben über dem binären Bruchkörper eindeutige Lösung, und vorhandene Lösungen sind linear. Der Beweis der Proportionalität der Θ-Zeilen für gleiche L aus §1 gilt nun mit beiden Ergänzungskomponenten (kein unbenutzter Kanal nötig). Daher keine mehrfachen Rohgeraden. Für eine reduzible Determinantenquadrik können Mehrfachlagen nur auf ihren linearen Komponenten auftreten, denn auf allen anderen Geraden greift dieselbe Eindeutigkeit. Dieser letzte Satz über Mehrfachlagen bezieht sich auf aktive Stellen; eine inaktive Stelle liegt ebenfalls auf einer Determinantenkomponente.

**offen** — A11-5–7 sind notwendige Filter, keine Realisierbarkeit und kein Ausschluss des Rang-zwei-Zweiges. Der Fall det ℓ irreduzibel ist ein klarer nächster Test: zwölf aktive verschiedene Geraden, voller Kubikrang, exakte binäre Teilbarkeit von adj(ℓ^T)F·ν durch det ℓ|L (AF §6.3), S_sl=0, höchstens eine reine Paarlinie. Der bisherige κ-Ansatz kann nicht unverändert benutzt werden: bei rationalem Rang zwei der Ergänzungsmatrix gibt es keine zusätzliche reine Kubik κ aus einer linearen Ergänzungssyzygie. Es bedarf einer neuen globalen Kopplung der beiden Quotienten auf der Determinantenkurve und der tatsächlichen Y-Blockzerlegung.

## 5. Reichweite, Gegenlesung und Ende

**hergeleitet (Prosa)** — Der neue Satz ist eine echte globale Starrheitsfolge, aber die konkrete A₁₁-Anwendung schließt den Rang-eins-Frobeniuszweig schon vor dem Operatorquotienten. Das ist stärker als der frühere konditionale Mischrangtest A11-Q für denselben Zweig mit u=8. Der neue Tangentensatz beruht auf Charakteristik 2 und der reinen Frobeniusform; er wird nicht auf L=18 oder ungerade Charakteristik übertragen. Eine allgemeine skalierende Version der Operatorstarrheit oder eine Verbesserung von 63/13 folgt nicht.

**offen — gezielte Gegenlesung:** (i) AF (6),(10)–(15), insbesondere die genaue Annihilator-/Θ-Konvention und die Unsichtbarkeit des freien Ergänzungskanals; (ii) die Eindeutigkeit der benutzten linearen Ergänzungsform und die Rahmenwechsel-Proportionalität in A11-1; (iii) Rang-eins/Rang-zwei-Alternative der Ableitung, Identifikation des Tangentenraums mit dem Normalenbüschel, Kreuzverhältnis bzw. semilineare Fixpunkte, Erhaltung der Mehrfachnullstellen bei Kartenwechsel; (iv) Kubikrang und beide Büschelschranken in §3, die gewichtete Zählung und die Folgerung κ∈P₁R₀; (v) die reine Ergänzungskernform und die gesättigten Schnittargumente in A11-5–7. Kein Lean-Lauf, keine unabhängige Gegenlesung dieser neuen Schlüsse, kein Statuswechsel, kein Anspruch auf Neuheit gegenüber sämtlichen übrigen Berichten. Abbruch nach dem ersten ganzen Präsentationszweig und den genannten Filtern; kein Angriff auf L=18 und keine Profil- oder Feldsuche. Für eine Fortsetzung auf Rang zwei ist vorab insbesondere der gesamte AF-Eingang und die alternative Kopplung an der Determinantenkurve zu sichern.
