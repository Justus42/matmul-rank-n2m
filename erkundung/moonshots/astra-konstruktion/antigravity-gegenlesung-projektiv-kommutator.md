# Gegenlesung: Projektive Schnittgeraden und projektiver Kommutator

Autor: Antigravity (Gemini 4 Helium)

## Kurztabelle

| Prüfpunkt | Aussage | Belegart | Urteil |
|---|---|---|---|
| 1. (P) Projektive Geraden, Punkt bei \(\infty\), duale Basis und Zählung | Für \(h=np-1\ge2\), \(h\le k\le q+1\) über \(\mathbb F_q\) gilt \(R\le(n+p)\binom{k}{h}+\binom{k}{h-1}\); mit \(k=q+1\) folgt Steigung \(\le n+p+h/(q-h+2)\) für \(q\ge h-1\). | hergeleitet; gerechnet (Kleinproben über \(\mathbb F_2,\mathbb F_4\)) | trägt |
| 2. (K) Kommutatoridentität (1) und Quotiententrennung | \([\partial_f,X_e]=\delta_{ef}(I+U_e)\) auf der gemeinsamen Monombasis; \(\partial_e\) nur als linearer Operator über \(V_{\rm nil}\), Produkte nur über \(V_{\rm ev}\). | hergeleitet | trägt |
| 3. (K) Projektive Auswertung, Ursprung bei \(q=3\), Bild von \(U_e\) | Auswertung auf \(\mathbb P^{s-1}(\mathbb F_q)\) ist Isomorphismus für \(V_1\) (\(q\ge3\)); bei \(q=3\) verschwindet \((M_Af_k)(0)=0\) identisch; \(\dim\operatorname{im}(U_e|_{V_1})=N_{s-1}\). | hergeleitet | trägt |
| 4. (K) Echte Primzahlpotenz \(\mathbb F_4\) | Für \((n,p)=(2,2)\), \(s=4\), \(m=N_4=85\), \(N_3=21\) gilt \(R=424=(2+2)\cdot85+4\cdot21\); alle \(115\,600\) Tensoreinträge stimmen über \(\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)\) überein. | gerechnet (Anhang) | trägt |

## Lesegrundlage

**übernommen (Quelle).** Ausschließlich gelesen wurden:

- `erkundung/moonshots/astra-konstruktion/schnittgeraden-744/chatgpt-schnittgeraden-744.md`, §2 (projektive Fassung), und `erkundung/moonshots/astra-konstruktion/schnittgeraden-744/pruefer-projektiv.py`;
- `erkundung/moonshots/astra-konstruktion/kommutator/chatgpt-projektiver-kommutator.md`, §1, und `erkundung/moonshots/astra-konstruktion/kommutator/begleitchat-tensorpruefer.py`.

