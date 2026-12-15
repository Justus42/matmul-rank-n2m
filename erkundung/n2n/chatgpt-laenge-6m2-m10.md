Außerhalb der Stufen, ungeprüft, kein Status.

# Länge 62 für ⟨4,2,10⟩: Profilfilter und erzwungene Veronese-Struktur

## 0. Ergebnis zuerst

**hergeleitet.** Eine echte Zerlegung der Länge 62 muss, relativ zu den Beweiseingängen der n4-Beweisfassung und Astras Argument, den inneren Rückkehrkern

$$D_0=\{y\in D:E_y(X)\subseteq D\}$$

**gleich null** haben. Insbesondere gilt die verschärfte notwendige Profilbedingung

$$\boxed{h\le 4(10-s)-10=30-4s.}$$

Die neue Brücke ist: Ist $0\ne y\in D_0$, dann ist $b(Y)=b(y)\odot\mathcal A^2$, wobei die gewichtete Quadrikenauswertung ein Isomorphismus ist. Wegen $\dim Y=10$ erzwingt dies die generische Identität (V) mitsamt invertierbarem Rahmen, nicht bloß eine Ähnlichkeit zum Polynommodell. Auch die kubische Injektivität folgt aus den gemischten Brent-Gleichungen. Astras Ausschluss greift dann. Das konkrete Profil $(\rho,l,h,\delta,s)=(6,10,15,0,4)$ ist deshalb für **echte Zerlegungen** ausgeschlossen, nicht nur für freiwillig gewählte Modellansätze.

**hergeleitet.** Der in §2 exakt definierte ganzzahlige Filter liefert 261 Profile vor Anwendung des neuen Ausschlusses. Davon entfallen 23 mit $h=30-4s+1$; 238 bleiben nach diesen Filtern übrig. Die Zählung ist keine Klassifikation realisierbarer Sternbüschel. Sie enthält nur notwendige Dimensionsbedingungen und die ausdrücklich nachgewiesenen Ausschlüsse. Die vollständige reproduzierbare Liste steht in §5, mit den Ausschlüssen markiert.

**offen.** Ob eine Zerlegung der Länge 62 existiert, bleibt offen. Insbesondere wird **nicht** $R_K(\langle4,2,10\rangle)\ge63$ behauptet. Der Zweig $D_0=0$ ist durch Astra nicht abgedeckt. Die neue Herleitung einschließlich der hier nachvollzogenen Astra-Argumente ist noch nicht unabhängig gegengelesen. Die aus dem Moonshot übernommene Untergrenze 62 ist ebenfalls nur in dessen dokumentierter Reichweite zu verstehen. Keine Formalisierung, kein Statuswechsel.

## 1. Lesestand und Normalform

