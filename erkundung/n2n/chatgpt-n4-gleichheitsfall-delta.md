Außerhalb der Stufen, ungeprüft, kein Status.

# Ausschluss des Gleichheitsfalls dim D = m − 5 bei δ ≥ 1 für ⟨4,2,m⟩

## 0. Ergebnis und Reichweite

**[hergeleitet] Satz.** Für jeden Körper $K$ und jedes $m\ge7$ ist bei einer hypothetischen Zerlegung der Länge $6m+1$ für $\langle4,2,m\rangle$ in der beschriebenen generischen Normalform die Kombination $\dim D=m-5$, $\delta\ge1$ ausgeschlossen. Der Beweis ist relativ zu den allgemeinen Eingängen der Gleichheitsfamilien-Vorarbeit, insbesondere (SN), $(S_y)$, (QS), $(P_s)$ und Yangs Rangbudget (1). Er benutzt die Kopplung (C), den H-Kern und (Qshort), erweitert aber die Sternabschätzung durch (SS) unten. Für die verbleibende Familie $\rho=3,\delta=1$ werden zusätzlich zwei Koeffizienten eines maximalrangigen Matrixbüschels ausgewertet. Alle Schlüsse gelten auch in Charakteristik 2.

**[hergeleitet]** Der entscheidende neue Zusammenhang ist, mit $I=\operatorname{im} f_1$ und $t=\operatorname{rk}(\bar f_2,\bar f_3)$ (Balken: modulo $I$),

$$
2(l-\rho)\le3t,\qquad
2(\rho+\delta-3)\le t\le\rho.\tag{SS}
$$

Er erzwingt zunächst $(\rho,\delta)=(3,1)$ oder $(4,1)$. Der zweite Fall fällt durch H-Kern und (Qshort), der erste durch das Matrixbüschel. Teilfrage 1 ist damit geschlossen; Teilfrage 2 entfällt.

**[offen]** Der vorliegende Beweis ist noch nicht unabhängig gegengelesen. Er behandelt keine Profile mit $\dim D<m-5$ und beweist nicht den Gesamtrang.

## 1. Lesestand, Notation und übernommene Eingänge

**[übernommen (Quelle: Gleichheitsfamilie §§1–3; Lesenotiz, „Übertragung auf andere Profile“; Gesamtfassung §3)]** Repo `Justus42/matmul-rank-n2m`, fixierter Lesestand `35fe5c91c758b76c8e3741d798ccfb9edee06f4d`, lesender Abruf am 14.12.2026. Die drei angeforderten Dateien wurden an diesem Commit gelesen (Gleichheitsfamilie und Lesenotiz vollständig, Gesamtfassung §3). Yangs Gleichung (1) und die allgemeine Reichweite der Eingänge werden aus der Gleichheitsfamilie übernommen, nicht nochmals aus der Originalarbeit abgeleitet.

**[übernommen (Quelle: Gleichheitsfamilie §1)]** Über $F=K(z)$ seien $X=F^4,Y=F^m$, $a:X\to F^r$, $b:Y\to F^r$, $r=6m+1$, die generischen Auswertungen der Faktoren. Mit einem generischen Basispunkt $x_0$ und $u=a(x_0)$ koordinatenweise invertierbar setze

$$
\mathcal A=a(X)\oslash u,\quad \mathcal B=b(Y),\quad
J=u\odot\mathcal B,\quad Q=\ker W/J,\quad
F_x(y)=[a(x)\odot b(y)]\in Q.
$$

Hier ist $W$ der Ausgabekanal, $\dim Q=m+1$, $\mathbf1\in\mathcal A$; Produkte von Teilräumen bezeichnen ihre koordinatenweisen Produktspannen. Ergänze $x_0$ zur Basis $x_0,x_1,x_2,x_3$ mit $F_1=F_{x_1}$ generisch maximalrangig, setze $F_i=F_{x_i}$, $N=\ker F_1$, $D=\bigcap_{i=1}^3\ker F_i$ sowie

$$
\rho=\operatorname{rk} F_1=\max_{x\in X}\operatorname{rk} F_x,\qquad
\delta=\dim(F_2(N)+F_3(N)).
$$

**[übernommen (Quelle: Gesamtfassung §3; Gleichheitsfamilie §1)]** Die Abbildungen und Ränge sind

