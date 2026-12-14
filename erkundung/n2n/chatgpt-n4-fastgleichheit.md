Außerhalb der Stufen, ungeprüft, kein Status.

# Ausschluss des Fast-Gleichheitsfalls dim D = m − 6 bei ⟨4,2,m⟩

## 0. Ergebnis und Reichweite

**[hergeleitet] Satz.** Für jeden Körper $K$ und jedes $m\ge8$ ist bei einer hypothetischen Zerlegung der Länge $6m+1$ für $\langle4,2,m\rangle$ in der beschriebenen generischen Normalform die Gleichung $\dim D=m-6$ unmöglich. Der Beweis ist relativ zu den übernommenen Eingängen (SN), $(S_y)$, (QS), $(P_s)$, (1) und den Definitionen der Rangabbildungen. Die vorliegende Rechnung behandelt alle möglichen Werte von $\delta$, einschließlich null, innerhalb dieser einzigen Kerngröße.

**[hergeleitet]** Mit $t=\operatorname{rk}(\bar f_3,-\bar f_2)$ und $q=l-\rho$ liefert die um höchstens eine Dimension abgeschwächte Erzeugung des Quotienten die Ungleichungen

$$
2q\le3t+1,\qquad 2(\rho+\delta-3)-1\le t\le\rho.\tag{SS6}
$$

Dadurch verbleiben nur $(\rho,\delta)=(3,2),(4,1),(5,1),(6,0)$. Die ersten beiden Fälle fallen durch das Matrixbüschel, die letzten beiden durch H-Kern und quadratische Verkürzung. Teilfrage 1 ist geschlossen, Teilfrage 2 entfällt.

**[offen]** Der Bericht ist noch nicht unabhängig gegengelesen. Insbesondere werden die früheren Rangbudgets und die Gültigkeit von (QS) für allgemeines $m$ übernommen. Kein Beweis der vollen Untergrenze $6m+2$.

## 1. Lesestand, Notation und Eingänge

**[übernommen (Quelle: Gleichheitsfall-delta §§1–3; Gleichheitsfamilie §§2–3; Lesenotiz, „Stand nach diesem Schritt“).]** Repo `Justus42/matmul-rank-n2m`, fixierter Commit `393177cbb8ae7d4f8089bcbbb333a00f2cc8d39c`, Abruf 14.12.2026. Alle drei angeforderten Dateien wurden an diesem Commit gelesen (Gleichheitsfall-delta vollständig, Gleichheitsfamilie §§2–3, Lesenotiz vollständig einschließlich des geforderten Abschnitts). Die Lesenotiz berichtet über Neons Bestätigung des allgemeinen Rangbudgets und der Gleichheitsfamilie; der originale Gegenlesungsbericht wurde hier nicht separat abgerufen. Yangs Originalarbeit wird nicht erneut gelesen, sondern (1) in der bereits dokumentierten rechteckigen Fassung übernommen.

**[übernommen (Quelle: Gleichheitsfall-delta §1).]** Über $F=K(z)$ seien $X=F^4,Y=F^m$, $a:X\to F^r$, $b:Y\to F^r$, $r=6m+1$, die generischen Auswertungen der Faktoren. Sei $x_0$ ein generischer Basispunkt mit koordinatenweise invertierbarem $u=a(x_0)$. Setze

$$
\mathcal A=a(X)\oslash u,\quad \mathcal B=b(Y),\quad
J=u\odot\mathcal B,\quad Q=\ker W/J,\quad F_x(y)=[a(x)\odot b(y)].
$$

Hier ist $W$ der Ausgabekanal, $\dim Q=m+1$, $\mathbf1\in\mathcal A$. Produkte von Teilräumen bedeuten stets den linearen Spann der koordinatenweisen Produkte. $a,b$ sind nach (SN) injektiv. Ergänze $x_0$ zur Basis $x_0,x_1,x_2,x_3$ mit $F_1=F_{x_1}$ generisch maximalrangig, setze $F_i=F_{x_i}$ für $i=2,3$ und

