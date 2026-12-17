Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Das Profil \((u,q,l,s)=(0,0,d,0)\) fällt im **gesamten Schwellenrand L5** für \(p=3,\ n\ge7,\ n\le m<m_0(n,3)\). | **hergeleitet:** Charakteristikfreier Prosabeweis relativ zur analytischen Restprofilreduktion. Ein Teilrückkehrraum liefert mehr als \(3d\) gewichtete Quadriken in einem Schnitt der Dimension \(3d\). | Unabhängig gegenlesen: gemeinsame Zielhyperebene, Ableitungsidentität einschließlich Charakteristik 2 und Anwendung der Restprofilreduktion. |
| Insbesondere \(R_K(\langle7,3,7\rangle)\ge77\) und \(R_K(\langle7,3,8\rangle)\ge87\) über jedem Körper. | **hergeleitet:** Beide Fälle verlangen 21 unabhängige Quadriken in einem Raum der Dimension 18. | Kein separater Kleinformatbeweis; dieselbe Gegenlesung wie für L5. |
| **L6 fällt mit demselben Argument**, soweit die angegebene Restprofilreduktion für \(p\ge4\) gilt. | **hergeleitet:** Der Beweis benutzt nur \(a=p-1\ge2\) und \(\delta\le\lfloor d/2\rfloor-1\), nicht \(a=2\). | Reichweite der übernommenen (K-P+)-Reduktion für L6 gegenlesen. Kein neuer L6-Fallscan. |

