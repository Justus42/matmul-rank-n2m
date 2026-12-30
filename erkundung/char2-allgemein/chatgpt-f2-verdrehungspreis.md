Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Verdrehungspreis – ein gemeinsamer Ausschluss bei a_Ω=2, h*=0

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert). Nachtauftrag 30.12.2026. Nur gelesen; keine Repo-Änderung, keine Lean-Ausführung. Lesestand main `e0aa30dfece4e21487b2bdf7a83dce2295f1ab44` nach #2209; zusätzlich Opus' offener #2210 `opus-vh-frobenius.md` als Anlass, nicht als mathematischer Eingang. Die tragenden Eingänge sind Astra `erkundung/moonshots/astra-verdrehung.md` §§1–3 und die zugehörige Gegenlesung #2191, `opus-vh-ersparnis-eins.md` §2, dessen Rahmennotation und (G3) aus Dots Architektur (gegengelesen #1994). [H] hergeleitet, [N] exakt nachgerechnet, [Ü] übernommen, [V] vermutet.

## Ergebnis zuerst

| Aussage | Belegart | Geltungsbereich | Noch offen |
|---|---|---|---|
| **Satz V0: In der Klasse k=1,g=0,θ≥1,d+e≤2 ist h*=0 mit a_Ω≤2 unmöglich.** | H/N, relativ zu Astras Kernlemma und den Eingängen §1 | jede Breite, keine Induktion über kleinere Ränge nötig | Gegenlesung des neuen Beweises |
| Symmetrische Alternative der binären Transporterhülle fällt vollständig. | H/N, 7 kleine Normalformen / 385 primitive Normalen | jede Breite und jeder Fall einer eindimensionalen Kreuzkernrichtung vom Rang drei wie §2 | keine neue Hypothese außer dieser Form |
| Rang-eins-Alternative fällt ebenfalls: 30 primitive Quotienten → 2 Gradtypen; bei Grad zwei kein vollständiger Rang-eins-Hüllenplan, bei Grad eins alle 307 Zweirelationenformen ausgeschlossen. | H/N | a_Ω=2,h*=0 (codim 2 des binären Auswertungsbildes) | die neuen endlichen Rangtests noch nicht fremd gegengelesen |
| **Outputquotienten-Preis OQ.** Die notwendige zusätzliche Ω-Outputdimension kann durch einen dualen Rangtest gelesen werden. | H, unabhängige Rechnungen | beliebiger Körper / lineare Projektion eines Verfahrens; konkrete Anwendung binär | breitere Anwendung |
| Profilfolgen | H/Ü | E₁₁ und 14.7 ohne kleineren Rang als Eingang; 14.8 im Zweig a_Ω=2 | a_Ω=3,4 von 14.8; h*=1 von C₁₂,15.9,15.10; keine vollständige 70-/75-Kette |
| Erster Übertrag auf h*=1 | H/N | j=1, Kreuzkern eindimensional, ggf. eine fehlende Outputrichtung | Rang-eins- und andere Kreuzkernlagen bleiben; §7 |

**Der wesentliche Gewinn ist nicht eine neue Falltabelle nach m.** Der bewegte symmetrische Kern und sein Rang-eins-Gegenstück werden auf eine feste Koordinatenzahl reduziert. Statt Ω-Faktoren in Breite 11 oder 14 zu rekonstruieren, prüft man wenige lokale Polynommatrizen vom Grad höchstens zwei und ein universelles Outputquotientenkriterium. Der Satz ist stärker als die bloße Frobenius-Sättigung: Er erlaubt Verdrehung als Eingangsphänomen und schließt erst ihre niedrige Kostenlage aus.

## 1. Rahmen und übernommene Reduktion

[Ü] Notation: A=F₂³, X=F₂^m, K=F₂(s). Ein Produkt hat linken Paarvektor (p,q) und rechten Paarvektor (u,v); die drei Farben sind (p,u),(q,v),(p+q,u+v). In der generischen Farbe lauten die Werte ℓ(s)=p+s q, ρ(s)=u+s v. Ω bezeichnet die Stellen mit unabhängigem p,q; alle anderen Stellen heißen Y. Der Ausgabekern des Farbbilds wird als τ(A⊗X) geschrieben, mit
```
τ(a⊗x) = (a,0)⊗(0,x) + (0,a)⊗(x,0).
```
Das ist die Konvention von OV und den früheren Prüfern (rechte Rollen um J gedreht). Die Brent-Identität besagt für sämtliche y∈A⊗X:
```
τ(y) = Σ_t 〈C_t,y〉 [ (p_t,q_t)⊗(u_t,v_t) ].
```
Die C_t sind Ausgabekovektoren in (A⊗X)*, mit der üblichen Matrixidentifikation. L=span der C_t für t∈Ω. Der generische Transporterraum M_s besteht aus G:X_K→A_K mit ℓ(s)×Gρ(s)=0 bei allen Stellen. n=dim_K M_s, S_s=D_s^⊥, dim S_s=m+1 bei k=1,g=0. Kos(s)=[A_K]_× M_s hat nach Lemma F Dimension 3n. h*=dim S_s−3n. Die binäre Hülle T ist der kleinste F₂-Matrixraum mit M_s⊂T_K; j=dim T−n. a_Ω=dim L−dim S_s=d_Ω+q_Ω gemäß Astra. Nicht mit dem Summenschnitt a aus Teil IX verwechseln.