$$
N=\ker F_1,\quad D=\bigcap_{i=1}^3\ker F_i,\quad
\rho=\operatorname{rk}F_1=\max_{x\in X}\operatorname{rk}F_x,\quad
\delta=\dim(F_2(N)+F_3(N)).
$$

**[übernommen (Quelle: Gleichheitsfall-delta §1).]** Die Rangabbildungen sind

$$
\begin{aligned}
L(v_1,v_2,v_3)&=F_1v_1+F_2v_2+F_3v_3,\\
H(v_1,v_2,v_3)&=(F_2v_1+F_3v_2,-F_1v_1+F_3v_3,-F_1v_2-F_2v_3),\\
l&=\operatorname{rk}L,\qquad h=\operatorname{rk}H.
\end{aligned}
$$

Es gelten $3\le\rho\le l\le m+1$, $h\le l+3$ (1). Für $y\in D$ existiert die in $y$ lineare Rückkehrabbildung $E_y:X\to Y$ mit $E_yx_0=y$ und

$$
b(E_yx)=\mu_y\odot a(x),\qquad \mu_y=b(y)\oslash u.\tag{S_y}
$$

Für $0\ne y\in D$ ist die Abbildung $\operatorname{Sym}^2X\to F^r$, $xx'\mapsto\mu_y\odot a(x)\odot a(x')$, injektiv (QS). Die Mehrkernschranke $(P_s)$ liefert für $s=\dim D\ge2$:

$$
s+5\le\dim(\mathcal A\odot b(D))\le m.
$$

## 2. Quotient, Kopplung und innere-Kern-Abschätzung

**[hergeleitet]** Nehme im gesamten Folgenden $m\ge8$, $s=m-6$ an, somit $s\ge2$. Setze $U=Y/D$, $\pi:Y\to U$, also $\dim U=6$. Die induzierten Abbildungen $f_i:U\to Q$ sind eindeutig durch $F_i=f_i\pi$ bestimmt. Es gilt $\bigcap_i\ker f_i=0$. Setze $N_U=N/D=\ker f_1$. Dann

$$
\dim N_U=6-\rho,\qquad \delta=\dim(f_2(N_U)+f_3(N_U)).\tag{N6}
$$

Die Abbildung $N_U\to (f_2(N_U)+f_3(N_U))^2$, $n\mapsto(f_2n,f_3n)$, ist injektiv, weil ihr Kern der gemeinsame Kern aller drei $f_i$ wäre. Daher

$$
3\le\rho\le6,\qquad 6-\rho\le2\delta.\tag{ND}
$$

Insbesondere ist $\delta=0$ genau dann, wenn $\rho=6$.

**[hergeleitet]** Definiere $G_i:D\to U$ durch $G_i(y)=\pi(E_y x_i)$ und den Rückkehrspann $U_* = G_1(D)+G_2(D)+G_3(D)$. Nach $(S_y)$ und Injektivität von $b$ ist

$$
b\left(\sum_{y\in D}E_y(X)\right)=\mathcal A\odot b(D).
$$

Die Summe enthält $D$, da $E_yx_0=y$. Ihr Bild in $U$ ist genau $U_*$. Also folgt aus $(P_s)$

$$
\dim U_* =\dim(\mathcal A\odot b(D))-s\ge5,
\qquad \operatorname{codim}_U U_*\le1.\tag{G6}
$$

Das Bild von $D$ in $U$ ist null; es muss nicht zusätzlich zum Rückkehrspann gezählt werden. Die Möglichkeit $U_*=U$ ist eingeschlossen, wird aber nicht vorausgesetzt.

**[übernommen (Quelle: Gleichheitsfamilie §2).]** Die kommutative Kopplung (C) bleibt unverändert:

$$
f_iG_j(y)=[\mu_y\odot a(x_i)\odot a(x_j)]=f_jG_i(y).\tag{C}
$$