$$
\begin{aligned}
L(v_1,v_2,v_3)&=F_1v_1+F_2v_2+F_3v_3,\\
H(v_1,v_2,v_3)&=(F_2v_1+F_3v_2,-F_1v_1+F_3v_3,-F_1v_2-F_2v_3),\\
l&=\operatorname{rk}L,\qquad h=\operatorname{rk}H.
\end{aligned}
$$

Es gelten $3\le\rho\le l\le m+1$, $h\le l+3$ (1) und $2h\ge3\rho+l+2\delta$ (S). (SN) sichert insbesondere die Injektivität von $a,b$. Für $y\in D$ existiert die in $y$ lineare Rückkehrabbildung $E_y:X\to Y$ mit $E_y x_0=y$ und

$$
b(E_y x)=\mu_y\odot a(x),\qquad \mu_y=b(y)\oslash u.\tag{S_y}
$$

Für $y\ne0$ in $D$ ist die gewichtete Quadrikenauswertung $\operatorname{Sym}^2X\to F^r$, $xx'\mapsto\mu_y\odot a(x)\odot a(x')$, injektiv (QS). Die Mehrkernschranke $(P_s)$ besagt für $s=\dim D\ge2$: $\dim(\mathcal A\odot b(D))\ge s+5$.

**[hergeleitet]** Im gesamten Folgenden sei $s=m-5\ge2$, $\delta\ge1$. Dann folgt aus $(P_s)$ und der Produktinklusion die Gleichheit

$$
\mathcal A\odot b(D)=\mathcal B,\qquad Y=\sum_{y\in D}E_y(X).\tag{G}
$$

Setze $U=Y/D$, $\pi:Y\to U$, $\dim U=5$. Die induzierten Abbildungen $f_i:U\to Q$ sind durch $F_i=f_i\pi$ bestimmt. Es gilt $\bigcap_i\ker f_i=0$. Schreibe $N_U=N/D=\ker f_1$. Somit

$$
\dim N_U=5-\rho,\qquad \delta=\dim(f_2(N_U)+f_3(N_U)).\tag{N}
$$

Weil $D\subseteq N$, gilt $\rho\le5$. Da $\delta\ge1$, ist $N_U\ne0$, also $\rho\le4$. Zusammen mit $\rho\ge3$ bleiben genau die Möglichkeiten $\rho=3$ oder $4$.

## 2. Kopplung, H-Kern und quadratische Verkürzung

**[übernommen (Quelle: Gleichheitsfamilie §§2–3)]** Definiere $G_i:D\to U$, $G_i(y)=\pi(E_y x_i)$. Nach (G) und $E_yx_0=y$ gilt

$$
U=G_1(D)+G_2(D)+G_3(D).\tag{Gspan}
$$

Die Kommutativität der Koordinatenprodukte liefert

$$
f_iG_j(y)=[\mu_y\odot a(x_i)\odot a(x_j)]=f_jG_i(y).\tag{C}
$$

Für diese beiden Identitäten ist keine Injektivität von $f_1$ erforderlich.

**[hergeleitet]** Definiere den inneren Kern $D_0=\bigcap_i\ker G_i=\{y\in D:E_y(X)\subseteq D\}$, $d=\dim D_0$. Weil $F_i$ auf $D$ verschwinden, faktorisiert $H$ durch $U^3$, mit induzierter Abbildung $\widetilde H$ nach derselben Formel mit $f_i$ statt $F_i$. Sie hat Rang $h$. Nach (C) liegt

$$
\Gamma(y)=(G_3(y),-G_2(y),G_1(y))\in\ker\widetilde H
$$

für alle $y\in D$: Die drei Komponenten sind $f_2G_3-f_3G_2$, $-f_1G_3+f_3G_1$ und $f_1G_2-f_2G_1$, jeweils angewandt auf $y$. Da $\ker\Gamma=D_0$, erhält man das H-Kern-Lemma hier unverändert:

$$
s-d\le15-h,\qquad d\ge s+h-15.\tag{HK}
$$

**[übernommen (Quelle: Gleichheitsfamilie §3; Lesenotiz „Übertragung auf andere Profile“)]** Falls $d>0$, gilt die quadratische Verkürzung

$$
\dim(\mathcal A^2\odot b(D_0))\ge d+9.\tag{Qshort}
$$