**übernommen (Quelle: GitHub, main).** Lesestand am 15.12.2026: [`62eda9204adfc7bfa7f67ccc1be4874b83d293ee`](https://github.com/Justus42/matmul-rank-n2m/commit/62eda9204adfc7bfa7f67ccc1be4874b83d293ee), Merge #1206. Alle nachfolgenden Repo-Verweise beziehen sich auf diesen fixierten Stand, nicht auf den jeweiligen historischen Lesestand der Vorberichte.

**übernommen (Quelle: Dateien am Lesestand).** Gelesen: [Astra, Grad zwei](https://github.com/Justus42/matmul-rank-n2m/blob/62eda9204adfc7bfa7f67ccc1be4874b83d293ee/erkundung/n2n/grad-zwei-astra/bericht.md), §§1–7; [Moonshot alle m](https://github.com/Justus42/matmul-rank-n2m/blob/62eda9204adfc7bfa7f67ccc1be4874b83d293ee/erkundung/n2n/chatgpt-moonshot-n4-alle-m.md), insbesondere §§1–4; [n4-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/62eda9204adfc7bfa7f67ccc1be4874b83d293ee/erkundung/n2n/chatgpt-n4-beweisfassung.md), insbesondere §§2–4; ergänzend [Grad zwei](https://github.com/Justus42/matmul-rank-n2m/blob/62eda9204adfc7bfa7f67ccc1be4874b83d293ee/erkundung/n2n/chatgpt-grad-zwei.md), §§1–3, und [Gegenlesung Gleichheitsfamilie](https://github.com/Justus42/matmul-rank-n2m/blob/62eda9204adfc7bfa7f67ccc1be4874b83d293ee/erkundung/n2n/antigravity-gegenlesung-gleichheitsfamilie.md), §1 (allgemeines Yang-Budget aus Brent). Keine erneute Prüfung von Yangs Originalarbeit; die Beweiseingänge werden aus den Repo-Dateien übernommen.

**übernommen (Quelle: Beweisfassung §§2–3, Moonshot §1).** Angenommen, eine Zerlegung mit 62 Produkten existiert. Nullterme können ausgeschlossen werden, relativ zum Moonshot für Länge 61 und Yangs Untergrenze. Über $F=K(z)$ setze $X=F^4,Y=F^{10}$, $a(x)_t=\alpha_t(x(1,z))$, $b(y)_t=\beta_t((-z,1)^Ty^T)$, $W(c)=\sum_t c_t O_t$. Die ursprünglichen Pencils sind linear in $z$ mit konstantem Ausgabekanal $W$. Es gelten (SN) und die gemischten Brent-Identitäten

$$W(ab)=0,\qquad W(\dot a b)=x\otimes y,\qquad W(a\dot b)=-x\otimes y,\qquad W(\dot a\dot b)=0.\tag{B4}$$

Produkte von Koordinatenvektoren sind stets komponentenweise, Produkte von Räumen ihre linearen Spanne. Punkte bezeichnen Ableitungen der Abbildungsmatrizen, nicht der übergebenen Argumente. Alle diese Identitäten gelten in jeder Charakteristik.

**hergeleitet.** Wähle $x_0$ konstant nach gegebenenfalls rein transzendenter Erweiterung des Konstantenkörpers, sodass $u=a(x_0)$ überall eine Einheit ist. Setze $q_x=a(x)/u$, $\mathcal A=q_X$, $\mathcal B=b(Y)$, $J_0=u\mathcal B$, $Q=\ker W/J_0$. Dann $1\in\mathcal A$, $\dim\ker W=22$, $\dim J_0=10$, $\dim Q=12$. Der Buchstabe $J_0$ bezeichnet hier den Sternnormierungsraum; der später verwendete Rahmen $J_z$ ist eine andere Abbildung. Setze $F_x(y)=[a(x)b(y)]\in Q$. Mit generisch maximalrangiger erster Ergänzungsrichtung $x_1$ und weiteren $x_2,x_3$ seien $F_i=F_{x_i}$, $\rho=\operatorname{rk} F_1$, $I=\operatorname{im} F_1$, $N=\ker F_1$, $D=\bigcap_i\ker F_i$, $s=\dim D$, $\delta=\dim(F_2(N)+F_3(N))$. Der Defekt $\delta$ wird in $Q$ gemessen, nicht modulo $I$.

**übernommen (Quelle: Beweisfassung §2.2).** Setze $U=Y/D$, $k=10-s$, $j=k-\rho$; die induzierten $f_i:U\to Q$ haben gemeinsamen Kern null. Es seien $l,h$ die Ränge von

$$L(v_1,v_2,v_3)=\sum_i f_i v_i,$$
$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

Schreibe $q=l-\rho$ (eine Zahl, nicht $q_x$), $M_* =\ker\bar f_2\cap\ker\bar f_3$, $t=k-\dim M_*$, wobei der Balken modulo $I$ bedeutet. $l,h$ sind unter Basiswechsel der Ergänzungsrichtungen invariant.

## 2. Ansatz 1: ganzzahlige Profilbilanz, Kopplung und Büschel

**hergeleitet.** Das allgemeine Budget $3m+h\le l+3\dim Q$ (Beweisfassung §2.2; Gegenlesung Gleichheitsfamilie §1, Beweis über $\Phi$) hängt nicht von der angenommenen Länge 61 ab. Bei Länge 62 folgt

$$\boxed{h\le l+6},\qquad 3\le\rho\le l\le12.$$

Der Sternprojektionsbeweis liefert unverändert $h\ge2\rho+\delta+t$, $q\le2t$ und damit $2h\ge3\rho+l+2\delta$. Folglich $3\rho+2\delta\le l+12\le24$, insbesondere $\rho\le8$. Den alten Ausschluss $\delta=2$ darf man gerade nicht übernehmen.

**hergeleitet.** In der Blockform aus Beweisfassung §4.1 gilt $f_1=\operatorname{diag}(1_P,0)$ mit $\dim P=\rho$, $f_i=\left(\begin{smallmatrix}A_i&B_i\\ C_i&0\end{smallmatrix}\right)$ für $i=2,3$, und $C_iB_i=0$, $C_2B_3+C_3B_2=0$, $C_iA_iB_i=0$. Setze $T_i=\operatorname{im}B_i$, $R_i=\operatorname{im}C_i$, $T=T_2+T_3$, $K_C=\ker C_2\cap\ker C_3$. Dann $\dim T=\delta$, $q=\dim(R_2+R_3)$, $t=\rho-\dim K_C$, $M_*=(N/D)\oplus K_C$. Die Defektbilanz lautet

$$2\rho-\delta-q=\sum_{i=2}^3(\rho-\dim T_i-\dim R_i)+\dim(T_2\cap T_3)+\dim(R_2\cap R_3)\ge0.$$

Mit dem Sternbudget ergibt sich $3\rho+2\delta-12\le l\le3\rho-\delta$, daher $\delta\le4$. Bei $\delta=4$ ist die Bilanz null: $\ker C_i=T_i$, $R_2\cap R_3=T_2\cap T_3=0$. Der gemischte Koeffizient impliziert dann $C_2B_3=C_3B_2=0$, also $T_3\subseteq T_2$ und $T_2\subseteq T_3$, beide null. Widerspruch. Somit $0\le\delta\le3$. Dies ist das echte Analogon des alten Ausschlusses von $\delta=2$.

**hergeleitet.** Die Injektion $(B_2,B_3):N/D\to T^2$ liefert $j\le2\delta$, die Bilddimension $\delta\le2j$ und $\dim T_2+\dim T_3\ge j$. Daraus folgen die etwas stärkeren numerischen Büschelfilter

$$q\le2\rho-\max(\delta,j),\qquad t\le\rho-\max(0,j-\delta).\tag{B+}$$

Für die zweite Ungleichung benutze $T_2\cap T_3\subseteq K_C$ und $\dim(T_2\cap T_3)\ge j-\delta$. Bei $\delta=1$ folgt zusätzlich $T\subseteq K_C$ (auch wenn nur ein $B_i$ nichtnull ist: dann benutze den gemischten Koeffizienten), also $t\le\rho-1$ (Moonshot §4.1).

**übernommen (Quelle: Beweisfassung §§3.1–3.5; Moonshot §2).** Die Rückkehr $E_y$ für $y\in D$ erfüllt $b(E_y x)=q_x b(y)$. Setze $G_i(y)=E_y x_i\bmod D$, $U_*=\sum_iG_i(D)$, $p_*=\dim U_*$. Die Kopplung ist $f_iG_j=f_jG_i$. Die Mehrkernschranke ergibt bei $s\ge2$ $p_*\ge5$ und $s\le5$. Bei $s=1$ ist $p_*=3$ (Injektivität von $E_y$); bei $s=0$ ist $p_*=0$. Somit stets $5\le k\le10$.

**hergeleitet.** Mit $p=5$ für $s\ge2$, $p=3$ für $s=1$, $p=0$ für $s=0$, liefert Moonshot-Lemma 1 unverändert

$$2q\le3t+k-p,\qquad p\le3(k-t).\tag{C+}$$

Die erste Ungleichung ist der Relationsraumbeweis: In $U/M_*$ (Dimension $t$) hat $c_3g_2=c_2g_3$ einen Lösungsraum der Dimension $2t-q$, und dessen beide Projektionen spannen mindestens $p-(k-t)$ Dimensionen. Die zweite Ungleichung benutzt die Richtungsvariation: Auf einem nichtleeren offenen Teil der maximalrangigen Richtungen sind sowohl $\delta$ als auch $t$ konstant (Ränge auf Kern- und Quotientenbündeln); wähle $x_1$ dort. Für jede solche Richtung $x$ liegt $G_x(D)$ im zugehörigen $M_x$ von Dimension $k-t$, wegen $f_wG_x=f_xG_w$. Drei generische Richtungen ergänzen $x_0$ zur Basis, also $p_*=\dim U_*\le3(k-t)$. Es wird keine Konstanz von $M_x$ vorausgesetzt. Anders als bei Länge 61 folgt nur $t\ge2\rho+2\delta-k+p-12$, nicht $t\ge2\rho+2\delta-k+p-6$. Das gleichmäßige Argument des Moonshots ist daher nicht einfach wiederverwendbar.

**hergeleitet.** Ein weiterer Ausschluss aus der Bildgeradeninvarianz: Bei $s\ge2,\delta=1,q\ge2\rho-3$ muss mindestens ein $C_i$ Rang $\rho-1$ haben, weil sonst $q\le2\rho-4$. In der zweidimensionalen Richtungsfamilie kann man zwei unabhängige generische Kombinationen wählen, bei denen jeweils $C_i$ Rang $\rho-1$ und $B_i$ Bild $T$ hat (beides nichtleere offene Bedingungen; für $B_i$ ist mindestens eine ursprüngliche Abbildung nichtnull). Dann $\ker C_i=T$, und $C_iA_iB_i=0$ ergibt $A_i(T)\subseteq T$. Somit $M_*=(N/D)\oplus T$, $f_i(M_*)\subseteq f_1(T)$ und $f_1^{-1}(f_1(T))=M_*$. Die Kopplung gibt erst $G_1(D)\subseteq M_*$ und dann $G_i(D)\subseteq M_*$ für alle $i$. Folglich $5\le p_*\le j+1\le3$, Widerspruch. Also ist bei $s\ge2,\delta=1$ notwendig $q\le2\rho-4$. Diese Fassung benötigt nicht $j=2$.

**hergeleitet.** Für den inneren Kern $D_0=\bigcap_i\ker G_i$, $d=\dim D_0$, gelten (HK) und (Qshort) unabhängig vom Längenbudget: $s-d\le3k-h$ und, falls $d>0$, $d+9\le10$. Also immer $d\le1$ und

$$h\le3k-s+1=4k-9.\tag{HK1}$$

Dazu $h\le3k$ aus der Faktorisierung von $H$ durch $U^3$. Insbesondere erzwingt jedes Profil mit $h=4k-9$ den Fall $d=1$.

**hergeleitet.** Die folgende exakte Spezifikation des Zahlenfilters (vor Ansatz 2) vermeidet eine unübersichtliche Liste einzelner Fünftupel: $3\le\rho\le8$, $0\le\delta\le3$, $5\le k\le10$, $s=10-k$, $j=k-\rho$, $\lceil\delta/2\rceil\le j\le2\delta$; $\rho\le l\le\min(12,3\rho-\max(\delta,j))$; $2\rho+\delta\le h\le\min(l+6,3k,4k-9)$. Es muss eine ganze Zahl $t$ geben mit

$$0\le t\le\rho-\max(0,j-\delta),\quad q\le2t,\quad h\ge2\rho+\delta+t,\quad 2q\le3t+k-p,\quad p\le3(k-t).$$

Für $\delta=1$ fordere zusätzlich $t\le\rho-1$ und, falls $s\ge2$, $q\le2\rho-4$. Dies sind exakt die im Tabellenanhang eingesetzten Filter. Bei $s=0,1$ werden keine Mehrkernannahmen benutzt. Das ganzzahlige Auszählen ist keine Verfahrenssuche.

**offen.** Ansatz 1 schließt nicht alle Profile: beispielsweise überlebt $(\rho,l,h,\delta,s)=(6,9,14,0,4)$ mit $k=6,j=0,t=2,p=5$. Es erfüllt sogar die nach Ansatz 2 verbleibende HK-Schranke. Der Punkt des Scheiterns des gleichmäßigen 61er-Beweises ist der um drei Dimensionen größere Spielraum im Yang-Budget; weder die alte $\delta$-Beschränkung noch die alte Kopplungssättigung gilt. Keine Behauptung, dass das Beispiel durch ein reales Büschel oder eine Zerlegung realisiert wird.

## 3. Ansatz 2: Veronese aus dem inneren Kern und Ausschluss durch Astra

### 3.1 Die generische Identität (V) ist im Zweig d > 0 erzwungen

**hergeleitet. Satz (Brücke).** Jede hypothetische echte Zerlegung der Länge 62 mit $d>0$ erfüllt Astras generische Modellvoraussetzungen für $n=4,m=10$. Insbesondere muss ihre Profilstruktur die des quadratischen Auswertungsmodells sein.

**hergeleitet. Beweis.** Wähle $0\ne y\in D_0$ über $F$. Aus der Definition gilt $\mathcal A b(y)\subseteq b(D)$, also $\mathcal A^2 b(y)\subseteq\mathcal B$. Nach (QS) aus Beweisfassung §3.2 ist die Abbildung $xx'\mapsto b(y)q_xq_{x'}$ auf $S_2=\operatorname{Sym}^2 X$ injektiv (sie unterscheidet sich von (QS) nur um den Einheitsfaktor $u$). Da $\dim S_2=\dim\mathcal B=10$, ist sie surjektiv auf $\mathcal B$. Jede Zeile $b_t$ ist als Funktional nichtnull. Daher ist jeder Eintrag $v_t=b_t(y)$ nichtnull; andernfalls wäre die ganze $t$-te Zeile von $\mathcal B$ null. Mit dem Isomorphismus $J_z=b^{-1}\circ(xx'\mapsto vq_xq_{x'})$ gilt

