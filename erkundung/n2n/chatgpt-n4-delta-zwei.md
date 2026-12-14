Außerhalb der Stufen, ungeprüft, kein Status.

# Ausschluss der δ = 2-Familie bei ⟨4,2,m⟩

## 0. Ergebnis

**[hergeleitet] Satz.** Für jeden Körper $K$ und jedes $m\ge6$ ist bei einer hypothetischen Zerlegung der Länge $6m+1$ für $\langle4,2,m\rangle$ in der beschriebenen generischen Normalform ein Profil mit $\delta=2$ unmöglich, unabhängig von $\dim D$. Der Beweis verwendet ausschließlich die Maximalrangbedingung, die Definitionen der Profilränge und die übernommenen Rangbudgets (1), (S). Insbesondere benötigt er weder einen nichttrivialen gemeinsamen Kern noch (C), (QS), H-Kern oder (Qshort).

**[hergeleitet] Teilfrage 1 (Urteil).** Die Herleitung $q\le2\rho-\delta$ in der Lesenotiz trägt: $Z_i=0$ identifiziert die beiden Bildsummen mit denjenigen der Blöcke $B_i,C_i$, und $C_iB_i=0$ liefert die behauptete Rangabschätzung ohne weitere Voraussetzung an den gemeinsamen Kern.

**[hergeleitet] Teilfrage 2.** Der entscheidende zusätzliche Schritt ist, (MP) nicht nur für $f_2$ und $f_3$ getrennt, sondern auch für $f_2+f_3$ anzuwenden. Der gemischte quadratische Koeffizient erzwingt im Gleichheitsfall $\delta=2$ zugleich $B_2(N/D)\subseteq B_3(N/D)$ und die umgekehrte Inklusion. Da diese Bildräume disjunkt sein müssen, verschwinden beide: Widerspruch zu $\delta=2$.

**[offen]** Die neue Beweiskette ist noch nicht unabhängig gegengelesen. Die früheren allgemeinen Rangbudgets werden übernommen. Es wird keine Aussage über den Gesamtrang getroffen.

## 1. Lesestand und Eingänge

**[übernommen (Quelle: Fastgleichheit §§1–4; Gleichheitsfall-delta §3; Lesenotiz, „Büschelschranke für δ“ und „Stand“).]** Repo `Justus42/matmul-rank-n2m`, fixierter Commit `c7b415b3b269912d850a78155d1576f09b93c52c`, lesender Abruf am 14.12.2026. Alle drei angeforderten Dateien wurden an diesem Stand gelesen (Fastgleichheit vollständig, Gleichheitsfall-delta §3, Lesenotiz vollständig einschließlich der beiden verlangten Abschnitte). Die allgemeine Reichweite von (1), (S) und (MP) wird aus den Vorarbeiten übernommen; Yangs Originalarbeit wird nicht nochmals direkt abgerufen.

**[übernommen (Quelle: Fastgleichheit §1).]** Über $F=K(z)$ seien $X=F^4,Y=F^m$ und $F_x:Y\to Q$ die aus der generischen Normalform gewonnenen Abbildungen. Der Basispunkt $x_0$ erfüllt $F_{x_0}=0$, und $x_1,x_2,x_3$ ergänzen ihn zur Basis. Setze $F_i=F_{x_i}$, mit generisch maximalrangigem $F_1$,

$$
\rho=\operatorname{rk}F_1=\max_{x\in X}\operatorname{rk}F_x,\quad
N=\ker F_1,\quad D=\bigcap_{i=1}^3\ker F_i,
\quad \delta=\dim(F_2(N)+F_3(N)).
$$

**[übernommen (Quelle: Fastgleichheit §§1–3).]** Die Abbildungen $L,H$ und ihre Ränge sind

$$
\begin{aligned}
L(v_1,v_2,v_3)&=F_1v_1+F_2v_2+F_3v_3,\\
H(v_1,v_2,v_3)&=(F_2v_1+F_3v_2,-F_1v_1+F_3v_3,-F_1v_2-F_2v_3),\\
l&=\operatorname{rk}L,\qquad h=\operatorname{rk}H.
\end{aligned}
$$