Diese Gleichung benötigt weder $\dim U=5$ noch eine Injektivität von $f_1$ oder $U_*=U$.

**[hergeleitet]** Setze $D_0=\bigcap_i\ker G_i=\{y\in D:E_y(X)\subseteq D\}$ und $d=\dim D_0$. Die Abbildung $H$ faktorisiert durch $U^3$ mit induzierter Abbildung $\widetilde H$ nach derselben Formel mit $f_i$ statt $F_i$. Ihr Rang bleibt $h$. Nach (C) liegt $\Gamma(y)=(G_3(y),-G_2(y),G_1(y))$ in $\ker\widetilde H$ (die drei Komponenten sind $f_2G_3-f_3G_2$, $-f_1G_3+f_3G_1$, $f_1G_2-f_2G_1$). Weil $\ker\Gamma=D_0$, gilt

$$
s-d\le18-h,\qquad d\ge s+h-18.\tag{HK6}
$$

**[übernommen (Quelle: Gleichheitsfamilie §3).]** Für $d>0$ gilt (Qshort): $\dim(\mathcal A^2\odot b(D_0))\ge d+9$. Zur Erinnerung: Verkürze $b(D_0)$ an $d-1$ unabhängigen Koordinaten; ein verbleibender nichtnull Multiplikator liefert nach (QS) zehn Dimensionen im Kern der Projektion des quadratischen Produktraums. Die Projektion selbst hat Rang $d-1$, da $\mathbf1\in\mathcal A$. Das ergibt $10+d-1$. Nach Definition von $D_0$ gilt $\mathcal A\odot b(D_0)\subseteq b(D)$, also

$$
\mathcal A^2\odot b(D_0)\subseteq\mathcal A\odot b(D)\subseteq\mathcal B.
$$

**[hergeleitet]** Auch hierfür ist die frühere Gleichheit mit $\mathcal B$ unnötig. Es folgt

$$
d>0\quad\Longrightarrow\quad d+9\le m=s+6,\qquad d\le s-3.\tag{QB6}
$$

## 3. Sternabschätzung mit einem fehlenden Erzeuger

**[übernommen (Quelle: Gleichheitsfall-delta §3.1).]** Setze $I=f_1(U)$, $\dim I=\rho$, und schreibe $\bar f_i$ für die Abbildung modulo $I$. Definiere

$$
M=\ker\bar f_2\cap\ker\bar f_3,\quad
 t=\operatorname{rk}(\bar f_3,-\bar f_2)=6-\dim M,\qquad q=l-\rho.
$$

Dann $q=\dim(\operatorname{im}\bar f_2+\operatorname{im}\bar f_3)$. Der Stern $\widetilde H(v_1,v_2,0)$ hat Rang $2\rho+\delta$: Die Projektion auf die letzten beiden Komponenten hat Bild $I^2$ und der Kern dieser Projektion im Sternbild ist $(f_2(N_U)+f_3(N_U),0,0)$. Die Projektion des gesamten H-Bilds auf die letzten beiden Komponenten modulo $I$ hat Rang $t$ und vernichtet das Sternbild. Somit

$$
h\ge2\rho+\delta+t.\tag{S_t}
$$

**[hergeleitet] Lemma (SS6, erste Hälfte).** Es gilt $2q\le3t+1$.

**[hergeleitet] Beweis.** Setze $V=U/M$ (Dimension $t$), $c_i:V\to Q/I$ die durch $\bar f_i$ induzierten Abbildungen für $i=2,3$, und $g_i$ die Komposition von $G_i$ mit $U\to V$. Aus (C) folgt $\bar f_iG_1=0$ für $i=2,3$, also $g_1=0$ und $G_1(D)\subseteq M$. Wegen (G6) hat das Bild von $U_*$ in $V$ höchstens Kodimension eins: Der natürliche Quotient $U/U_*\to U/(M+U_*)$ ist surjektiv. Folglich

$$
\dim(g_2(D)+g_3(D))\ge t-1.
$$