$$b_t(J_z(xx'))=v_t q_x(t)q_{x'}(t)=\frac{v_t}{u_t^2}a_t(x)a_t(x').\tag{V}$$

Das ist die reparierte (V) mit sämtlichen Gewichten nichtnull. Alle Größen sind rational in $z$ über dem (gegebenenfalls erweiterten) Konstantenkörper; insbesondere gilt dieselbe Identität bei einem unabhängigen Transzendenten $w$. Der Rahmen ist nicht als konstant angenommen. Außerdem $J_z(x_0^2)=y$ und $v=b(J_z(x_0^2))$.

**hergeleitet.** Noch zu zeigen: Die kubische Auswertung $\operatorname{ev}_3:S_3\to F^{62}$, $x x' x''\mapsto q_xq_{x'}q_{x''}$ ist injektiv. Schreibe $b_f=b(J_zf)/v=\operatorname{ev}_2(f)$, $c_x=\dot a(x)/u$, $d_f=\dot b(J_zf)/v$, $D_z=\operatorname{diag}(uv)$ und $\mathcal W=(1\otimes J_z^{-1})WD_z$. Dann folgen aus (B4)

$$\mathcal W(q_xb_f)=0,\quad \mathcal W(c_xb_f)=x\otimes f,\quad \mathcal W(q_xd_f)=-x\otimes f.\tag{N}$$

Sei $C\in S_3$ mit $\operatorname{ev}_3(C)=0$. Differenziere die Nullrelation in einer konstanten Basis $e_i$ des ursprünglichen $X$, einschließlich der rationalen Koeffizienten von $C$. Für konstante $e_i$ gilt $q'_{e_i}=c_{e_i}-c_{x_0}q_{e_i}$. Der Koeffizientenableitungsterm liegt im kubischen Auswertungsraum, den $\mathcal W$ annulliert; der Term mit $c_{x_0}$ ist $-3c_{x_0}\operatorname{ev}_3(C)=0$. Anwendung von $\mathcal W$ auf die übrigen Terme ergibt

$$\sum_i e_i\otimes \partial_{e_i}C=0,$$

wobei $\partial_{e_i}$ formale Polynombasisableitung meint. In Charakteristik ungleich 3 kann kein kubisches Monom mit sämtlichen Exponenten durch die Charakteristik teilbar auftreten (auch nicht in Charakteristik 2), daher $C=0$. In Charakteristik 3 bleibt $C=\sum_i c_i e_i^3$. Die Auswertung dieses Polynoms auf $X^*$ ist additiv und erfüllt $C(\lambda p)=\lambda^3 C(p)$. Die Zeilen $q(t)$ spannen $X^*$ (Injektivität von $a$), und auf allen verschwindet $C$; also verschwindet $C$ auf ganz $X^*$, insbesondere auf der dualen Basis. Alle $c_i=0$. Das Argument verlangt keine Perfektheit. Somit ist $P_3=\operatorname{ev}_3(S_3)$ 20-dimensional und liegt in $\mathcal K=\ker\mathcal W$ der Dimension 22.

**hergeleitet.** Die Profilstruktur folgt jetzt sogar ohne Astra: Im Rahmen $J_z$ ist $D$ genau $x_0X\subset S_2$, denn $q_x\operatorname{ev}_2(f)\in\operatorname{ev}_2(S_2)$ für alle $x$ bedeutet nach kubischer Injektivität $xf\in x_0S_2$ für alle $x$, also $x_0\mid f$. Daher $s=4$, $k=6$. Modulo $x_0$ sind die Sternabbildungen Multiplikationen mit drei unabhängigen Variablen von den homogenen Quadriken in drei Variablen (Dimension 6) in deren Kubiken (Dimension 10). Jede nichtnull Richtung ist injektiv, also $\rho=6,\delta=0$, und $l=10$. Für $H$ ist der Kern auf $U^3$ genau $(x_3g,-x_2g,x_1g)$ mit linearer Form $g$ in den drei Variablen: Aus $x_2v_1=-x_3v_2$ folgt durch Teilerfremdheit $v_1=x_3g,v_2=-x_2g$, dann aus der zweiten Gleichung $v_3=x_1g$; die dritte ist automatisch erfüllt. Somit $h=18-3=15$. Also ist $d>0$ nur im einen Profil $(6,10,15,0,4)$ möglich. Alle anderen Grenzprofile aus (HK1) sind schon durch diese Brücke widerlegt. □

### 3.2 Astras Dualisierung und der Rang-eins-Rahmenwechsel: vollständiger Schluss im erzwungenen Modell

**übernommen (Quelle: Astra §§1–2).** Schreibe jetzt $A=\mathcal A$, $P_3=A^3$, $M:S_1\otimes S_2\to S_3$ für Polynommultiplikation, $L_3=\ker M$ mit Dimension 20. Nicht mit dem Sternoperator $L$ verwechseln. Setze $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M\mathcal W)$. Da $\mathcal K/P_3$ zwei Dimensionen hat und $A P_3=A^4$ höchstens Dimension 35, gilt $\dim A\mathcal K\le43$. Daher $\dim D^\vee\ge19$, $\dim H^\vee=20$.