Nicht Gegenstand dieser Gegenlesung sind die affine \(t\)-Fassung der Schnittgeraden (PR #1653), die Barriere in §3 der Schnittgeraden-Notiz sowie §§2–4 der Kommutator-Notiz. Die von `pruefer-projektiv.py` importierte Datei `pruefer.py` wurde nicht gelesen.

---

## Prüfpunkt 1: (P) Projektive Fassung der Schnittgeraden

**Urteil: trägt.**

### 1.1 Punkt im Unendlichen ohne globalen affinen Anker

**hergeleitet.** Für \(h=np-1\) wähle \(k\) paarweise verschiedene Punkte \(i=[x_i:y_i]\in\mathbb P^1(K)\) über einem beliebigen Körper \(K\) (insbesondere \(K=\mathbb F_q\) für beliebige Primzahlpotenzen \(q\), da \(|\mathbb P^1(\mathbb F_q)|=q+1\)). Jedem \(i\) wird eine nichtnull Linearform \(\ell_i(X,Y)=c_i(y_iX-x_iY)\) mit \(c_i\in K^\times\) zugeordnet, deren Nullstellenmenge genau die projektive Gerade \(i\) ist. Mit der Konvention \(0^0=1\) sind
\[
B_i[r,c]=x_i^{pr+c}y_i^{h-(pr+c)}
=(x_i^{pr}y_i^{p(n-1-r)})(x_i^cy_i^{p-1-c})=u_i[r]\,v_i[c]
\]
auch an den Randpunkten \([0:1]\) (\(B_0[r,c]=\delta_{r,0}\delta_{c,0}\)) und \([1:0]=\infty\) (\(B_\infty[r,c]=\delta_{r,n-1}\delta_{c,p-1}\)) wohldefinierte Rang-eins-Matrizen.

Die Paarung einer Matrix \(A\in K^{n\times p}\) mit einer homogenen Binärform \(f(X,Y)=\sum_{j=0}^h f_j X^j Y^{h-j}\in K[X,Y]_h\) lautet \(\langle A,f\rangle=\sum_{r=0}^{n-1}\sum_{c=0}^{p-1}A_{r,c}f_{pr+c}\). Für \(A=B_i\) ergibt sich \(\langle B_i,f\rangle=f(x_i,y_i)\), unabhängig von Charakteristik oder affiner Karte. Somit gilt \(\langle B_i,f\rangle=0\iff \ell_i\mid f\).

Für jede \(h\)-Menge \(I\) ist \(a_I=\prod_{i\in I}\ell_i\in K[X,Y]_h\). Für jede \((h-1)\)-Menge \(S\) wird ein \(s_0\in S\) gewählt und \(d_S=\ell_{s_0}\prod_{s\in S}\ell_s\in K[X,Y]_h\) gesetzt. Dies setzt \(S\ne\emptyset\), also \(h\ge2\) voraus (im Quelltext ausdrücklich genannt; für \(n,p\ge2\) ist \(h\ge3\)). Für jedes \(i\notin S\) sind alle \(s\in S\) (einschließlich \(s_0\)) von \(i\) verschieden, daher \(\ell_s(x_i,y_i)\ne0\) für alle \(s\in S\) und folglich im Körper \(K\) auch
\[
d_S(x_i,y_i)=\ell_{s_0}(x_i,y_i)\prod_{s\in S}\ell_s(x_i,y_i)\ne0,
\]
unabhängig davon, ob \(\infty\in S\) (sogar \(s_0=\infty\)) oder \(\infty=i\notin S\) liegt. Eine Umskalierung \((x_i,y_i)\mapsto\lambda(x_i,y_i)\) (\(\lambda\in K^\times\)) skaliert \(B_i\) und \(d_S(x_i,y_i)\) gleichermaßen um \(\lambda^h\), und eine Umskalierung von \(\ell_s\) skaliert \(d_S\) und \(d_S(x_i,y_i)\) gleichermaßen; der Quotient \(B_i/d_S(i)\) und die Auswertung \(\langle A,d_S\rangle B_i/d_S(i)\) sind daher vollständig repräsentantenunabhängig.

**Bemerkung zu den Randfällen \(h\le1\).** Für \(h=1\) (\(\{n,p\}=\{1,2\}\)) ist \(S=\emptyset\), sodass kein \(s_0\in S\) existiert. Für \(h\le1\) (\(\min(n,p)=1\)) gilt die Steigungsungleichung der Behauptung (P) dennoch trivial, weil \(R(\langle 1,p,m\rangle)=pm<(1+p)m+\binom{k}{h-1}\) beziehungsweise \(R(\langle 1,1,1\rangle)=1\le2\).

### 1.2 Duale Basis der Diagonalidentität und Offdiagonal-Aufhebung

**hergeleitet.** In §2 der Schnittgeraden-Notiz ist die Diagonalidentität nicht mit „(1)“ nummeriert; gemeint ist die Identität
\[
A=\langle A,a_I\rangle J_I+\sum_{i\in I}\langle A,d_{I\setminus\{i\}}\rangle\frac{B_i}{d_{I\setminus\{i\}}(i)}.
\]
Die \(h+1\) Formen \(\{a_I\}\cup\{d_{I\setminus\{i\}}:i\in I\}\) liegen in \(K[X,Y]_h\) (\(\dim_K K[X,Y]_h=h+1\)). Zum Nachweis der linearen Unabhängigkeit nehme man \(\lambda a_I+\sum_{i\in I}\mu_i d_{I\setminus\{i\}}=0\) an. Paarung mit \(B_j\) für ein festes \(j\in I\) liefert:
- \(\langle B_j,a_I\rangle=0\), da \(j\in I\);
- \(\langle B_j,d_{I\setminus\{i\}}\rangle=0\) für alle \(i\in I\setminus\{j\}\), da \(j\in I\setminus\{i\}\);
- \(\langle B_j,d_{I\setminus\{j\}}\rangle=d_{I\setminus\{j\}}(x_j,y_j)\ne0\), da \(j\notin I\setminus\{j\}\).

Daraus folgt \(\mu_j=0\) für alle \(j\in I\) und anschließend \(\lambda a_I=0\). Da \(a_I\) als Produkt nichtnuller Linearformen im Integritätsring \(K[X,Y]\) nichtnull ist, folgt \(\lambda=0\). Die Familie bildet also eine Basis von \(K[X,Y]_h\). Im Dualraum \((K[X,Y]_h)^*\cong K^{n\times p}\) gilt \(\langle B_i/d_{I\setminus\{i\}}(i),d_{I\setminus\{j\}}\rangle=\delta_{ij}\) und \(\langle B_i/d_{I\setminus\{i\}}(i),a_I\rangle=0\); der fehlende Dualbasisvektor \(J_I\) mit \(\langle J_I,a_I\rangle=1\) und \(\langle J_I,d_{I\setminus\{i\}}\rangle=0\) (\(i\in I\)) existiert daher eindeutig. Da \(d_S\) nur von \(S\) abhängt, stimmen die an verschiedenen Punkten \(I,J\supset S\) verwendeten Formen \(d_S\) exakt überein.

Für zwei verschiedene Knoten \(I=S\cup\{i\}\) und \(J=S\cup\{j\}\) (\(i\ne j\), \(i,j\notin S\)) ist \(S=I\cap J\) eindeutig (keine Mehrfachbelegung eines Offdiagonalblocks). Weil \(i\ne j\) in \(\mathbb P^1(K)\) gilt, sind \(\ell_i,\ell_j\) linear unabhängig und spannen die zweidimensionalen Linearformen auf; also existieren eindeutige \(\alpha,\beta\in K\) mit \(\ell_{s_0}=\alpha\ell_i+\beta\ell_j\) und nach Multiplikation mit \(\prod_{s\in S}\ell_s\) auch \(d_S=\alpha a_I+\beta a_J\). Mit \(C_{IJ}=u_iv_j^\top/d_S(j)\), \(P_{IJ}=-\beta C_{IJ}\) und \(Q_{IJ}=\alpha C_{IJ}\) gilt
\[
(PD_A-D_AQ)_{IJ}+\langle A,d_S\rangle C_{IJ}
=\langle A,-\beta a_J-\alpha a_I+d_S\rangle C_{IJ}=0.
\]
Die Produkte der Geraden haben die Form \(\langle A,d_S\rangle\cdot\sum_{j\notin S}v_j^\top b_{S\cup\{j\}}/d_S(j)\) mit Ausgabefaktor \(u_i\) am Block \(I=S\cup\{i\}\); jede Gerade kostet genau eine bilineare Multiplikation. Die Grundoperationen \(PD_A\) und \(D_AQ\) kosten \(pm\) beziehungsweise \(nm\) bilineare Multiplikationen.

### 1.3 Abgleich mit `pruefer-projektiv.py` und Kleinproben

**hergeleitet.** In `pruefer-projektiv.py` repräsentiert \(t=q\) den Punkt \(\infty=[1:0]\) mit `L(q) = [1, 0]` (Form \(Y\)), und endliches \(t\) den Punkt \([t:1]\) mit `L(t) = [-t % q, 1]` (Form \(X-tY\)). `coef(I)` baut die homogenen Koeffizienten in \(X^jY^{d-j}\); `ev(t, w)` liefert für \(t=q\) den Leitkoeffizienten `w[-1]`, sonst \(w(t,1)\); `outer(i, j)` liefert \(u_i[r]=\delta_{r,N-1}\) bei \(i=q\) (sonst \(i^{Pr}\)) und \(v_j[c]=\delta_{c,P-1}\) bei \(j=q\) (sonst \(j^c\)). Die Cramersche Regel (Zeilen 51–54) löst \(d_S=\alpha a_s+\beta a_t\) exakt auf (`det = a0*b1 - a1*b0 != 0` wegen \(u\ne v\)); Zeile 59 prüft exakt `a[t][j]*Pblock[l] - a[s][j]*Q[l] + d[j]*B[l] == 0`. Die Zeilen 60–66 bestimmen \(J_s\) aus einer nichtnull Komponente von `a[s]` und prüfen anschließend sämtliche Einträge `(j, l)` der Diagonalidentität. Das Skript prüft den 744-Spalten-Schnitt über \(\mathbb F_{17}\), nicht alle \(\binom{18}{15}=816\) Spalten.

**gerechnet.** Unabhängig davon wurde die projektive Blockidentität für \((n,p)=(2,2)\), \(h=3\) mit allen \(q+1\) Punkten über \(\mathbb F_2\) (Randfall \(q=h-1=2\): \(m=1\), \(3\) Ein-Punkt-Geraden, \(0\) Offdiagonalblöcke) und über \(\mathbb F_4\) (\(k=5\): \(m=10\), \(10\) Geraden, \(60\) Offdiagonalblöcke) ohne Abweichung nachgerechnet.

### 1.4 Zählung \(\binom{k}{h-1}\) mit \(k=q+1\) und Grenzfall \(q=h-1\)

**hergeleitet.** Auf der vollen Menge aller \(h\)-Teilmengen einer \(k\)-elementigen Teilmenge von \(\mathbb P^1(\mathbb F_q)\) gilt \(m=\binom{k}{h}\); die Zahl der Geraden ist genau die Zahl der \((h-1)\)-Teilmengen, also \(\binom{k}{h-1}\). Der Quotient lautet
\[
\frac{\binom{k}{h-1}}{\binom{k}{h}}=\frac{h}{k-h+1}.
\]
Für \(k=q+1\) ergibt sich \(k-h+1=q-h+2\), also die Produktzahl \((n+p)m+\binom{k}{h-1}\) und Steigung
\[
n+p+\frac{h}{q-h+2}.
\]
Für \(q=h-1\) ist \(k=h\), \(m=1\), der Nenner \(q-h+2=1>0\), und es existieren \(h\) Geraden mit je genau einem Knoten (keine Offdiagonalblöcke). Sämtliche Schritte der Konstruktion bleiben gültig. Durch direkte Blocksumme über \(t\) Kopien von \(\langle n,p,m\rangle\) überträgt sich der Quotient als obere Schranke auf die asymptotische Steigung \(L_{\mathbb F_q}(\langle n,p\rangle)\).

---

## Prüfpunkt 2: (K) Identität (1) und Quotiententrennung

**Urteil: trägt.**

**hergeleitet.** Sei \(q=p_0^r\) eine beliebige Primzahlpotenz, \(K=\mathbb F_q\) mit \(\operatorname{char} K=p_0\), und \(s=np\). Beide Quotienten
\[
V_{\rm nil}=K[x_e:e]/(x_e^q:e),\qquad V_{\rm ev}=K[x_e:e]/(x_e^q-x_e:e)
\]
besitzen als Normalformenbasis dieselbe Monombasis \(\mathcal B=\{x^\alpha:\alpha\in\{0,\dots,q-1\}^s\}\) der Dimension \(q^s\) (die Erzeuger \(x_e^q\) beziehungsweise \(x_e^q-x_e\) haben paarweise teilerfremde Leitterme und bilden jeweils eine Gröbner-Basis). Damit ist die Vektorraumidentifikation \(V_{\rm nil}\cong V\cong V_{\rm ev}\) über \(\mathcal B\) kanonisch und eindeutig.

Die Operatoren auf \(V=\operatorname{span}_K(\mathcal B)\) lauten auf einem Basismonom \(x^\alpha\):
- \(X_e^{\rm nil}(x^\alpha)=x^{\alpha+\epsilon_e}\) falls \(\alpha_e<q-1\), und \(0\) falls \(\alpha_e=q-1\);
- \(X_e(x^\alpha)=x^{\alpha+\epsilon_e}\) falls \(\alpha_e<q-1\), und \(x^{\alpha-(q-2)\epsilon_e}\) falls \(\alpha_e=q-1\);
- \(U_e(x^\alpha)=x^{\alpha-(q-1)\epsilon_e}\) falls \(\alpha_e=q-1\), und \(0\) falls \(\alpha_e<q-1\);
- \(\partial_e(x^\alpha)=(\alpha_e\bmod p_0)\,x^{\alpha-\epsilon_e}\) falls \(\alpha_e\ge1\), und \(0\) falls \(\alpha_e=0\).

Da \(\operatorname{char} K=p_0\mid q\) auch für echte Primzahlpotenzen \(q=p_0^r\) gilt, ist \(\partial_e(x_e^q)=q x_e^{q-1}=0\) in \(K[x_e]\). Das Ideal \((x_e^q:e)\) ist unter \(\partial_e\) stabil; \(\partial_e\) ist also eine wohldefinierte Derivation auf \(V_{\rm nil}\). (Auf \(V_{\rm ev}\) gilt dagegen \(\partial_e(x_e^q-x_e)=-1\notin(x_e^q-x_e)\), weshalb \(\partial_e\) dort keine Derivation ist.)

Für jedes \(x^\alpha\in\mathcal B\) gilt \(X_e^{\rm nil}U_e=X_eU_e\) (notiert als \(x_eU_e\)), da jedes Monom in \(\operatorname{im}(U_e)\) in der Variable \(e\) den Grad \(0<q-1\) hat (\(q\ge2\)). Fallunterscheidung auf \(x^\alpha\):
- \(\alpha_e<q-1\): \(U_e(x^\alpha)=0\) und \(X_e^{\rm nil}(x^\alpha)=x^{\alpha+\epsilon_e}=X_e(x^\alpha)\);
- \(\alpha_e=q-1\): \(x_eU_e(x^\alpha)=x^{\alpha-(q-2)\epsilon_e}=X_e(x^\alpha)\), also \((X_e-x_eU_e)(x^\alpha)=0=X_e^{\rm nil}(x^\alpha)\).

Damit gilt \(X_e=X_e^{\rm nil}+x_eU_e\) exakt in \(\operatorname{End}_K(V)\).

Für den Kommutator \([\partial_f,X_e]=[\partial_f,X_e^{\rm nil}]+[\partial_f,x_eU_e]\) in \(\operatorname{End}_K(V)\):
1. Ist \(f\ne e\), wirken die Operatoren auf disjunkte Variablen und kommutieren.
2. Für \(f=e\) in \([\partial_e,X_e^{\rm nil}]\):
   - Bei \(\alpha_e<q-1\): \(\partial_e X_e^{\rm nil}(x^\alpha)-X_e^{\rm nil}\partial_e(x^\alpha)=(\alpha_e+1-\alpha_e)x^\alpha=x^\alpha\) in \(K\).
   - Bei \(\alpha_e=q-1\): \(\partial_e X_e^{\rm nil}(x^\alpha)=0\) und \(X_e^{\rm nil}\partial_e(x^\alpha)=(q-1)x^\alpha=-x^\alpha\) in \(K\) (da \(q=0\) in \(\mathbb F_q\)), also \(0-(-x^\alpha)=x^\alpha\).
   Somit \([\partial_f,X_e^{\rm nil}]=\delta_{ef}I\). (Dies entspricht unmittelbar der Leibniz-Regel in \(V_{\rm nil}\).)
3. Für \(f=e\) in \([\partial_e,x_eU_e]\):
   - \(\partial_e x_e U_e(x^\alpha)\) ist \(0=U_e(x^\alpha)\) bei \(\alpha_e<q-1\), und \(\partial_e(x_e x^{\alpha-(q-1)\epsilon_e})=x^{\alpha-(q-1)\epsilon_e}=U_e(x^\alpha)\) bei \(\alpha_e=q-1\), also \(\partial_e x_e U_e=U_e\).
   - Jedes Monom in \(\operatorname{im}(\partial_e)\) hat in Variable \(e\) höchstens Grad \(q-2<q-1\), also \(U_e\partial_e=0\) und damit \(x_eU_e\partial_e=0\).
   Somit \([\partial_f,x_eU_e]=\delta_{ef}U_e\).

Addition liefert exakt \([\partial_f,X_e]=\delta_{ef}(I+U_e)\). Einsetzen von \(M_A=\sum_{j,l}A_{jl}X_{jl}\) und \(D_i(f)=\sum_k\partial_{ik}f_k\) ergibt
\[
D_i(M_Af_1,\dots,M_Af_p)-M_AD_i(f)
=\sum_{k=1}^p[\partial_{ik},M_A]f_k
=\sum_{k=1}^p A_{ik}(I+U_{ik})f_k,
\]
also exakt Gleichung (1):
\[
(AB)_i=D_i(M_Af_1,\dots,M_Af_p)-M_AD_i(f)-\sum_{k=1}^p A_{ik}U_{ik}f_k.
\]

**Sauberkeit der Trennung.** Es wird zu keinem Zeitpunkt in \(V_{\rm ev}\) differenziert. Alle Produkte \(M_Af_k\) und \(M_AD_i(f)\) werden als Multiplikation in \(V_{\rm ev}\) über punktweise Auswertung auf \(\mathbb F_q^s\) gebildet und vor jeder Ableitung eindeutig in die gemeinsame Monombasis \(\mathcal B\) von \(V\) zurückinterpoliert; erst auf diesen Normalform-Koeffizienten wirkt der lineare Operator \(\partial_{ik}\) (der mit der Derivation in \(V_{\rm nil}\) übereinstimmt). Die Komposition findet vollständig in \(\operatorname{End}_K(V)\) statt.

**Hinweis zu `begleitchat-tensorpruefer.py`.** In Zeile 61 wird `-1` als `q - 1` kodiert. Das ist für Primzahlen \(q\) exakt (im Kopfkommentar des Skripts gefordert); bei echten Primzahlpotenzen \(q=p_0^r\) ist dafür \(-1\in\mathbb F_q\) (also \(p_0-1\), in \(\mathbb F_4\) die \(1\)) einzusetzen.

---

## Prüfpunkt 3: (K) Projektive Auswertung, Ursprung bei \(q=3\) und Dimension von \(\operatorname{im}(U_e)\)

**Urteil: trägt.**

### 3.1 Restklassengradierung und Isomorphie für \(d=1\)

**hergeleitet.** Zerlege \(\mathcal B\) nach dem Gesamtgrad modulo \(q-1\) in Teilräume \(V_d=\operatorname{span}_K\{x^\alpha\in\mathcal B:\sum_e\alpha_e\equiv d\pmod{q-1}\}\) für \(d\in\mathbb Z/(q-1)\mathbb Z\). Beide Ideale respektieren diese Gradierung: \((x_e^q)\) ist homogen vom Grad \(q\), und \((x_e^q-x_e)\) verknüpft Grad \(q\) mit Grad \(1\equiv q\pmod{q-1}\). Die Operatoren verschieben den Grad wie folgt:
- \(X_e(V_d)\subseteq V_{d+1}\) (auch bei Reduktion \(q\mapsto1\));
- \(\partial_e(V_d)\subseteq V_{d-1}\);
- \(U_e(V_d)\subseteq V_d\) (da der abgezogene Grad \(q-1\equiv0\pmod{q-1}\) ist).

Die vollständige Auswertungsabbildung \(\operatorname{ev}:V_{\rm ev}\to K^{K^s}\) ist ein \(K\)-Algebrenisomorphismus (als \(s\)-faches Tensorprodukt der univariaten Lagrange-Interpolationen \(K[x_e]/(x_e^q-x_e)\xrightarrow{\sim}K^K\)). Für jedes \(c\in K^\times\) lässt die Skalierung \(x_e\mapsto cx_e\) das Ideal \((x_e^q-x_e)\) invariant (da \(c^q=c\) in \(\mathbb F_q\)). Auf \(x^\alpha\in V_d\) wirkt sie als Multiplikation mit \(c^{|\alpha|}=c^d\) (da \(c^{q-1}=1\) in \(\mathbb F_q^\times\)). Somit liegt \(\operatorname{ev}(V_d)\) im Eigenraum
\[
W_d=\{g:K^s\to K\mid g(cx)=c^dg(x)\text{ für alle }c\in K^\times,\ x\in K^s\}.
\]
Zerlege \(K^s=\{0\}\sqcup\bigsqcup_{[x]\in\mathbb P^{s-1}(K)}K^\times\cdot x\) in die \(N_s=(q^s-1)/(q-1)\) projektiven Bahnen und den Ursprung. Auf jeder Bahn ist \(g\in W_d\) durch seinen Wert an genau einem festen Repräsentanten eindeutig und frei festgelegt. Am Ursprung lautet die Bedingung \(g(0)=c^dg(0)\) für alle \(c\in K^\times\):
- Für \(d\not\equiv0\pmod{q-1}\) liefert ein Erzeuger \(c\) der zyklischen Gruppe \(K^\times\) der Ordnung \(q-1\) sofort \(c^d\ne1\), also \(g(0)=0\) und \(\dim W_d=N_s\).
- Für \(d\equiv0\pmod{q-1}\) ist \(g(0)\in K\) frei, also \(\dim W_0=N_s+1\).

Wegen \(\sum_d\dim V_d=q^s=(q-2)N_s+(N_s+1)=\sum_d\dim W_d\) und Injektivität von \(\operatorname{ev}\) gilt \(\operatorname{ev}(V_d)=W_d\) für alle \(d\). Insbesondere ist für \(q\ge3\) die Restklasse \(d=1\not\equiv0\pmod{q-1}\), sodass die Auswertung an je einem Vertreter der \(N_s\) Punkte von \(\mathbb P^{s-1}(\mathbb F_q)\) ein Isomorphismus \(V_1\xrightarrow{\sim}\mathbb F_q^{N_s}\) ist und \(\dim V_1=N_s\) gilt. Dies gilt für sämtliche Primzahlpotenzen \(q\ge3\).

### 3.2 Der Ursprung bei \(d+1\equiv0\), insbesondere \(q=3\)

**hergeleitet.** Für \(f_k\in V_1\) liegen die beiden Produktterme in \(V_2\) beziehungsweise \(V_1\):
- \(M_AD_i(f)\in V_1\): Zwar liegt \(D_i(f)\) in \(V_0\) und kann am Ursprung ungleich null sein (etwa \(\partial_{ik}(x_{ik})=1\)). Für die Rückgewinnung von \(M_AD_i(f)\in V_1\) wird aber wegen \(1\not\equiv0\pmod{q-1}\) nur die Auswertung auf den \(N_s\) projektiven Repräsentanten benötigt; dort tritt \(D_i(f)(0)\) nicht auf (am Ursprung gilt ohnehin \(a_A(0)D_i(f)(0)=0\)). Das kostet \(nN_s\) Multiplikationen.
- \(M_Af_k\in V_2\): Für \(q\ge4\) gilt \(2\not\equiv0\pmod{q-1}\), sodass die \(N_s\) projektiven Auswertungen allein einen Isomorphismus \(V_2\xrightarrow{\sim}\mathbb F_q^{N_s}\) bilden. Für \(q=3\) gilt \(q-1=2\) und daher \(d+1=2\equiv0\pmod2\): Die Auswertung von \(V_0\) braucht den Ursprung zusätzlich (\(\dim V_0=N_s+1\)). Da der linke Faktor \(a_A(x)=\sum_{i,k}A_{ik}x_{ik}\) homogen vom Grad \(1\) ist, gilt jedoch \((M_Af_k)(0)=a_A(0)f_k(0)=0\) identisch für alle Eingaben \(A,B\). Die letzte Spalte der inversen Auswertungsmatrix wird somit immer mit \(0\) multipliziert und entfällt ohne zusätzliche Multiplikation (`Int2 = inv_mod(evm(c2, P2), q)[:, :Ns]` in `begleitchat-tensorpruefer.py`). Das kostet in allen Fällen \(q\ge3\) genau \(pN_s\) Multiplikationen.

### 3.3 Dimension \(N_{s-1}\) der \(U_e\)-Bilder und Produktzahl

**hergeleitet.** Ein Basismonom \(x^\alpha\in V_1\) überlebt \(U_e\) genau dann, wenn \(\alpha_e=q-1\) ist; sein Bild \(x^{\alpha'}\) hat \(\alpha'_e=0\), \(0\le\alpha'_t<q\) für \(t\ne e\) und Gesamtgrad \(|\alpha'|=|\alpha|-(q-1)\equiv1\pmod{q-1}\). Umgekehrt ergänzt jedes solche \(\alpha'\) in den übrigen \(s-1\) Variablen sich durch \(\alpha_e=q-1\) eindeutig zu einem \(x^\alpha\in V_1\). Damit bildet \(U_e\) den Raum \(V_1\) auf den Raum \(V_1\) in den verbleibenden \(s-1\) Variablen ab. Nach §3.1 (für \(s\ge2\); im Fall \(s=1\) ist \(U_1|_{V_1}=0\) wegen \(1<q-1\) und \(N_0=0\)) gilt
\[
\dim\operatorname{im}(U_e|_{V_1})=N_{s-1}=\frac{q^{s-1}-1}{q-1}.
\]
Jede Koordinate \(\mu\) in diesem \(N_{s-1}\)-dimensionalen Bild von \(U_{ik}\) trägt in Gleichung (1) den Rang-eins-Term \(-A_{ik}\cdot(f_k)_{x_{ik}^{q-1}x^\mu}\cdot e_{i,\mu}\). Alle Ein- und Ausgänge von \(B\) und \(C\) stehen dabei in derselben Monombasis \(\mathcal B_1\) von \(V_1\). Die Gesamtzahl der Produkte ist exakt
\[
pN_s+nN_s+sN_{s-1}=(n+p)N_s+sN_{s-1}.
\]

**Hinweis zu `begleitchat-tensorpruefer.py`.** Die Zeile 58 (`if sum(mu) == 0: continue`) greift im angegebenen Geltungsbereich \(q\ge3\), \(d=1\) nie, da dort \(\sum\mu\equiv1\pmod{q-1}\) stets \(\ge1\) ist. Für einen Aufruf mit \(d=0\) oder \(q=2\) würde sie dagegen den konstanten Term \(\mu=0\) auslassen.

---

## Prüfpunkt 4: (K) Echte Primzahlpotenz \(\mathbb F_4\)

**Urteil: trägt.**

**gerechnet.** Mit dem im Anhang abgedruckten Python-3-Programm (nur Standardbibliothek) wurde die Konstruktion aus §1 für die echte Primzahlpotenz \(q=4\) über \(\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)\) (Elemente `0, 1, 2 = ω, 3 = ω+1`, Addition als XOR, \(\operatorname{char}\mathbb F_4=2\)) im Fall \((n,p)=(2,2)\), \(s=4\), \(d=1\) vollständig nachgerechnet.

Ergebnis der Programmausführung (`python3 verify_f4.py`, Laufzeit `0.246 s`):

```json
{"R": 424, "boundary": 84, "coefficients": 115600, "field": "F_4", "formula": 424, "m": 85, "mismatches": 0, "n": 2, "operator_checks": 4096, "p": 2, "s": 4, "seconds": 0.246, "u_dims": [21, 21, 21, 21]}
```

Nachgeprüfte Kennzahlen:
- \(m=N_4=(4^4-1)/(4-1)=255/3=85\); beide projektiven Auswertungsmatrizen \(V_1\) und \(V_2\) auf \(\mathbb P^3(\mathbb F_4)\) sind über \(\mathbb F_4\) invertierbar (\(85\times85\));
- Dimensionen der Bilder von \(U_e|_{V_1}\) für \(e=0,1,2,3\): je \(N_3=(4^3-1)/(4-1)=63/3=21\);
- Produktzahl: \(R=(2+2)\cdot85+4\cdot21=340+84=424\), davon `84` Randprodukte;
- Operatoridentität \([\partial_f,X_e]=\delta_{ef}(I+U_e)\) über \(\mathbb F_4\) für alle \(4^4\cdot4\cdot4=4\,096\) Tupel \((\alpha,f,e)\): `0` Fehler;
- Voller Brent-Tensor \(\langle 2,2,85\rangle\) der Größe \(4\times170\times170=115\,600\) Einträge über \(\mathbb F_4\): `0` Abweichungen (die bitgepackte \(\mathbb F_4\)-Skalarmultiplikation wird im Programm zusätzlich auf allen \(16\) Paaren gegen die \(4\times4\)-Multiplikationstabelle geprüft).

**gerechnet (ergänzende Stichprobe in Charakteristik 3).** Die Monom-Operatoridentität wurde zusätzlich für \((s,q)=(2,9)\) über \(\mathbb F_9=\mathbb F_3[t]/(t^2+1)\) geprüft (`324` Vergleiche, `0` Fehler). Ein voller Brent-Tensortest für \(q=9\) wurde nicht durchgeführt.

---

## Offene Punkte außerhalb dieser Gegenlesung

**offen.** Wie in beiden Quelldokumenten vermerkt, sind Prior-Art-Prüfung und Katalogvergleich für (P) und (K) nicht Gegenstand dieser Gegenlesung.

---

## Anhang: Python-3-Prüfprogramm für \(\mathbb F_4\)

```python
#!/usr/bin/env python3
"""Full Brent tensor verification of the projective commutator construction
over F_4 = F_2[w]/(w^2 + w + 1) for (n, p) = (2, 2), s = 4, m = N_4 = 85, d = 1.
Pure Python standard library only.
"""
from itertools import product

# F_4 = F_2[w] / (w^2 + w + 1):
# 0 -> 0, 1 -> 1, 2 -> w, 3 -> w + 1.
# Addition and subtraction are bitwise XOR (char F_4 = 2).
MUL = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)
INV = (0, 1, 3, 2)


def f4_pow(a, b):
    res = 1
    for _ in range(b):
        res = MUL[res][a]
    return res


def f4_add_vec(u, v):
    return [x ^ y for x, y in zip(u, v)]


def f4_scale_vec(k, v):
    row = MUL[k]
    return [row[x] for x in v]


def f4_inv_matrix(M):
    n = len(M)
    A = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            raise ValueError(f"Matrix is singular at column {c}")
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
        inv_p = INV[A[c][c]]
        A[c] = f4_scale_vec(inv_p, A[c])
        row_c = A[c]
        for r in range(n):
            if r == c or A[r][c] == 0:
                continue
            fac = MUL[A[r][c]]
            A[r] = [x ^ fac[y] for x, y in zip(A[r], row_c)]
    return [row[n:] for row in A]


def mat_vec(M, v):
    out = []
    for row in M:
        acc = 0
        for a, b in zip(row, v):
            if a and b:
                acc ^= MUL[a][b]
        out.append(acc)
    return out


def vec_mat(v, M):
    cols = len(M[0])
    out = [0] * cols
    for a, row in zip(v, M):
        if a == 0:
            continue
        fac = MUL[a]
        for j, b in enumerate(row):
            if b:
                out[j] ^= fac[b]
    return out


def pack_vec(v):
    lo = 0
    hi = 0
    for idx, x in enumerate(v):
        if x & 1:
            lo |= 1 << idx
        if x & 2:
            hi |= 1 << idx
    return lo, hi


def pack_scale(k, lo, hi):
    if k == 0:
        return 0, 0
    if k == 1:
        return lo, hi
    if k == 2:
        return hi, lo ^ hi
    return lo ^ hi, lo


def test_operator_f4(s):
    q = 4
    count = 0
    for ex in product(range(q), repeat=s):
        for i in range(s):
            for j in range(s):
                def der(e):
                    x = list(e)
                    c = x[i] & 1  # mod char(F_4) = 2
                    x[i] -= 1
                    return tuple(x), c

                def mulx(e):
                    x = list(e)
                    x[j] = 1 if x[j] == q - 1 else x[j] + 1
                    return tuple(x)

                acc = {}

                def add(t, u):
                    if u:
                        acc[t] = acc.get(t, 0) ^ u

                a, c = der(mulx(ex))
                b, d = der(ex)
                add(a, c)
                if d:
                    add(mulx(b), d)
                if i == j:
                    add(ex, 1)
                    if ex[i] == q - 1:
                        x = list(ex)
                        x[i] = 0
                        add(tuple(x), 1)
                assert not any(acc.values()), (ex, i, j, acc)
                count += 1
    return count


def check_f4(n=2, p=2, d=1):
    q = 4
    s = n * p
    allm = list(product(range(q), repeat=s))
    mons = {
        c: [
            v
            for v in allm
            if (sum(v) - c) % (q - 1) == 0 and (sum(v) > 0 or c == 0)
        ]
        for c in range(q - 1)
    }
    idx = {c: {v: j for j, v in enumerate(mons[c])} for c in mons}
    pts = [x for x in allm if next((a for a in x if a), 0) == 1]
    Ns = len(pts)
    Ns1 = (q ** (s - 1) - 1) // (q - 1)

    c1 = d % (q - 1)
    c2 = (d + 1) % (q - 1)
    c0 = (d - 1) % (q - 1)
    m = len(mons[c1])
    assert m == Ns == 85
    assert len(mons[c2]) == Ns

    def evm(c, P):
        M = []
        for x in P:
            row = []
            for v in mons[c]:
                val = 1
                for a, b in zip(x, v):
                    if b:
                        val = MUL[val][f4_pow(a, b)]
                row.append(val)
            M.append(row)
        return M

    Ev1 = evm(c1, pts)
    Ev2 = evm(c2, pts)
    Ev0 = evm(c0, pts)
    Int1 = f4_inv_matrix(Ev1)
    Int2 = f4_inv_matrix(Ev2)

    def der(c, e):
        cc = (c - 1) % (q - 1)
        M = [[0] * len(mons[c]) for _ in range(len(mons[cc]))]
        for j, v in enumerate(mons[c]):
            if v[e] & 1:  # char(F_4) = 2
                w = list(v)
                w[e] -= 1
                M[idx[cc][tuple(w)]][j] = 1
        return M

    D2 = [der(c2, e) for e in range(s)]
    D1 = [der(c1, e) for e in range(s)]

    # Check dimension of U_e(V_d)
    u_dims = []
    for e in range(s):
        img = [tuple(0 if t == e else v[t] for t in range(s)) for v in mons[c1] if v[e] == q - 1]
        assert len(set(img)) == len(img) == Ns1
        u_dims.append(len(img))

    # Build factor vectors (U, V, W) explicitly
    U, V, W = [], [], []
    Int1_cols = [[Int1[r][c] for r in range(Ns)] for c in range(Ns)]
    Int2_cols = [[Int2[r][c] for r in range(Ns)] for c in range(Ns)]

    for xi in range(Ns):
        x = list(pts[xi])
        col2 = Int2_cols[xi]
        col1 = Int1_cols[xi]
        for k in range(p):
            v = [0] * (p * m)
            v[k * m : (k + 1) * m] = Ev1[xi]
            w = [0] * (n * m)
            for i in range(n):
                w[i * m : (i + 1) * m] = mat_vec(D2[i * p + k], col2)
            U.append(x)
            V.append(v)
            W.append(w)
        for i in range(n):
            v = [0] * (p * m)
            for k in range(p):
                v[k * m : (k + 1) * m] = vec_mat(Ev0[xi], D1[i * p + k])
            w = [0] * (n * m)
            w[i * m : (i + 1) * m] = col1  # -1 == 1 in F_4
            U.append(x)
            V.append(v)
            W.append(w)

    nb = 0
    for e in range(s):
        i, k = divmod(e, p)
        for j, v0 in enumerate(mons[c1]):
            if v0[e] == q - 1:
                mu = tuple(0 if t == e else v0[t] for t in range(s))
                u = [0] * s
                u[e] = 1
                v = [0] * (p * m)
                v[k * m + j] = 1
                w = [0] * (n * m)
                w[i * m + idx[c1][mu]] = 1  # -1 == 1 in F_4
                U.append(u)
                V.append(v)
                W.append(w)
                nb += 1

    R = len(U)
    formula = (n + p) * Ns + s * Ns1
    assert R == formula == 424
    assert nb == s * Ns1 == 84

    # Sanity-check packed F_4 multiplication against MUL table
    for k in range(4):
        for x in range(4):
            lo, hi = pack_scale(k, x & 1, (x >> 1) & 1)
            assert (lo | (hi << 1)) == MUL[k][x]

    # Full Brent tensor verification over all s * (p*m) * (n*m) = 115,600 entries
    W_packed = [pack_vec(w) for w in W]
    checked = 0
    mismatches = 0
    for a in range(s):
        i, k = divmod(a, p)
        # Precompute active products for index a
        active = [(r, U[r][a]) for r in range(R) if U[r][a] != 0]
        # Accumulate T[a, b, :] as packed (lo, hi) over all c in 0..n*m-1
        acc_lo = [0] * (p * m)
        acc_hi = [0] * (p * m)
        for r, ua in active:
            wlo, whi = W_packed[r]
            vr = V[r]
            fac = MUL[ua]
            for b, vb in enumerate(vr):
                if vb:
                    slo, shi = pack_scale(fac[vb], wlo, whi)
                    acc_lo[b] ^= slo
                    acc_hi[b] ^= shi
        # Compare with target Brent tensor Tt[i*p+k, k*m+j, i*m+j] = 1
        for b in range(p * m):
            t_lo = 0
            if k * m <= b < (k + 1) * m:
                j = b - k * m
                t_lo = 1 << (i * m + j)
            if acc_lo[b] != t_lo or acc_hi[b] != 0:
                mismatches += 1
            checked += n * m

    assert mismatches == 0, f"{mismatches} row mismatches!"
    assert checked == s * (p * m) * (n * m) == 115600
    return dict(
        field="F_4",
        n=n,
        p=p,
        s=s,
        m=m,
        R=R,
        formula=formula,
        boundary=nb,
        u_dims=u_dims,
        coefficients=checked,
        mismatches=mismatches,
        operator_checks=test_operator_f4(s),
    )


if __name__ == "__main__":
    import json
    import time
    t0 = time.perf_counter()
    res = check_f4(2, 2, d=1)
    res["seconds"] = round(time.perf_counter() - t0, 3)
    print(json.dumps(res, sort_keys=True))
```