[Ü] Astra §§1–3, gegengelesen:
* [A]_×T⊂L, j=0 genau bei n=n₀ (konstante Transporter).
* S_s rang-eins-frei auch nach algebraischer Schließung von K; jeder nichtnullige G∈M_s hat Rang drei.
* Bei a_Ω≤1 bereits Widerspruch; bei a_Ω=2 und h*=0 gilt j=1. Der Kreuzoperator A⊗T→L hat eine eindimensionale Kerngerade. Seine Bilddimension ist 3dim T−1=3n+2=dim L; mithin hier **L=[A]_×T**.
* Zwei Alternativen (Astra §3): entweder T enthält genau eine projektive Rang-eins-Richtung, binär normierbar, oder der Kreuzkern hat bezüglich A|T Rang drei. Im zweiten Fall gibt es drei unabhängig binäre Matrizen G₁,G₂,G₃∈T, so dass Z(x) mit den Spalten G_i x für jedes x symmetrisch ist.
* Bei h*=0 impliziert 3n=m+1 zusammen mit (G3) ρ_H=3n−k_H=1, also k_H=m. Hier ist k_H der Rang der gestapelten Zeilen der generischen Transporter. Diese letzte Folgerung benutzt die übernommene Schranke ρ_H≤1 aus k=1,g=0,d+e≤2. Weder R₂(10), R₂(11), R₂(12) noch R₂(14) werden gebraucht.

[H] Im Folgenden sind nur noch die zwei Alternativen aus der Tabelle zu behandeln. Ich gebe ihnen einen universellen Projektions- und einen Outputquotiententest.

## 2. Zwei allgemeine Werkzeuge

### 2.1 Quotient der rechten Koordinaten

[H] Sei F:X→W eine surjektive lineare Abbildung auf den tatsächlich auftretenden rechten Bildraum W und i:W→X eine Sektion. Projektiere in der Brent-Identität die rechten Eingabefaktoren durch F und restringiere C_t entlang id_A⊗i. Dann ist F i=id, somit bleibt die Brent-Identität für A⊗W erhalten, genau mit den projizierten Produktvektoren und restringierten C_t. Insbesondere muss der Spann aller zulässigen projizierten Produkte τ(A⊗W) enthalten. Das gilt auch, wenn verschiedene ursprüngliche Produkte gleich projiziert werden.

Für die folgenden Endtests werden nur die möglichen rechten Bildpaare eines festen linken (p,q) aus den Transportergleichungen ermittelt. Es wird ihnen jede Vielfachheit und jede Ausgabe erlaubt. Ist W⊂W_max unbekannt, bilde den Spann P aller zulässigen Produkte mit Rechten in W_max und den Raum
```
W_out = {x∈W_max : τ(A⊗x)⊂P}.
```
W muss in W_out liegen. Iteriere die Bedingung, indem die beiden Rechten jeweils im neuen Raum gewählt werden. Sie ist monoton und trägt über jedem Körper. Der dimensions-senkende Endtest ist für die folgenden kleinen binären Räume exakt als notwendige Bedingung (nicht als hinreichende Brent-Konstruktion).

### 2.2 Satz OQ (Outputquotienten-Preis)

[H] Sei E=A⊗W, P_Y der Spann **aller** erlaubten Y-Produktvektoren im Projektionsmodell. Bekannt sei ein Unterraum L₀ der wirklichen Ω-Ausgaben (Kovektorraum E*) oder deren restringiertem Spann L, mit dim L−dim L₀≤e. Dann gilt
```
price(L₀,P_Y) := rank( L₀^⊥ --τ--> Eingabetensorraum/P_Y ) ≤ e.        (OQ)
```
Begründung: Für y∈L^⊥ verschwindet in der Brent-Identität jedes Ω-Glied, also τ(y)∈P_Y. Weil L₀⊆L, ist L^⊥⊆L₀^⊥, und die auf L₀^⊥ eingeschränkte Quotientenabbildung verschwindet auf L^⊥. Ihr Rang ist höchstens dim(L₀^⊥/L^⊥)=dim L−dim L₀. Reale Y-Produktwahlen durch deren maximalen Spann zu ersetzen vergrößert den Kern und macht die Aussage nur schwächer.