**hergeleitet (Nachvollzug Astra §2).** Für jede Richtung $x$ mit $q_x$ koordinatenweise invertierbar und $\zeta=\sum_i x_i\otimes f_i\in L_3$ gilt

$$\sum_i(q_{x_i}/q_x)(c_xb_{f_i}+q_xd_{f_i})=\sum_i q_{x_i}d_{f_i}.$$

Die Klammern liegen nach (N) in $\mathcal K$; der rechte Vektor hat Ausgabe $-\zeta$ nach (N). Somit enthält $(A\mathcal K)/q_x$ sowohl $\mathcal K$ als auch Urbilder aller $L_3$-Vektoren und folglich $\ker(M\mathcal W)$. Dualisieren ergibt $q_x D^\vee\subseteq H^\vee$, und solche Richtungen spannen $X$. Also

$$D^\vee\subseteq AD^\vee\subseteq H^\vee,\qquad \dim H^\vee-\dim D^\vee\le1.\tag{A1}$$

**hergeleitet (Nachvollzug Astra §§2–3).** Identifiziere $h\in H^\vee$ mit $\phi\in S_3^*$ durch $h=\phi M\mathcal W$. Dann $h\perp\mathcal K$ und $\phi(xf)=\langle h,c_xb_f\rangle$. Gruppiere Koordinaten nach gleichen normierten Punkten $p_t=q(t)\in X^*$. Ein nichtnull $h$ auf genau einer Punktklasse liefert ein nichtnull Vielfaches der kubischen Auswertung an deren Punkt. Denn $\sum h_t=0$, $c_x=q'_x+c_{x_0}q_x$ für konstantes $x$, und $q'_x$ ist auf einer Klasse konstant. Damit bleibt nur der Faktor $\sum_t h_t c_{x_0}(t)$. Bei einer projektiv bewegten linearen Zeile sind ihre konstanten Koeffizienten unabhängig, und jede proportionale lineare Zeile ist ein *konstantes* Vielfaches davon: In zwei passenden Koordinaten stehen $1,z$, und eine rationale Skalierung, die beide linear lässt, muss konstant sein. Dann wäre $c_{x_0}$ auf der Klasse konstant und der Faktor null. Also sind solche nichtnull Einzelklassen statisch, d.h. ihre normierten Punkte über dem Konstantenkörper definiert.