Zur Erinnerung: Wähle $d-1$ Koordinaten, auf die $b(D_0)$ surjektiv projiziert, und darin einen nichtnull $b(y)$, der auf diesen Koordinaten verschwindet. Die aus (QS) folgende zehn-dimensionale Menge $\mathcal A^2\odot b(y)$ liegt im Kern dieser Projektion auf den gesamten quadratischen Produktraum; die Projektion selbst hat Rang $d-1$, da $\mathbf1\in\mathcal A$. Das gibt $10+d-1$. Nach Definition von $D_0$ und (G) liegt dieser quadratische Produktraum in $\mathcal A\odot b(D)=\mathcal B$. Insbesondere

$$
d>0\quad\Longrightarrow\quad d+9\le m=s+5.\tag{Qbudget}
$$

## 3. Verschärfte Sternabschätzung aus (C) und (Gspan)

### 3.1 Stern modulo I und ein neuer Kopplungsrang

**[hergeleitet]** Setze $I=f_1(U)$, $\dim I=\rho$, und $\bar f_i:U\to Q/I$ für die Quotientierung. Definiere

$$
M=\ker\bar f_2\cap\ker\bar f_3,\qquad
 t=\operatorname{rk}\big(v\mapsto(\bar f_3 v,-\bar f_2 v)\big)=5-\dim M,
\quad q=l-\rho.
$$

Dann ist $q=\dim(\operatorname{im}\bar f_2+\operatorname{im}\bar f_3)$. Die Vorzeichen ändern $t$ nicht.

**[hergeleitet]** Das Sternbild von $\widetilde H(v_1,v_2,0)$ hat Dimension exakt $2\rho+\delta$: Projektion auf die letzten beiden Komponenten hat Bild $I^2$ und der Kern dieser Projektion im Sternbild ist $(f_2(N_U)+f_3(N_U),0,0)$. Projiziert man das ganze Bild von $\widetilde H$ auf die letzten beiden Komponenten modulo $I$, erhält man exakt Rang $t$. Der Stern liegt im Kern dieser Projektion. Damit

$$
h\ge2\rho+\delta+t.\tag{S_t}
$$

Dieser Schritt ersetzt die injektive Sternrechnung der Vorarbeit und verwendet die volle Definition von $\delta$, nicht eine Dimension modulo $I$.

**[hergeleitet] Lemma (verstärkte Quotientenkopplung).** Es gilt $2q\le3t$.

**[hergeleitet] Beweis.** Setze $V=U/M$, $\dim V=t$. Die beiden induzierten Abbildungen $c_2,c_3:V\to Q/I$ haben zusammen Bildspann der Dimension $q$. Schreibe $g_i$ für die Komposition von $G_i$ mit $U\to V$. Nach (C) gilt

$$
\bar f_2 G_1=0,\qquad \bar f_3 G_1=0,
$$

also $g_1=0$. Folglich $V=g_2(D)+g_3(D)$ durch (Gspan). Außerdem $c_3g_2=c_2g_3$ nach (C). Betrachte den Relationenraum

$$
\mathcal R=\{(v,w)\in V\oplus V:c_3v=c_2w\}.
$$

Die lineare Abbildung $(v,w)\mapsto c_3v-c_2w$ hat Rang genau $q$, also $\dim\mathcal R=2t-q$. Für jedes $y\in D$ gehört $(g_2(y),g_3(y))$ zu $\mathcal R$. Die beiden Koordinatenprojektionen $p_1,p_2$ von $\mathcal R$ liefern daher $V=p_1(\mathcal R)+p_2(\mathcal R)$. Somit

$$
t\le \dim p_1(\mathcal R)+\dim p_2(\mathcal R)\le2(2t-q),
$$

was $2q\le3t$ beweist. $\square$

### 3.2 Maximalrangbedingung: zwei weitere Koeffizienten

**[hergeleitet] Lemma (Matrixbüschel).** Wähle eine Ergänzung $P$ zu $N_U$ in $U$ und eine Ergänzung $Q'$ zu $I$ in $Q$. Identifiziere $I$ mit $P$ mittels des Isomorphismus $f_1|_P$. Dann haben die Abbildungen Blockdarstellungen

$$
f_1=\begin{pmatrix}1_P&0\\0&0\end{pmatrix},\qquad
f_i=\begin{pmatrix}A_i&B_i\\ C_i&Z_i\end{pmatrix}\quad(i=2,3).
$$

Hier sind $A_i:P\to P$, $B_i:N_U\to P$, $C_i:P\to Q'$, $Z_i:N_U\to Q'$. Es gelten