**Gleichwertige duale Formel.** Die transponierte Abbildung Φ von Eingabekovektoren auf E* ist die Kontraktion gegen τ. Dann ist
```
price = dim(L₀+Φ(P_Y^⊥))−dim L₀.
```
Dies liefert einen Rangprüfer ohne Quotientenkonstruktion und eine kurze duale Zeugenliste für jeden positiven Preis. In einer richtigen Zerlegung muss jede Preisrichtung aus einer zusätzlichen Ω-Outputrichtung bezahlt werden. OQ ist keineswegs eine spezifische Binärzählung; es gilt auch ohne Transporter und über allgemeinen Körpern.

Im aktuellen Fall ist e=0, weil L=[A]_×T. Für Quotienten W, die alle relevanten Koordinatenblöcke enthalten und die übrigen freien Blöcke auf null setzen können, ist das restringierte L exakt [A]_×T_local. Der hierzu erforderliche Nachweis der freien Blöcke folgt in §4.3; bloßes Weglassen eines Transporters wäre nicht legitim.

## 3. Symmetrische Alternative vollständig ausgeschlossen

[H] Nach Astra enthält T drei unabhängige binäre Matrizen G_i mit Z(x)=(G₁x,G₂x,G₃x) symmetrisch. Ihr Dreierraum schneidet M_s in einer Ebene. Die Ebenengleichung kann durch das Auswählen einer nichtverschwindenden Zeile des Transportersystems auf diesem Dreierraum geschrieben werden: b(s)=(b_1(s),b_2(s),b_3(s)), die drei Einträge liegen in F₂[s] vom Grad ≤2. Dividiere den gemeinsamen Polynomfaktor heraus. Das ist erlaubt, da nur der generische Kern gebraucht wird. Die Ebene lautet b(s)^⊥. Für jedes Produkt und jedes c∈b(s)^⊥ muss Z(ρ(s))c parallel ℓ(s) sein. Über K gilt daher genau die notwendige lineare Polynomgleichung
```
[ℓ(s)]_× (Z(u)+s Z(v)) [b(s)]_× = 0.                              (S9)
```
Sie umfasst ausdrücklich auch die Lage ℓ∥b, in der die Formel mit zwei unabhängigen Rang-eins-Quadraten allein nicht verwendet werden dürfte. Die beiden unbekannten Z-Werte sind binäre symmetrische 3×3-Matrizen, also zwölf Bits. Die Gleichungen haben Grad ≤4.

[N/H] Normale b(s) primitiv ⇒ ihre Koordinaten spannen einen gcd-freien nichtnulligen Unterraum der dreidimensionalen Polynombasis (1,s,s²). Die Wirkung eines binären linken Basiswechsels C transformiert zugleich ℓ↦Cℓ, b↦Cb und Z↦C Z Cᵀ. Der Koordinaten-Polynomspann ist damit eine vollständige Invariante für diese kleinen GL₃-Klassen: zwei 3×3 Koeffizientenmatrizen mit gleichem Zeilenspann werden durch invertierbare Zeilenoperationen identifiziert. Die folgenden sieben Repräsentanten erfassen alle 385 primitiven Normalen. Polynommasken sind 1,s,s² in den unteren drei Bits; notiert werden b₀,b₁,b₂∈A (Koeffizientenvektoren).

| b₀,b₁,b₂ | Anzahl | W_out-Dimensionsfolge (Start 6) |
|---|---:|---|
| (1,0,0) | 7 | 6→1→1 |
| (1,0,2) | 42 | 6→0 |
| (1,1,2) | 42 | 6→0 |
| (1,2,0) | 42 | 6→1→0 |
| (1,2,1) | 42 | 6→0 |
| (1,2,2) | 42 | 6→0 |
| (1,2,4) | 168 | 6→0 |

[H] Jedes der nichtkonstanten Bilder ist null, entgegen der Unabhängigkeit der G_i. In der konstanten Klasse b=1 ist W_out=span der ersten Diagonalmatrix, entsprechend bbᵀ. Dann wird jeder c∈b^⊥ auf null abgebildet; der dazugehörige nichtnullige Transporter müsste sogar Rang drei haben. Widerspruch auch hier. Folglich ist diese Alternative unmöglich, unabhängig von m und ohne weitere Verwendung der Ω-Ausgaberänge.