Bei Länge $6m+1$ gelten $\dim Q=m+1$ und die Rangbudgets

$$
3\le\rho\le l\le m+1,\qquad h\le l+3,\tag{1}
$$

$$
2h\ge3\rho+l+2\delta.\tag{S}
$$

**[hergeleitet]** Setze $U=Y/D$, $\pi:Y\to U$, und $F_i=f_i\pi$. Die $f_i$ haben gemeinsamen Kern null; diese Aussage folgt unmittelbar aus der Definition von $D$, auch wenn $D=0$. Da $\pi$ surjektiv ist, bleiben alle Einzel- und Kombinationsränge erhalten. Schreibe $N_U=N/D=\ker f_1$ und $I=\operatorname{im}f_1$. Dann gelten $\delta=\dim(f_2(N_U)+f_3(N_U))$ und $q=l-\rho=\dim((\sum_i\operatorname{im}f_i)/I)$.

**[übernommen (Quelle: Gleichheitsfall-delta §3.2; Fastgleichheit §4).]** Wähle eine Ergänzung $P$ zu $N_U$ in $U$ und eine Ergänzung $Q'$ zu $I$ in $Q$. Identifiziere $I$ mittels $f_1|_P$ mit $P$. Somit $\dim P=\rho$ und die Blockdarstellungen sind

$$
f_1=\begin{pmatrix}1_P&0\\0&0\end{pmatrix},\qquad
f_i=\begin{pmatrix}A_i&B_i\\ C_i&Z_i\end{pmatrix},\quad i=2,3,
$$

wobei $B_i:N_U\to P$, $C_i:P\to Q'$, $A_i:P\to P$ und $Z_i:N_U\to Q'$. Das Maximalrangbüschel liefert

$$
Z_i=0,\qquad C_iB_i=0,\qquad C_iA_iB_i=0.\tag{MP}
$$

**[hergeleitet]** Die Reichweite von (MP) ist unabhängig von der Kerndimension: Für jedes $g=\alpha f_2+\beta f_3$ besitzt $f_1+\lambda g$ Rang höchstens $\rho$ für alle $\lambda\in F$, weil $x\mapsto F_x$ linear ist und $f_1$ maximalen Rang hat. Das Feld $F$ ist unendlich. Die $(\rho+1)$-Minoren verschwinden identisch, und der obere linke Block $1_P+\lambda A_g$ ist über $F(\lambda)$ invertierbar. Der Schurkomplementblock

$$
\lambda Z_g-\lambda^2 C_g(1_P+\lambda A_g)^{-1}B_g
$$

muss null sein. Formale Entwicklung bei null liefert insbesondere $Z_g=0$ und $C_gB_g=0$. Es ist unerheblich, ob $g$ selbst maximalen Rang hat. Damit ist die Anwendung auch auf $g=f_2+f_3$ legitim, in jeder Charakteristik.

## 2. Teilfrage 1: Kontrolle der Büschelschranke

**[hergeleitet]** Bezeichne $T_i=\operatorname{im}B_i\subseteq P$, $R_i=\operatorname{im}C_i\subseteq Q'$, $b_i=\dim T_i$ und $c_i=\dim R_i$, jeweils für $i=2,3$. Weil $Z_i=0$, gilt

$$
\delta=\dim(T_2+T_3),\qquad q=\dim(R_2+R_3).
$$

Die erste Identität benutzt die Identifikation $I\simeq P$; die zweite folgt durch Projektion des Bildspanns von $L$ auf $Q'$. Aus $C_iB_i=0$ folgt $T_i\subseteq\ker C_i$, also $c_i\le\rho-b_i$. Deshalb

$$
q\le c_2+c_3\le2\rho-b_2-b_3\le2\rho-\delta.\tag{BS}
$$