$$
Z_i=0,\qquad C_iB_i=0,\qquad C_i A_i B_i=0.\tag{MP}
$$

**[hergeleitet] Beweis.** Für jede $\lambda\in F$ besitzt $f_1+\lambda f_i$ Rang höchstens $\rho$, denn die entsprechende Abbildung $F_{x_1+\lambda x_i}$ faktorisiert durch $U$ und $\rho$ ist der Maximalrang. Da $F$ unendlich ist, verschwinden alle $(\rho+1)$-Minoren identisch als Polynome in $\lambda$. Damit gilt dieselbe Rangschranke über $F(\lambda)$. Der obere linke Block $1_P+\lambda A_i$ ist über $F(\lambda)$ invertierbar, da seine Determinante bei $\lambda=0$ gleich eins ist. Der Schurkomplementblock muss folglich null sein:

$$
\lambda Z_i-\lambda^2 C_i(1_P+\lambda A_i)^{-1}B_i=0.
$$

Die Entwicklung in $F[[\lambda]]$ (rein formal, ohne Konvergenzannahme) hat die ersten drei Koeffizienten $Z_i$, $-C_iB_i$, $C_i A_i B_i$. Sie verschwinden. Das beweist (MP), auch in Charakteristik 2. $\square$

**[hergeleitet]** Insbesondere gilt wegen $Z_2=Z_3=0$ die Inklusion $N_U\subseteq M$. Daher $t\le 5-\dim N_U=\rho$. Dies ist eine Folgerung des generischen Maximalranges, keine vorausgesetzte Injektivität von $f_1$.

### 3.3 Konsequenz für die Gleichheitsfamilie

**[hergeleitet]** Aus (1) und $(S_t)$ ergibt sich $\rho+q+3=l+3\ge h\ge2\rho+\delta+t$, also $q\ge\rho+\delta+t-3$. Mit $2q\le3t$ erhält man

$$
\boxed{2(\rho+\delta-3)\le t\le\rho.}\tag{SS}
$$

**[hergeleitet]** Da $3\le\rho\le4$, $\delta\ge1$, bleiben aus (SS) nur $(\rho,\delta)=(3,1)$ und $(4,1)$. Tatsächlich erzwingt $\rho=3$ die Ungleichung $2\delta\le3$, während $\rho=4$ die Ungleichung $2(1+\delta)\le4$ erzwingt. Es gibt keine weiteren Fälle. Diese Reduktion benutzt ausschließlich die notwendigen Bedingungen, keine Profiltabelle.

## 4. Ausschluss von ρ = 4, δ = 1

**[hergeleitet]** Aus (SS) folgt $t=4$. Die beiden Schranken für $q$ aus §3.3 geben $q\ge4+1+4-3=6$ und $q\le3t/2=6$. Somit $q=6$, $l=\rho+q=10$. Der Stern und (1) erzwingen $13=2\rho+\delta+t\le h\le l+3=13$, also $h=13$. Wegen $l\le m+1$ muss $m\ge9$ sein, insbesondere $s=m-5\ge4$.

**[hergeleitet]** Jetzt gilt nach (HK) $d\ge s+13-15=s-2\ge2$. Damit ist (Qbudget) anwendbar und liefert den Widerspruch

$$
\boxed{m\ge d+9\ge s+7=m+2.}
$$

Dies schließt $\rho=4,\delta=1$ im gesamten Zielbereich aus. Für $m=7,8$ war die Gruppe bereits durch $l=10\le m+1$ ausgeschlossen. $\square$

## 5. Ausschluss von ρ = 3, δ = 1

### 5.1 Die gemeinsame Bildgerade und der Rang t

**[hergeleitet]** Hier hat $N_U$ Dimension zwei. In der Blockdarstellung aus §3.2 sei $T\subseteq P$ die gemeinsame Bildgerade $B_2(N_U)+B_3(N_U)$ (Dimension eins nach $\delta=1$, unter der Identifikation $I\simeq P$). Die Abbildung

$$
N_U\longrightarrow T\oplus T,\qquad v\longmapsto(B_2v,B_3v)
$$

ist injektiv, da ein Element ihres Kerns nach $Z_2=Z_3=0$ von sämtlichen $f_i$ vernichtet würde. Wegen $\dim N_U=2$ ist sie sogar ein Isomorphismus. Insbesondere sind beide $B_i$ nichtnull, und $B_2(N_U)=B_3(N_U)=T$.