**hergeleitet (Nachvollzug Astra §3).** Ist $D^\vee$ oder $H^\vee$ unter $A$ stabil, zerfällt der stabile Raum nach Punktklassen (Interpolation in einem generischen Diagonaloperator, der die verschiedenen Punktwerte trennt). Dadurch erhält man statische kubische Auswertungen mit Spannrang mindestens 19. Deren quadratische Auswertungen spannen $S_2^*$: Würde eine Nichtnullquadrik $f$ auf ihnen verschwinden, dann verschwänden dort die vier unabhängigen Kubiken $xf$ für eine Basis von $X$, Widerspruch zum kubischen Auswertungsrang mindestens 19.

**hergeleitet.** Sonst gilt $H^\vee=AD^\vee=D^\vee\oplus Fe$ wegen (A1). Schreibe $ad\bmod D^\vee=\ell_a(d)e\bmod D^\vee$. Kommutativität gibt $\ell_b(d)[ae]=\ell_a(d)[be]$ modulo $H^\vee$. Da $H^\vee$ nicht stabil ist, existiert $a$ mit $[ae]\ne0$; also sind alle $\ell_b$ proportional. Der Kern $B=\{b\in A:\ell_b=0\}$ ist eine Hyperebene mit $1\in B$. $D^\vee$ zerfällt durch Interpolation nach den Fasern gleicher $B$-Werte; ebenso $AD^\vee$, denn Multiplikation mit $A$ erhält Koordinatenträger. Nur eine Faser $I_*$ kann wachsen, da die Gesamtdifferenz eins ist. Alle anderen Summanden sind $A$-stabil und zerfallen nach Punktklassen. Die Ausnahmefaser liegt in einer projektiven Geraden $\mathbb P(V_*)$, $\dim V_*=2$ in $X^*$: $B$ liefert nach Abzug der festen Werte mal $x_0$ genau zwei unabhängige lineare Nullbedingungen.

