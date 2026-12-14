Außerhalb der Stufen, ungeprüft, kein Status.

# Yang + 1 für ⟨4,2,m⟩ für alle m ≥ 10

## 0. Ergebnis und Reichweite

**[hergeleitet] Satz (relativ zu den unten benannten Beweiseingängen).** Für jeden Körper $K$ und jedes $m\ge10$ gilt

$$R_K(\langle4,2,m\rangle)\ge6m+2.$$

Der Ausschluss einer Zerlegung der Länge $6m+1$ gelingt gleichmäßig in beiden Zweigen $\delta=0,1$. Neu sind die Anwendung der Kopplungsabschätzung bei beliebiger Quotientendimension, die Variation der maximalrangigen Sternrichtung für $\delta=0$ und die Verallgemeinerung der gemeinsamen Bildgeraden für $\delta=1$. Es wird keine stärkere Fassung von $(P_s)$ benötigt. Der H-Kern und (Qshort) werden nicht benötigt. Teilfrage 1 schließt; Teilfrage 2 und die Abbruchregel werden daher nicht ausgelöst.

**[offen]** Dies ist eine neue, nicht unabhängig gegengelesene Herleitung. Der Satz wird nur relativ zu den bereits dokumentierten Eingängen beansprucht, insbesondere zur generischen Normalform, zum Rangbudget (1), zur Mehrkernschranke $(P_s)$ und zum Ausschluss von $\delta=2$. Kein Statuswechsel, kein Lean. Die vorliegende Arbeit behandelt ausschließlich $n=4,m\ge10$.

## 1. Lesestand, Notation und übernommene Eingänge

**[übernommen (Quelle: Repo, fixierter Lesestand).]** Repo `Justus42/matmul-rank-n2m`, Commit `f1bb8151edb5ccd674f28af5d4727bdbc32d84b6`, gelesen am 14.12.2026. Gelesen wurden `erkundung/n2n/chatgpt-n4-beweisfassung.md` vollständig (im Abruf auf zwei Textausschnitte verteilt) und `erkundung/n2n/chatgpt-n4-fastgleichheit.md`, insbesondere §7. Die Quellenlinks stehen in §7 dieses Berichts. Yangs Originalarbeit und die Einzelgegenlesungen werden nicht erneut als selbstständig geprüfte Quellen ausgegeben; sie werden über die Beweisfassung übernommen.

**[übernommen (Quelle: Beweisfassung §§1–2.2, Yang Satz 2 und Gleichung (1)).]** Angenommen, eine Zerlegung der Länge $r=6m+1$ existiert. Yangs Satz 2 schließt kürzere Zerlegungen aus. Arbeite über $F=K(z)$ mit $z$ transzendent. Die generische Normalform hat $X=F^4,Y=F^m$, die Faktorabbildungen $a:X\to F^r$, $b:Y\to F^r$, den Ausgabekanal $W$ und $u=a(x_0)$ koordinatenweise invertierbar. Setze

$$\mathcal A=a(X)\oslash u,\quad \mathcal B=b(Y),\quad J=u\odot\mathcal B,\quad Q=\ker W/J.$$

Es gelten $1\in\mathcal A$, $\dim Q=m+1$, und $b$ ist injektiv. Die lineare Familie der Sternabbildungen lautet

$$F_x:Y\to Q,\qquad F_x(y)=[a(x)\odot b(y)].$$

Dabei $F_{x_0}=0$. Ergänze $x_0$ zu einer Basis $(x_0,x_1,x_2,x_3)$, zunächst mit $x_1$ generisch maximalrangig. Schreibe $F_i=F_{x_i}$ und

$$\rho=\max_{x\in X}\operatorname{rk}F_x=\operatorname{rk}F_1,\quad I=\operatorname{im}F_1,\quad N=\ker F_1,$$
$$D=\bigcap_{x\in X}\ker F_x=\bigcap_{i=1}^3\ker F_i,\quad s=\dim D,\quad \delta=\dim(F_2(N)+F_3(N)).$$