[N] `twist.py`: alle 385 Normalen, nicht nur der Orbitquotient, je 63 linke Paare, lineare Polynom-Koeffizientenprüfung und τ-Spanntest. `twist_audit.py`: unabhängige Evaluation in F₈ bei allen acht Feldwerten (Grad ≤4) in den sieben Normalformen und Vergleich der Gleichungsräume mittels anderer Pivotreihenfolge (441 Räume). Keine numerische Spezialwert-Heuristik.

## 4. Rang-eins-Alternative: eine binäre Koordinatenkarte mit zwei Relationen

### 4.1 Die ausgezeichnete Nullrichtung und Polynomnormalform

[H/Ü] Schreibe die nach Astra binär normierte Rang-eins-Richtung als G_*=w⊗ξ, w≠0, ξ≠0, und wähle einen binären Basiswechsel w=e₁. Die Basis von T bestehe aus G_* und G₁,…,G_n. M_s ist deren generische Hyperebene, und G_* liegt nicht in M_s (Rang drei für alle Nichtnulltransporter). Eine nichtverschwindende Zeile des Transportersystems liefert ein primitives Polynomnormalensystem f(s),g₁(s),…,g_n(s) vom Grad ≤2 mit f≠0. Vorzeichen sind in F₂ belanglos. Also sind
```
H_i(s)=G_i+(g_i(s)/f(s))G_*
```
eine K-Basis von M_s. Da die binäre Hülle T größer als M_s ist, hat der binäre Polynomspann der Normalen Rang t+1≥2. Durch Basiswechsel unter G_i, Hinzufügen von G_* und Auswahl der Konstanten kann man t∈{1,2} nichtkonstante Quotienten wählen; die verbleibenden G_i sind tatsächliche konstante Transporter C_j. Dabei ist t=n−n₀. Er ist gleich dem Rang des Polynomnormalenspanns modulo span(f): Konstanz bedeutet gerade eine binäre Linearkombination im Kern dieser Polynomabbildung. Konstantenbasis und bewegte Ergänzung existieren deshalb ohne Spezialisierung von s.

Für eine einzelne bewegte Richtung ist die rechte Karte Z:X→A⊕F₂, x↦(G_i x,ξ(x)). Ihre projizierten Paarwerte (y,z),(y',z') müssen
```
ℓ(s) × [ f(s)(y+s y') + g(s)w(z+s z') ] = 0                    (R9)
```
erfüllen, wobei f,g nach Division ihres gemeinsamen Faktors primitiv sind. Es gibt genau 30 verschiedene nichtkonstante primitive Quotientenpaare f,g mit Grad ≤2. `twist_rankone.py` führt den Fixpunkttest aus §2.1 in vier rechten Bits durch:
* 18 Paare: verbleibender Ausgaberaum hat nur die drei y-Richtungen und keine ξ-Richtung. Diese Paare sind unvereinbar mit ξ≠0.
* 12 Paare: voller Viererraum. Kein Ausschluss durch dieses einzelne Projektionslemma allein.

[N] `twist_normalize.py`: Die zwölf Paare sind genau zwei Typen modulo linearer innerer Farbsubstitution GL₂(F₂) und g↦g+f. Die Wirkung wird homogen in Grad D=max(deg f,deg g) gerechnet, nicht nur durch eine affine Verschiebung von s:
```
Grad 1: (1,s), (1,1+s), (s,1), (s,1+s), (1+s,1), (1+s,s).
Grad 2: (s,1+s²), (s,1+s+s²), (1+s,s²), (1+s,1+s+s²),
        (s+s²,1), (s+s²,1+s+s²).
```
Jede innere GL₂-Substitution auf beiden linken/rechten Farbvektoren erhält τ (Determinante eins über F₂); G_i↦G_i+G_* ändert g um f, ohne die H_i oder den Hüllspann zu ändern. Bei t=2 ist der Polynomspann die ganze dreidimensionale Klasse. Für jede andere nichtnullige Normalenrichtung g im Spann muss der Paartest bestehen. Übrig bleiben als f genau s,1+s,s+s²; homogen sind sie die Produkte zweier verschiedener binärer Linearformen, transitiv unter GL₂. Wähle f=s und g₁=1,g₂=s².

Damit genügen drei Normalfamilien:
```
t=1, Grad 1:          H_s = G+s G_*.
t=1, Grad 2:          H_s = G+((1+s²)/s) G_*.
t=2, Grad 2:          H_1 = G_1+(1/s)G_*, H_2=G_2+s G_*.
```
Dazu beliebig viele konstante Karten C_j. Diese Klassifikation ist breitenfrei.

### 4.2 Exakt zwei binäre Relationen