**hergeleitet.** Die statischen Einzelklassen außerhalb $I_*$ liefern wieder quadratische Auswertungen, die $S_2^*$ spannen. Wähle eine Nichtnullform $l_0\in V_*^\perp\subset X$ über $F$. Auf $I_*$ folgt aus $a_t(l_0)=0$ durch Ableiten $c_{l_0}=-q_{l_0'}$. Für auf $I_*$ getragenes $h$ verschwindet $\phi(l_0 f)=\langle h,c_{l_0}b_f\rangle$, weil $h\perp P_3$. Wenn $f$ an allen statischen Einzelklassen verschwände, würden auch alle übrigen Summanden $\phi(l_0f)$ annullieren. Da diese zusammen mit den Ausnahmesummanden ganz $S_3^*$ repräsentieren, müsste $l_0 f=0$, also $f=0$ sein.

**hergeleitet (Nachvollzug Astra §4).** Adjungiere ein unabhängiges $w$ über dem Konstantenkörper. Setze $T=J_w^{-1}J_z$ auf $S_2$. Für einen statischen Punkt mit nichtnull Einzelklassenfunktional gilt nach (N) auch $\langle h,q_xd_f\rangle=-\phi(xf)$. Wären die projektiv gleichen ursprünglichen rechten Zeilen dieser Klasse projektiv bewegt, wären sie konstante Vielfache voneinander (wie links), und $d_f$ wäre klassenkonstant; dann wäre der Ausdruck null, weil $q_x$ klassenkonstant und $\sum h_t=0$ ist. Die rechte projektive Richtung ist folglich ebenfalls statisch. Wegen (V) folgt $b_t(z)J_z\sim\epsilon_{p_t}\sim b_t(w)J_w$, mit quadratischer Auswertung $\epsilon_{p_t}$. Da $b_t(z)$ und $b_t(w)$ proportional sind, ist $\epsilon_{p_t}$ linker Eigenvektor von $T$.

**hergeleitet.** Sei $R_T=M(1\otimes T)|_{L_3}$. Im stabilen Fall verschwindet sein Bild an den mindestens 19 unabhängigen statischen kubischen Auswertungen (quadratische Auswertungen sind Eigenvektoren und $M|_{L_3}=0$), also $\operatorname{rk}R_T\le1$. Im Ausnahmefall gilt $\operatorname{rk}R_T\le2$, wie folgt. Setze $Z=M(1\otimes T)\mathcal W=M(1\otimes J_w^{-1})WD_z$. Die Zeilen von $Z$ sind Zeilen von $H^\vee(w)$ multipliziert mit $D_w^{-1}D_z$. Außerhalb $I_*$ liegt jede Restriktion einer Zeile von $H^\vee(w)$ auf eine Punktklasse wieder in $H^\vee(w)$: Die Körperumbenennung $z\mapsto w$ erhält die Indexmengen der Punktklassen und Fasern. Eine solche Restriktion annulliert $D_w^{-1}\ker W$, somit annulliert die entsprechende Restriktion von $Z$ den Raum $P_3(z)$, denn $D_z P_3(z)\subseteq\ker W$. Auch die Restriktion auf $I_*$ annulliert $P_3(z)$, weil $ZP_3(z)=0$ und sämtliche anderen Klassenrestriktionen dies tun. Hier wird die Konstanz von $W$ benötigt.

**hergeleitet.** Für $\zeta=\sum_i x_i\otimes f_i\in L_3$ gilt $R_T\zeta=Z\sum_i c_{x_i}b_{f_i}$. Auf jeder Klasse außerhalb $I_*$ fällt der Anteil $c_{x_0}\sum_i q_{x_i}b_{f_i}$ weg. Der verbleibende Anteil ist klassenkonstant (schreibe $\zeta$ in konstanter Basis des ersten Faktors); $Z$ annulliert ihn, da $1\in P_3$ und die entsprechende Klassenrestriktion $P_3$ annulliert. Auf $I_*$ kann man von $x\mapsto c_x|_{I_*}$ eine linear von $x$ abhängige Punktauswertung abziehen, die auf $V_*^\perp$ gleich $c_x|_{I_*}$ ist: wähle auf einer Basis von $V_*^\perp$ die linearen Formen $-x'$ aus dem vorherigen Ableitungsargument und erweitere die Zuordnung linear auf $X$. Die abgezogenen Produkte sind eingeschränkte Kubiken und verschwinden unter $Z$. Der Rest hängt nur von der Einschränkung von $\zeta$ auf $V_*$ ab, also von einem Element des Kerns der Multiplikation $V_*^*\otimes\operatorname{Sym}^2V_*^*\to\operatorname{Sym}^3V_*^*$ (Dimension $2\cdot3-4=2$). Dies zeigt die Rangschranke. Keine Annahme eines festen rechten Rahmens.

### 3.3 Das Lemma aus Astra §5 und der Widerspruch

**hergeleitet (Nachvollzug Astra §5).** Für $T\in\operatorname{End}(S_2)$ mit $\operatorname{rk}R_T\le2$ gilt $T=s_0\operatorname{id}+Q_2\otimes\lambda$; bei Rang höchstens eins ist $T$ skalar. Zur Kontrolle in beliebiger Charakteristik: Die Kubiken $D_{ij}(y)=x_iT(x_jy)-x_jT(x_i y)$ spannen das Bild von $R_T$, da die Differenzen der Monomfaktorisierungen den Multiplikationskern erzeugen. Sie erfüllen $x_iD_{jk}-x_jD_{ik}+x_kD_{ij}=0$. Bei einem Nichtnullwert und einem dritten unabhängigen Index ist dies eine nichttriviale lineare Syzygie zwischen höchstens zwei unabhängigen Kubiken. Rang eins wäre unmöglich, weil die drei Variablen unabhängig sind. Bei Rang zwei haben die beiden unabhängigen Kubiken einen gemeinsamen quadratischen Faktor $Q_2$ (die zwei nichtnull linearen Syzygienkoeffizienten sind teilerfremd, sonst wären die Kubiken proportional). Daher $x_iT(x_jy)=x_jT(x_i y)\bmod Q_2$ in jeder Basis. Wähle eine lineare Form $x_0'$ teilerfremd zu $Q_2$ und $x_1'$ mit Restklasse teilerfremd zu $Q_2\bmod x_0'$. Möglich über dem unendlichen Körper: Es gibt nur endlich viele lineare Faktoren zu vermeiden, und der Rest von $Q_2$ ist nicht null. Reduktion der Gleichung für dieses Paar modulo $x_0'$ zeigt $T(x_0'y)=x_0'L_y\bmod Q_2$ mit eindeutiger Linearform $L_y$. Kürzen von $x_0'$ modulo $Q_2$ ist auch bei reduzibler oder nicht quadratfreier Quadrik zulässig, weil $\gcd(x_0',Q_2)=1$. Somit $T(x_i y)=x_i L_y\bmod Q_2$. Symmetrie ergibt $x_iL_{x_j}-x_jL_{x_i}\in FQ_2$. Die Dreierrelation impliziert, dass alle diese skalaren Koeffizienten null sind (Integritätsring, unabhängige Variablen). Daher $L_{x_i}=s_0x_i$ für alle $i$. Also $T-s_0\operatorname{id}$ hat Bild in $FQ_2$. Im Nullrangfall gilt dieselbe Rechnung ohne Modulus, durch gewöhnliche Teilbarkeit. Das Lemma benötigt keine Division durch 2.

**hergeleitet (Nachvollzug Astra §6).** Die statischen quadratischen Auswertungen enthalten eine Basis von $S_2^*$ über dem Konstantenkörper. In dieser Basis ist $T^*$ diagonal und weicht an höchstens einem Eintrag vom Skalar $s_0$ ab; $s_0\ne0$ wegen der Invertierbarkeit. Sei $\epsilon_b$ der entsprechende konstante Basisvektor (bei skalarem $T$ irgendeiner). Projektion $\pi$ modulo $F\epsilon_b$ ergibt für jede Zeile

$$\pi(b_t(z)J_z)=s_0\pi(b_t(z)J_w).$$

Nach (V) ist links bis auf einen nichtnull rationalen Faktor die projizierte quadratische Auswertung der linken Zeile. Rechts steht bis auf $s_0$ eine in $z$ lineare Zeile über dem Körper der Konstanten mit $w$. Falls sich eine linke Zeile projektiv auf einer Geraden bewegt, die $b$ nicht enthält, bleiben ihre drei quadratischen Koeffizienten nach Projektion unabhängig: in einer konstanten Basis mit den zwei unabhängigen Zeilenkoeffizienten und $b$ stehen die drei Koordinaten $1,z,z^2$, und nur die zum Punkt $b$ gehörige reine Quadratkoordinate wird wegprojiziert. Auch eine gemeinsame rationale Skalierung kann drei unabhängige Funktionen nicht in einen zweidimensionalen Raum bringen. Also geht jede bewegte Gerade durch $b$.

**hergeleitet.** Folglich gilt in jeder Koordinate $c_x(t)=\alpha_t q_x(t)+\beta_t b(x)$, weil die ursprüngliche Ableitungszeile im Spann der Zeile und des festen Punkts $b$ liegt (bei statischer Zeile genügt $\beta_t=0$). Hier ist $b(x)$ die Auswertung des Punkts $b\in X^*$, nicht die ursprüngliche rechte Faktorabbildung. Für $\zeta=\sum_i x_i\otimes f_i\in L_3$ folgt

$$\zeta=\mathcal W\left(\sum_i c_{x_i}b_{f_i}\right)=\mathcal W\left(\beta\,b_{\sum_i b(x_i)f_i}\right).$$

Denn $\sum_i q_{x_i}b_{f_i}=0$ für eine Polynommultiplikationssyzygie. Die Identität auf dem 20-dimensionalen Raum $L_3$ faktorisiert also über den 10-dimensionalen Raum $S_2$. Widerspruch. Damit ist der Zweig $d>0$ für echte Zerlegungen ausgeschlossen. □

**hergeleitet.** Konsequenz aus (HK): $d=0$ erzwingt $h\le3k-s=4k-10$. Insbesondere ist das Modellprofil $(6,10,15,0,4)$ ausgeschlossen, da $15>14$. Mit der Brücke §3.1 wird der Ausschluss nicht nur auf Modellkandidaten beschränkt. Es ist nicht erforderlich, dass alle Zerlegungen Veronese-Struktur haben, sondern nur, dass die zu eliminierenden Grenzprofile sie erzwingen.

## 4. Wo (V) benötigt wird und welche Abschwächung tatsächlich trägt

**hergeleitet.** Die reine Dualisierung lässt sich ohne (V) übernehmen. Normiere lediglich links durch $u$ und setze $\widehat W=W\operatorname{diag}(u)$, $K'=\ker\widehat W$, $P'=A\mathcal B$, $M':X\otimes Y\to P'$ durch $x\otimes y\mapsto q_x b(y)$. Dann $\dim P'=10+l$, weil $uP'=J_0+\sum_i a(x_i)\mathcal B$. Ersetze in §3.2 die Polynommultiplikation durch $M'$, $b_f$ durch $b(y)$, $d_f$ durch $\dot b(y)$ und verwende die drei gemischten Gleichungen für $\widehat W$. Der Nennerbeweis liefert exakt

$$A(AK')^\perp\subseteq\operatorname{row}(M'\widehat W),\qquad \dim AK'\ge52-l.$$

Die zweite Aussage folgt aus $\dim(AK')^\perp\le\dim P'=10+l$ bei $r=62$. Dies ist eine gültige Abschwächung für jede echte Zerlegung, nicht nur für das Modell.

**hergeleitet.** Die kritische fehlende Obergrenze ist nun $\dim AK'\le53-l$, die benötigt würde, damit die beiden Dualräume höchstens eine Dimension auseinanderliegen. Im Veronese-Zweig kommt sie exakt aus dem quartischen Budget $35+2\cdot4=43$ bei $l=10$. Im allgemeinen Fall gilt nur die elementare Obergrenze $\dim AK'\le\dim(A^2\mathcal B)+4(12-l)$ (und natürlich $\le62$); die vorliegenden Profilfilter kontrollieren $A^2\mathcal B$ nicht ausreichend. Der Schluss auf eine einzige Ausnahmegerade ist deshalb nicht allgemein verfügbar. Selbst bei hypothetisch kleinem Dualspalt müsste man die weiteren Schritte gesondert absichern.

**hergeleitet.** Genaue Abhängigkeiten von (V) in Astras Bericht:

- §1: $\mathcal B/v=A^2$ in einem gemeinsamen Rahmen, $P=A^3$ und $AP=A^4$; kubische Injektivität und Quartikbudget ergeben den kleinen Dualspalt. Die bloßen Sternränge oder Gleichheit $\dim P'=20$ identifizieren die Räume nicht als Polynomräume.
- §2: Der Nennerbeweis selbst ist modellfrei (voriger Absatz); die Identifikation des Dualraums mit kubischen Auswertungen und der Klassenfunktionale benutzt dagegen die gemeinsamen Auswertungen $b_f$.
- §§3–4: Die Ausnahmefaser-Argumentation benutzt zuerst den kleinen Dualspalt, dann die Auswertungsform $b_f$ und die generische Ableitung der Nullbedingungen. Der Eigenvektorschluss für $T=J_w^{-1}J_z$ benötigt (V) bei beiden unabhängigen Variablen und die gleiche Punktklasseneinteilung. Die Klassenrestriktion beim Wechsel von $D_z$ zu $D_w$ benötigt darüber hinaus die Konstanz von $W$. Ein isolierter Schnitt reicht nicht.
- §5: Das Lemma für $R_T$ ist reine Polynomalgebra; es benötigt (V) nicht als Axiom, ist aber nur anwendbar, nachdem der rechte Raum als $S_2$ identifiziert und $\operatorname{rk}R_T\le2$ bewiesen wurde. Ein allgemeiner Produktsyzygienraum $\ker M'$ hat nicht die in §5 benutzten Monomsyzygien.
- §6: Die Projektion der quadratischen Auswertungen bewegter linearer Zeilen ist erneut eine direkte Anwendung von (V). Ohne (V) folgt aus einem kleinen Rahmenwechsel nicht der gemeinsame Punkt aller Bewegungsgeraden.

**offen.** Im Zweig $d=0$ ist keine generische quadratische Auswertungsidentität aus den Profilbedingungen erzwungen. Die modellfreie Dualisierung trägt, die kleine Dualspaltbedingung und der Rahmenwechselanschluss sind dort nicht bewiesen. Dies ist der konkrete Abbruchpunkt von Ansatz 2. Die Prüfung von Astra §§4–5 im erzwungenen Zweig ist oben ausgeschrieben; sie ersetzt keine unabhängige Gegenlesung der neuen Gesamtkette. Kein dritter Ansatz und keine Suche nach Zerlegungen.

## 5. Vollständiger Zahlenfilter (reproduzierbare Aufzählung)

**hergeleitet.** Die folgende Tabelle kodiert die Fünftupel in der Reihenfolge $(\rho,l,h,\delta,s)$ durch feste Spalten $(\rho,\delta,s)$ und Einträge `l:h_min–h_max` (alle ganzen Zahlen im Intervall). Die erste Spalte der Einträge enthält sämtliche nach §2 verbleibenden Profile, die letzte die nach §3 zusätzlich ausgeschlossenen Paare $(l,h)$. Die endgültige notwendige Restliste besteht aus den Intervallen abzüglich der expliziten Ausschlüsse. Auch strukturelle Ausschlüsse, die weitere Hypothesen über einzelne Büschel voraussetzen, sind nicht automatisch in dieser Tabelle enthalten. Die Auszählung prüft keine Zerlegung, keinen Punktkandidaten und keine Tensoridentität numerisch.

| ρ | δ | s | l:h (vor Astra) | zusätzlich ausgeschlossen (l,h) |
|---:|---:|---:|---|---|
| 3 | 1 | 5 | 3:7–9; 4:8–10; 5:9–11 | (5,11) |
| 3 | 2 | 5 | 3:8–9; 4:9–10; 5:10–11; 6:10–11; 7:11 | (5,11), (6,11), (7,11) |
| 3 | 2 | 4 | 3:8–9; 4:9–10; 5:9–11; 6:10–12 | — |
| 3 | 2 | 3 | 3:8–9; 4:9–10; 5:9–11 | — |
| 3 | 3 | 5 | 3:9; 4:10; 5:11; 6:11 | (5,11), (6,11) |
| 3 | 3 | 4 | 3:9; 4:10; 5:10–11; 6:11–12 | — |
| 3 | 3 | 3 | 3:9; 4:10; 5:10–11 | — |
| 3 | 3 | 2 | 3:9; 4:10 | — |
| 3 | 3 | 1 | 3:9 | — |
| 4 | 1 | 5 | 4:9–10; 5:10–11; 6:11; 7:11 | (5,11), (6,11), (7,11) |
| 4 | 1 | 4 | 4:9–10; 5:10–11; 6:10–12; 7:11–13; 8:12–14 | — |
| 4 | 2 | 5 | 4:10; 5:11 | (5,11) |
| 4 | 2 | 4 | 4:10; 5:11; 6:11–12; 7:12–13; 8:13–14; 9:13–15; 10:14–15 | (9,15), (10,15) |
| 4 | 2 | 3 | 4:10; 5:11; 6:11–12; 7:12–13; 8:12–14; 9:13–15 | — |
| 4 | 2 | 2 | 4:10; 5:11; 6:11–12; 7:12–13; 8:12–14 | — |
| 4 | 3 | 4 | 6:12; 7:13; 8:14; 9:14–15 | (9,15) |
| 4 | 3 | 3 | 6:12; 7:13; 8:13–14; 9:14–15 | — |
| 4 | 3 | 2 | 6:12; 7:13; 8:13–14 | — |
| 4 | 3 | 1 | 6:12; 7:13 | — |
| 4 | 3 | 0 | 6:12 | — |
| 5 | 0 | 5 | 5:10–11; 6:11 | (5,11), (6,11) |
| 5 | 1 | 4 | 5:11; 6:12; 7:12–13; 8:13–14; 9:14–15; 10:14–15; 11:15 | (9,15), (10,15), (11,15) |
| 5 | 1 | 3 | 5:11; 6:12; 7:12–13; 8:13–14; 9:13–15; 10:14–16; 11:15–17 | — |
| 5 | 2 | 4 | 7:13; 8:14; 9:15; 10:15 | (9,15), (10,15) |
| 5 | 2 | 3 | 7:13; 8:14; 9:14–15; 10:15–16; 11:16–17; 12:16–18 | — |
| 5 | 2 | 2 | 7:13; 8:14; 9:14–15; 10:15–16; 11:15–17; 12:16–18 | — |
| 5 | 2 | 1 | 7:13; 8:14; 9:14–15; 10:15–16; 11:15–17 | — |
| 5 | 3 | 3 | 9:15; 10:16; 11:17; 12:17–18 | — |
| 5 | 3 | 2 | 9:15; 10:16; 11:16–17; 12:17–18 | — |
| 5 | 3 | 1 | 9:15; 10:16; 11:16–17 | — |
| 5 | 3 | 0 | 9:15; 10:16 | — |
| 6 | 0 | 4 | 6:12; 7:13; 8:13–14; 9:14–15; 10:15; 11:15 | (9,15), (10,15), (11,15) |
| 6 | 1 | 3 | 8:14; 9:15; 10:15–16; 11:16–17; 12:17–18 | — |
| 6 | 1 | 2 | 8:14; 9:15; 10:15–16; 11:16–17; 12:16–18 | — |
| 6 | 2 | 3 | 10:16; 11:17; 12:18 | — |
| 6 | 2 | 2 | 10:16; 11:17; 12:17–18 | — |
| 6 | 2 | 1 | 10:16; 11:17; 12:17–18 | — |
| 6 | 2 | 0 | 10:16; 11:17; 12:17–18 | — |
| 6 | 3 | 2 | 12:18 | — |
| 6 | 3 | 1 | 12:18 | — |
| 6 | 3 | 0 | 12:18 | — |
| 7 | 0 | 3 | 9:15; 10:16; 11:16–17; 12:17–18 | — |
| 7 | 1 | 2 | 11:17; 12:18 | — |
| 7 | 1 | 1 | 11:17; 12:18 | — |
| 8 | 0 | 2 | 12:18 | — |

**hergeleitet.** Rechenprotokoll der reinen ganzzahligen Filterung. Python-Code (keine Bibliotheken außer der Standardbibliothek; kein Zugriff auf Zerlegungen):

```python
from collections import defaultdict
out=defaultdict(list)
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   j=k-rho;s=10-k
   if not (delta+1)//2<=j<=2*delta:continue
   p=5 if s>=2 else 3 if s==1 else 0
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q=l-rho
    if delta==1 and s>=2 and q>=2*rho-3:continue
    for h in range(2*rho+delta,min(l+6,3*k,4*k-9)+1):
     ts=[t for t in range(rho-max(0,j-delta)+1) if q<=2*t and h>=2*rho+delta+t and 2*q<=3*t+k-p and p<=3*(k-t) and (delta!=1 or t<=rho-1)]
     if ts:out[rho,delta,k].append((l,h,ts))
print("Gruppen", len(out))
print("Profile", sum(map(len, out.values())))
a = sum(h == 4*k-9 for (r,d,k), v in out.items() for l,h,t in v)
print("Ausschluss", a)
print("Rest", sum(map(len, out.values())) - a)
```

**hergeleitet.** Ausgabe des Zählcodes:

```text
Gruppen 45
Profile 261
Ausschluss 23
Rest 238
```

**offen.** Prüfpflicht für die Gegenlesung: (i) die Wahl gleichzeitig generischer Sternrichtung für die beiden Ränge δ,t und die verallgemeinerte Bildgeradeninvarianz; (ii) die Anwendung von (QS) auf D₀, die volle Unterstützung von b(y) und die kubische Injektivität insbesondere in Charakteristik 3; (iii) die Konstanz von W und die Klassenrestriktionen im Zweirahmenargument sowie das Kürzen modulo Q₂. Der Bericht ist relativ zu den angegebenen Beweiseingängen, nicht Lean-geprüft. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