Damit trägt die in §0 beurteilte Schranke exakt in der behaupteten Allgemeinheit.

**[hergeleitet]** Mit $l=\rho+q$ ergibt (BS) die obere Schranke $l\le3\rho-\delta$. Aus (1), (S) folgt $3\rho+l+2\delta\le2h\le2l+6$, somit $l\ge3\rho+2\delta-6$. Der Vergleich ergibt $3\delta\le6$. Für den im Auftrag betrachteten Fall $\delta=2$ sind beide Grenzen gleich.

## 3. Teilfrage 2: Ausschluss der gesamten Familie

### 3.1 Sämtliche Gleichheitsbedingungen

**[hergeleitet]** Nehme im Folgenden ausschließlich $\delta=2$ an. Die beiden Grenzen für $l$ ergeben

$$
l=3\rho-2,\qquad q=2\rho-2,\qquad h=3\rho+1.
$$

Die letzte Gleichheit folgt aus (1), (S): Beide Schranken für $2h$ sind dann $6\rho+2$. Insbesondere ist (BS) an jeder Stelle eine Gleichheit. Um dies präzise zu sehen, definiere die nichtnegativen ganzen Zahlen

$$
\epsilon_i=\rho-b_i-c_i,\qquad e_T=\dim(T_2\cap T_3),\qquad e_R=\dim(R_2\cap R_3).
$$

Dann lautet die exakte Defektbilanz

$$
2\rho-\delta-q=\epsilon_2+\epsilon_3+e_T+e_R.
$$

Denn $\delta=b_2+b_3-e_T$ und $q=c_2+c_3-e_R$. Die linke Seite ist null. Folglich verschwinden alle vier Summanden.

**[hergeleitet]** Aus $T_i\subseteq\ker C_i$ und $\epsilon_i=0$ folgt durch Dimensionsgleichheit $T_i=\ker C_i$. Die beiden anderen Gleichheiten geben insgesamt

$$
\boxed{\ker C_2=T_2,\quad\ker C_3=T_3,\quad T_2\cap T_3=0,\quad R_2\cap R_3=0.}\tag{E}
$$

Dies gilt auch dann, wenn einer der Bildräume $T_i$ oder $R_i$ null sein sollte; keine Nichtnullannahme wird eingeführt.

### 3.2 Der gemischte Büschelkoeffizient

**[hergeleitet]** Wende die in §1 nachgerechnete allgemeine Büschelbedingung auf $g=f_2+f_3$ an. Wegen Linearität der Blockzerlegung gilt $C_g=C_2+C_3$ und $B_g=B_2+B_3$. Also

$$
0=C_gB_g=(C_2+C_3)(B_2+B_3).
$$

Die beiden Diagonalprodukte verschwinden bereits durch (MP). Es bleibt

$$
\boxed{C_2B_3+C_3B_2=0.}\tag{MPmix}
$$

Die beiden Summanden sind Abbildungen $N_U\to Q'$. Für jedes $n\in N_U$ liegt $C_2B_3n$ in $R_2$ und $C_3B_2n$ in $R_3$. Nach (E) sind diese Zielräume disjunkt. Aus (MPmix) folgt deshalb komponentenweise

$$
C_2B_3=0,\qquad C_3B_2=0.
$$

**[hergeleitet]** Mit den exakten Kernen aus (E) erhält man unmittelbar

$$
T_3=\operatorname{im}B_3\subseteq\ker C_2=T_2,\qquad
T_2=\operatorname{im}B_2\subseteq\ker C_3=T_3.
$$

Da $T_2\cap T_3=0$, müssen beide Räume null sein. Damit folgt der Widerspruch

$$
\boxed{2=\delta=\dim(T_2+T_3)=0.}
$$

Das schließt alle verlangten Profile $(\rho,3\rho-2,3\rho+1,2)$ aus, insbesondere $(3,7,10,2)$, ohne Annahme an $\dim D$. $\square$