[H] Bilde die gemeinsame binäre Auswertung
```
F_all:X → A^n ⊕ F₂,
        x ↦ (G₁x,…,G_nx,ξ(x)).
```
Auf dieses Bild folgt die generische lineare Auswertung der H_i. Deren Rang ist k_H=m durch §1. Somit ist F_all injektiv und sein Bild W hat Dimension m=3n−1. Im binären Umgebungsraum der Dimension 3n+1 liegt W also genau in Kodimension zwei. Schreibe R=Ann(W), dim R=2. Keine dieser Relationen ist die reine ξ-Richtung, da ξ≠0.

Die Projektion auf ausgewählte bewegte und konstante Karten hat Kodimension **höchstens zwei**, denn es ist eine Koordinatenprojektion eines Kodimension-zwei-Raums. Für jede einzelne Relation in R kann man den konstanten Teil durch Basiswechsel der C_j auf höchstens drei konstante Karten konzentrieren: Die zugehörigen Koeffizienten-Covektoren r_j∈A* haben Spann E⊆A*, dim E≤3. Nur eine Basis E muss bestehen, alle weiteren Koeffizienten werden null. Die tatsächliche projizierte W-Lage liegt im Hyperraum der so konzentrierten Relation, möglicherweise nochmals in Kodimension eins darin.

[N] `twist_hyper.py` prüft die drei Familien über jede mögliche einzelne Relation in diesen Koordinaten. Für r=dim E konstante Karten und t bewegte Karten beträgt die kleine rechte Umgebung d=3(t+r)+1. Der universelle Fixpunkttest verwendet all die gleichzeitigen Polynomialbedingungen (R9) der t bewegten und der r konstanten Transporter. Falls er eine Kodimension >2 erzwingt, kann die wirkliche projizierte W-Lage den nötigen Rang nicht erreichen. Die exakte Tafel hat keine Lage mit erzwungener Kodimension genau zwei: entweder verbleibt der Hyperraum, oder die Kodimension ist mindestens drei. Die 2.557 Prüfzeilen der Tafel sind allein durch die binären Unterräume E⊆A*, die Koeffizienten der t bewegten Karten und das ξ-Bit aufgespannt. Insbesondere gilt:

* **t=1, Grad 2:** Die einzige überhaupt verbleibende Einzelrelation ist ξ=0 (E=0, bewegter Koeffizient null, ξ-Bit eins). Das ist ausgeschlossen. Damit fällt dieser Typ unabhängig vom Outputtest.
* **t=1, Grad 1:** Jede Nichtnullrelation hat entweder bewegten Covektor h mit h(w)=1, oder bewegten Covektor null, ξ-Bit eins und einen konstanten Koeffizientenspann E, der eine Form mit Wert eins auf w enthält. Das ist die in der Referenz sichtbare vollständige Charakterisierung.
* **t=2, Grad 2:** Die Tafel gibt eine vollständige endliche Auswahl an erlaubten projizierten Relationen und dem zugehörigen E. Insbesondere kann eine Nichtnullrelation nicht mit beiden bewegten Covektoren und ξ-Bit null sein. Die Projektion der Relationenebene auf die sieben bewegten/ξ-Dualkoordinaten ist injektiv.

[N] Die Polynomgleichungsräume werden in `twist_audit.py` nochmals durch direkte F₈-Auswertung bestimmt (1.890 Vergleiche für die 30 Paare und 1.134 für die Mehrtransportermodelle samt konstanten Blöcken). Die Unterraumzahlen von F₂³,F₂⁴,F₂⁵ und F₂⁶ werden mit den gaußschen Binomialzahlen abgeglichen (16,67,374,2825).

### 4.3 Beide Relationen gemeinsam: warum das Ausblenden der Konstanten erlaubt ist

[H] Transformationen unter den konstanten Karten C_j sowie Hinzufügen einer konstanten Karte zu G_i verändern die Klasse der Transportergleichungen nicht. Bei einer **geordneten Basis** (r^{(1)},r^{(2)}) von R kodiert jede konstante Karte ihre zwei Koeffizientencovektoren durch eine Spalte in A*⊕A*≅F₂⁶. Ein Basiswechsel unter den Konstanten verändert allein die Erzeuger dieser Spaltenfamilie. Die Operation G_i↦G_i+α C_j verschiebt die j-te Spalte um α mal das entsprechende Spaltenpaar der bewegten G_i. Damit kann jede konstante Spalte modulo dem festen Spann der bewegten Spaltenpaare normiert werden. Nach Basiswechsel unter den C_j kann man die verbliebenen Spalten durch eine Basis ihres Spanns ersetzen und alle übrigen Spalten auf null bringen.