Der Raum $D$ ist von der Wahl der Ergänzung zu $x_0$ unabhängig. $\delta$ wird im Zielraum $Q$, nicht modulo $I$, gemessen.

**[übernommen (Quelle: Beweisfassung §§2.2, 4.1, 5.4).]** Setze $U=Y/D$, $k=\dim U=m-s$, $\pi:Y\to U$, und $F_i=f_i\pi$. Die $f_i$ haben gemeinsamen Kern null. Setze $N_U=\ker f_1=N/D$ und $j=\dim N_U=k-\rho$. Die Ränge $l,h$ sind die Ränge von

$$L(v_1,v_2,v_3)=f_1v_1+f_2v_2+f_3v_3,$$
$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

Die Quotientierung nach $D$ ändert die Ränge nicht. Aus dem dokumentierten Yang-Budget und den Sternabschätzungen gelten

$$h\le l+3,\quad 3\le\rho\le l\le m+1,\quad 3\rho+2\delta\le m+7,\quad 0\le j\le2\delta.\tag{Z}$$

Weiter gilt $\delta\le1$ nach Beweisfassung §5.4. Dieser Ausschluss ist unabhängig von $m,s$: Bei $\delta=2$ erzwingen die Stern- und Büschelschranken Gleichheit in der Defektbilanz. Dann sind die Bilder der beiden unteren Blöcke disjunkt, ihre Kerne gleich den jeweiligen oberen N-Kernbildern; der gemischte Koeffizient erzwingt deren beiderseitige Inklusion und damit ihr Verschwinden, Widerspruch zu $\delta=2$. Es wird kein Ausschluss aus der Fallbilanz für kleine $m$ übernommen.

**[hergeleitet]** Für $m\ge10$ ist der Kern groß genug für $(P_s)$: Aus (Z) folgt

$$s=m-k\ge m-\rho-2\delta\ge \frac{2m-7-4\delta}{3}\ge\frac{2m-11}{3}\ge3.$$

Insbesondere $s\ge2$. Es genügt, die Zweige $\delta=0,1$ unter dieser Bedingung zu behandeln.

## 2. Gleichmäßige Kopplungsabschätzung

**[übernommen (Quelle: Beweisfassung §§3.1, 3.3–3.4).]** Für jedes $y\in D$ sei $E_y:X\to Y$ die eindeutig bestimmte Rückkehrabbildung mit

$$b(E_yx)=b(y)\odot a(x)\oslash u,\qquad E_yx_0=y.$$

Sie ist in $x,y$ bilinear. Setze $G_x:D\to U$, $G_x(y)=\pi(E_yx)$, und $G_i=G_{x_i}$. Wegen $G_{x_0}=0$ hängt der Rückkehrspann

$$U_*=\sum_{i=1}^3G_i(D)=\sum_{x\in X}G_x(D)$$

nicht von der Ergänzungsbasis ab. Die Kopplung (C) lautet $f_iG_j=f_jG_i$. Aus $(P_s)$, gültig für $s\ge2$, und (Gdim) folgt

$$\dim U_*=\dim(\mathcal A\odot b(D))-s\ge5.\tag{P5}$$

**[übernommen (Quelle: Beweisfassung §2.2, §4.1).]** Schreibe $\bar f_i$ für die Abbildung modulo $I$, und definiere

$$q=l-\rho,\quad M=\ker\bar f_2\cap\ker\bar f_3,\quad t=\operatorname{rk}(\bar f_3,-\bar f_2)=k-\dim M.$$

Die Rangabschätzung des Sterns und der restlichen Projektion lautet

$$h\ge2\rho+\delta+t.\tag{S_t}$$

Ferner gilt $t\le\rho$ nach dem ersten Büschelkoeffizienten (siehe §4 unten). Aus (1) und $(S_t)$ folgt unmittelbar