# Schwellenrand: Eine gemeinsame Zielhyperebene statt einer festen Rückkehrhyperebene

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: `main` bei [c5a0c96a5d106880e9881e785b8adfde66a8bce9](https://github.com/Justus42/matmul-rank-n2m/tree/c5a0c96a5d106880e9881e785b8adfde66a8bce9). [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/c5a0c96a5d106880e9881e785b8adfde66a8bce9/erkundung/format-npm/auftrag-chatgpt-schwellenrand.md). Kein Lean, keine Repo-Änderung und keine neue Profilaufzählung.

## 1. Profil und Notation

**übernommen (Quelle).** [Opus, Lückenkarte und analytische Reduktion, §§1 und 3](https://github.com/Justus42/matmul-rank-n2m/blob/c5a0c96a5d106880e9881e785b8adfde66a8bce9/erkundung/format-npm/opus-plus-zwei-ueberall.md) reduziert L5/L6 bei der hypothetischen Länge \(r=(n+p)m+d\) auf \(u=q=s=0,\ \rho=l=d,\ k=am\), wobei \(d=n-1,\ a=p-1,\ m\ge n=d+1\). Weiter gilt nach (K-P+) und (1)
\[
 a\le\delta\le
 \begin{cases}
 \lfloor d/2\rfloor-1,&a=2,\\
 \lfloor d/a\rfloor-a+1,&a\ge3 .
 \end{cases}
\]
Insbesondere \(1\le\delta\le\lfloor d/2\rfloor-1\). Diese analytische Reduktion wird als Eingang übernommen, nicht neu bewiesen. S1 schließt die kürzeren Längen im fraglichen Bereich bereits aus.

**übernommen (Quelle).** In [S1, §§3 und 5.1](https://github.com/Justus42/matmul-rank-n2m/blob/c5a0c96a5d106880e9881e785b8adfde66a8bce9/erkundung/format-npm/chatgpt-stapleton-plus-eins.md) ist \(F=K(z_1,\ldots,z_a)\), \(U=Y^a\) mit \(Y=F^m\) und \(X=F^n\). Der rechte Eingaberaum \(B=B(U)\subset F^r\) hat Dimension \(b=am\), und \(P=\mathcal A B\) hat Dimension \(b+l\). Bei einer Basis \(x_0,\ldots,x_d\) von \(X\) gilt \(q_{x_0}=1\); \(F_x:U\to P/B\) sendet \(\eta\) auf \(q_x B_\eta\bmod B\), wobei Produkte koordinatenweise gemeint sind. \(x_1\) wird mit maximalem Rang gewählt. Da \(D_R=0\), ist \(U'=U\), und ich schreibe \(f_i=F_{x_i}\). Setze
\[
N=\ker f_1,\qquad D=\sum_{i=2}^{d}f_i(N)\subseteq P/B.
\]
Dann ist \(\dim N=b-d\), \(\dim D=\delta\). \(\dim P=b+d\) im Restprofil. Der Buchstabe \(D\) hier bezeichnet das kleine **Ziel** gemeinsamer Rückkehrfehler, nicht den (leeren) Rückkehrkern \(D_R\).

## 2. Die Änderung gegenüber dem früheren Teilkern

**hergeleitet.** Wähle eine beliebige Hyperebene \(D'\subset D\) und fixiere sie **im Ziel**. Definiere
\[
N'=\{\eta\in N:f_i(\eta)\in D'\ \text{für }i=2,\ldots,d\}.
\]
Jedes \(i\) stellt nur **eine** skalare Bedingung, denn \(D/D'\) ist eindimensional. Folglich
\[
\dim N'\ge (b-d)-(d-1)=b-2d+1.
\tag{Z}
\]
Wegen \(b=am\ge2(d+1)\) ist die rechte Seite mindestens 3. Anders als bei [Opus §4 (Q-H)](https://github.com/Justus42/matmul-rank-n2m/blob/c5a0c96a5d106880e9881e785b8adfde66a8bce9/erkundung/format-npm/opus-plus-zwei-ueberall.md#4-gescheiterter-ansatz-preis-auf-einem-teilkern-q-h) wird also nicht im Voraus verlangt, dass \(\eta\) für eine bestimmte Familie von linken Richtungen zurückkehrt.

**hergeleitet.** Für jedes \(\eta\in N'\setminus\{0\}\) wählen wir erst **danach** seinen eigenen Teilrückkehrraum
\[
H_\eta=\{x\in X:F_x(\eta)=0\}.
\]
Die Abbildung \(x\mapsto F_x(\eta)\) nimmt Werte in \(D'\) an: Die Bilder unter \(x_0,x_1\) sind null, die anderen liegen in \(D'\). Also \(\dim H_\eta\ge n-(\delta-1)=d+2-\delta\). Somit haben wir zugleich einen großen Pool \(N'\) für die Koordinatenverkürzung und für jeden daraus gewählten Vektor einen hinreichend großen Teilrückkehrraum. Dass die Räume \(H_\eta\) mit \(\eta\) wechseln, ist unproblematisch, weil der quadratische Preis nur beim **einen** schließlich ausgewählten Vektor bezahlt werden muss.

## 3. Der gewichtete Preis für diesen einen Teilrückkehrraum

**übernommen (Quelle).** Wir benutzen die Brent- und Ableitungsidentitäten aus [S1 §§3 und 5.1](https://github.com/Justus42/matmul-rank-n2m/blob/c5a0c96a5d106880e9881e785b8adfde66a8bce9/erkundung/format-npm/chatgpt-stapleton-plus-eins.md). Zur unabhängigen Prüfbarkeit wird das für den beweglichen Teilraum benötigte Stück von [Opus (Q-H), §4](https://github.com/Justus42/matmul-rank-n2m/blob/c5a0c96a5d106880e9881e785b8adfde66a8bce9/erkundung/format-npm/opus-plus-zwei-ueberall.md#4-gescheiterter-ansatz-preis-auf-einem-teilkern-q-h) hier hergeleitet. Schreibe \(A_x\) für den rohen linken Auswertungsvektor, \(u_0=A_{x_0}\), \(q_x=A_x/u_0\) und \(W\) für die rohe konstante Ausgabeabbildung. Für \(i=1,\ldots,a\) ist \(A_x^{(i)}\) die Auswertung mit der konstanten inneren Zeile \(e_i^*\); \(D_y^{(0)}\) bezeichnet die rechte Auswertung an \(e_0 y^{\mathsf T}\), und \(\pi_i\) den i-ten Kanal von \(U\). Die drei Identitäten lauten \(W(A_xB_\zeta)=0\), \(W(A_x D_y^{(0)})=x\otimes y\) und \(W(A_x^{(i)}B_\zeta)=x\otimes\pi_i\zeta\).

**hergeleitet.** Fixiere nun \(\eta\ne0\) und \(H=H_\eta\). Mit \(\mu=B_\eta/u_0\) definiert \(A_x\mu=B_{E_\eta x}\) für \(x\in H\) eine lineare Abbildung \(E_\eta:H\to U\), weil \(q_x B_\eta\in B\) und \(B:U\to B\) injektiv ist. (SN) macht \(E_\eta\) injektiv. Für \(x,x'\in H\) differenziere \(A_x\mu=B_{E_\eta x}\) nach \(z_i\), multipliziere mit \(A_{x'}\) und wende \(W\) an. Es ergibt sich
\[
W\big((\partial_i\mu)A_x A_{x'}\big)
=-x'\otimes\pi_i E_\eta x-x\otimes\pi_i E_\eta x'.
\tag{A}
\]
Der Term mit \(A_{\partial_i x}\) verschwindet, weil \(\mu A_{x'}=B_{E_\eta x'}\) und \(W(A_{\partial_i x}B_\zeta)=0\). Man fordert **nicht**, dass \(\partial_i x\) wieder in \(H\) liegt. Rechts verschwindet der Ableitungsterm \(B_{\partial_i(E_\eta x)}\) nach Multiplikation mit \(A_{x'}\) und Anwendung von \(W\); der übrige Term kommt von der Ableitung der inneren Kanalbasis \(v_j=e_j-z_j e_0\). Alle Ableitungen bleiben im rein transzendenten \(F\).

**hergeleitet.** Wähle eine Basis \(h_1,\ldots,h_e\) von \(H\), wobei \(e\) hier nur \(\dim H\) bezeichnet, nicht den Längenüberschuss. Angenommen, eine Quadrik \(Q(Z)=\sum_{k\le l}T_{kl} Z_k Z_l\) erfülle \(\mu Q(A_{h_1},\ldots,A_{h_e})=0\). Koordinatenweise folgt für alle \(i\) auch \((\partial_i\mu)Q(A_{h_1},\ldots,A_{h_e})=0\): Ist der Auswertungswert nicht null, ist \(\mu\) an dieser Koordinate das Nullelement von \(F\). Wir differenzieren **nicht** die Koeffizienten von \(Q\). Mit (A) folgt für jede Zeile \(k\) der Matrix \(T+T^{\mathsf T}\) und jeden Kanal \(i\), dass \(\pi_i E_\eta(\sum_l(T+T^{\mathsf T})_{kl}h_l)=0\). Weil die Kanäle gemeinsam injektiv sind und \(E_\eta\) injektiv ist, folgt \(T+T^{\mathsf T}=0\).

**hergeleitet.** Für \(\operatorname{char}K\ne2\) folgt aus der oberen Dreiecksform \(Q=0\). In Charakteristik 2 bleiben nur Quadrate. Die linken Koordinaten-Auswertungsformen auf dem Träger \(B_\eta\ne0\) spannen \(H^*\), denn \(\mu A_x=B_{E_\eta x}\) ist injektiv auf \(H\). Die verbliebene Summe von Quadraten verschwindet auf diesen Formen; durch Additivität und quadratische Skalierung verschwindet sie damit insbesondere auf einer Basis von \(H^*\). Eine reine Quadratform in Charakteristik 2, die auf einer Basis verschwindet, ist das Nullpolynom (nach jedem linearen Basiswechsel wieder reine Quadratsumme). Das beweist in jeder Charakteristik
\[
\dim\bigl(\mathcal A_H^2 B_\eta\bigr)
=\binom{\dim H+1}{2},\qquad \mathcal A_H=q_H.
\tag{Q}
\]
Hier unterscheiden sich die gewichteten Vektoren \(\mu A_x A_{x'}\) von \(q_xq_{x'}B_\eta\) nur um den gemeinsamen invertierbaren Diagonalfaktor \(u_0\). Außerdem \(\mathcal A_H^2 B_\eta\subseteq P\), weil \(\mathcal A_H B_\eta\subseteq B\). Es wird keine Injektivität der Kreuzterme außerhalb von \(H\) behauptet.

## 4. Verkürzung und Widerspruch

**hergeleitet.** Wähle \(b-2d\) Koordinaten, deren Einschränkungen auf \(B(N')\) linear unabhängig sind. Das geht nach (Z) und Injektivität von \(B\). Sie sind dann auch auf \(P\) linear unabhängig. Ihr gemeinsamer Nullraum **in \(P\)** hat daher Dimension
\[
(b+d)-(b-2d)=3d.
\]
Sie verbrauchen weniger Bedingungen als \(\dim N'\). Wähle also \(\eta\ne0\) in \(N'\), für den \(B_\eta\) dort null ist. Dann liegen auch alle gewichteten Quadriken aus (Q) in diesem 3d-dimensionalen Schnitt. Wichtig ist die Reihenfolge: Zielhyperebene wählen, Koordinaten verkürzen, \(\eta\) wählen, *seinen* Teilrückkehrraum verwenden.

**hergeleitet.** Mit \(u_*=\lceil d/2\rceil\) gilt \(\dim H_\eta\ge d+2-\delta\ge u_*+3\), da \(\delta\le\lfloor d/2\rfloor-1\). Deshalb fordert (Q)
\[
3d\ \ge\ \binom{\dim H_\eta+1}{2}\ \ge\ \binom{u_*+4}{2}\ >\ 6u_*\ \ge\ 3d .
\]
Die strikte Ungleichung folgt aus \(u_*^2-5u_*+12=(u_*-5/2)^2+23/4>0\). Das widerspricht dem Restprofil. (KD), (KZ), ein nc-Rang-Zeuge und die Mehrschnitte werden im **neuen Ausschluss** nicht benötigt; soweit sie in die vorausgesetzte Restprofilreduktion eingehen, bleiben sie Eingänge.

**hergeleitet.** Bei \(n=7,p=3\) gilt \(d=6,\delta=2\). Für \(m=7\) bzw. \(8\) ist \(b=14\) bzw. \(16\); der Pool \(N'\) hat mindestens 3 bzw. 5 Dimensionen. Man verkürzt um 2 bzw. 4 Koordinaten und erhält beide Male 18 Dimensionen in \(P\). Die mögliche Rückkehr erfolgt jeweils auf mindestens 6 linken Richtungen, was 21 Dimensionen erzwingt. Damit fallen Länge 76 bzw. 86 und zusammen mit S1 auch die kürzeren Längen.

**hergeleitet.** Für L6 folgt aus \(\lfloor d/a\rfloor-a+1\le\lfloor d/2\rfloor-1\) bei \(a\ge3\) dieselbe verwendete \(\delta\)-Schranke. Auch \(b\ge2(d+1)\) bleibt gültig. Daher trägt derselbe Widerspruch ohne weiteren mathematischen Fall, **sofern** die zitierte analytische Reduktion das Profil im gesamten angegebenen L6-Streifen wirklich erschöpft.

**offen.** Bitte als Erstes (Z), (A) und den Wechsel der Reihenfolge beim Verkürzen gegenlesen. Für den Gesamtschluss zusätzlich Opus §§1 und 3, insbesondere die Voraussetzungen von (K-P+) und den Schritt zu \(s=0,u=q=0\) in genau L5/L6 prüfen. Außerhalb dieser reduzierten Bereiche wird hier keine neue Schranke behauptet. Mit dem Ausschluss desselben Profils endet der Durchgang; kein separater MDS- oder shrunk-subspace-Angriff.
