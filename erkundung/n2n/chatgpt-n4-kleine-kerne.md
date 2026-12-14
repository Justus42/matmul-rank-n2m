Außerhalb der Stufen, ungeprüft, kein Status.

# Kleine Kerne bei ⟨4,2,6⟩ und ⟨4,2,7⟩: Ausschluss der fünf Restprofile

## 0. Ergebnis und Reichweite

**[hergeleitet] Satz.** Über jedem Körper sind bei der hypothetischen Länge $6m+1$ die vier Profile $(3,5,8,1)$, $(3,6,9,1)$, $(3,7,9,1)$, $(3,7,10,1)$ für $m=6$ und das Profil $(4,8,11,1)$ für $m=7$, jeweils unter der Voraussetzung $\dim D=1$, unmöglich. Die Reihenfolge der Profilparameter ist $(\rho,l,h,\delta)$. Teilfrage 1 ist geschlossen, Teilfrage 2 entfällt.

**[hergeleitet]** Der Beweis kombiniert den zehn-dimensionalen Quadrikenraum aus C1 der Gesamtfassung mit den allgemeinen Büschelrelationen und der exakten Sternrechnung. Der neue Punkt für $m=7$ ist: Bei Gleichheit in $(S_t)$ und disjunkten Bildern der beiden unteren Büschelblöcke erzwingt die Sternrechnung die Invarianz ihres gemeinsamen Kerns unter den oberen Blöcken. Es ist nicht erforderlich, Satz B oder die gesamte Koszulrechnung von Satz C zu übertragen.

**[hergeleitet]** Relativ zur Vollständigkeit des übernommenen Restprofilstands und Yangs Untergrenze $6m+1$ folgen $R_K(\langle4,2,6\rangle)\ge38$ und $R_K(\langle4,2,7\rangle)\ge44$. Die Vollständigkeit dieses Restprofilstands ist hier Eingang, nicht Gegenstand einer neuen Gesamtprüfung. Keine Aussage über größere Formate.

**[offen]** Die neue Beweiskette ist noch nicht unabhängig gegengelesen. Insbesondere wird keine Statusänderung beansprucht.

## 1. Lesestand, Notation und Eingänge

**[übernommen (Quelle: Lesenotiz, „Stand“; Delta-zwei §§1–3; Gleichheitsfall-delta §3; Gesamtfassung §§6–7).]** Repo `Justus42/matmul-rank-n2m`, fixierter Commit `b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8`, lesender Abruf am 14.12.2026. Alle vier angeforderten Dateien wurden am fixierten Commit gelesen; §§6 und 7 der Gesamtfassung wurden separat vollständig abgerufen. Die fünf Restprofile einschließlich $\dim D=1$ werden entsprechend Auftrag und Lesenotiz übernommen. Die allgemeinen Rangbudgets und die rechteckige Reichweite von (QS) werden aus den Vorarbeiten übernommen. Yangs Originalarbeit wird nicht erneut abgerufen.

**[übernommen (Quelle: Delta-zwei §1; Gleichheitsfall-delta §3; Gesamtfassung C1).]** Arbeite über $F=K(z)$ mit $z$ transzendent, $X=F^4,Y=F^m$. Die generischen Auswertungen $a:X\to F^r$, $b:Y\to F^r$ der ursprünglichen Faktoren sind injektiv; $r=6m+1$. Mit generischem Basispunkt $x_0$ sei $u=a(x_0)$ koordinatenweise invertierbar und $J=u\odot b(Y)$, $Q=\ker W/J$, $\dim J=m$, $\dim Q=m+1$. Hier ist $W$ der Ausgabekanal. Ergänze $x_0$ zu einer Basis $(x_0,x_1,x_2,x_3)$, mit $F_1$ generisch maximalrangig, wobei

$$
F_x(y)=[a(x)\odot b(y)]\in Q,\qquad F_i=F_{x_i},\qquad F_{x_0}=0.
$$

**[übernommen (Quelle: Delta-zwei §1).]** Sei $N=\ker F_1$, $D=\bigcap_{i=1}^3\ker F_i$, $\rho=\operatorname{rk}F_1=\max_x\operatorname{rk}F_x$ und $\delta=\dim(F_2(N)+F_3(N))$. Definiere

$$
L(v_1,v_2,v_3)=F_1v_1+F_2v_2+F_3v_3,
$$