$$q\ge\rho+\delta+t-3.\tag{Qlo}$$

**[hergeleitet] Lemma 1 (allgemeine Kopplungsabschätzung).** Für jede Quotientendimension $k$ und $p_*:=\dim U_*$ gilt

$$2q\le3t+k-p_*,\qquad t\ge2\rho+2\delta-k+p_*-6.$$

Insbesondere unter (P5):

$$\boxed{2q\le3t+k-5,\qquad t\ge2\rho+2\delta-k-1.}\tag{SSk}$$

**[hergeleitet] Beweis.** Setze $V=U/M$, $\dim V=t$. Die $\bar f_i$ induzieren $c_i:V\to Q/I$ ($i=2,3$); schreibe $g_i$ für $G_i$ gefolgt von $U\to V$. Aus $f_iG_1=f_1G_i$ folgt $g_1=0$. Ferner $c_3g_2=c_2g_3$. Der Raum

$$\mathcal R=\{(v,w)\in V^2:c_3v=c_2w\}$$

hat Dimension $2t-q$, denn die definierende Abbildung hat Bildspann der Dimension $q$. Die Summe seiner beiden Koordinatenprojektionen hat Dimension höchstens $2(2t-q)$. Sie enthält $g_2(D)+g_3(D)$, das Bild von $U_*$ in $V$. Dieses Bild hat Dimension mindestens $p_*-(k-t)$, da $\dim M=k-t$. Somit

$$p_*-k+t\le2(2t-q).$$

Das ist die erste Behauptung. Zusammen mit (Qlo) ergibt sich die zweite. Es wird nicht angenommen, dass $U_*=U$, und keine Abschätzung für die Dimension eines Einzelbilds von $G_i$ benutzt. $\square$

**[hergeleitet]** Die eigentliche Wirkung von (SSk) wird sichtbar, wenn man $k=\rho+j$ einsetzt:

$$\boxed{t\ge\rho+2\delta-j-1.}\tag{SSj}$$

Damit ist der Abstand zwischen $t$ und $\rho$ unabhängig von $m$ und von der absoluten Kerngröße.

## 3. Gleichmäßiger Ausschluss von δ = 0

**[hergeleitet] Satz 3.1.** Unter den Eingängen aus §§1–2 und $s\ge2$ ist $\delta=0$ unmöglich.

