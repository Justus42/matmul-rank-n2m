Außerhalb der Stufen, ungeprüft, kein Status.

# Produktvariante der Steigungsschranke für ⟨n,2,m⟩ über endlichen Körpern

**[übernommen (Quelle)]** Lesestand: `Justus42/matmul-rank-n2m`, `main`, fixiert auf [`0fbe99afbe84b14d89f1cb9ab2745227d683c893`](https://github.com/Justus42/matmul-rank-n2m/commit/0fbe99afbe84b14d89f1cb9ab2745227d683c893), Merge PR #1154. Gelesen: [chatgpt-spektralschranke-reichweite.md, §2](https://github.com/Justus42/matmul-rank-n2m/blob/0fbe99afbe84b14d89f1cb9ab2745227d683c893/erkundung/n2n/chatgpt-spektralschranke-reichweite.md) (Blob `e596b5a2258721a4eb9c29af4e57101f6c298efc`); [chatgpt-spektralprinzip-n3.md, §2.2](https://github.com/Justus42/matmul-rank-n2m/blob/0fbe99afbe84b14d89f1cb9ab2745227d683c893/erkundung/n2n/chatgpt-spektralprinzip-n3.md) (Blob `27c61ec880b475daaff830605e9b721fa4b09014`); [begleitchat-lesenotiz-diagnose-und-produkt.md, Abschnitt Produktvariante](https://github.com/Justus42/matmul-rank-n2m/blob/0fbe99afbe84b14d89f1cb9ab2745227d683c893/erkundung/n2n/begleitchat-lesenotiz-diagnose-und-produkt.md) (Blob `5bf9954958a491b166d49aa2860914ee324f0723`). Die ersten beiden Dateien wurden zunächst auf `a10f88006d6866db327553b6e11ef8efa80ab283` gelesen und haben auf dem endgültigen Lesestand dieselben Blob-SHAs; die Lesenotiz wurde inzwischen durch #1154 auf main verfügbar. Extern: Jason Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Version vom 12.10.2026, Satz 2, Lemmata 6, 10, 11, 13–15, insbesondere Gleichung (1) und §4.2.1; Abruf 14.12.2026. Nur gelesen; kein Lean, keine Repo-Änderung, keine Suche nach einzelnen Rängen.

## Ergebnis

**[hergeleitet]** Setze \(Q_q=q^2+q\). Für jeden festen endlichen Körper \(K=\mathbb F_q\) und \(m\ge n\ge4\) ergibt sich der folgende ungeprüfte Beweisvorschlag:

\[
 \boxed{R_{\mathbb F_q}(\langle n,2,m\rangle)\ge
 \left\lceil (n+2+\varepsilon^{\rm prod}_{n,q})m\right\rceil,\quad
 \varepsilon^{\rm prod}_{n,q}=\begin{cases}
 \dfrac{2}{18(q^2+q)-5},&n=4,\\[4pt]
 \dfrac{n-3}{(n-1)(q^2+q)},&n\ge5.
 \end{cases}}
\tag{E}
\]

**[hergeleitet]** Der Vorschlag von Dot für \(n\ge5\) trägt exakt. Die Produktabschätzung \(\rho\ge m/Q_q\) ist für **jedes** voll getragene \(x_0\) der starken Normalform gültig; es ist genau dasselbe \(\rho\) wie in Bilanz (5) der Reichweite-Datei. Der generische Minorenübergang der Spektralvariante entfällt hier. Für \(n=4\) ergibt der direkte Austausch der Spektralkette zunächst \(2/(18Q_q+1)\). Die zusätzliche, unabhängig hergeleitete Ungleichung \(\kappa\le t\) verbessert diese Konstante zu der in (E) angegebenen. Alle Aussagen gelten einschließlich Charakteristik 2. Die Konstanten sind nicht als optimal behauptet.

## 1. Teilfrage 1: Produktabschätzung und n ≥ 5

### 1.1 Normalform und unveränderte Bilanz

**[übernommen (Quelle)]** Wir verwenden Yangs starke Normalisierung und die Notation der Reichweite-Datei, §§1, 2.2. Sei eine minimale Zerlegung der Länge \(r\) gegeben, mit ursprünglichen Faktoren \(\alpha_t,\beta_t,C_t\) über \(K=\mathbb F_q\), \(1\le t\le r\). Arbeite über \(F=K(z)\), \(X=F^n\), \(Y=F^m\), mit transzendentem \(z\), innerer Zeile \(p=(1,z)\), innerer Spalte \(v=(-z,1)^T\). Schreibe

\[
 a(x)_t=\alpha_t(xp),\qquad B(y)_t=\beta_t(vy^T),\quad
 f_x(y)=a(x)\odot B(y),\quad W(c)=\sum_t c_t C_t.
\]

**[hergeleitet]** Die bilineare Identität liefert \(Wf_x(y)=0\), und \(W\) ist surjektiv auf \(F^{n\times m}\). Zur Kontrolle der starken Normalisierung gerade über \(F\): Für den Träger \(S\) der \(\beta\)-Auswertungen einer nichtnull rechten Eingabe \(M\in F^{2\times m}\) wähle eine innere Zeile \(p'\) mit \(p'M\ne0\). Die Zerlegungsidentität erzwingt die Injektivität von \(x\mapsto(\alpha_t(xp'))_{t\in S}\). Daher gibt es einen nichtnull maximalen Minor in der variablen inneren Zeile; er ist ein homogenes Polynom über \(K\), das bei \((1,z)\) nichtnull bleibt. Das Argument gilt für jeden realisierten Träger, auch wenn dieser erst über \(F\) realisiert wird. Somit

\[
 f_x(y)\ne0\quad(x\ne0,\ y\ne0).
\tag{1}
\]

**[hergeleitet]** Insbesondere ist \(f_x:Y\to F^r\) injektiv für jedes \(x\ne0\). Minimalität schließt Nullterme aus. Jede Form \(a_t\) ist daher nichtnull: ihr identisches Verschwinden über \(F\) würde das Verschwinden beider ursprünglicher Koeffizientenspalten bedeuten. Wähle über dem unendlichen \(F\) einen Vektor \(x_0\) mit \(a_t(x_0)\ne0\) für alle \(t\); ergänze zur Basis \(x_0,\dots,x_{n-1}\). Diese Wahl entspricht Yangs Normalform: Mit \(S=(x_0,\dots,x_{n-1})\), \(T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}\) sind die neuen Faktoren \(\alpha'_t(A)=\alpha_t(SAT^{-1})\), \(\beta'_t(B')=\beta_t(TB')\), \(C'_t=S^{-1}C_t\). Die erste Spalte links und zweite Zeile rechts geben die gewünschten Auswertungen; der Ausgabekern bleibt unverändert. Wir behalten die ursprünglichen Koeffizienten über \(K\) für die spätere Produktidentität.

**[übernommen (Quelle)]** Setze \(J=f_{x_0}(Y)\) (Dimension \(m\)), \(\mathcal Q=\ker W/J\), \(F_x=f_x\bmod J\), \(F_i=F_{x_i}\) für \(1\le i\le n-1\). Definiere \(L:Y^{n-1}\to\mathcal Q\) als Summenabbildung der \(F_i\), \(H\) als ihre alternierende Augmentation (Nulldiagonale auch in Charakteristik 2), \(l=\operatorname{rk}L\), \(h=\operatorname{rk}H\) und

\[
 \rho=\max_{\gamma\in F^{n-1}}\operatorname{rk}\Big(\sum_{i=1}^{n-1}\gamma_i F_i\Big).
\tag{2}
\]

**[hergeleitet]** Setze \(e=r-(n+2)m\). Dann \(\dim\mathcal Q=m+e\), \(\rho\le l\le m+e\), \(\rho\le m\). Yangs Lemma 10, Gleichung (1), gibt für diese Normalform

\[
 (n-1)e\ge h-l.
\tag{3}
\]

**[übernommen (Quelle)]** Die präzisierte Sternabschätzung aus der Reichweite-Datei, Gl. (2), gibt bei Wahl von \(x_1\) mit \(\operatorname{rk}F_1=\rho\), \(N=\ker F_1\), \(\delta=\dim\sum_{i=2}^{n-1}F_i(N)\) (in \(\mathcal Q\), nicht modulo \(\operatorname{im} F_1\)):

\[
 h-l\ge(n-3)\rho+\delta+\frac{n-5}{2}(l-\rho).
\tag{4}
\]

**[hergeleitet]** Zur Kontrolle der verwendeten Sternform: Beschränke \(H\) auf alternierende Matrizen mit freien Einträgen nur in erster Zeile und Spalte. Die letzten \(n-2\) Ausgabekomponenten haben Rang \((n-2)\rho\); der Kern dieser Projektion im Sternbild hat Dimension \(\delta\). Das Sternbild hat also Dimension \((n-2)\rho+\delta\). Projektion der letzten \(n-2\) Ausgabekomponenten von \(H\) modulo \(\operatorname{im}F_1\) annihiliert den Stern; ihr Bild ist die alternierende Augmentation der Restabbildungen im Quotienten, deren Summenrang \(l-\rho\) beträgt. Yangs Lemma 11 liefert mindestens \((n-3)(l-\rho)/2\) Dimensionen für dieses Bild. Addition und Subtraktion von \(l\) ergeben (4). Es ist die korrigierte Sternbeschreibung der Vorarbeiten (nicht die wörtliche Sternraumdefinition in Yangs Text). Die Division durch 2 findet nur in einer Ungleichung ganzer Dimensionen statt.

**[hergeleitet]** Für \(n\ge5\), \(m\ge n\) gilt nach Satz 2 \(e=n-3+b\), \(b\ge0\), und die Bilanz (5) der Reichweite-Datei lautet unverändert

\[
 (n-1)b=(n-3)(\rho-(n-1))+\delta+
 \tfrac{n-5}{2}(l-\rho)+u+w,
\]

wobei \(u=(n-1)e-(h-l)\ge0\), \(w=h-l-(n-3)\rho-\delta-(n-5)(l-\rho)/2\ge0\). Insbesondere folgt unmittelbar aus (3)–(4)

\[
 (n-1)e\ge(n-3)\rho\qquad(n\ge5).
\tag{5}
\]

### 1.2 Das annihilierende Produkt ursprünglicher Richtungen

**[hergeleitet]** Fixiere einen dreidimensionalen \(K\)-Unterraum \(U_0\subset K^n\) in den ursprünglichen linken Außenkoordinaten, beispielsweise den Spann der ersten drei Standardbasisvektoren. Sei \(\mathcal U\) eine Menge von je einem nichtnull Repräsentanten jeder projektiven Richtung von \(U_0\). Dann

\[
 s:=|\mathcal U|=\frac{q^3-1}{q-1}=q^2+q+1=Q_q+1.
\tag{6}
\]

**[hergeleitet]** Für jede Produktkoordinate \(t\) gibt es zwei ursprüngliche \(K\)-Linearformen \(A_t,C_t':K^n\to K\) mit \(a_t(u)=A_t(u)+z C_t'(u)\) für \(u\in K^n\). Die Bezeichnung \(C_t'\) meint hier eine Koeffizientenform und nicht die Ausgabematrix. Die Abbildung \(U_0\to K^2\), \(u\mapsto(A_t(u),C_t'(u))\), hat wegen \(3>2\) einen nichtnull Kern. Einer der projektiven Repräsentanten \(u\in\mathcal U\) erfüllt daher \(a_t(u)=0\) als Element von \(F\), nicht lediglich nach einer Spezialisierung von \(z\).

**[hergeleitet]** Für jedes \(x\in X\) definiere auf dem gesamten Koordinatenraum \(F^r\) den Diagonaloperator

\[
 T_x=\operatorname{diag}\left(\frac{a_t(x)}{a_t(x_0)}:1\le t\le r\right).
\tag{7}
\]

Die Nenner sind alle nichtnull. Es gilt \(T_x f_{x_0}(y)=f_x(y)\); für \(x\ne0\) ist \(T_x|_J\) injektiv nach (1). Die Operatoren brauchen auf \(F^r\) nicht injektiv zu sein. Weil jede Koordinate von mindestens einem Faktor annihiliert wird, gilt als Identität auf ganz \(F^r\)

\[
 \boxed{\prod_{u\in\mathcal U}T_u=0.}
\tag{8}
\]

Die Faktoren kommutieren, da sie diagonal sind. Die Nullkoordinaten sind beabsichtigt und stehen nicht im Widerspruch zur Injektivität auf \(J\).

### 1.3 Vollständige Dimensionsrechnung bei festem x₀

**[hergeleitet]** Für jedes \(x\in X\) liegt \(T_xJ=f_x(Y)\) in \(\ker W\). Die Bedingung \(T_x j\in J\) für \(j\in J\) hat genau \(\operatorname{rk}F_x\) lineare Kosten, weil \(f_{x_0}:Y\to J\) ein Isomorphismus auf sein Bild ist. Schreibe \(x=c_0x_0+\sum_{i\ge1}c_ix_i\). Dann ist \(F_x=\sum_{i\ge1}c_iF_i\), weil \(F_{x_0}=0\), also

\[
 \operatorname{codim}_J\{j:T_xj\in J\}=\operatorname{rk}F_x\le\rho.
\tag{9}
\]

Das ist das **identische** \(\rho\) aus (2) und (5), kein Maximum über wechselnde Bezugspunkte. Die Basisergänzung kann nachträglich geändert werden, ohne \(J\) oder dieses Maximum zu verändern.

**[hergeleitet]** Nummeriere \(\mathcal U=\{u_1,\dots,u_s\}\). Definiere \(P_0=1\), \(P_i=T_{u_i}\cdots T_{u_1}\). Sei \(V_0=J\) und rekursiv

\[
 V_i=\{j\in V_{i-1}:P_i j\in J\}\qquad(1\le i\le s-1).
\]

Auf \(V_{i-1}\) hat \(P_{i-1}\) Bild in \(J\). Die Bedingung für \(V_i\) ist die Rückziehung der linearen Bedingung (9) unter \(P_{i-1}\), kostet also höchstens \(\rho\) Dimensionen. Folglich \(\dim V_i\ge m-i\rho\). Alle Zwischenprodukte \(P_i\) sind auf \(V_i\) injektiv: induktiv ist \(P_{i-1}\) injektiv und sein Bild liegt in \(J\), auf dem der nächste Faktor injektiv ist. Diese Injektivität braucht man erst für den Widerspruch, nicht für die Kodimensionsabschätzung.

**[hergeleitet]** Falls \(m>(s-1)\rho\), wähle \(0\ne j\in V_{s-1}\). Dann ist \(P_{s-1}j\ne0\) und liegt in \(J\); auch \(T_{u_s}P_{s-1}j\ne0\). Dies widerspricht (8). Genau \(s-1\) Rückkehrbedingungen genügen; nach dem letzten Faktor braucht der Vektor nicht mehr in \(J\) zu liegen. Damit

\[
 \boxed{m\le(q^2+q)\rho.}
\tag{10}
\]

**[hergeleitet]** Die Richtungen müssen für das dimensionsunabhängige Annihilationsargument aus einem dreidimensionalen Raum über dem **ursprünglichen** endlichen Koeffizientenkörper stammen. Äquivalent kann man in einer transformierten Normalform das Bild dieser festen Richtungen mittransportieren. Beliebige \(F\)-Richtungen oder die Standardbasis einer rationalen Normalform ohne Rücktransport dürfen nicht als ursprüngliche \(K\)-Richtungen gezählt werden. Dagegen muss \(x_0\) selbst nicht über \(K\) liegen und wird nur einmal gewählt. Keine generische Paar-Minorenrechnung ist erforderlich. Das Argument gilt für jede minimale Zerlegung mit ursprünglichen linken Faktoren über \(K\) (oder bis auf Nichtnullskalare aus einem festen solchen Koeffizientenvorrat). Es behauptet keine gleichmäßige Schranke über beliebigen Erweiterungskörpern.

### 1.4 Folgerung und Tabelle

**[hergeleitet]** Kombiniere (5) und (10):

\[
 e\ge\frac{n-3}{n-1}\rho\ge\frac{n-3}{(n-1)(q^2+q)}m.
\]

Mit Ganzzahligkeit von \(r\) folgt (E) für \(m\ge n\ge5\). Die additive Schranke aus Yangs Satz 2 kann als Maximum mit dieser Schranke verwendet werden, nicht durch Addition. Für \(n=3\) gilt die Umrechnung (5) nicht; aus (10) allein folgt dort insbesondere keine Steigung größer als 5.

**[hergeleitet]** Tabelle der Steigungszusätze \(\varepsilon\), jeweils **Produkt / bisherige Spektralvariante**, nicht der gesamten Steigung \(n+2+\varepsilon\). Alle Werte sind exakte Brüche.

| n | q=2 Produkt / Spektral | q=3 Produkt / Spektral | q=4 Produkt / Spektral |
|---:|---:|---:|---:|
| 5 | 1/12 / 1/16 | 1/24 / 1/54 | 1/40 / 1/128 |
| 6 | 1/10 / 3/40 | 1/20 / 1/45 | 3/100 / 3/320 |
| 7 | 1/9 / 1/12 | 1/18 / 2/81 | 1/30 / 1/96 |
| 8 | 5/42 / 5/56 | 5/84 / 5/189 | 1/28 / 5/448 |

**[hergeleitet]** Für \(n\ge5\) ist der Verbesserungsfaktor der Zusätze genau \(q^3/(q^2+q)=q^2/(q+1)>1\), also \(4/3,9/4,16/5\) bei \(q=2,3,4\). Insbesondere wird die untere Steigung bei \(n=6,q=2\) von \(8+3/40=8{,}075\) auf \(8+1/10=8{,}1\) verbessert. Die Tabelle ist durch Einsetzen in die beiden Formeln gewonnen, ohne Suche nach Zerlegungen oder einzelnen Rängen.

## 2. Teilfrage 2: Produktvariante im Viererfall

### 2.1 Defektgrößen und der Unterschied zur Paarroute

**[übernommen (Quelle)]** Die Reichweite-Datei, §2.3, entwickelt Yangs Lemma 15 quantitativ. Für \(n=4\) genügt (5) nicht. Setze \(e=r-6m\), \(t=3\rho-l\ge0\) (jede der drei Bilddimensionen ist höchstens \(\rho\)). Aus (3)–(4) folgt

\[
 3e\ge h-l\ge t/2+\delta,\qquad t+2\delta\le6e.
\tag{11}
\]

**[hergeleitet]** Wähle wie zuvor einen ursprünglichen dreidimensionalen Raum \(U_0\subset K^4\), und wähle den voll getragenen Vektor \(x_0\) außerhalb \(F U_0\). Dies sind gleichzeitig offene Nichtleerbedingungen: Die Linearformen \(a_t\) sind nichtnull und ein nichtnull Linearform-Annihilator von \(FU_0\) existiert; das Produkt aller dieser nichtnull Polynome besitzt über dem unendlichen \(F\) einen Nichtnullwert. Ergänze zur Basis \(x_0,x_1,x_2,x_3\) mit \(\operatorname{rk}F_1=\rho\), was über \(F\) möglich ist. Man kann sogar die Ergänzung in \(FU_0\) wählen, weil dieser Raum isomorph auf \(X/Fx_0\) projiziert. Der folgende Beweis benötigt keine drei ursprünglichen Basisvektoren mit gleichzeitig maximalem Rang.

**[hergeleitet]** Definiere den basisunabhängigen gemeinsamen Kern \(D=\bigcap_{x\in X}\ker F_x=\bigcap_{i=1}^3\ker F_i\), \(d=\dim D\), \(N=\ker F_1\), \(\kappa=\operatorname{codim}_N D\). Dann \(d=m-\rho-\kappa\). Die gemeinsame Abbildung \(N\to\mathcal Q^2\), \(y\mapsto(F_2y,F_3y)\), hat ihr Bild in einer Kopie des \(\delta\)-dimensionalen Raums je Komponente, also \(\kappa\le2\delta\). Somit wie in (8) der Reichweite-Datei

\[
 d=m-\rho-\kappa,\qquad t+\kappa\le6e.
\tag{12}
\]

**[hergeleitet]** Für \(x\in X\) ist auf \(D\) die Rückkehrabbildung \(E_x:D\to Y\) durch \(f_{x_0}(E_x y)=f_x(y)\) wohldefiniert. Sie ist für \(x\ne0\) injektiv. Aus (7) und Kommutativität der Diagonalen folgt für alle \(x,w\in X\), \(y\in D\):

\[
 f_w(E_x y)=T_wT_x f_{x_0}(y)=T_xT_w f_{x_0}(y)=f_x(E_w y),
 \qquad F_w(E_x y)=F_x(E_w y).
\tag{13}
\]

Die Paarroute der Reichweite-Datei benutzt diese Identität für zwei feste Richtungen mit einem gemeinsamen Maximalrangpartner. Für das Produkt aus \(s\) ursprünglichen Richtungen reicht es nicht, nur deren Paarerweiterung zu beschränken: Man muss nach jedem inneren Schritt in den **selben** gemeinsamen Kern zurückkehren. Die folgende Einzelabschätzung leistet das, indem der Maximalrangpartner pro Richtung variieren darf; weder \(D\) noch \(x_0\) oder \(\rho\) variieren.

### 2.2 Gleichmäßige Rückkehrkosten für jede ursprüngliche Richtung

**[hergeleitet]** Behauptung: Für alle \(0\ne u\in U_0\) gilt

\[
 \boxed{\operatorname{codim}_D\{y\in D:E_u y\in D\}\le t+\kappa.}
\tag{14}
\]

**[hergeleitet]** Beweis: Weil \(x_0\notin FU_0\), ist \(u\) unabhängig modulo \(Fx_0\). Wähle \(w\in X\) mit \(\operatorname{rk}F_w=\rho\) und \(w\notin\langle x_0,u\rangle_F\). Das ist möglich: Ein \(\rho\)-Minor der Matrix von \(F_w\) ist als Polynom in \(w\) nicht identisch null; die Vermeidung des echten Unterraums kann durch Nichtverschwinden einer weiteren Linearform erzwungen werden. Über \(F\) erfüllen beide Bedingungen gleichzeitig einen Punkt. Der Partner \(w\) muss nicht über \(K\) liegen, weil er nicht zum annihilierenden Produkt gehört. Ergänze \(x_0,u,w\) durch \(v'\) zu einer Basis von \(X\). Schreibe \(I_x=\operatorname{im}F_x\) für beliebiges \(x\). Da die Summe \(I_u+I_w+I_{v'}\) genau \(\operatorname{im}L\) ist und alle Einzelränge höchstens \(\rho\) sind, folgt

\[
 \begin{aligned}
 l&\le\dim I_u+\dim I_w+\dim I_{v'}-\dim(I_u\cap I_w)\\
 &\le3\rho-\dim(I_u\cap I_w),\\
 \dim(I_u\cap I_w)&\le t.
 \end{aligned}
\tag{15}
\]

**[hergeleitet]** Nach (13) liegt \(F_w(E_u D)\subseteq I_w\cap I_u\), also hat diese Abbildung Rang höchstens \(t\). Weil \(D\subseteq\ker F_w\) und \(\operatorname{rk}F_w=\rho\), gilt \(\dim(\ker F_w/D)=m-\rho-d=\kappa\), unabhängig von der Wahl des Partners. Die Abbildung \(F_w\) faktorisiert über \(Y/D\); ihr induzierter Kern dort hat genau Dimension \(\kappa\). Deshalb hat \(D\xrightarrow{E_u}Y\to Y/D\) Rang höchstens \(t+\kappa\) (Rang-Nullität auf ihrem Bild, unter dem induzierten \(F_w\)). Ihr Kern ist genau der in (14) behauptete Rückkehrraum. □

**[hergeleitet]** Entscheidend ist, dass (14) nicht verlangt, alle ursprünglichen Richtungen zugleich mit demselben Maximalrangpartner zu kontrollieren. Für jede Richtung existiert ein geeigneter Partner, und die Kosten werden immer im selben Raum \(D\) und mit denselben Größen \(t,\kappa\) gemessen. Die beim Stern verwendete Maximalrangbasis und ihr \(\delta\) bleiben fest; für die Hilfsbasis in (15) wird die Sternbilanz nicht erneut mit einem möglicherweise anderen \(\delta\) verwendet.

### 2.3 Produktkette auf dem gemeinsamen Kern: zwei letzte Faktoren ohne Schnitt

**[hergeleitet]** Setze \(V=f_{x_0}(D)\subseteq J\). Für alle ursprünglichen \(u\in\mathcal U\) gilt \(T_u V\subseteq J\), da \(D\subseteq\ker F_u\). Die Bedingung \(T_u v\in V\) kostet für \(v\in V\) nach (14) höchstens \(t+\kappa\) Dimensionen. Nummeriere die \(s=Q_q+1\) ursprünglichen Richtungen wie in §1.3. Verlange für einen Anfangsvektor in \(V\) nur, dass die ersten \(s-2\) sukzessiven Multiplikationen in \(V\) bleiben. Jede solche Rückziehung kostet höchstens \(t+\kappa\) Dimensionen; der resultierende Anfangsraum hat Dimension mindestens \(d-(s-2)(t+\kappa)\). Alle Zwischenprodukte sind dort injektiv, da vor jeder Multiplikation der Vektor in \(V\subseteq J\) liegt.

**[hergeleitet]** Ist diese Dimension positiv, so überlebt ein nichtnull Vektor die ersten \(s-2\) Schritte in \(V\). Der vorletzte Faktor führt ihn ohne weitere Bedingung nach \(J\) und ist injektiv auf \(V\). Der letzte Faktor ist auf \(J\) injektiv, braucht aber nicht wieder nach \(J\) zu führen. Also wäre das Gesamtprodukt auf diesem Vektor nichtnull, im Widerspruch zu (8). Damit

\[
 \boxed{d\le(s-2)(t+\kappa)=(q^2+q-1)(t+\kappa).}
\tag{16}
\]

**[hergeleitet]** Dies ist genau die gesuchte Ersetzung von (11) in der Reichweite-Datei. Sie gilt auch für \(D=0\), wo sie trivial ist. Der Abzug von zwei statt nur einem Faktor beruht ausschließlich auf \(T_uV\subseteq J\) und der Injektivität auf \(J\); es wird keine Invarianz von \(V\) unter allen Operatoren behauptet. Keine der Rückkehrbedingungen ist eine Bedingung über dem endlichen Grundkörper selbst; die Dimensionsrechnung findet über \(F\) statt.

### 2.4 Direkte Elimination: neue Konstante 2/(18Q_q+1)

**[hergeleitet]** Setze \(A=Q_q-1\). Wegen \(3\rho-t=l\le m+e\) und \(\rho=m-d-\kappa\) gilt

\[
 2m\le e+t+3d+3\kappa.
\tag{17}
\]

Durch Einsetzen von (16) und (12) folgt wie in der Reichweite-Datei

\[
 \begin{aligned}
 2m&\le e+3A(t+\kappa)+t+3\kappa\\
 &\le e+3(A+1)(t+\kappa)\\
 &\le(18A+19)e=(18Q_q+1)e.
 \end{aligned}
\]

**[hergeleitet]** Also liefert bereits die direkte Ersetzung

\[
 \varepsilon^{\rm prod,direkt}_{4,q}=\frac{2}{18(q^2+q)+1}.
\tag{18}
\]

Sie ist für jedes \(q\ge2\) besser als \(2/(18q^3+19)\), die bisherige Spektralvariante aus (12) der Reichweite-Datei.

### 2.5 Zusätzliche Rangrechnung: κ ≤ t und schärfere Konstante

**[hergeleitet]** Die folgende Verbesserung benutzt keine weitere Körperannahme. Arbeite in der festen Basis mit \(\operatorname{rk}F_1=\rho\) aus §2.1. Setze \(I_i=\operatorname{im}F_i\), und betrachte den externen direkten Summenraum \(I_1\oplus I_2\oplus I_3\) (unabhängig davon, wie sich die drei Bilder in \(\mathcal Q\) schneiden). Definiere

\[
 G:Y\longrightarrow I_1\oplus I_2\oplus I_3,\quad y\longmapsto(F_1y,F_2y,F_3y),\qquad
 \Sigma:(v_1,v_2,v_3)\longmapsto v_1+v_2+v_3.
\]

**[hergeleitet]** Es gilt \(\ker G=D\), also \(\operatorname{rk}G=m-d=\rho+\kappa\). Da \(\Sigma G=F_1+F_2+F_3\) ein Pencil-Mitglied ist, gilt \(\operatorname{rk}(\Sigma G)\le\rho\). Die Einschränkung von \(\Sigma\) auf \(\operatorname{im}G\) hat somit Kern von Dimension mindestens \(\kappa\). Andererseits ist \(\operatorname{rk}\Sigma=l\) und daher

\[
 \dim\ker\Sigma=\sum_{i=1}^3\dim I_i-l\le3\rho-l=t.
\]

**[hergeleitet]** Somit \(\boxed{\kappa\le t}\). Das ist die quantitative Version des Schritts in Yangs Lemma 15, der aus direkter Summe der Bilder (\(t=0\)) und Maximalrang einen gemeinsamen Kern erzwingt. Die Ungleichung gilt auch in Charakteristik 2; sie benutzt nur einen Summenoperator und Rang-Nullität. Sie ersetzt nicht die separate Schranke \(\kappa\le2\delta\), sondern ergänzt sie.

**[hergeleitet]** Jetzt ist \(t+3\kappa\le2(t+\kappa)\). Mit (16), (17), (12) folgt schärfer

\[
 \begin{aligned}
 2m&\le e+3A(t+\kappa)+t+3\kappa\\
 &\le e+(3A+2)(t+\kappa)\\
 &\le(18A+13)e=(18Q_q-5)e.
 \end{aligned}
\]

**[hergeleitet]** Dies beweist die in (E) angegebene Verbesserung

\[
 \boxed{\varepsilon^{\rm prod}_{4,q}=\frac{2}{18(q^2+q)-5}.}
\tag{19}
\]

Hier ist kein zusätzliches, offenes Lemma eingesetzt. Die Rechnung ist lediglich eine etwas schärfere Ausnutzung der Rangbilanz. Zur Trennung der beiden neuen Beiträge seien die Konstanten explizit tabelliert:

| q | bisherige Spektralvariante | direkter Produktaustausch (18) | mit κ ≤ t (19) |
|---:|---:|---:|---:|
| 2 | 2/163 | 2/109 | 2/103 |
| 3 | 2/505 | 2/217 | 2/211 |
| 4 | 2/1171 | 2/361 | 2/355 |

**[hergeleitet]** Über \(\mathbb F_2\) lautet die neue Vierer-Steigung damit \(6+2/103\approx6{,}019417\). Zum Vergleich würde die Zusatzungleichung \(\kappa\le t\) auch allein die alte Spektralvariante zu \(2/(18q^3+13)\) verbessern; (19) ist auch gegenüber dieser nachgeschärften Spektralversion stärker. Die beiden Verbesserungen werden also nicht miteinander verwechselt. Die Rechenwerte entstehen durch unmittelbares Einsetzen; keine Suche nach einzelnen Rängen.

## 3. Reichweite, Gegenlese und Endpunkt

**[hergeleitet]** Beide Teilfragen sind geschlossen, vorbehaltlich der unabhängigen Gegenlesung. Das Produktargument liefert eine feste Anzahl von Rückkehrbedingungen der Größenordnung \(q^2\) statt \(q^3\). Die eigentliche Körperabhängigkeit liegt bei (6)–(8): Der dreidimensionale Raum ursprünglicher Richtungen ist über dem endlichen Grundkörper gewählt. Die Dimensions- und Kommutativitätsrechnung ist charakteristikfrei. Keine gleichmäßige Aussage für beliebige Körper oder Erweiterungskörper. Kein Rückgriff auf A* oder B*. Kein Transfer von (5) auf \(n=3\).

**[offen]** Besonders zu prüfen: (i) die Verwendung des gleichen Maximalrangs bei festem Bezugspunkt und die Originalkoeffizienten in (8)–(10); (ii) in (14) die Wahl des Hilfspartners über \(F\), während das Produkt ausschließlich ursprüngliche Richtungen verwendet, und die Inklusion (13); (iii) Rang-Nullität auf \(Y/D\) mit \(\kappa\)-dimensionalem Kern; (iv) die zwei letzten Faktoren in (16); (v) die externe direkte Summe und die Beschränkung auf \(\operatorname{im}G\) in §2.5. Kein Optimalitätsanspruch und keine Prioritätsbehauptung. Keine mathematische Lücke in der hier ausgeschriebenen Kette identifiziert. Alle Ergebnisse ungeprüft, außerhalb der Stufen. Kein Lean, keine Kontaktaufnahme, keine Einreichung und keine Repo-Änderung. Datei nur zur späteren Ablage unter `erkundung/n2n/chatgpt-produktvariante.md`.