$$
H(v_1,v_2,v_3)=(F_2v_1+F_3v_2,-F_1v_1+F_3v_3,-F_1v_2-F_2v_3).
$$

Ihre Ränge seien $l,h$. Es gelten $h\le l+3$, $l\le m+1$ und $2h\ge3\rho+l+2\delta$. Wir benutzen weiter die genauere Sternschranke $(S_t)$ unten.

**[hergeleitet]** Für die fünf betrachteten Profile ist $\delta=1$, $\dim D=1$ und $m-\rho=3$. Setze $U=Y/D$, $\pi:Y\to U$, $f_i\pi=F_i$, $N_U=N/D$, $I=\operatorname{im}f_1$. Dann gilt

$$
\dim U=m-1=\rho+2,\quad \dim N_U=2,\quad \bigcap_i\ker f_i=0.
$$

Die letzte Aussage folgt aus der Definition von $D$, nicht aus einer zusätzlichen Normalisierungsannahme. Alle Ränge der $f_i$ und ihrer Linearkombinationen sind dieselben wie bei den entsprechenden $F_i$, weil $\pi$ surjektiv ist.

## 2. Zwei allgemeine Werkzeuge für die fünf Profile

### 2.1 Der minimale quadratische Bildrang

**[übernommen (Quelle: Gesamtfassung C1 und Gleichheitsfall-delta §1, letztere über die Vorarbeit.)]** Wähle $0\ne y\in D$. Schreibe $E=E_y:X\to Y$, $\mu=b(y)\oslash u$. Es gelten

$$
b(Ex)=\mu\odot a(x),\qquad E x_0=y,\qquad E\text{ injektiv}.\tag{Sy}
$$

Die gewichtete Auswertung $\operatorname{Sym}^2 X\to F^r$, $xx'\mapsto\mu\odot a(x)\odot a(x')$, ist nach (QS) injektiv. Die Dimension ihres Bildes $\mathfrak Q$ ist deshalb zehn, auch in Charakteristik 2. Dies ist genau der allgemeingültige Eingang aus C1, nicht die anschließende spezielle Beschreibung des gesamten Produktraums in C2–C6.

**[hergeleitet]** Setze $w_i=\pi(Ex_i)\in U$ für $i=1,2,3$ und $U_* =\langle w_1,w_2,w_3\rangle=\pi(EX)$. Es gilt $D=FEx_0\subset EX$, also $\dim U_*=3$. Nach (Sy) folgt die kommutative Kopplung

$$
f_iw_j=f_jw_i=[\mu\odot a(x_i)\odot a(x_j)]\qquad(i,j=1,2,3).\tag{C}
$$

**[hergeleitet] Lemma (Qmin).** Der gemeinsame Bildspann auf $U_*$ hat die untere Schranke

$$
\boxed{\dim\big(f_1(U_*)+f_2(U_*)+f_3(U_*)\big)\ge 10-m.}\tag{Qmin}
$$

**[hergeleitet] Beweis.** Der Raum $\mathfrak Q$ liegt in $\ker W$, da jedes seiner erzeugenden Produkte gleich $a(x)\odot b(Ex')$ ist. Sein Bild in $Q$ wird von den Klassen der zehn Basisprodukte erzeugt. Die vier Produkte mit Faktor $a(x_0)$ liegen in $J$ (sie sind $a(x_0)\odot b(Ex')$). Die sechs übrigen Produkte sind genau $f_iw_j$ für $1\le i\le j\le3$. Somit ist das Bild von $\mathfrak Q$ in $Q$ exakt $\sum_i f_i(U_*)$. Seine Dimension ist $10-\dim(\mathfrak Q\cap J)\ge10-\dim J=10-m$. $\square$

**[hergeleitet]** Wichtig: (Qmin) setzt weder $\mathfrak Q+J=\ker W$ noch $\mathfrak Q\cap J=\mu\odot a(x_0)\odot a(X)$ voraus. Es bleibt daher bei $m=6,7$ gültig, ohne die speziellen Komplementdimensionen in C2/C3 zu verwenden. Die Zielwerte sind mindestens vier für $m=6$ und mindestens drei für $m=7$.

### 2.2 Büschelblöcke bei der gemeinsamen Bildgeraden

**[übernommen (Quelle: Gleichheitsfall-delta §3.2; Delta-zwei §§1–3).]** Wähle $U=P\oplus N_U$ und $Q=I\oplus Q'$, identifiziere $I$ mit $P$ mittels $f_1|_P$. Dann ist $\dim P=\rho$ und die Blockform lautet