Die Kopplung $c_3g_2=c_2g_3$ bedeutet, dass $(g_2(y),g_3(y))$ für jedes $y\in D$ im Relationenraum

$$
\mathcal R=\{(v,w)\in V^2:c_3v=c_2w\}
$$

liegt. Dieser hat Dimension $2t-q$, denn das Bild der definierenden Abbildung ist $\operatorname{im}c_2+\operatorname{im}c_3$. Für die beiden Koordinatenprojektionen $p_1,p_2$ folgt

$$
t-1\le\dim(g_2(D)+g_3(D))\le\dim p_1(\mathcal R)+\dim p_2(\mathcal R)\le2(2t-q).
$$

Umstellen ergibt $2q\le3t+1$. $\square$

## 4. Matrixbüschel und Reduktion der Fälle

**[übernommen (Quelle: Gleichheitsfall-delta §3.2).]** Wähle eine Ergänzung $P$ zu $N_U$ in $U$ und eine Ergänzung $Q'$ zu $I$ in $Q$. Identifiziere $I$ mit $P$ mittels des Isomorphismus $f_1|_P$. Dann haben wir die Blockdarstellungen

$$
f_1=\begin{pmatrix}1_P&0\\0&0\end{pmatrix},\qquad
f_i=\begin{pmatrix}A_i&B_i\\ C_i&Z_i\end{pmatrix}\quad (i=2,3),
$$

mit $A_i:P\to P$, $B_i:N_U\to P$, $C_i:P\to Q'$, $Z_i:N_U\to Q'$. Die Maximalrangbedingung auf $f_1+\lambda f_i$ erzwingt

$$
Z_i=0,\qquad C_iB_i=0,\qquad C_iA_iB_i=0.\tag{MP}
$$

Genauer: Alle $(\rho+1)$-Minoren verschwinden für alle $\lambda\in F$, also identisch über dem unendlichen $F=K(z)$. Der obere linke Block $1_P+\lambda A_i$ ist über $F(\lambda)$ invertierbar. Der Schurkomplementblock $\lambda Z_i-\lambda^2 C_i(1_P+\lambda A_i)^{-1}B_i$ muss null sein. Formale Entwicklung bei null liefert die drei Identitäten ohne Division durch zwei. Dasselbe Argument gilt für jede Linearkombination von $f_2,f_3$ anstelle von $f_i$.

**[hergeleitet]** Wegen $Z_2=Z_3=0$ ist $N_U\subseteq M$, daher $t\le\rho$. Die Bilder modulo $I$ sind unter der Identifikation mit $Q'$ genau die Bilder von $C_2,C_3$, also $q=\dim(\operatorname{im}C_2+\operatorname{im}C_3)$ und $t=\operatorname{rk}(C_3,-C_2)$ auf $P$. Insbesondere

$$
M=N_U\oplus(\ker C_2\cap\ker C_3).
$$

**[hergeleitet]** Aus (1) und $(S_t)$ folgt $\rho+q+3\ge h\ge2\rho+\delta+t$, also $q\ge\rho+\delta+t-3$. Zusammen mit §3 ergibt dies

$$
2(\rho+\delta-3)\le t+1,\qquad
\boxed{2(\rho+\delta-3)-1\le t\le\rho.}\tag{SS6}
$$

Insbesondere $\rho+2\delta\le7$. Mit (ND) ist die Fallreduktion elementar: Für $\rho=3$ ist $\delta\ge2$ und $\delta\le2$; für $\rho=4$ ist $\delta\ge1$ und $\delta\le1$; für $\rho=5$ ist $\delta\ge1$ und $\delta\le1$; bei $\rho=6$ ist $\delta=0$. Keine weiteren Profile in der verlangten Kerngröße können auftreten.

## 5. Ausschluss von ρ = 3, δ = 2

**[hergeleitet]** Aus (SS6) folgt $3\le t\le3$, also $t=3$. Die Schranken für $q$ ergeben $q\ge3+2+3-3=5$ und $2q\le3\cdot3+1=10$, also $q=5$.