Im Ergebnis stehen **beide** Relationen vollständig in den ausgewählten Koordinatenblöcken. Die übrigen konstanten Karten sind dann freie volle A-Blöcke: W ist das direkte Produkt des kleinen zweifach-relationierten Bildraums W_local mit diesen freien Blöcken. Die Projektion nach W_local und die Sektion, die alle freien Blöcke auf null setzt, sind damit tatsächlich zulässig. Da auf diesem Schnitt sämtliche ausgelassenen konstanten Karten verschwinden, restringiert sich L=[A]_×T genau auf den Kreuzspann der verbliebenen Karten G_i,C_j und w⊗ξ. Dies rechtfertigt den Outputtest OQ; es wird nicht einfach ein möglicherweise verkoppelter Ausgabefaktor vergessen.

## 5. Grad eins: 307 Zweirelationenkonfigurationen, alle ausgeschlossen

[H] Im Grad-eins-Typ projizieren die Nichtnullrelationen mit bewegtem Covektor h entweder auf eine Form mit h(w)=1 oder auf null (Tafel §4.2). Wären die bewegten Covektoren zweier Relationen unabhängig, hätten beide Wert eins auf w, ihre Summe wäre jedoch nichtnull und hätte Wert null. Widerspruch. Der Bildrang des bewegten Teils der Relationenebene ist somit höchstens eins. Er ist nicht null, denn dann hätten sämtliche Nichtnullrelationen ξ-Bit eins und ihre Summe ξ-Bit null. Folglich gibt es eine eindeutige Nichtnullrelation mit bewegtem Covektor null und ξ-Bit eins. Wähle sie als zweite Relation und normiere die erste durch Addition der zweiten auf ξ-Bit null:
```
h^T G + Σ_j Y_j^T C_j = 0,          h(w)=1,
ξ + Σ_j Z_j^T C_j = 0.
```
Durch einen linken Basiswechsel, der w=e₁ festhält, ist h=e₁* wählbar. Aus der Tafel muss mindestens eine der Z_j-Formen Wert eins auf w haben. Ersetze G durch G+Σ α_j C_j, so dass jedes Y_j modulo span(h) normiert wird. Die konstante Spaltenfamilie ist damit ein Unterraum eines festen F₂⁵ (Z_j in drei Bits, Y_j modulo h in zwei Bits). Es gibt genau 307 Unterräume, die nicht ganz im Hyperraum Z_1=0 liegen: 374−67. Jede tatsächliche Konfiguration ist durch einen solchen Unterraum mit höchstens n₀ Basisvektoren repräsentiert. Wir erlauben **alle** 307, selbst wenn n₀ in einem Einzelprofil kleiner wäre.

[N] `twist_plane1.py`: Für jeden dieser Unterräume den genauen W_local=ann der zwei Relationen bilden und den universellen τ-Spanntest aus §2.1 anwenden, diesmal auf dem tatsächlichen Kodimension-zwei-Raum. Die 307 Formen teilen sich nach dem Rang r der konstanten Spaltenfamilie wie folgt:

| r | Eingänge | bleiben nach reinem Inputspanntest | danach Outputpreisverteilung |
|---:|---:|---:|---|
| 1 | 16 | 0 | – |
| 2 | 120 | 30 | Preis 1: 12; Preis 2: 18 |
| 3 | 140 | 117 | Preis 1: 3; Preis 2: 90; Preis 4: 24 |
| 4 | 30 | 30 | Preis 2: 30 |
| 5 | 1 | 1 | Preis 2: 1 |
| Summe | 307 | 178 | **kein Preis null** |

[H/N] `twist_output.py`: Erzeuge für jedes der 178 verbliebenen W_local den ganzen möglichen Y-Produktraum P_Y aus allen linken Paaren (p=0, q=0 oder p=q; p,q nicht beide null), mit den rechten Paaren aus den wirklichen gleichzeitigen polynomialen Transportergleichungen. Für L₀ werden sämtliche Kreuzmatrizen der lokalen binären Karten aufgebaut. Berechne den Rang von τ(L₀^⊥) modulo P_Y. Alle Preise sind positiv. Im vorliegenden Fall ist L=[A]_×T und somit e=0 in OQ. Widerspruch für alle 178. Damit fällt der **gesamte Grad-eins-Typ**, unabhängig von m.

Ein Outputpreis ist hier unverzichtbar für den kurzen Weg: Der reine Inputspanntest lässt tatsächlich 178 der 307 Formen bestehen. Das sind keine Algorithmen, sondern ein genauer Gegenbefund zu einer zu schwachen universellen Spanntest-Version.