$$
f_1=\begin{pmatrix}1_P&0\\0&0\end{pmatrix},\qquad
f_i=\begin{pmatrix}A_i&B_i\\ C_i&0\end{pmatrix}\quad(i=2,3),\tag{Block}
$$

mit $A_i:P\to P$, $B_i:N_U\to P$, $C_i:P\to Q'$. Das Nullsetzen des unteren rechten Blocks und die Identitäten

$$
C_iB_i=0,\qquad C_i A_i B_i=0,\qquad C_2B_3+C_3B_2=0\tag{MP}
$$

folgen aus der Maximalrangbedingung. Für jede Linearkombination $g$ von $f_2,f_3$ gilt (MP) in der Einzelschreibweise mit ihren eigenen Blöcken: Der Schurkomplementblock von $f_1+\lambda g$ ist identisch null über $F(\lambda)$, weil der Rang höchstens $\rho$ und der obere linke Block $1+\lambda A_g$ invertierbar ist. Die formale Entwicklung in $\lambda$ liefert insbesondere $C_gB_g=C_g A_g B_g=0$. Keine Division durch 2.

**[hergeleitet]** Sei $T=B_2(N_U)+B_3(N_U)\subset P$. Wegen $\delta=1$ und der unteren Nullblöcke ist $\dim T=1$. Der gemeinsame Kern der drei $f_i$ ist null; daher ist $(B_2,B_3):N_U\to T\oplus T$ injektiv. Da $\dim N_U=2$, ist dies ein Isomorphismus. Insbesondere gilt

$$
\operatorname{im}B_2=\operatorname{im}B_3=T,\qquad C_2(T)=C_3(T)=0.\tag{T}
$$

**[hergeleitet]** Setze $q=l-\rho$, $R_i=\operatorname{im}C_i\subset Q'$, $K_C=\ker C_2\cap\ker C_3\subset P$, $M=N_U\oplus K_C$ sowie $t=\operatorname{rk}(C_3,-C_2)$ auf $P$. Diese Größen erfüllen

$$
q=\dim(R_2+R_3),\quad t=\rho-\dim K_C,\quad
\operatorname{rk}C_i\le t\le\rho-1,\quad q\le2t.\tag{Bdim}
$$

Die obere Schranke $t\le\rho-1$ kommt aus der gemeinsamen Bildgeraden (T). Der Raum $M$ ist gerade der gemeinsame Kern von $\bar f_2,\bar f_3$ modulo $I$.

**[übernommen (Quelle: Gleichheitsfall-delta §3.1).]** Der Stern $v_3=0$ in der durch $U^3$ faktorisierten Abbildung $\widetilde H$ hat Bilddimension $2\rho+\delta=2\rho+1$. Die Projektion auf die letzten beiden Komponenten modulo $I$ hat auf dem ganzen H-Bild Rang $t$ und vernichtet den Stern. Damit

$$
h\ge2\rho+1+t.\tag{S_t}
$$

**[hergeleitet]** Aus (C) folgt immer $w_1\in M$: Denn modulo $I$ sind $\bar f_2 w_1=\bar f_1 w_2=0$ und $\bar f_3 w_1=0$. Falls zusätzlich $R_2\cap R_3=0$ und $\ker C_2=\ker C_3=K_C$, gilt auch $w_2,w_3\in M$. In der Tat liefert $\bar f_2 w_3=\bar f_3 w_2$ zwei gleiche Vektoren in disjunkten Räumen, also zwei Nullvektoren, und wegen der gemeinsamen Kerne folgt die Behauptung.

## 3. Ausschluss der vier Profile für m = 6

### 3.1 Profil (3,5,8,1)

**[hergeleitet]** Hier sind $\rho=3$, $q=2$, $h=8$. Aus $(S_t)$ und (Bdim) folgt $2\le2t$ und $t\le8-7=1$, mithin $t=1$. Da $q=2$, müssen beide $C_i$ Rang eins haben und ihre Bilder disjunkt sein. Die gestapelte Abbildung hat ebenfalls Rang eins, also haben die beiden $C_i$ denselben Kern $K_C$ (Dimension zwei in $P$).

**[hergeleitet]** Nach der letzten Folgerung in §2.2 liegen alle $w_i$ in $M$. Für $v\in M$ liegen sämtliche $f_i(v)$ in $I$, weil die unteren Blöcke auf $M$ verschwinden. Daher