**[hergeleitet]** Aus $C_iB_i=0$ folgt $C_i(T)=0$ für beide $i=2,3$. Damit liegt $N_U\oplus T$ in $M$, denn die unteren Blöcke von $f_i$ sind $C_i,Z_i=0$ und entsprechen genau den Abbildungen $\bar f_i$. Also $\dim M\ge3$ und $t\le2$. (SS) gibt andererseits $t\ge2$. Es folgt

$$
t=2,\qquad M=N_U\oplus T,\qquad \dim M=3.\tag{M3}
$$

**[hergeleitet]** Weiter gilt $q\ge3+1+2-3=3$ und $q\le3t/2=3$. Somit $q=3$, $l=6$, $h=9$ (der Stern gibt $h\ge9$, (1) gibt $h\le9$). Diese Werte schließen noch nichts aus; der nächste Schritt benutzt die Struktur, nicht nur die Zahlen.

### 5.2 Beide Quotientenabbildungen haben Rang zwei

**[hergeleitet]** In der Notation von §3.1 ist nun $\dim V=2$ und $\dim(\operatorname{im}c_2+\operatorname{im}c_3)=q=3$. Jede Abbildung $c_i$ hat Rang höchstens zwei. Angenommen, eine von beiden hat Rang höchstens eins. Dann müssen die Einzelränge genau eins und zwei sein und die Bilder disjunkt, da ihre Summe Dimension drei hat.

**[hergeleitet]** Sei zunächst $\operatorname{rk}c_2=1$, $\operatorname{rk}c_3=2$. Aus $c_3g_2=c_2g_3$ und der Disjunktheit folgt $c_3g_2=c_2g_3=0$. Wegen der Injektivität von $c_3$ auf $V$ ist $g_2=0$, und $g_3(D)$ liegt im eindimensionalen Kern von $c_2$. Dies widerspricht $V=g_2(D)+g_3(D)$. Sind die beiden Ränge vertauscht, so liefert dieselbe Gleichung $g_3=0$, $g_2(D)\subseteq\ker c_3$ und denselben Widerspruch. Folglich

$$
\operatorname{rk}c_2=\operatorname{rk}c_3=2.\tag{R2}
$$

**[hergeleitet]** Da $M=N_U\oplus T$ und $U=P\oplus N_U$, ist $V$ kanonisch zu $P/T$ isomorph. Somit ist der Rang von $C_i$ gleich dem Rang von $c_i$, also zwei. Wegen $\dim P=3$ und $T\subseteq\ker C_i$ folgt

$$
\ker(C_2:P\to Q')=\ker(C_3:P\to Q')=T.\tag{CT}
$$

### 5.3 Der zweite Büschelkoeffizient schließt die Kopplung

**[hergeleitet]** Jetzt wird der dritte Koeffizient der Schurkomplemententwicklung in (MP) benutzt: $C_i A_i B_i=0$. Weil $B_i(N_U)=T$ und $\ker C_i=T$, folgt

$$
A_i(T)\subseteq T\qquad(i=2,3).\tag{AT}
$$

**[hergeleitet]** Unter der Identifikation $I\simeq P$ schreibe $T_I=f_1(T)\subseteq I\subseteq Q$ für die Bildgerade im tatsächlichen Zielraum. Für $v=p+n\in M=T\oplus N_U$ mit $p\in T$, $n\in N_U$ gilt nach (MP), (CT), (AT)

$$
f_i(v)=\begin{pmatrix} A_i p+B_i n\\ C_i p+Z_i n\end{pmatrix}\in T_I\quad(i=2,3).
$$

Außerdem $f_1(M)=T_I$ und $f_1^{-1}(T_I)=M$, weil $f_1|_P$ ein Isomorphismus nach $I$ ist. Damit ist die entscheidende zusätzliche Inklusion gewonnen:

$$
f_2(M)+f_3(M)\subseteq f_1(M),\qquad f_1^{-1}(f_1(M))=M.\tag{Inv}
$$

**[hergeleitet]** Nach (C) ist bereits $G_1(D)\subseteq M$ (§3.1). Für $i=2,3$ liefert erneut (C) die Identität $f_1G_i=f_iG_1$. Die rechte Seite liegt in $T_I$ nach (Inv). Folglich $G_i(D)\subseteq f_1^{-1}(T_I)=M$. Also liegen sämtliche drei Rückkehrbilder in $M$. Dies widerspricht (Gspan):