**[hergeleitet]** Der entscheidende Koeffizient ist derjenige von $\lambda^2$ im Schurkomplement von $f_1+\lambda(f_2+f_3)$, nicht der kubische Koeffizient $C_iA_iB_i$ eines einzelnen Büschels. Er ist in (MP) für Linearkombinationen bereits enthalten; neu ist seine Auswertung unter den simultanen Gleichheitsbedingungen. Weder der Beweis des Koeffizienten noch die Trennung seiner beiden Summanden erfordern Division durch zwei. Auch bei Charakteristik 2 erzwingt die direkte Summe $R_2\oplus R_3$ deren separates Verschwinden.

## 4. Schluss, Prüfstellen und Abbruch

**[hergeleitet]** Teilfrage 1 trägt; Teilfrage 2 ist vollständig geschlossen. Die Wahl des gemischten Büschels statt höherer Einzelkoeffizienten ist durch die Maximalrangbedingung gedeckt. Der Ausschluss verwendet keinerlei Erzeugungsbedingung an Rückkehrbilder und keine positive Kerndimension. Es gibt deshalb keinen gesonderten Grenzfall für kleine $m$ oder kleine Kerne. Die weiteren angebotenen Werkzeuge (C), H-Kern und (Qshort) werden nicht benötigt.

**[hergeleitet]** Gegenlesepunkte: (i) der Rang von $f_1+\lambda(f_2+f_3)$ ist für alle $\lambda$ höchstens $\rho$; (ii) in (BS) erzwingt die Gleichheit sowohl exakte Kerne als auch beide disjunkten Bildpaare; (iii) die beiden Summanden in (MPmix) liegen im tatsächlichen direkten Summenpaar $R_2,R_3\subseteq Q'$, nicht bloß in irgendwie identifizierten Quotienten; (iv) der Widerspruch gilt auch, wenn $B_i$ oder $C_i$ null sind. Die Abhängigkeit von (1), (S) in allgemeinem $m$ ist ausdrücklich übernommen.

**[offen]** Keine unabhängige Gegenlesung dieses Berichts. Keine Untersuchung von $\delta\le1$, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an $m=5$. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.

## 5. Quellen

**[übernommen (Quellenliste).]** Alle drei Dateien wurden am 14.12.2026 am fixierten Commit `c7b415b3b269912d850a78155d1576f09b93c52c` lesend abgerufen:

- [begleitchat-lesenotiz-n4-fastgleichheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/c7b415b3b269912d850a78155d1576f09b93c52c/erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md), insbesondere „Neu: Büschelschranke für δ (Begleitchat, nicht gegengelesen)“ und „Stand“. Blob `30e0e664df1b5eef651609a4cf4f7d409f264b66`.
- [chatgpt-n4-fastgleichheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/c7b415b3b269912d850a78155d1576f09b93c52c/erkundung/n2n/chatgpt-n4-fastgleichheit.md), insbesondere §§1–4 und §5: Normalform, Rangbudgets und (MP) für Linearkombinationen. Blob `f0df0da69437b9cc25bc4efc72e64ec4a6283a64`.
- [chatgpt-n4-gleichheitsfall-delta.md](https://github.com/Justus42/matmul-rank-n2m/blob/c7b415b3b269912d850a78155d1576f09b93c52c/erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md), §3, besonders §3.2: Schurkomplement und Matrixbüschel. Blob `2c2213578ac865b9b3bda0e498c41c28ae37a8a9`.

**[übernommen (Quelle: Fastgleichheit §1 und Gleichheitsfall-delta §3).]** Jason Yang, arXiv:2609.14393v3, Gleichung (1), in der in den Vorarbeiten dokumentierten rechteckigen Fassung; die Originalarbeit wurde hier nicht nochmals abgerufen.

**[hergeleitet]** Neu in diesem Bericht sind die exakte Defektbilanz, der gemischte Koeffizient (MPmix) unter den Gleichheitsbedingungen und der daraus folgende Ausschluss. Der gesamte Beweis ist symbolisch.