$$
\dim\sum_i f_i(U_*)\le\dim I=3<4=10-m.
$$

Widerspruch zu (Qmin). $\square$

### 3.2 Profile (3,6,9,1), (3,7,9,1), (3,7,10,1)

**[hergeleitet]** Hier ist $\rho=3$ und $q=3$ oder $4$. Nach (T) haben beide $C_i$ Rang höchstens zwei. Da ihre Bildsumme Dimension mindestens drei hat, muss mindestens eines Rang zwei haben. Nach Vertauschung der Indizes $2,3$ darf dies $C_2$ sein. Dieser Schritt setzt nicht voraus, dass beide ursprünglichen Blöcke maximalrangig sind.

**[hergeleitet]** Über dem unendlichen $F$ wähle $\lambda\ne0$ so, dass $C_2+\lambda C_3$ ebenfalls Rang zwei hat. Ein bei $\lambda=0$ nichtverschwindender 2-Minor bleibt außerhalb endlich vieler Werte nichtnull. Der Rang kann wegen (T) nicht größer werden. Ersetze $x_3$ durch $x_2+\lambda x_3$. Die Basis bleibt eine Basis, $x_0,x_1$ bleiben fest, die Blöcke und $w_3$ werden linear kombiniert. Insbesondere bleiben $D,N_U,T,K_C,U_*$ unverändert. Die Abbildung $(B_2,B_3)$ nach $T^2$ bleibt ein Isomorphismus, und (C) sowie (MP) gelten auch in der neuen Basis. Der Bildspann $\sum_i f_i(U_*)$ bleibt unverändert. Wir verwenden wieder die bisherigen Symbole für die neuen Blöcke.

**[hergeleitet]** Nun haben beide $C_i$ Rang zwei und $\ker C_i=T$ wegen $\dim P=3$, $T\subseteq\ker C_i$. Folglich $K_C=T$ und $M=N_U\oplus T$. Mit der Surjektivität der $B_i$ nach $T$ ergibt der nächste Büschelkoeffizient

$$
C_i A_i B_i=0\quad\Longrightarrow\quad A_i(T)\subseteq T.
$$

Also gilt, unter der Identifikation von $I$ und $P$,

$$
f_i(M)\subseteq T_I=f_1(T)\subset I\quad(i=1,2,3),\qquad f_1^{-1}(T_I)=M.
$$

**[hergeleitet]** Es gilt bereits $w_1\in M$. Die Kopplung $f_1 w_i=f_i w_1$ liefert $f_1w_i\in T_I$, also auch $w_i\in M$ für $i=2,3$. Damit folgt der Widerspruch

$$
\dim\sum_i f_i(U_*)\le\dim T_I=1<4=10-m.
$$

Dies schließt alle drei Profile gleichzeitig aus. $\square$

## 4. Ausschluss des Profils (4,8,11,1) für m = 7

### 4.1 Die Gleichheit im Stern

**[hergeleitet]** Hier sind $\rho=4$, $q=4$, $h=11$. Nach (Bdim) und $(S_t)$ gilt

$$
2\le t\le11-(2\cdot4+1)=2.
$$

Also $t=2$. Die beiden $C_i$ haben Rang höchstens zwei und ihre Bildsumme hat Dimension vier. Daher haben beide Rang zwei, $R_2\cap R_3=0$, und wegen des gestapelten Rangs zwei sind ihre Kerne identisch:

$$
\ker C_2=\ker C_3=K_C,\qquad \dim K_C=2.
$$

**[hergeleitet]** Folglich $U_*\subseteq M=N_U\oplus K_C$ nach §2.2. Dies allein liefert nur $f_i(U_*)\subset I$ (Dimension vier) und reicht nicht gegen die Mindestdimension drei in (Qmin). Die fehlende Information ist die Invarianz von $K_C$ unter $A_2,A_3$. Der zweite Einzelbüschelkoeffizient garantiert zunächst nur $A_i(T)\subseteq K_C$, nicht $A_i(K_C)\subseteq K_C$. Hier wird der volle Stern benutzt.

### 4.2 Stern-Invarianz-Lemma

**[hergeleitet] Lemma.** Sei $\ker C_2=\ker C_3=K_C$, $R_2\cap R_3=0$ und $h=2\rho+\delta+t$ in der Blockform aus §2.2. Dann gilt