[N] Unabhängige Kontrolle aller 178 Preise mit der transponierten Formel aus OQ und direkten F₈-Gleichungen statt der Polynomkoeffizienten: exakt dieselbe Verteilung, inkl. aller Preis-1-Fälle. Jeder positive Preis besitzt somit einen kleinen linearen Zeugen, ohne einen einzigen 69er- oder 74er-Faktor aufzubauen.

## 6. Grad zwei mit zwei bewegten Karten

[H] Die Einzelrelationstafel verlangt, dass die Relationenebene in ihren sieben bewegten/ξ-Dualkoordinaten injektiv projiziert wird. Ihre Projektion ist daher eine Zweiebene in F₂⁷. Von den dort möglichen Ebenen bleiben nach Prüfung ihrer **drei** Nichtnullworte gegen die Menge der in §4.2 überhaupt verträglichen bewegten Koeffizienten genau 24. Wähle je Ebene eine feste Basis h,g. Die zwei bewegten Spaltenpaare in A*⊕A* spannen in diesen 24 Fällen jeweils einen Zweierraum D. Jede konstante Spalte kann nach §4.3 modulo D reduziert werden; der verbleibende Unterraum liegt in einem festen Viererraum F₂⁶/D und hat daher höchstens 67 Möglichkeiten. Die Zahl der physisch vorhandenen konstanten Karten wird wiederum nicht als Filter missbraucht.

[N] `twist_plane2.py`: 24·67=1.608 Normformen. Für jede die drei tatsächlichen konstanten Spanne E₁,E₂,E₁+₂ aus den gewählten Spalten bilden und die vollständige Einzelrelationstafel mit diesen Spannen (nicht nur deren Dimensionen) erneut anwenden. 1.596 fallen. In den letzten zwölf Relationenpaaren ist die zweite Relation die **reine ξ-Richtung** (zwei bewegte Covektoren null und alle konstanten Covektoren null, ξ-Bit eins). Damit verlangten sie ξ=0. Das widerspricht schon der Rang-eins-Richtung G_*=w⊗ξ≠0. Als unabhängige zusätzliche Kontrolle ergibt OQ bei allen zwölf einen Preis eins. Sie fallen somit auch ohne Verwendung der ξ-Nullwidersprüche durch den Outputtest für h*=0.

Hiermit sind auch beide Grad-zwei-Typen erledigt, und zusammen mit dem Grad-eins-Typ und der symmetrischen Alternative ist **Satz V0 hergeleitet/nachgerechnet**.

### 6.1 Geltungsbereich

[H/Ü] Die V-h-Profile mit h*=0 und d=1 (E₁₁,14.7) erfüllen nach Astra §1 a_Ω≤2; damit fallen sie mit dem neuen einheitlichen Satz. Bei 14.8 (d=2) fällt der Teil a_Ω=2, während a_Ω=3,4 nicht behandelt sind. Die Herleitung benötigt keine kleineren binären Rangwerte, soweit die Rahmenlemmata, G3 und die Zählsätze aus Astra ohne diese vorausgesetzt werden.

**Lean-Bedeutung [V]:** Der neue Satz ist ein Ersatzkandidat für die ausgedehnte E₁₁- und 14.7-Fallanalyse. Er spart sie nicht automatisch vollständig, solange der Astra-Kern und die Rahmenbrücke noch nicht formalisiert sind. Sein endlicher Schluss besteht aus winzigen Bit- und Polynommatrixregistern: sieben symmetrische Klassen, 30 Quotienten, 2.557 Hyperraumzeilen, 307 sowie 1.608 paarweise normalisierte Relationenfälle. Alle Spaltenränge haben feste, von m unabhängige Größen; der Outputpreis kann durch den dualen Zeugen als lineare Rangprüfung formalisiert werden. Das ist wesentlich aussichtsreicher für Lean als die Wiederkehr der ursprünglichen E₁₁-/14.7-Faktorlisten. Erst nach Fremdgegenlesung und einem Lean-Pilot lässt sich eine Einsparung in Sitzungen beziffern.

## 7. Was sich auf h*=1 überträgt – genaue Grenze, kein neuer Gesamtausschluss