**[hergeleitet]** In diesem Fall hat $N_U$ Dimension drei. Nach $Z_i=0$ ist die Abbildung $n\mapsto(B_2n,B_3n)$ auf $N_U$ injektiv (gemeinsamer Kern null); die Summe $B_2(N_U)+B_3(N_U)$ hat Dimension $\delta=2$. Wäre $B_2=0$, so wäre $B_3$ injektiv auf einem dreidimensionalen Raum, hätte aber Rang höchstens zwei. Wäre $B_3=0$, so würde das entsprechende Argument $B_2$ betreffen. Folglich sind beide $B_i$ nichtnull.

**[hergeleitet]** Da $C_iB_i=0$, besitzt jedes $C_i:P\to Q'$ einen nichttrivialen Kern. Weil $\dim P=\rho=3$, gilt $\operatorname{rk}C_i\le2$ für $i=2,3$. Damit

$$
\boxed{5=q=\dim(\operatorname{im}C_2+\operatorname{im}C_3)\le2+2=4.}
$$

Widerspruch. Dieser Ausschluss benutzt nur den ersten nichttrivialen Büschelkoeffizienten nach $Z_i=0$. $\square$

## 6. Ausschluss von ρ = 4, δ = 1

### 6.1 Gemeinsame Bildgerade und Quotientenränge

**[hergeleitet]** Hier hat $N_U$ Dimension zwei. Setze $T=B_2(N_U)+B_3(N_U)\subseteq P$ (Dimension eins). Die Abbildung $N_U\to T^2$, $n\mapsto(B_2n,B_3n)$, ist wie oben injektiv, also wegen gleicher Dimension ein Isomorphismus. Insbesondere sind beide $B_i$ surjektiv auf $T$. Daher erzwingt $C_iB_i=0$ die Inklusion $T\subseteq\ker C_i$ für beide $i$. Also $M\supseteq N_U\oplus T$, $\dim M\ge3$, $t\le3$. Andererseits gibt (SS6) $t\ge2(4+1-3)-1=3$. Somit

$$
t=3,\quad M=N_U\oplus T,\quad \dim M=3.
$$

**[hergeleitet]** Die Schranken für $q$ geben $q\ge4+1+3-3=5$ und $2q\le10$, also $q=5$. Weil $T$ in beiden Kernen liegt und $\dim P=4$, haben beide $C_i$ Rang höchstens drei. Mindestens eines muss Rang drei haben: Sonst wäre $q\le2+2=4$. Anders als im vorherigen Gleichheitsfall ist damit noch nicht gezeigt, dass beide ursprünglichen $C_i$ maximalen Rang haben. Wir benötigen einen zulässigen Basiswechsel.

### 6.2 Basiswechsel zur Erzeugung zweier maximalrangiger Blöcke

**[hergeleitet]** Vertausche nötigenfalls die Indizes 2 und 3, so dass $\operatorname{rk}C_2=3$. Wähle $\lambda\in F\setminus\{0\}$ mit $\operatorname{rk}(C_2+\lambda C_3)=3$. Eine solche Wahl existiert: Ein bei $\lambda=0$ nichtverschwindender 3-Minor ist ein nichtnull Polynom; das unendliche $F$ enthält einen nichtnull Wert außerhalb seiner endlich vielen Nullstellen. Der Rang kann nicht größer als drei sein, da $T$ weiterhin im Kern liegt. Ersetze $x_3$ durch $x_2+\lambda x_3$, halte $x_0,x_1,x_2$ fest. Dies ist ein Basiswechsel, weil $\lambda\ne0$.