$$
\boxed{A_2(K_C)\subseteq K_C,\qquad A_3(K_C)\subseteq K_C.}\tag{SI}
$$

**[hergeleitet] Beweis.** Schreibe $\widetilde H:U^3\to Q^3$ für die durch die Quotientierung nach $D$ induzierte Abbildung mit denselben Vorzeichen wie $H$. Sie hat Rang $h$. Sei $S_H=\widetilde H(U,U,0)$ das Sternbild und $\Pi:Q^3\to(Q/I)^2$ die Projektion auf die letzten beiden Komponenten modulo $I$. Nach der Sternrechnung gilt

$$
S_H\subseteq \operatorname{im}\widetilde H\cap\ker\Pi,
\quad \dim S_H=2\rho+\delta,
\quad \operatorname{rk}(\Pi|_{\operatorname{im}\widetilde H})=t.
$$

Wegen der Gleichheit $h=2\rho+\delta+t$ stimmen die beiden Räume in der Inklusion durch Dimensionsvergleich überein:

$$
S_H=\operatorname{im}\widetilde H\cap\ker\Pi.\tag{SE}
$$

**[hergeleitet]** Wähle beliebig $p\in K_C\subseteq P\subset U$. Da $C_i p=0$, liegen $f_i p$ in $I$ und entsprechen dort $A_i p$. Der Vektor

$$
\widetilde H(0,0,p)=(0,f_3p,-f_2p)
$$

liegt also in $\ker\Pi$. Nach (SE) gibt es $v_1,v_2\in U$ mit

$$
(f_2v_1+f_3v_2,-f_1v_1,-f_1v_2)=(0,f_3p,-f_2p).
$$

Die letzten beiden Gleichungen bestimmen die $P$-Komponenten von $v_1,v_2$ eindeutig als $-A_3p$ bzw. $A_2p$; die $N_U$-Komponenten bleiben beliebig. Projektion der ersten Gleichung modulo $I$ liefert, weil $Z_2=Z_3=0$,

$$
-C_2 A_3p+C_3 A_2p=0.
$$

Die beiden Vektoren liegen in $R_2$ bzw. $R_3$. Da diese disjunkt sind, verschwinden beide. Deshalb $A_3p\in\ker C_2=K_C$ und $A_2p\in\ker C_3=K_C$. Dies gilt für jedes $p\in K_C$ und beweist (SI). $\square$

**[hergeleitet]** Das Lemma setzt die Gleichheit in $(S_t)$ voraus, nicht lediglich die Gleichheit in der schwächeren, halbierten Sternschranke (S). Im vorliegenden Profil ist die benötigte Gleichheit durch $t=2$ exakt gesichert: $11=8+1+2$. Der Beweis benutzt nur lineare Algebra und die tatsächliche Disjunktheit der Bilder in $Q'$. Auch im Fall der Charakteristik 2 sind die Gleichungen gültig.

### 4.3 Dimensionswiderspruch

**[hergeleitet]** Nach (SI) gilt $A_i(K_C)\subseteq K_C$, nach (T) gilt $B_i(N_U)=T\subseteq K_C$. Wegen der unteren Nullblöcke folgt daher $f_i(M)\subseteq f_1(K_C)\subseteq I$ für $i=2,3$; für $i=1$ gilt dies mit Gleichheit. Aus $U_*\subseteq M$ folgt nun

$$
\boxed{\dim\sum_i f_i(U_*)\le\dim f_1(K_C)=2<3=10-m.}
$$

Dies widerspricht (Qmin) und schließt das letzte Profil aus. $\square$

## 5. Reichweite der älteren Sätze und Abbruch

**[übernommen (Quelle: Gesamtfassung §§6–7).]** Die Transporterargumente (Z, A, B) und die Koszulrechnung (C) sind im Ausgangstext mit ihren jeweiligen Dimensionsvoraussetzungen formuliert. Satz Z liefert in allgemeiner rechter Dimension die Schranke $m-n+2$ für einen Multiplikatorraum, dessen Produktspann in einem um eine Gerade erweiterten rechten Raum liegt. Satz C1 liefert den zehn-dimensionalen Quadrikenraum.