[H] OQ bleibt gültig, wenn L einen zusätzlichen Outputkanal gegenüber dem Kreuzspann enthält; dann ist ein Preis ≥2 bereits ein Widerspruch zur Grenze eins. Für j=1 und eine eindimensionale Kreuzkernrichtung trägt die symmetrische Alternative unverändert, weil ihr Widerspruch gar nicht vom Outputpreis abhängt. Bei Rang eins hat die Auswertung F_all nun je nach k_H eine Bild-Kodimension eins oder zwei (m=3n); unsere Hyperraumtafel bleibt notwendiger Eingang. Im Grad-zwei-Rang-zwei-Polynomtyp ist die pure ξ-Relation weiterhin unmöglich, und im reinen Grad-zwei-Doppelrelationszweig scheitert die ξ-Richtung wie oben. Für die Grad-eins-Doppelrelationen bleiben 15 Formen mit Outputpreis eins, die durch einen möglichen zusätzlichen Kanal nicht mehr gestrichen werden können. Bei nur einer binären Relation zeigt `twist_h1.py` zudem Preis-0/1-Zeugen; der Outputpreis allein reicht dort nicht.

[H/N] Auch für h*=0 und a_Ω>2 lässt sich ein echter bedingter Teil übertragen: Falls j=1 und der Kreuzoperator wiederum eine Kerngerade hat, ist sein Bild L₀ von Dimension 3n+2 und der Outputüberschuss e≤a_Ω−2. Die Eingangs-Kodimension bleibt zwei. Beide Grad-zwei-Typen und die symmetrische Alternative fallen unverändert. Im Grad-eins-Typ lässt a_Ω=3 nur die 15 Preis-1-Formen stehen (163 der alten 178 Preise fallen); a_Ω=4 entfernt wenigstens die 24 Preis-4-Formen. Das ist eine kleinere, gemeinsame Restbeschreibung für die betreffenden Zweige von 14.8, **nicht** der Ausschluss des ganzen a_Ω=3/4-Zweigs: dort können j>1 oder eine injektive Kreuzabbildung auftreten.

[H] Astra lässt bei h*=1 und a_Ω=2 auch j=2 bzw.3 und eine Kreuzabbildung ohne eindimensionalen Kern zu. Unsere Dichotomie und damit die Polynomnormalform darf dort nicht vorausgesetzt werden. Das ist die genaue strukturelle Hürde für C₁₂ und 15.9, nicht eine offene bloße Frobenius-Spezialisierung. Im nächsten allgemeinen Schritt müsste die Beziehung zwischen minimalen Indizes eines mehrdimensionalen Kreuzkerns und dem erforderlichen Outputquotientenrang hergestellt werden. Bei h*=0,a_Ω=3,4 ist zumindest der minimale Quotient für jede zusätzliche Transporterklasse frei von Rang-eins-Matrizen; die Breite von j ist dadurch beschränkbar, aber die eben verwendete eindeutige Kreuzkerngerade fehlt. Für diese Fälle behaupte ich keinen Ausschluss.

## 8. Reproduktion und Gegenproben

Alle Tabellen werden durch kleine Python-3-Programme im gemeinsamen ZIP ausgeführt. `twist.py`, `twist_rankone.py`, `twist_normalize.py`, `twist_hyper.py`, `twist_plane1.py`, `twist_output.py`, `twist_plane2.py`, `twist_h1.py`, `twist_audit.py` (sowie Hilfsdateien). Standardbibliothek; kein externer Solver. Kein stochastischer Schritt in den Entscheidungsrechnungen. Ausgabe ohne Zeitangaben, SHA256SUMS, POSIX-run.sh mit exaktem Referenzvergleich.

Gegenproben:

1. Echter binärer 79er: alle 79 Produkte, 16 Spalten, Brent-Identität anhand aller 48 Ausgabekoordinaten unabhängig überprüft. Ω-Ausgabespann Rang 17, Y-Eingabespann Rang 62; der Outputpreis gegenüber der wirklichen L-Hülle ist null. Wird absichtlich eine echte tragende Outputrichtung entfernt, hat die transponierte OQ-Prüfung Preis eins. Das kontrolliert die Vorzeichen und die Richtung der notwendigen Bedingung.
2. Weglassen der obersten Polynomkoeffizienten 3 und 4 in einer bewusst verfälschten R9-Rechnung: Kontrollpaar (f,g,p,q)=(1,2,0,2) hat exakten Gleichungsrang 5, verkürzter Test nur 4. Der unabhängige F₈-Test erkennt den Fehler.
3. Weglassen des Outputquotiententests im Grad-eins-Zweig: 178 explizite Hyperraum-/Planarklassen bestehen, gegenüber null nach OQ.
4. Über 3.000 unabhängige Gleichungsraumvergleiche in F₈ und unabhängige duale Ränge für sämtliche 178 Grad-eins-Outputpreise und die zwölf Grad-zwei-Endzeugen, wie §5–6.

Der vollständige POSIX-Prüflauf wurde mit gesetztem PYTHONSAFEPATH und zwei parallelen Markierungsjobs am Stück ausgeführt. Rückgabecode 0; alle Referenzdateien identisch. Keine Laufzeiten in den Referenzen.