**[hergeleitet]** Unter diesem Wechsel wird $f_3$ durch $f_2+\lambda f_3$ und $G_3$ durch $G_2+\lambda G_3$ ersetzt; die Blockmatrizen werden entsprechend linear kombiniert. Die Räume $N_U$, $T$, $M$, $U_*$ bleiben unverändert: $N_U$ hängt nur von $f_1$ ab; $T$ und die gemeinsame Nullmenge der $C_i$ sind invariant unter invertibler Kombination; für $U_*$ gilt dies wegen der Linearität von $E_y$ in seinem Argument. Auch (C) gilt in der neuen Basis, und (MP) gilt wegen der Maximalrangbedingung für jedes neue Büschel. Für die neuen $B_i$ gilt weiterhin $B_i(N_U)=T$, da die gestapelte Abbildung $N_U\to T^2$ nach einem invertiblen Basiswechsel in den beiden Zielkomponenten ein Isomorphismus bleibt. Wir schreiben ab jetzt wieder $A_i,B_i,C_i,G_i,f_i$ für die neuen Blöcke und Abbildungen.

**[hergeleitet]** In dieser Basis gilt $\operatorname{rk}C_i=3$, $T\subseteq\ker C_i$, $\dim P=4$, also

$$
\ker C_2=\ker C_3=T.
$$

Der zweite nichttriviale Büschelkoeffizient $C_iA_iB_i=0$ und die Surjektivität von $B_i$ auf $T$ liefern

$$
A_i(T)\subseteq T\qquad(i=2,3).
$$

### 6.3 Invarianz und Widerspruch

**[hergeleitet]** Schreibe $T_I=f_1(T)\subseteq I\subseteq Q$ für die Bildgerade im tatsächlichen Zielraum. Für $p+n\in M=T\oplus N_U$ ergibt die Blockdarstellung

$$
f_i(p+n)=(A_i p+B_i n,\ C_i p+Z_i n)\in T_I\qquad(i=2,3).
$$

Dabei liegt die erste Komponente in $T$ unter der Identifikation $I\simeq P$, die zweite ist null. Zudem $f_1^{-1}(T_I)=T\oplus N_U=M$ (auch wenn $f_1$ nicht injektiv auf $U$ ist). Nach (C) gilt $G_1(D)\subseteq M$, und für $i=2,3$ folgt

$$
f_1G_i(y)=f_iG_1(y)\in T_I,\qquad G_i(y)\in M.
$$

Damit ist $U_*\subseteq M$, im Widerspruch zu (G6):

$$
\boxed{5\le\dim U_*\le\dim M=3.}
$$

Der Basiswechsel ist der zusätzliche Schritt gegenüber der früheren Gleichheitsfall-Vorarbeit; die um eine Dimension abgeschwächte Erzeugung reicht für diesen Widerspruch. $\square$

## 7. Ausschluss von (ρ, δ) = (5, 1) und (6, 0)

**[hergeleitet]** Für $(\rho,\delta)=(5,1)$ liefert (SS6) $t\ge5$. Aus $(S_t)$ folgt $h\ge2\cdot5+1+5=16$. Für $(\rho,\delta)=(6,0)$ liefert (SS6) ebenfalls $t\ge5$, also $h\ge2\cdot6+5=17$. Beide Fälle erfüllen demnach $h\ge16$.

**[hergeleitet]** Nach (1) folgt $l\ge h-3\ge13$, $m\ge l-1\ge12$, somit $s=m-6\ge6$. Für kleinere $m$ waren diese Fälle bereits wegen des Rangbudgets unmöglich. Das H-Kern-Lemma (HK6) liefert nun $d\ge s+h-18\ge s-2\ge4$. Insbesondere ist $d>0$ gesichert; (QB6) ist anwendbar und ergibt

$$
\boxed{m\ge d+9\ge s-2+9=s+7=m+1.}
$$

Widerspruch. Beide Fälle sind vollständig ausgeschlossen, ohne weitere Aufspaltung nach $l,h,t,q$. $\square$

## 8. Schluss, Prüfstellen und Abbruch