**[hergeleitet] Beweis, erster Schritt: Invarianz des gemeinsamen Kerns.** Wegen $j\le2\delta=0$ gilt $k=\rho$, $D=N$. Halte $x_0$ und damit die Familie $F_x$ sowie $D$ fest. Für JEDE maximalrangige Richtung $x\in X$ gilt $\ker F_x=D$: Einerseits $D\subseteq\ker F_x$, andererseits haben beide die Dimension $m-\rho$. Ergänzt man $(x_0,x)$ zu einer Basis, so ist der in dieser Basis berechnete Defekt wieder null, da alle $F_{x'}$ auf $D$ verschwinden. Insbesondere braucht die ursprüngliche Generizität von $\delta$ nicht auf andere Richtungen übertragen zu werden.

**[hergeleitet] Zweiter Schritt: (SSk) für eine beliebige maximalrangige Sternrichtung.** Wähle eine solche Richtung $x$ als neue erste Sternrichtung und zwei weitere Ergänzungsrichtungen. Alle Voraussetzungen von Lemma 1 gelten erneut: $D,U,U_*,s,k,\rho$ bleiben unverändert, und $\delta=0$. Auch $l,h$ bleiben invariant. Für $l$ ist das unmittelbar der Bildspann der Familie. Für $h$ sei $V_X=X/Fx_0$, und $f_{\bar x}:U\to Q$ die von $F_x$ induzierte Familie. Die Abbildung

$$\Lambda^2 V_X\otimes U\longrightarrow V_X\otimes Q,\qquad (v\wedge w)\otimes y\longmapsto v\otimes f_w(y)-w\otimes f_v(y)$$

ist wohldefiniert, alternierend auch in Charakteristik 2 und hat in jeder Ergänzungsbasis die angegebene Matrix von $H$. Somit ist ihr Rang basisunabhängig. Alternativ ist das Yang-Budget in jeder solchen normalisierten Basis anwendbar.

**[hergeleitet]** Bezeichne den zur neuen Sternrichtung gehörenden Raum $M$ mit $M_x$ und den gestapelten Rang mit $t_x$. Aus (SSk) folgt mit $k=\rho$, $\delta=0$

$$t_x\ge\rho-1=k-1,\qquad \dim M_x=k-t_x\le1.$$

Die Kopplung liefert $G_x(D)\subseteq M_x$, da für jede Ergänzungsrichtung $w$ die Gleichung $f_wG_x=f_xG_w$ gilt und die rechte Seite im Bild von $f_x$ liegt. Daher

$$\boxed{\operatorname{rk}G_x\le1\quad\text{für jede maximalrangige Richtung }x.}\tag{Var}$$

**[hergeleitet] Dritter Schritt: Drei maximalrangige Richtungen.** Der maximalrangige Ort der linearen Familie $x\mapsto F_x$ ist ein nichtleerer Zariski-offener Teil von $X$; er ist durch das Nichtverschwinden mindestens eines $\rho$-Minors gegeben. Weil $F=K(z)$ unendlich ist, kann man drei maximalrangige Richtungen $x_1',x_2',x_3'$ wählen, die zusammen mit $x_0$ eine Basis bilden. Elementarer Nachweis: Wähle einen $\rho$-Minor, der als Polynom nicht identisch null ist. In jedem Auswahlschritt multipliziere diesen Minor mit einer nichtnull Linearform, welche den bisher aufgespannten echten Teilraum vernichtet. Das Produktpolynom ist nicht null und besitzt über $F$ eine Stelle, an der es nicht verschwindet. Diese liefert die nächste Richtung außerhalb des bisherigen Spanns.

**[hergeleitet]** Wegen der Linearität von $G_x$ in $x$ und $G_{x_0}=0$ gilt nun

$$U_*=G_{x_1'}(D)+G_{x_2'}(D)+G_{x_3'}(D).$$

Nach (Var) hat jeder Summand Dimension höchstens eins. Das widerspricht (P5):

$$\boxed{5\le\dim U_*\le3.}$$

Damit ist der gesamte Zweig $\delta=0$ ausgeschlossen. $\square$

**[hergeleitet] Bemerkung.** Die feste Sternrichtung allein gäbe nur eine Einschränkung für ein Einzelbild $G_1(D)$. Entscheidend ist, dass $D$ bei $\delta=0$ mit dem Kern jeder maximalrangigen Sternrichtung übereinstimmt. Dadurch lässt sich (SSk) dreimal auf dieselbe, basisunabhängige Rückkehrfamilie anwenden. Weder $t_x$ noch $M_x$ müssen für verschiedene Richtungen gleich sein.

## 4. Gleichmäßiger Ausschluss von δ = 1

### 4.1 Gemeinsame Bildgerade für beide möglichen N-Kerngrößen

**[übernommen (Quelle: Beweisfassung §4.1).]** Wähle $U=P\oplus N_U$, $Q=I\oplus Q'$ und identifiziere $I$ mittels $f_1|_P$ mit $P$. Die Büschelblöcke lauten

$$f_1=\begin{pmatrix}1_P&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A_i&B_i\\ C_i&Z_i\end{pmatrix}\quad(i=2,3).$$

Hier $\dim P=\rho$. Für jede Linearkombination $g$ der beiden anderen Sternabbildungen liefert die Rangschranke $\operatorname{rk}(f_1+\lambda g)\le\rho$ über $F(\lambda)$ durch das Schurkomplement

$$Z_g=0,\qquad C_gB_g=0,\qquad C_gA_gB_g=0.\tag{MP}$$

Insbesondere $Z_2=Z_3=0$, $C_2B_3+C_3B_2=0$ (MPmix). Setze

$$T=\operatorname{im}B_2+\operatorname{im}B_3,\qquad K_C=\ker C_2\cap\ker C_3.$$

Dann $\dim T=\delta$, $M=N_U\oplus K_C$, $t=\rho-\dim K_C$, $q=\dim(\operatorname{im}C_2+\operatorname{im}C_3)$. Der gemeinsame Kern der $f_i$ ist null, daher ist $(B_2,B_3):N_U\to T^2$ injektiv.

**[hergeleitet] Lemma 2 (allgemeine Bildgerade).** Für $\delta=1$ gilt unabhängig davon, ob $j=1$ oder $j=2$,

$$T\subseteq K_C,\qquad t\le\rho-1.\tag{Line}$$

**[hergeleitet] Beweis.** Mindestens eines der $B_i$ ist nichtnull. Falls beide nichtnull sind, haben beide wegen $\dim T=1$ genau Bild $T$. Dann folgt $C_2(T)=C_3(T)=0$ aus $C_iB_i=0$. Falls etwa $B_2\ne0$ und $B_3=0$, folgt $C_2(T)=0$ aus $C_2B_2=0$, und $C_3(T)=0$ aus $C_3B_2=-C_2B_3=0$. Der umgekehrte Fall ist symmetrisch. Somit (Line). $\square$

### 4.2 Die Kerndifferenz muss zwei sein, und das Büschel ist gesättigt

**[hergeleitet]** Da $\delta=1>0$, gilt $j\ge1$; aus (Z) folgt $j\le2$. Aus (SSj) und (Line) ergibt sich

$$\rho+1-j\le t\le\rho-1.$$

Für $j=1$ ist das unmöglich. Daher $j=2$ und

$$k=\rho+2,\qquad t=\rho-1,\qquad K_C=T.$$

Die letzte Gleichheit folgt aus $T\subseteq K_C$ und $\dim K_C=\rho-t=1$. Mit (Qlo) und (SSk) folgt

$$q\ge\rho+1+(\rho-1)-3=2\rho-3,$$
$$2q\le3(\rho-1)+(\rho+2)-5=4\rho-6.$$

Also sind die relevanten Budgets gesättigt:

$$\boxed{q=2\rho-3,\quad l=3\rho-3,\quad h=3\rho,\quad t=\rho-1.}\tag{Sat}$$

Für $h$ folgt die Gleichheit aus $(S_t)$ und $h\le l+3$.

### 4.3 Invarianz der Bildgeraden und Widerspruch

**[hergeleitet]** Jeder der beiden Blöcke $C_i$ hat Rang höchstens $\rho-1$ wegen (Line). Da $q=2\rho-3$, muss mindestens einer den Rang $\rho-1$ besitzen: Andernfalls wäre $q\le2(\rho-2)=2\rho-4$. Vertausche nötigenfalls die Richtungen 2 und 3, sodass $\operatorname{rk}C_2=\rho-1$. Wähle dann $\lambda\in F\setminus\{0\}$ mit $\operatorname{rk}(C_2+\lambda C_3)=\rho-1$ und ersetze $x_3$ durch $x_2+\lambda x_3$. Die Wahl ist möglich, weil ein bei null nichtverschwindender maximaler Minor ein nichtnull Polynom ist und $F$ unendlich ist. Der Rang kann nicht größer werden, da $T$ im Kern bleibt.

**[hergeleitet]** Dieser Basiswechsel erhält $x_0,x_1,D,N_U,U_*,T,K_C,M$; die gemeinsamen Bild- und Kernräume der beiden Blöcke sind unter invertibler Kombination invariant. Die Kopplung (C) und die Büschelidentitäten (MP) gelten auch in der neuen Basis. Wegen $j=2$ ist die injektive Abbildung $(B_2,B_3):N_U\to T^2$ ein Isomorphismus; dies bleibt nach der invertiblen Kombination erhalten. In der neuen Basis sind also beide $B_i$ surjektiv auf $T$ und beide $C_i$ haben Kern genau $T$. Schreibe wieder dieselben Buchstaben für die neuen Blöcke.

**[hergeleitet (Verwendung des Bildgeradenarguments aus Beweisfassung §4.3).]** Der Koeffizient $C_iA_iB_i=0$ erzwingt nun $A_i(T)\subseteq T$. Damit gilt

$$M=N_U\oplus T,\qquad f_i(M)\subseteq f_1(T)\quad(i=1,2,3),\qquad f_1^{-1}(f_1(T))=M.$$

Wegen (C) ist zunächst $G_1(D)\subseteq M$. Für $i=2,3$ folgt dann

$$f_1G_i(D)=f_iG_1(D)\subseteq f_1(T),\qquad G_i(D)\subseteq M.$$

Folglich $U_*\subseteq M$, aber $\dim M=j+\dim T=3$. Das widerspricht wiederum (P5):

$$\boxed{5\le\dim U_*\le3.}$$

Damit ist der gesamte Zweig $\delta=1$ ausgeschlossen. $\square$

## 5. Schluss und Vergleich mit der Ausgangslage

**[hergeleitet]** Bei einer Zerlegung der Länge $6m+1$ mit $m\ge10$ sind nach §1 nur $\delta=0,1$ möglich und es gilt $s\ge2$. §3 schließt den ersten, §4 den zweiten Zweig aus, jeweils mit demselben Widerspruch zur Mehrkernschranke. Yangs Satz 2 liefert die Untergrenze $6m+1$; deren Gleichheitsfall ist ausgeschlossen. Da der Rang ganzzahlig ist, folgt über jedem Körper

$$\boxed{R_K(\langle4,2,m\rangle)\ge6m+2\qquad(m\ge10).}$$

**[hergeleitet]** Zur Kontrolle der im Auftrag genannten kleinsten Zahlenfamilie: $(\rho,l,h,\delta,k)=(5,11,14,1,7)$ hat $q=6$. (SSk) verlangt $t\ge4$; $(S_t)$ verlangt daher $h\ge15$. Sie scheitert bereits vor der Bildgeradeninvarianz. Dieser Einzelcheck ist keine zusätzliche Falluntersuchung. Alle größeren Zahlenprofile, auch solche mit $k>7$, werden durch §§3–4 ausgeschlossen.

**[hergeleitet]** Der in Fastgleichheit §7 benutzte alternative Weg über (HK) und (Qshort) führt allgemein zu $d\ge s+h-3k$ und, falls dieser Ausdruck positiv ist, zu $h\le4k-9$. Diese Schranke ist für wachsende $k$ nicht offensichtlich ausschließend. Die vorliegende Herleitung umgeht genau diese Schwierigkeit durch (SSj) und die Richtungsvariation. Es werden weder $d>0$ noch eine Anwendung von (Qshort) vorausgesetzt.

## 6. Prüfstellen für die Gegenlesung

**[hergeleitet]** Die kritischen Schritte sind:

1. Die Abschätzung $\dim U_*\ge5$ kommt aus $(P_s)$; sie gilt im Quotienten ohne Zusatzbild von $D$. Der allgemeine Relationsraumbeweis liefert (SSk) mit $k-5$, auch wenn $U_*\ne U$.
2. Im Zweig $\delta=0$ bleibt $D$ bei der Variation von $x_1$ fest, weil $x_0$ fest bleibt. Die Gleichheit $D=\ker F_x$ gilt für jede maximalrangige Richtung; es wird nicht verlangt, dass $\delta$ für alle Richtungen eines allgemeinen Profils konstant ist. Die Ränge $l,h$ sind basisunabhängig; die Alternierung funktioniert auch in Charakteristik 2. Die drei maximalrangigen Richtungen werden über $F=K(z)$ gewählt, nicht über dem möglicherweise endlichen Grundkörper $K$.
3. Im Zweig $\delta=1$ wird (MPmix) nur benötigt, wenn einer der beiden $B_i$ null ist. Die gemeinsame Bildgerade ist damit auch für $j=1$ gesichert. Für $j=2$ wird die Isomorphie $N_U\to T^2$ erst nach der Dimensionsreduktion eingesetzt.
4. Nach (Sat) ist mindestens ein $C_i$ vom Rang $\rho-1$. Der Basiswechsel macht beide maximalrangig, ohne den gemeinsamen Kern oder die Kopplung zu ändern. Erst danach wird die Invarianz $A_i(T)\subseteq T$ aus dem zweiten nichttrivialen Büschelkoeffizienten geschlossen.
5. In beiden Zweigen ist der abschließende Widerspruch ausschließlich $\dim U_*\ge5$ gegen $\dim U_*\le3$. Kein nicht belegter Schluss aus der Existenz eines Zahlenprofils auf eine Zerlegung, kein Einsatz von (SI), kein Einsatz von (Qshort) ohne positive Kerndimension.

**[offen]** Eine Gegenlesung der neuen Argumentation, vor allem der Richtungsvariation in §3 und des gemischten Koeffizienten in §4.1, fehlt. Die übernommenen Grundlagen wurden nicht erneut vom ursprünglichen Tensor aus unabhängig bewiesen. Kein Anspruch auf einen bereits formalisierten oder registrierten Satz. Keine Rechnersuche, kein Lean, keine Arbeit an $m\le9$ oder $n\ne4$, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Teilfrage 2 entfällt, da die gleichmäßige Herleitung schließt.

## 7. Quellen

**[übernommen (Quelle: fixierter Repo-Commit).]** Beide Dateien am Commit `f1bb8151edb5ccd674f28af5d4727bdbc32d84b6`:

- [chatgpt-n4-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/f1bb8151edb5ccd674f28af5d4727bdbc32d84b6/erkundung/n2n/chatgpt-n4-beweisfassung.md), vollständig. §§1–2: Yang-Budget, Normalform, Sternabschätzung, Zählfakten. §§3.1–3.4: (R), (QS), (C), (Gdim), $(P_s)$. §3.5: (HK), (Qshort). §§4.1–4.4: (MP), (MPmix), (SS/SS6), (Tline), (Inv), (SI). §5.4: charakteristikfreier Ausschluss von $\delta=2$. §9: Herkunft und dokumentierte Gegenlesungen der Eingänge.
- [chatgpt-n4-fastgleichheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/f1bb8151edb5ccd674f28af5d4727bdbc32d84b6/erkundung/n2n/chatgpt-n4-fastgleichheit.md), insbesondere §7: Ausschluss mittels H-Kern und quadratischer Verkürzung bei $k=6$; §§2–3 zur Kopplung. Der dortige historische Lesestand wird nicht mit dem hier gelesenen Commit verwechselt.

**[übernommen (Quelle: Beweisfassung §§1–2 und §9).]** Jason Yang, arXiv:2609.14393v3, Satz 2 und Gleichung (1), über die Beweisfassung übernommen. Keine neue Literaturprüfung und kein Vorranganspruch.

**[hergeleitet]** Neu in diesem Bericht sind Lemma 1 bei beliebigem $k$, (SSj), der Ausschluss von $\delta=0$ durch Variation der maximalrangigen Richtung, Lemma 2 einschließlich $j=1$ und der gleichmäßige Sättigungsschluss (Sat) für $\delta=1$. Die abschließende Bildgeradeninvarianz ist die Anwendung des bereits dokumentierten Arguments, jetzt ohne Beschränkung auf eine bestimmte Kerngröße.