$$
\boxed{U=G_1(D)+G_2(D)+G_3(D)\subseteq M,\qquad 5=\dim U>\dim M=3.}
$$

Damit ist $\rho=3,\delta=1$ für jedes $m\ge7$ im verlangten Gleichheitsfall ausgeschlossen. $\square$

## 6. Schluss und Prüfstellen

**[hergeleitet]** Teilfrage 1 ist relativ zu den übernommenen Eingängen vollständig geschlossen. Die Verschärfung $(SS)$ der Sternabschätzung funktioniert ohne Injektivität von $f_1$. Der Fall $\rho=4,\delta=1$ fällt über die allgemeine innere-Kern-Abschätzung (HK) und (Qshort). Im verbleibenden Fall $\rho=3,\delta=1$ ersetzt die aus dem Maximalrang erzwungene Inklusion (Inv) die fehlende Injektivität. Der Beweis benötigt keine weitere Auswertung der polaren Rückkehridentität (R) außer dem bereits übernommenen (QS).

**[hergeleitet]** Für die unabhängige Gegenlesung besonders wichtig: (i) die Rangzählung $2q\le3t$ verwendet (Gspan) erst nach Quotientierung und die beiden Projektionen desselben Relationenraums; (ii) $Z_i=0$, $C_iB_i=0$ und $C_iA_iB_i=0$ stammen aus der Rangschranke für das gesamte Büschel, nicht allein aus dem Rang von $f_i$; (iii) im Fall $\rho=3,\delta=1$ ist die gemeinsame Bildgerade beider $B_i$ wirklich dieselbe, weil $\delta$ im tatsächlichen Zielraum gemessen wird und der gestapelte Kern auf $N_U$ null ist; (iv) in (Inv) ist das Urbild exakt $M$, obwohl $f_1$ nicht injektiv ist. Keine Rechnung dividiert durch 2 oder verwendet eine separable Skalarerweiterung.

**[offen]** Keine unabhängige Gegenlesung dieses Berichts. Die allgemeinen Rangbudgets und die frühere quadratische Verkürzung sind übernommene Eingänge; Yangs Originalarbeit wurde hier nicht nochmals abgerufen. Teilfrage 2 entfällt, da Teilfrage 1 geschlossen ist. Keine Aussage über Profile mit $\dim D<m-5$, kein Abstieg, keine Rechnersuche, kein Lean, keine neue Untersuchung von $m=5$. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.

## 7. Quellen

**[übernommen (Quellenliste)]** Alle nachstehenden Dateien wurden am 14.12.2026 am fixierten Commit `35fe5c91c758b76c8e3741d798ccfb9edee06f4d` lesend abgerufen:

- [chatgpt-n4-gleichheitsfamilie.md](https://github.com/Justus42/matmul-rank-n2m/blob/35fe5c91c758b76c8e3741d798ccfb9edee06f4d/erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md), insbesondere §§1–4 (Notation, (G), (C), H-Kern, (Qshort), früherer Sternwiderspruch). Blob `357efb675fbad650e37a785fd8167fe25d5b4084`.
- [begleitchat-lesenotiz-n4-gleichheitsfamilie.md](https://github.com/Justus42/matmul-rank-n2m/blob/35fe5c91c758b76c8e3741d798ccfb9edee06f4d/erkundung/n2n/begleitchat-lesenotiz-n4-gleichheitsfamilie.md), Abschnitt „Übertragung auf andere Profile“ (allgemeines H-Kern-Lemma, Gleichheitsfall mit $\delta\ge1$). Blob `dc573e7cae02cd57e3b4d19d19235cd14280da80`.
- [chatgpt-425-geschlossene-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/35fe5c91c758b76c8e3741d798ccfb9edee06f4d/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §3 (Definition von $H$, $\rho$, $\delta$, $N$, $D$ und Sternabschätzung). Blob `54db187a7918c9e9687abadb7b7c56429e03b42c`.

**[übernommen (Quelle: Gleichheitsfamilie §1 und Gesamtfassung §3)]** Jason Yang, arXiv:2609.14393v3, Gleichung (1), wird in der dort dokumentierten rechteckigen Form übernommen. Kein erneuter direkter Abruf der Originalarbeit in diesem Auftrag.

**[hergeleitet]** Die verschärfte Quotientenkopplung, die Matrixbüschel-Koeffizienten und die beiden daraus gewonnenen Ausschlüsse sind die neuen symbolischen Schritte dieses Berichts.