**[hergeleitet]** Die vier möglichen Familien aus §4 sind ausgeschlossen. Damit schließt Teilfrage 1 für alle $m\ge8$ und $s=m-6$; Teilfrage 2 entfällt gemäß Auftrag. Es wurde ausschließlich die verlangte Kerngröße betrachtet. In Verbindung mit dem früheren Ausschluss von $s=m-5$ und (K5) ergibt sich für tatsächliche hypothetische Verfahren der Länge $6m+1$ bei $m\ge8$ die verschärfte notwendige Bedingung $\dim D\le m-7$ (für $\dim D<2$ gilt sie ohnehin). Diese Folgerung setzt die genannten früheren Ergebnisse voraus; kleinere Kerne werden nicht untersucht.

**[hergeleitet]** Prüfstellen für die Gegenlesung: (i) (G6) folgt im Quotienten ohne Zusatzbild von $D$; (ii) in §3 wird nur die Kodimension des Rückkehrspanns benutzt, die sich beim Übergang nach $V$ nicht vergrößern kann; (iii) $\delta$ wird vor der Quotientierung modulo $I$ gemessen, und erst $Z_i=0$ erlaubt die Identifikation mit dem Spann der $B_i$; (iv) in §6 erhält der Basiswechsel den Maximalrang, die gemeinsame Bildgerade, den Rückkehrspann und die Kopplung; er setzt keine zweite ursprünglich maximalrangige Abbildung voraus; (v) die Anwendung von (Qshort) in §7 erfolgt erst nach dem Nachweis $d>0$. Sämtliche Rechnungen sind symbolisch und charakteristikfrei, insbesondere auch bei Charakteristik 2.

**[offen]** Keine unabhängige Gegenlesung dieses Berichts. Die allgemeinen Rangbudgets, (QS), die Mehrkernschranke und das H-Kern-Verfahren sind übernommene Eingänge. Keine Aussage über die verbleibenden Profile mit $\dim D\le m-7$, keine kleinen Kerne bei $m=6,7$, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an $m=5$. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.

## 9. Quellen

**[übernommen (Quellenliste).]** Alle drei Dateien wurden am 14.12.2026 am fixierten Commit `393177cbb8ae7d4f8089bcbbb333a00f2cc8d39c` lesend abgerufen:

- [chatgpt-n4-gleichheitsfall-delta.md](https://github.com/Justus42/matmul-rank-n2m/blob/393177cbb8ae7d4f8089bcbbb333a00f2cc8d39c/erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md), insbesondere §§1–5: Notation, (S_t), Quotientenkopplung, (MP) und Invarianz im Gleichheitsfall. Blob `2c2213578ac865b9b3bda0e498c41c28ae37a8a9`.
- [chatgpt-n4-gleichheitsfamilie.md](https://github.com/Justus42/matmul-rank-n2m/blob/393177cbb8ae7d4f8089bcbbb333a00f2cc8d39c/erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md), §§2–3: Kopplung (C), H-Kern und (Qshort). Blob `357efb675fbad650e37a785fd8167fe25d5b4084`.
- [begleitchat-lesenotiz-n4-gleichheitsfall-delta.md](https://github.com/Justus42/matmul-rank-n2m/blob/393177cbb8ae7d4f8089bcbbb333a00f2cc8d39c/erkundung/n2n/begleitchat-lesenotiz-n4-gleichheitsfall-delta.md), insbesondere „Stand nach diesem Schritt“. Blob `6de5ab050421fa3d94d9d8928c6968a2edd5d133`.

**[übernommen (Quelle: Gleichheitsfall-delta §7).]** Jason Yang, arXiv:2609.14393v3, Gleichung (1), wird in der dort dokumentierten rechteckigen Form übernommen, nicht nochmals direkt abgerufen.

**[hergeleitet]** Neu in diesem Bericht sind (G6), (SS6), die Fallreduktion mittels (ND), der Rangwiderspruch in §5, der Basiswechsel samt Invarianzwiderspruch in §6 sowie die Anwendung von (HK6) und (QB6) auf die beiden letzten Familien in §7.