**[hergeleitet]** Die neue Kette benutzt nur diesen Eingang aus C1 und (QS), nicht die späteren speziellen Dimensionen in B1–B7 oder C2–C6. Eine unveränderte Übernahme der übrigen Argumente wäre nicht begründet: Bei den hier vorliegenden Dimensionen ist etwa der Transporter einer generischen Ebene $m-\rho=3$-dimensional, nicht zweidimensional wie in B1. Auch das Komplement von $EX$ in $Y$ hat Dimension $m-4$, nicht eins. Diese Feststellung dient nur der Abgrenzung des verwendeten Beweiswegs; keine neue Untersuchung des früheren Formats.

**[hergeleitet]** Teilfrage 1 ist für alle fünf Profile geschlossen. Die eigentliche Erweiterung ist (Qmin) zusammen mit (SI). Die Untergrenze aus (Qmin) ist absichtlich schwach (nur $10-m$), genügt aber in allen fünf Fällen. Die Wahl der Büschelroute anstelle des vollständigen Transporterbeweises ist vom Auftrag gedeckt. Teilfrage 2 entfällt.

**[hergeleitet]** Prüfstellen für eine unabhängige Gegenlesung: (i) (Qmin) ist eine Rechnung im tatsächlichen Quotienten $Q$, nicht im formalen Quadrikenraum allein; (ii) $\dim N_U=2$ und $\delta=1$ machen $(B_2,B_3)$ zu einem Isomorphismus auf $T^2$; (iii) der Basiswechsel in §3.2 erhält beide Bildgeraden und die Kopplung; (iv) in §4.2 wird die Gleichheit der Sternräume aus exakten Rängen abgeleitet, und die unteren Nullblöcke lassen die freien $N_U$-Komponenten aus der projizierten ersten Gleichung verschwinden; (v) die abschließende Inklusion $f_i(M)\subseteq f_1(K_C)$ nutzt sowohl die Invarianz als auch die gemeinsame Bildgerade. Kein Schritt verwendet Division durch 2 oder eine Skalarerweiterung außer $F=K(z)$.

**[offen]** Die vorausgehende Profilklassifikation, insbesondere der bereits dokumentierte Restprofilstand, wird hier nicht unabhängig als ganze Kette erneut geprüft. Die daraus folgenden Ranguntergrenzen sind deshalb ausdrücklich relativ zu diesen Eingängen und bleiben ungeprüft. Keine Arbeit an $m\ge8$ oder $m=5$, kein Abstieg, keine Rechnersuche, kein Lean, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.

## 6. Quellen

**[übernommen (Quellenliste).]** Die folgenden vier Dateien wurden lesend am 14.12.2026 am fixierten Commit `b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8` abgerufen:

- [begleitchat-lesenotiz-n4-delta-zwei.md](https://github.com/Justus42/matmul-rank-n2m/blob/b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8/erkundung/n2n/begleitchat-lesenotiz-n4-delta-zwei.md), Abschnitt „Stand“: die fünf verbleibenden Zahlenprofile und Kerndimensionen. Blob `e7df4eebbac5280b5ea2465e31e768b7ee2f8951`.
- [chatgpt-n4-delta-zwei.md](https://github.com/Justus42/matmul-rank-n2m/blob/b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8/erkundung/n2n/chatgpt-n4-delta-zwei.md), §§1–3: Normalform, Rangbudgets, Büschelblöcke, gemischter Koeffizient, Defektbilanz. Blob `2bdc6abd7b63e49c5835e8056a39b35bbadfb90b`.
- [chatgpt-n4-gleichheitsfall-delta.md](https://github.com/Justus42/matmul-rank-n2m/blob/b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8/erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md), §3: exakter Sternrang, $(S_t)$ und Matrixbüschel. Blob `2c2213578ac865b9b3bda0e498c41c28ae37a8a9`.
- [chatgpt-425-geschlossene-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §§6–7: Sätze Z, A, B, C, insbesondere C1. Blob `54db187a7918c9e9687abadb7b7c56429e03b42c`.

**[übernommen (Quelle: Delta-zwei §1 und Gleichheitsfall-delta §3).]** Jason Yang, arXiv:2609.14393v3, Gleichung (1) und die in der Vorarbeitskette benutzte allgemeine Untergrenze; in der dort dokumentierten Fassung übernommen, kein erneuter direkter Abruf.

**[hergeleitet]** Neu in diesem Bericht sind (Qmin), die Ausschlüsse in §3 und insbesondere das Stern-Invarianz-Lemma (SI) mit dem Ausschluss in §4. Alle Herleitungen sind symbolisch.
