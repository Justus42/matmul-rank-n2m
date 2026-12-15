Außerhalb der Stufen, ungeprüft, kein Status.

# Familie ⟨4,2,m⟩: Yang + 2 einheitlich ab m = 16

## 0. Ergebnis zuerst

**hergeleitet — SATZ (relativ zu den unten bezeichneten Repo-Eingängen und dem linearen Kneser-Satz).** Für jeden Körper $K$ und jedes ganze $m\ge16$ gilt

$$\boxed{R_K(\langle4,2,m\rangle)\ge6m+3.}$$

Es gibt keine Zusatzannahme über den inneren Rückkehrkern $D_0$, insbesondere weder $D_0=0$ noch eine Veronese-Annahme. Die Reichweite ist unbeschränkt in $m$; es handelt sich nicht um eine Extrapolation der Rechnung bis 200. Der Beweis ist Prosa, ohne Profilenumeration und ohne Verfahrenssuche. Für $m\ge17$ genügen (PZ+) und die Zahlbedingungen; für $m=16$ werden zusätzlich die Konstanz bei $\Delta=0$, die konstante Scheibe bei $\Delta=1$ und die strikte Wurzelschranke verwendet. Diese drei Werkzeuge werden in der benötigten allgemeinen Form unten begründet.

**hergeleitet.** Die entscheidende Verbesserung gegenüber Opus §4.2 ist, den tatsächlichen Schlupf $\upsilon$ in der unteren Sternschranke zu behalten und zugleich den Hüllenzuwachs durch $\epsilon\le\upsilon$ zu beschränken. So folgt nicht nur $\rho\ge m-10$, $l\ge3m-42$, sondern

$$\rho\ge m-6+\delta-\upsilon,\qquad l\ge3m-30+5\delta-\upsilon,$$

$$2m\le32-5\delta+\upsilon\le34.$$

Die verbleibenden Gleichheitslagen bei $m=16,17$ werden ohne Rechner ausgeschlossen.

**offen.** Die einheitliche Fassung ist nicht unabhängig gegengelesen und nicht in Lean formalisiert. Sie setzt die allgemeine n4-Untergrenze $6m+2$ und die bezeichneten Beweiseingänge voraus; ich habe weder deren gesamte Formalisierung noch den externen Kneser-Satz erneut bewiesen. Die Lücke zwischen dem separat bearbeiteten $m=10$ und dieser Familie ist genau $m=11,12,13,14,15$. Dieser Bericht schließt keinen dieser fünf Werte und beansprucht keinen Statuswechsel. Auch $m=6,7,8,9$ werden hier nicht bearbeitet. Dass $16$ die kleinste mögliche Schwelle für den Satz selbst sei, wird nicht behauptet.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand: [`752652ebeb7362cd9ef817a5c72131653e7d8a9d`](https://github.com/Justus42/matmul-rank-n2m/commit/752652ebeb7362cd9ef817a5c72131653e7d8a9d), Merge #1290. Die Dateiliste dieses Merge-Commits enthält den Auftrag mit Neuanlage-Patch `@@ -0,0 +1,33 @@`; das ist seine Aufnahme auf main. Der Bericht verwendet ausschließlich diesen Lesestand. Nur lesender Zugriff.

**übernommen (Quelle: Repo, am angegebenen Commit).** Gelesene Hauptquellen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/auftrag-chatgpt-familie-4m-einheitlich.md), [Opus Familie](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/opus-familie-4m-yang2.md) (vollständig, insbesondere §§1, 2.3, 4.2), [Opus Kette](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/opus-kette-4210-63.md) §§1, 4, [Länge 62](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/chatgpt-laenge-6m2-m10.md) §§1–2, [Moonshot 4210](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/chatgpt-moonshot-4210.md) §§2–4.3, [Schlupf zwei](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/chatgpt-4210-schlupf-zwei.md) §§1–3.4, [Opus-Gegenlesung Schlupf zwei](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md) §§1–5, ergänzend [n4-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/chatgpt-n4-beweisfassung.md) §§3.3–3.4 und [Moonshot alle m](https://github.com/Justus42/matmul-rank-n2m/blob/752652ebeb7362cd9ef817a5c72131653e7d8a9d/erkundung/n2n/chatgpt-moonshot-n4-alle-m.md) §4.1.

**übernommen (Quelle: G1, Opus Kette §1).** Der Satz `n4_rank_ge` in `erkundung/n2n/lean/paket-n4/N4Large.lean` liefert für $m\ge10$ über jedem Körper bereits $R_K\ge6m+2$. Der Satz wird hier gemäß der Kettentabelle als Eingang übernommen, nicht neu gebaut. Es genügt also, eine minimale Zerlegung der Länge $r=6m+2$ auszuschließen. Sie hat keine Nullterme. Ein Ausschluss kürzerer Längen ist nicht Gegenstand der neuen Argumentation.

**übernommen (Quelle: G2–G3, Moonshot 4210 §2, Schlupf zwei §1).** Erweitere den Körper der Konstanten zum algebraischen Abschluss $k$ von $K$ und arbeite über $F=k(z)$. Eine Zerlegung über $K$ liefert nach dieser Erweiterung eine Zerlegung derselben Länge. Schreibe $X=F^4,Y=F^m$, die ursprünglichen Produktpencils $a_i(z)=A_i+zC_i$, $b_i(z)=B_i+zJ_i$ und den konstanten Ausgabekanal $W:F^r\to X\otimes Y$. Es gelten (SN) und (B4):

$$M_z(x\otimes y)=(a_i(x)b_i(y))_i,\qquad M_z(x\otimes y)\ne0\quad(x,y\ne0),$$
$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.$$

Die Punkte sind Ableitungen der Matrizen, nicht der übergebenen Argumente. Insbesondere $W(CB)=I$ durch Koeffizientenvergleich. Alle Identitäten sind charakteristikfrei. Die generische Wahl von konstantem $x_0$ als Einheitsrichtung, und die generische Wahl weiterer Richtungen, sind über dem unendlichen $k$ bzw. $F$ möglich. Wir wählen $x_0$ generisch auch bezüglich des maximalen intrinsischen Sternrangs: für alle $v\ne0,x\in X$ ist der Rang von $y\mapsto M_z(x,y)\bmod M_z(v,Y)$ höchstens $\rho$. Dies folgt aus dem Maximalrang der nebeneinandergestellten Produktmatrizen minus $m$; die Einheitsbedingung ist eine zusätzliche nichtleere offene Bedingung.

**hergeleitet.** Setze $u=a(x_0)$, $q_x=a(x)/u$, $A=q_X$, $\mathcal B=b(Y)$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$, $Q=\mathcal K/\mathcal B$. Dann $1\in A$, $\dim A=4$ (SN), $\dim\mathcal K=2m+2$, $\dim\mathcal B=m$, $\dim Q=m+2$. Sei $P=A\mathcal B\subset\mathcal K$ und $l=\dim P-m$. Die drei Sterne modulo $\mathcal B$ induzieren $f_i:U=Y/D\to Q$ mit gemeinsamem Kern null, wobei $D$ der gemeinsame Rückkehrkern ist. Sei $s=\dim D$, $k_U=m-s$, $\rho=\operatorname{rk}f_1$ generisch maximal, $j=k_U-\rho$, $N=\ker f_1\subset U$, $I=\operatorname{im}f_1$, $\delta=\dim(f_2(N)+f_3(N))$. Weiter $t=\operatorname{codim}_U(\ker\bar f_2\cap\ker\bar f_3)$, Balken modulo $I$, und $q_0=l-\rho$. Schließlich ist $h$ der Rang der Stern-Koszul-Abbildung

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

Der Schlupf ist $\upsilon=l+6-h$. Der Buchstabe $k_U$ bezeichnet eine Dimension und ist nicht der Konstantenkörper $k$. Der Buchstabe $q_0$ bezeichnet die Profilzahl, nicht den unten verwendeten Scheibenrang $q$.

## 2. Ansatz 1 — Schlupf höchstens zwei ohne (HK)

**übernommen (Quelle: G4, G6, G8, G9, G10; Opus Kette §§1, 4; Länge 62 §2).** Die folgenden notwendigen Zahlbedingungen gelten in m-Form:

$$\begin{gathered}
0\le\upsilon,\quad l\le m+2,\quad j\le2\delta,\quad \delta\le2j,\quad 0\le t\le\rho,\\
h\ge2\rho+\delta+t,\quad q_0\le2t,\\
q_0\le2\rho-\max(\delta,j),\\
2q_0\le3t+k_U-p,\qquad p\le3(k_U-t),\\
s\ge2,\ \delta=1\ \Longrightarrow\ q_0\le2\rho-4.
\end{gathered}\tag{ZB}$$

Hier ist $p=0,3,5$ für $s=0,1,\ge2$ (eine untere Schranke für $p_*=\dim U_*$). Der Beweis der Schlupf-Nichtnegativität folgt auch aus (SB) in §3. Weder $h\le4k_U-m$ noch eine schwächere Variante von (HK) wird benutzt.

**hergeleitet (m-Unabhängigkeit von G8).** In der Blockform $f_1=\operatorname{diag}(1,0)$ schreibe $f_i=(A_i\ B_i; C_i\ 0)$ für $i=2,3$ (diese Buchstaben bezeichnen hier nur Büschelblöcke). Die gemischten Schurkoeffizienten sind $C_iB_i=0$, $C_2B_3+C_3B_2=0$, $C_iA_iB_i=0$, auch für jede Linearkombination. Mit $T_i=\operatorname{im}B_i,R_i=\operatorname{im}C_i$ gilt

$$2\rho-\delta-q_0=\sum_{i=2}^3(\rho-\dim T_i-\dim R_i)+\dim(T_2\cap T_3)+\dim(R_2\cap R_3)\ge0.$$

Die Injektivität von $(B_2,B_3)$ auf $N$ liefert $j\le\dim T_2+\dim T_3$, also zusätzlich $q_0\le2\rho-j$. Aus $2h\ge3\rho+l+2\delta$ und $h\le l+6$ folgt $3\rho+2\delta\le l+12$. Zusammen mit $l\le3\rho-\delta$ ergibt sich $\delta\le4$. Bei $\delta=4$ sind alle Summanden der Defektbilanz null; somit $\ker C_i=T_i$ und beide Bildschnittdimensionen null. Der gemischte Koeffizient erzwingt $C_2B_3=C_3B_2=0$, also $T_2=T_3=0$, Widerspruch. Daher $\delta\le3$, für jedes m. Hier kürzt sich m schon im Yang-Budget heraus.

**hergeleitet (Bildgerade, G8).** Bei $\delta=1$ ist $T=T_2+T_3$ eine Gerade in $\ker C_2\cap\ker C_3$ (bei einem Nullblock mittels Mischrelation). Falls $q_0\ge2\rho-3$, besitzt mindestens ein $C_i$ Rang $\rho-1$. Zwei unabhängige generische Kombinationen der beiden Richtungen besitzen jeweils diesen Rang und zugleich $\operatorname{im}B_i=T$; beide Bedingungen sind offen und nichtleer. Dann $\ker C_i=T$, und $C_iA_iB_i=0$ impliziert $A_iT\subset T$. Für $M_*=N\oplus T$ folgt $f_i(M_*)\subset f_1(T)$ und $f_1^{-1}(f_1(T))=M_*$. Die Rückkehrkopplung $f_iG_j=f_jG_i$ ergibt $G_1(D)\subset M_*$ und dann $G_i(D)\subset M_*$ für alle i. Das Rückkehrspannbild $U_*=\sum_iG_i(D)$ hat folglich Dimension höchstens $j+1\le3$. Bei $s\ge2$ widerspricht dies (P_s)/(Gdim), also $p_*\ge5$. Dies ist der ganze zusätzliche Filter; weder die konkrete Dimension 10 noch der innere Kern kommen vor.

**übernommen (Quelle: Beweisfassung §§3.3–3.4; Moonshot alle m Lemma 1; Opus Kette §4.6).** Die Mehrkernschranke $p_*\ge5$ bei $s\ge2$ benutzt (I1), (P7) und die Projektion auf $s-2$ unabhängige Koordinaten von $b(D)$. Sie ist unabhängig von $D_0$: $\dim(A b(D))\ge s+5$, und $p_*=\dim(A b(D))-s$. Für $s=1$ folgt $p_*=3$ aus der injektiven Rückkehr, für $s=0$ ist es null. Der allgemeine Relationsraumbeweis liefert $2q_0\le3t+k_U-p_*$. Die zweite (C+)-Ungleichung folgt durch Variation maximalrangiger Richtungen: für generisches x liegt $G_x(D)$ im Raum $M_x$ der Dimension $k_U-t$, und drei solche Richtungen spannen das Rückkehrbild auf. Also $p_*\le3(k_U-t)$. Ersetzen durch die untere Schranke $p$ erhält beide Ungleichungen. Die generische Konstanz ist nur die von Rängen, nicht die der Räume $M_x$. Es wird keine Injektivität von $D\to U^3$ verlangt.

**hergeleitet. Lemma 1.** Für jede Zerlegung der angenommenen Länge mit $m\ge15$ gilt $s\ge2$ und $0\le\upsilon\le2$.

**hergeleitet.** Aus $q_0=l-\rho\le2t$ und $h=l+6-\upsilon\ge2\rho+\delta+t$ folgt die schlupfgenaue untere Schranke

$$\boxed{l\ge3\rho+2\delta-12+2\upsilon.}\tag{Lmin}$$

Wegen $\rho=m-s-j\ge m-s-2\delta$ liefert dies $l\ge3m-3s-4\delta-12$. Falls $s\le1$, ist wegen $\delta\le3$ sogar $l\ge3m-27$. Mit $l\le m+2$ folgt $2m\le29$, also $m\le14$. Damit ist ab m=15 stets $p=5$.

**hergeleitet.** Setze die nichtnegativen ganzzahligen Defekte $a=\rho-t$, $b=2t-q_0$ (hier Skalare, keine Pencils). Dann liefern (ZB)

$$\begin{aligned}
\upsilon&\le6-\delta-a-b,\\
\max(\delta,j)&\le2a+b,\\
5&\le a+j+2b,\\
5&\le3(a+j).
\end{aligned}\tag{AB}$$

Die dritte Zeile ist $2(2t-b)\le3t+(\rho+j)-5$, die vierte $k_U-t=a+j$. Angenommen $\upsilon\ge3$. Dann $\delta+a+b\le3$. Wir prüfen alle vier möglichen Werte von $\delta$:

**hergeleitet ($\delta=0$).** $j=0$ aus $j\le2\delta$. Die letzte Zeile von (AB) erzwingt $a\ge2$, daher aus $a+b\le3$ die Schranke $a+2b\le6-a\le4$. Das widerspricht $5\le a+2b$.

**hergeleitet ($\delta=1$).** Die Bildgeradeninvarianz $q_0\le2\rho-4$ liefert $2a+b\ge4$. Wegen $a+b\le2$ ist zwingend $a=2,b=0$. Da $j\le2$, folgt $a+j+2b\le4<5$, Widerspruch.

**hergeleitet ($\delta=2$).** $a+b\le1$, und $j\le2a+b$. Damit $a+j+2b\le3(a+b)\le3<5$, Widerspruch.

**hergeleitet ($\delta=3$).** $a=b=0$. Dies widerspricht $\delta\le2a+b$.

**hergeleitet.** Damit ist Lemma 1 bewiesen. Kein Rückgriff auf (HK), (Qshort) für den inneren Kern, die Brücke G11/G12 oder die Zahl $238$. (QS) im Beweis von (I1) ist hingegen die allgemeine quadratische Separation, nicht ein Ausschluss des inneren Kerns. Sie gilt als Eingang der n4-Beweisfassung unabhängig von dessen Dimension.

## 3. Ansatz 2 — Allgemeine Dualbilanz und konstante Scheibenhülle

### 3.1 G15: (DS)/(SB) in allgemeiner Dimension

**hergeleitet (Nachvollzug von Moonshot 4210 §3).** Schreibe $\lambda=m+2-l$. Die Multiplikation $L^3\to AP/P$ mit $L=P/\mathcal B$ ist surjektiv und annulliert $\operatorname{im}H$ wegen Kommutativität. Also $\dim(AP/P)\le3l-h$. Die Multiplikation $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ ist ebenfalls surjektiv. Damit

$$\dim A\mathcal K\le m+l+(3l-h)+4\lambda=5m+8-h.$$

Definiere $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M\widehat W)$, wobei $M(x,y)=q_x b(y)$ (normalisierte Produktabbildung mit demselben Kern und demselben Produktdualraum wie $M_z$). Wegen $\widehat W$ surjektiv gilt $\dim H^\vee=m+l$.

**hergeleitet.** Für $\zeta=\sum_i x_i\otimes y_i\in\ker M$ und generisches $v$ mit invertierbarem $q_v$ gilt mit $c_v=\dot a(v)/u$, $d_y=\dot b(y)$:

$$\sum_i(q_{x_i}/q_v)(c_v b(y_i)+q_v d_{y_i})=\sum_i q_{x_i}d_{y_i}.$$

Die Klammern liegen nach (B4) in $\mathcal K$. Die Ausgabe der rechten Seite ist $-\zeta$. Außerdem $\mathcal K\subset (A\mathcal K)/q_v$. Folglich enthält $(A\mathcal K)/q_v$ die Urbilder von $\ker M$ unter $\widehat W$, also $\ker(M\widehat W)$. Dualisieren und Spannen der generischen Richtungen ergibt

$$D^\vee\subset AD^\vee\subset H^\vee.\tag{N}$$

Setze $\Delta=\dim H^\vee-\dim D^\vee$, $\eta_1=3l-h-\dim(AP/P)$, $\eta_2=4\lambda-\dim(A\mathcal K/AP)$. Alle drei sind nichtnegativ. Exaktes Auszählen bei $r=6m+2$ gibt

$$\boxed{\Delta+\eta_1+\eta_2=l+6-h=\upsilon.}\tag{SB}$$

Damit auch (DS). Die Dimension des Rückkehrkerns und erst recht die seines inneren Kerns kommen im Beweis nicht vor.

**hergeleitet.** In der Identifikation $R_z=(\ker M_z)^\perp\cong H^\vee$ durch $\phi\mapsto h^\vee=\phi\widehat W$ gilt

$$\phi(x,y)=\langle h^\vee,c_x b(y)\rangle,\qquad h^\vee\perp P.$$

Setze $T=AD^\vee$, $\gamma=\dim T-\dim D^\vee$, $d=\dim H^\vee-\dim T=\Delta-\gamma$. Nach §2 und (SB) ist $\gamma+d=\Delta\le2$ für $m\ge15$. Das Symbol $d$ bezeichnet hier ausdrücklich nicht $\dim D_0$.

### 3.2 Hüllenrückkehr und strikte Wurzelschranke

**hergeleitet (m-Fassung von Schlupf zwei §3.1).** Für einen konstanten linken Raum $V\subset X$ der Dimension $n'\ge2$ sei $R_V(z)=R_z|_{V\otimes Y}$ und $R_V^+$ dessen kleinste konstante Hülle: der von sämtlichen Koeffizienten der eingeschränkten polynomialen Zeilen erzeugte konstante Raum. Sei $\mathcal L_V^+=(R_V^+)^\perp$ und $M_V^+$ die entsprechende konstante Quotientenabbildung. Wegen (SN) ist $M_V^+(v,-)$ für jeden $v\ne0$ injektiv. Für einen generischen konstanten Vektor v definiere $D_V^+(v)$ durch $M_V^+(V,y)\subset M_V^+(v,Y)$ und $\rho_V^+$ als maximalen Hüllensternrang. Mit $l_V^+=\dim R_V^+-m$ gilt

$$n'\dim D_V^+(v)\le m,\qquad \dim\mathcal L_V^+=m(n'-1)-l_V^+\le(n'-1)\rho_V^+.\tag{RH}$$

Für $n'\ge3$ und positive Syzygiedimension ist die letzte Ungleichung strikt.

**hergeleitet.** Beweis: Die Klassen $g_i=C_i|_V\otimes B_i\bmod R_V^+$ spannen den Quotienten $(V\otimes Y)^*/R_V^+$ wegen $W(CB)=I$. Ein aktiver Index ($g_i\ne0$) besitzt auf beiden Seiten linear unabhängige konstante und lineare Koeffizienten; wäre ein Pencil statisch, lägen die nötigen einzelnen Koeffizientenprodukte bereits in der Hülle (gemeinsamen skalaren Faktor kürzen). Wähle v generisch konstant, $C_i(v)\ne0$ an aktiven Indizes. Bei $z_i=-A_i(v)/C_i(v)$ entstehen $p_i=a_i(z_i)|_V\ne0$, $d_i=b_i(z_i)\ne0$, mit $p_i(v)=0$ und $p_i\otimes d_i\in R_V^+$ sowie $g_i=C_i|_V\otimes d_i\bmod R_V^+$, weil $C_i|_V\otimes J_i$ ein Hüllenkoeffizient ist. (Die Wurzelnamen $d_i$ sind unabhängig vom obigen Defekt d.) Der Raum $B_*=\operatorname{span}\{d_i\}$ annulliert $D_V^+(v)$, und bei generischer Kontraktion x hat man $\dim B_*\le\rho_V^+$. Da die $g_i$ spannen, gilt $(V\otimes Y)^*=R_V^++V^*\otimes B_*$. Einschränkung auf $V\otimes D_V^+(v)$ zeigt, dass $M_V^+$ dort injektiv ist. Die Rückkehr $V\otimes D_V^+(v)\to Y$, definiert durch $M_V^+(x,y)=M_V^+(v,E_y^+x)$, ist daher injektiv: erste (RH)-Ungleichung.

**hergeleitet.** Setze $b_*=\dim B_*$ und $R_*=R_V^+\cap(V^*\otimes B_*)$. Es gilt $\dim R_*\ge b_*$ durch Kontraktion der $p_i\otimes d_i$ mit generischem x; daher $\dim\mathcal L_V^+=n'b_*-\dim R_*\le(n'-1)b_*$. Für die Striktheit wähle v zusätzlich so, dass verschiedene feste aktive Pencilebenen verschiedene Wurzelgeraden in $v^\perp$ liefern (bei verschiedenen Ebenen ist die Schnittdimension höchstens eins, und die endlich vielen gemeinsamen Geraden können vermieden werden). Im Gleichheitsfall müsste $\dim R_*=b_*$ und $b_*=\rho_V^+$. Dann besitzt $R_*$ eine Basis $p_i\otimes d_i$ mit unabhängigen $d_i$. Koeffizientenvergleich nach dieser rechten Basis zwingt jeden aktiven $d_j$ in die Gruppe gleicher Wurzelgerade wie $p_j$: schreibt man $p_j\otimes d_j$ in der Basis, sind nur Koeffizienten zu proportionalen linken Formen möglich. Die Gruppen der rechten Räume sind direkt. Je Gruppe liegen die linken Pencils in derselben zweidimensionalen Koeffizientenebene, und die Wurzelgerade mal dem rechten Gruppenraum liegt bereits in $R_V^+$. Ihre Klassen $g_i$ tragen daher höchstens die Dimension dieses Gruppenraums bei. Zusammen $\dim\mathcal L_V^+\le b_*$, im Widerspruch zu $\dim\mathcal L_V^+=(n'-1)b_*>0$ bei $n'\ge3$. Dies beweist (RH) einschließlich Striktheit. Die Hülle muss keine Zerlegung sein; nur die ursprünglichen Zeilen und $W(CB)=I$ werden verwendet.

### 3.3 PZ+-Budget für eine beliebige konstante Zweierscheibe

**hergeleitet (m-Fassung von Schlupf zwei §3.2).** Sei $Z\subset X$ konstant, $\dim Z=2$. Schreibe $q=\dim R_Z(z)-m$, $\epsilon=\dim R_Z^+-\dim R_Z(z)$, $q^+=q+\epsilon$. Für jede Basis v,w von Z ist der intrinsische Scheibensternrang $q$ (beide Produktbilder spannen den Scheibenproduktraum auf), daher $q\le\rho$. Der Scheibenkern $N_v$ hat Dimension $m-q$, sein Hüllenanalogon $N_v^+$ Dimension $m-q-\epsilon$, und $N_v^+\subset N_v$. Nach (RH) gilt $2(m-q-\epsilon)\le m$, also $q+\epsilon\ge\lceil m/2\rceil$.

**hergeleitet.** Die Hüllenrückkehr liefert für geeignete konstante v und konstante $y\in N_v^+$ die polynomialen Identitäten $a_i(x)b_i(y)=a_i(v)b_i(E_y^+x)$ für $x\in Z$. Wähle v so, dass $a_i(v)$ bei jeder nicht identisch auf Z verschwindenden linken Zeile ein Nichtnullpolynom ist. Kommutativität und Kürzen ergeben $a_i(x)b_i(E_y^+w)=a_i(w)b_i(E_y^+x)$; für die Nullrestriktionen gilt dies trivial. Weil alle Argumente konstant sind, annullieren auch sämtliche Koeffizienten der Originalzeilen den entsprechenden Tensor. Die Gleichung gilt somit in der Hülle, und $E_y^+w\in N_w^+$. Nach freier Rückkehr und gleicher Kerndimension ist $E^+_\cdot(w):N_v^+\to N_w^+$ ein Isomorphismus für jede konstante Nichtnullrichtung w. Für zwei unabhängige konstante Richtungen $w_1,w_2$ liefert die Injektivität auf $Z\otimes N_v^+$ die direkte Summe

$$Y_0^+=N_{w_1}^+\oplus N_{w_2}^+,\qquad\dim Y_0^+=2(m-q-\epsilon).$$

**hergeleitet.** Setze $G_z=R_z\cap(Z^\perp\otimes Y^*)$, $\dim G_z=l-q$; für $x\in X$ sei $B_x=\{r(x,-):r\in G_z\}$. Für eine Richtung v in Z betrachte auf $R_{z,0}^v=\{r\in R_z:r(v,-)=0\}$ die Kontraktionen $T_x(r)=r(x,-)$, dual zu den vollen Sternen. Für w unabhängig von v in Z gilt $\operatorname{rk}T_w=q$, $\operatorname{im}T_w=N_v^\perp$ und $G_z\subset\ker T_w$. Der Rang jeder Kombination $T_w+\tau T_x$ ist höchstens $\rho$. Der Schur-Komplementblock (mit $T_w=\operatorname{diag}(I_q,0)$, nach Division durch $\tau$ und Auswertung bei null) liefert

$$\dim B_x|_{N_v}\le\rho-q.$$

Erst danach wird auf $N_v^+$ eingeschränkt. Durch Anwendung an $w_1,w_2$ folgt

$$\dim B_x\le m-\dim Y_0^++2(\rho-q)=2\rho-m+2\epsilon.$$

Die Auswertung auf zwei Ergänzungsrichtungen von Z bettet $G_z$ in die direkte Summe ihrer $B_x$ ein, weil $G_z$ auf Z verschwindet. Also gilt für jede solche Scheibe

$$\boxed{q+\epsilon\ge\lceil m/2\rceil,\quad 0\le l-q\le4\rho-2m+4\epsilon,\quad q\le\rho.}\tag{PZ+-a}$$

Auch $G_z=0$ ist zulässig. Keine freie Rückkehr auf einem bewegten tatsächlichen Scheibenkern wurde unterstellt. Sämtliche m-abhängigen Zahlen wurden in der Dimension von Y und den Kernen ersetzt; der Koeffizient 4 vor $\epsilon$ stammt ausschließlich von zwei Kern- und zwei Ergänzungsrichtungen.

### 3.4 BLOCK und Scheibenwahl mit kleinem Hüllenzuwachs

**übernommen (Quelle: Mirandola–Zémor, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2), Theorem 3.3; Schlupf zwei §3.3 und Opus-Gegenlesung §4.1).** Für nichtnull Unterräume $U,V$ einer gespaltenen Koordinatenalgebra $F^n$ gilt der lineare Kneser-Satz $\dim UV\ge\dim U+\dim V-\dim\operatorname{Stab}(UV)$, wobei $\operatorname{Stab}(L)=\{f:fL\subset L\}$. Die Form gilt über beliebigen Körpern, hier $F=k(z)$. Der Satz wird aus den dokumentierten Quellen übernommen; keine neue externe Literaturprüfung. Es ist nicht der Satz für Körpererweiterungen mit Separabilitätsvoraussetzung.

**hergeleitet (BLOCK, Nachvollzug von Schlupf zwei §3.3).** Entferne für die Blockrechnung Koordinaten außerhalb des gemeinsamen Trägers von $D^\vee$ und $T=AD^\vee$ (derselbe Träger wegen $1\in A$). Der Stabilisator von T ist auf diesem Träger eine unitale Teilalgebra von $F^n$ und damit durch eine Partition gegeben: Koordinaten werden identifiziert, wenn alle Algebraelemente darauf gleiche Werte haben. Ein generisches Algebraelement trennt die Klassen, und Interpolation erzeugt die disjunkten Indikatoren. Also $T=\bigoplus_I T_I$, wobei $T_I=A_I D_I$ mit $D_I$ der Projektion von $D^\vee$, $A_I=A|_I$. Der Stabilisator jedes $T_I$ in $F^I$ hat Dimension eins (sonst würde Erweiterung durch null die Partition verfeinern). Kneser und $\dim D^\vee\le\sum_I\dim D_I$ geben

$$\boxed{\sum_I(\dim A_I-1)\le\gamma.}\tag{BLOCK}$$

Es wird keine Zerlegung von $D^\vee$ behauptet. Die Blockpartition bleibt unter $z\mapsto w$ erhalten, weil die Stabilisatorgleichungen durch den Körperisomorphismus transportiert werden und die Indikatoren aus Nullen und Einsen bestehen. Die Projektionen $T_I$ liegen in $H^\vee$.

**hergeleitet (RP links, Schlupf zwei §3.4).** Sei $V_{I,z}=\operatorname{span}_F\{a_i(z):i\in I\}\subset X^*$ und $S_I$ sein konstanter Anteil. Es gilt $\dim V_{I,z}=\dim A_I$. Zu jedem auf I getragenen $h^\vee\in H^\vee$ gehört ein Funktional $\phi\in S_I\otimes Y^*$. Der Grund: Modulo dem konstanten Raum $S_I$ enthält der Spann der projizierten linearen Pencils keinen konstanten Nichtnullvektor. Wähle daraus eine Basis $f_i(z)$. Deren führende Koeffizienten sind unabhängig, weil sonst eine konstante Linearkombination eine konstante Nichtnullform ergäbe (oder die gewählten Pencils abhängig wären). Ebenso sind ihre Auswertungen an jeder endlichen Stelle $z_0\in k$ unabhängig: Eine konstante Relation dort, dividiert durch $z-z_0$, ergäbe eine konstante Nichtnullform. Die rationalen Koeffizienten jeder weiteren projizierten Zeile in dieser Basis haben deshalb keine endlichen Pole (k algebraisch abgeschlossen); sie sind polynomial und wegen der unabhängigen führenden Koeffizienten und Grad höchstens eins konstant. Hebe die Basis zu Originalzeilen an und ergänze durch eine konstante Basis von $S_I$. Definiere $L$ auf dem Argumentraum dual durch die Ableitungen der gehobenen Basiszeilen und null auf den konstanten Formen. Dann gilt $\dot a_i-a_i L\in S_I$ für alle $i\in I$. In $\phi(x,y)=\langle h^\vee,\dot a(x)b(y)/u\rangle$ verschwindet der Anteil $q_{Lx}b(y)$ wegen $h^\vee\perp P$. Folglich $\phi\in S_I\otimes Y^*$. Das Argument verwendet keine Differentiations-Konstanzregel; es gilt auch in positiver Charakteristik.

**hergeleitet (statische Restriktion).** Sind die linken Pencils auf I nach Restriktion auf eine konstante Scheibe Z statisch oder null, dann liegen die Restriktionen der zu $T_I$ gehörigen Funktionale im konstanten Anteil $C_Z$ von $R_Z(z)$. Denn für $\zeta\in\ker M_z\cap(Z\otimes Y)$ verschwindet $(\dot a b)(\zeta)$ auf I (Ableitung proportional zum linken Pencil dort), und $\zeta=W((\dot a b)(\zeta))$. An unabhängigem Schnitt w ist $\phi_w W=h_w^\vee\operatorname{diag}(u(w)^{-1})$ auf derselben Indexmenge I getragen. Somit $\phi_w(\zeta)=0$. Koeffizientenvergleich einer polynomial gemachten Basis von $\ker M_z\cap(Z\otimes Y)$ bezüglich der unabhängigen Variablen z zeigt, dass die Restriktion von $\phi_w$ im konstanten Annulator dieser Koeffizienten liegt. Rückumbenennung ergibt die Behauptung. Dasselbe Argument gilt für Z=X. Ein bewegter Rahmen wird nirgends als konstant angenommen.

**hergeleitet. Lemma 2 (allgemeine Scheibenwahl).** Für $\Delta\le2$ existiert eine konstante Zweierscheibe Z mit $\epsilon\le d=\Delta-\gamma$. Bei $\Delta\le1$ kann sogar $\epsilon=0$ erreicht werden. Bei $\Delta=0$ ist darüber hinaus $R_z$ selbst konstant.

**hergeleitet.** Identifiziere T mit seinem Funktionalraum $R_T\subset R_z$. Wähle d echte originale Produktzeilen als Ergänzungsbasis von $R_z/R_T$; jede hat eine feste linke Koeffizientenebene der Dimension höchstens zwei. Aus (BLOCK) folgt, dass außerhalb der Blöcke mit linker Dimension eins entweder höchstens zwei Zweierblöcke oder ein Dreierblock auftreten können. Die Bedingungen an die konstante Zweierscheibe Z in $k^4$ lauten:

- **hergeleitet.** Block mit linker Dimension eins: $S_I\ne0$, denn sonst wäre $T_I=0$ nach RP links. Also konstant, keine Wahlbedingung.
- **hergeleitet.** Block mit linker Dimension zwei: Ist die Ebene konstant, muss Z ihren Annulator (eine feste Zweierscheibe) in mindestens einer Geraden treffen. Dann sind die eingeschränkten Pencils statisch oder null. Ist die Ebene beweglich, ist $\dim S_I\le1$; wähle $Z\subset S_I^\perp$. Dann verschwinden alle Blockfunktionale. Jeweils eine Wahlbedingung.
- **hergeleitet.** Block mit linker Dimension drei: Dann $\gamma=\Delta=2$, keine weitere nichttriviale Bedingung, $d=0$. Ist der Dreiraum konstant, wähle Z mit seiner Annulatorgeraden. Ist er beweglich, wähle $Z\subset S_I^\perp$ (Dimension mindestens zwei). Damit sind die Blockfunktionale statisch eingeschränkt bzw. null.
- **hergeleitet.** Ergänzungszeile: Bei zweidimensionalem konstantem linken Koeffizientenraum genügt eine Treffbedingung an dessen Annulator, sodass die eingeschränkte Zeile links statisch oder null ist; bei Dimension eins keine Bedingung.

**hergeleitet.** Außer dem isolierten Dreiraumfall sind höchstens $\sum_I(\dim A_I-1)+d\le\gamma+d=\Delta\le2$ Bedingungen zu erfüllen. Zwei Enthaltenseinsbedingungen (Hyperebenen) erlauben eine Ebene im Schnitt. Bei einer Hyperebene und einer Treffbedingung wähle eine Gerade im nichtnull Schnitt und ergänze innerhalb der Hyperebene. Bei zwei Treffbedingungen wähle je eine unabhängige Gerade in den beiden festen Ebenen und spanne sie auf (bei identischen Ebenen wähle diese). Das ist rein vierdimensionale Geometrie, unabhängig von m. Für die ausgewählte Z gilt nach RP links und statischer Restriktion $R_T|_{Z\otimes Y}\subset C_Z$. Die übrigen d Zeilen haben auf Z die Form eines skalaren Polynoms mal $p_i\otimes(B_i+zJ_i)$ mit konstantem $p_i$. Kürzen des Skalars ändert nur den Spann. Wähle $d_Z$ dieser Zeilen als Basis modulo $C_Z$, $d_Z=\dim R_Z(z)-\dim C_Z\le d$. Ihre konstanten und linearen Koeffizienten spannen modulo $C_Z$ höchstens $2d_Z$ konstante Dimensionen. Somit

$$\boxed{\epsilon\le d_Z\le d=\Delta-\gamma.}\tag{ENV}$$

**hergeleitet.** Zusatz bei $\Delta\le1$: Falls $d=0$, ist $\epsilon=0$ bereits nach (ENV). Falls $d=1$, gilt $\gamma=0$, alle Blöcke haben linke Dimension eins und sind statisch. Wähle Z im Annulator der einzigen ergänzenden Originalzeile, genauer ihres festen linken Koeffizientenraums der Dimension höchstens zwei. Diese Zeile verschwindet vollständig; die Blockrestriktionen sind konstant. Also $\epsilon=0$. Bei $\Delta=0$ ist $R_T=R_z$, alle Blöcke sind statisch, und die statische Restriktion mit Z=X ergibt Konstanz des ganzen $R_z$. Das beweist Lemma 2, einschließlich der beiden benötigten Sonderfälle. Dieser kleine Zusatz ersetzt für den vorliegenden Satz die gesonderte G16-Klassifikation.

**hergeleitet.** (PZ+-a) und (ENV) ergeben die verlangte vollständige m-Fassung von G20:

$$\boxed{q+\epsilon\ge\lceil m/2\rceil,\quad 0\le l-q\le4\rho-2m+4\epsilon,\quad q\le\rho,\quad 0\le\epsilon\le\Delta-\gamma\le\upsilon\le2.}\tag{PZ+_m}$$

Die letzte Schranke $\upsilon\le2$ ist Lemma 1; die Konstruktion selbst gilt für jedes m mit $\Delta\le2$. Insbesondere braucht sie nicht $\eta_1=\eta_2=0$, nicht $\Delta=2$ und nicht die alte 24er-Liste.

## 4. Einheitlicher Ausschluss und die beiden Randwerte

**hergeleitet.** Aus (PZ+_m) folgt zunächst wie im Auftrag

$$l\le5\rho-2m+8.$$

Zusammen mit der schwächeren Form $l\ge3\rho+2\delta-12$ von (Lmin) liefert das $\rho\ge m-10+\delta\ge m-10$ und $l\ge3m-42+5\delta\ge3m-42$. Wegen $l\le m+2$ ist dies für $m\ge23$ unmöglich. Damit ist der ausdrücklich verlangte Weg erledigt, für jeden Körper und ohne $D_0$-Annahme.

**hergeleitet (Verschärfung).** Behalte stattdessen den Schlupf in beiden Ungleichungen:

$$3\rho+2\delta-12+2\upsilon\le l\le5\rho-2m+4\upsilon.$$

Daraus folgen

$$\rho\ge m-6+\delta-\upsilon,\qquad l\ge3m-30+5\delta-\upsilon,$$

$$\boxed{2m\le32-5\delta+\upsilon.}\tag{FAM}$$

Für $m\ge18$ widerspricht dies $\upsilon\le2$. Das ist bereits ein unendlicher Familienbeweis ohne irgendeinen endlichen Rechenfilter.

**hergeleitet (m=17).** (FAM) erzwingt $\delta=0$, $\upsilon=2$. Damit $j=0$, $k_U=\rho$; aus der verschärften unteren Schranke $\rho\ge9$ und $l\ge3\rho-8$ sowie $l\le19$ folgt $\rho=9,l=19$. Also $q_0=10$, $h=l+6-\upsilon=23$. Aus $q_0\le2t$ und $h\ge2\rho+t$ folgt $t=5$. Aber (C+) mit $p=5$ verlangt $20=2q_0\le3t+k_U-5=15+9-5=19$. Widerspruch. Also schließt (PZ+) zusammen mit den Zahlbedingungen ab m=17 ohne weitere Dualklassifikation.

**hergeleitet (m=16, drei Fälle).** Aus (FAM) folgt $\delta=0$ (bei $\delta\ge1$ wäre die rechte Seite höchstens 29), also $j=0,k_U=\rho$. Es gilt $l\le18$, $0\le\upsilon\le2$. Die Schranken $\rho\ge10-\upsilon$, $l\ge3\rho-12+2\upsilon$ erzwingen $\rho=10-\upsilon$ für jeden der drei Werte: eine um eins größere $\rho$ gäbe $l\ge21-\upsilon>18$. Die untere und obere l-Schranke stimmen bei diesem $\rho$ überein, nämlich $l=18-\upsilon$; daher $q_0=8$, $h=24-2\upsilon$, $t=4$ in allen Fällen. Hier die drei Widersprüche:

**hergeleitet ($\upsilon=2$).** $\rho=k_U=8,l=16,h=20,t=4$. (C+) verlangt $16\le12+8-5=15$. Unmöglich.

**hergeleitet ($\upsilon=1$).** $\rho=k_U=9,l=17,h=22,t=4$. Wegen (SB) ist $\Delta\le1$. Lemma 2 liefert eine Scheibe mit $\epsilon=0$; (PZ+-a) verlangt $l\le5\rho-2m=45-32=13$. Unmöglich.

**hergeleitet ($\upsilon=0$).** $\rho=k_U=10,l=18,h=24,t=4$. Wegen (SB) ist $\Delta=0$, also ist $R_z$ konstant nach Lemma 2. Wende (RH) auf $V=X$ an: Hier $R_X^+=R_z$, $l_X^+=l$, und $\rho_X^+=\rho$. Die Syzygiedimension ist $3m-l=48-18=30>0$. Die strikte Wurzelschranke verlangt $30<3\rho=30$, Widerspruch.

**hergeleitet.** Damit sind alle Fälle ab m=16 ausgeschlossen. Aus G1 und Ganzzahligkeit des Rangs folgt der Satz in §0. □

## 5. Abhängigkeitsprüfung: G15, G16, G20 und der innere Kern

**hergeleitet.** G15: (KW), (AK), (N), (DS), (SB) stehen in §3.1 mit allen Dimensionen explizit in m-Form. Sie benutzen (B4), (SN), die drei Sterne und Kommutativität. $D^\vee$ ist der Annihilator von $A\mathcal K$, nicht der Annihilator des inneren Rückkehrkerns. Die Annahme $D_0=0$ in Moonshot 4210 §2 dient dem dortigen (RG)-Filter und geht in §3 nicht ein. Punktklassenlemma und Zweitschnittargument in §§4.1–4.3 benutzen ausschließlich (F), $h^\vee\perp P$, die linearen Pencils und konstantes W. Sie verwenden keinen HK-Schluss.

**hergeleitet.** G16: Der Kommutationsschluss in Moonshot 4210 §4.2 bei Kodimension eins benutzt nur $D^\vee\subset AD^\vee\subset H^\vee$, die Diagonalwirkung und die Dimension des linken Raums (vier); der Ausnahmeanteil wird durch (F) kontrolliert. Die übernommene Gegenlesung in Schlupf zwei §1 bestätigt, dass die eigentliche Dualklassifikation weder $\eta_1,\eta_2$ noch den Schlupfwert 1 voraussetzt. Für den hier beanspruchten Satz ist die getrennte Klassifikation aber entbehrlich: Lemma 2 liefert die konstante Scheibe für $\Delta\le1$ direkt über BLOCK. Damit hängt der Familienbeweis nicht von einem m-spezifischen Ausschluss einer bewegten Ausnahmegerade ab. Die alten G16-Anwendungen auf Restprofile werden nicht pauschal verallgemeinert.

**hergeleitet.** G20: Die in Schlupf zwei §1 vorausgesetzten 24 Profile, die dortige Schranke $\rho\le6$ und $h=l+4$ spielen in §§3.1–3.4 jener Datei (Hüllenrückkehr, VAR, BLOCK, RP, statische Restriktion, ENV) keine Rolle. Die vollständige m-Fassung steht in §§3.2–3.4 dieses Berichts. Kneser ist dimensionsunabhängig in der gespaltenen Algebra, RP arbeitet auf dem linken Raum der festen Dimension vier. Die Hüllenzählung hat genau die m-abhängigen Größen $m-q-\epsilon$, $2(m-q-\epsilon)$, $2\rho-m+2\epsilon$ und $4\rho-2m+4\epsilon$. Auch die Striktheit in (RH) ist unabhängig von m. Die späteren Einzelfallausschlüsse von Schlupf zwei §§3.5–3.7 werden nicht verwendet.

**hergeleitet.** Die gesamte Kette für diesen Satz ist daher G1, G2, G3, G4/G15, G6, G7/G8, G9/G10, G15, der allgemeine Teil von G20 (plus Lemma 2) und die neuen Handrechnungen. G5 ($\rho\ge3$) wird nicht einmal benötigt. G11/G12/G13 (soweit HK betroffen), G14 und G17–G19/G21–G22 sind entbehrlich. Insbesondere ist der Zweig $D_0\ne0$ mitbehandelt: er erfüllt alle benutzten notwendigen Bedingungen und erreicht denselben Widerspruch. Kein Ersatz der Veronese-Brücke für m>10 nötig.

## 6. Endliche Lücke, Abbruch und Gegenlesung

**offen.** Die Reichweite ist $m\ge16$, ohne endliche Lücke innerhalb dieses Bereichs. Zwischen $m=10$ (separate Kette, eigener Prüfstand) und $m=16$ bleiben $11,12,13,14,15$ durch den vorliegenden Beweis offen. Opus §4.2 nennt bei m=15 ohne HK noch das Profil $(8,17,21,0,7)$. Es erfüllt die in §4 benutzten groben Schranken und illustriert, warum man nicht einfach die Schwelle weiter heruntersetzen darf: $j=0$, $\upsilon=2$, $q_0=9$, $t=5$, $2q_0=18=3t+k_U-5$; (PZ+_m) lässt z.B. die numerische Wahl $q=8,\epsilon=2$ zu. Das ist keine Realisierbarkeitsbehauptung. Die kleindimensionale Restarbeit und ein möglicher zusätzlicher m=15-Angriff werden nicht ausgeführt.

**hergeleitet.** Abbruchregel eingehalten: Ansatz 1 sind die Zahlbedingungen mit zwei Defektvariablen; Ansatz 2 ist die Verallgemeinerung des Scheibenhüllenarguments mit anschließender Handrechnung. Keine dritte Methode, kein Programm, keine Suche nach Verfahren, keine neue Literaturrecherche. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Die Zahlbedingungen und die Hüllenargumente wurden als symbolische Beweisrechnung bearbeitet; keine Programmausgabe ist nötig.

**offen (gezielte Gegenlesung).** Die folgenden Stellen verdienen unabhängige Prüfung, bevor ein Status gesetzt wird:

1. **hergeleitet.** §2, (AB): die zweite (C+)-Ungleichung für beliebige m aus der Richtungsvariation, und die Bildgeradeninvarianz für $s\ge2$ ohne $D_0=0$. Insbesondere die Zeile $5\le3(a+j)$ bei $\delta=0$ ist tragend. Die Abschätzung $s\ge2$ für m≥15 und die vier Fälle sind kurze reine Arithmetik.
2. **hergeleitet.** §3.1, (N)/(SB): genaue Dualisierung des Nennerarguments, Konvention $r=6m+2$, und Unabhängigkeit vom inneren Rückkehrkern. Die ursprüngliche Zeilennormierung darf den Produktdualraum nicht ändern (sie skaliert einzelne Zeilen durch Einheiten).
3. **hergeleitet.** §3.2–3.3: freie Rückkehr nur auf der konstanten Hülle, Transport mittels polynomialem Koeffizientenvergleich, Maximalrang $\rho$ auch bei der nachträglich gewählten konstanten Scheibe. Für m=16, Schlupf null ist die *strikte* Version von (RH) wesentlich.
4. **hergeleitet.** §3.4: Stabilisatorblöcke auf dem gemeinsamen Träger, RP links im Quotienten modulo dem konstanten Anteil, der unabhängige Zweitschnitt, die simultane Scheibenwahl und die Koeffizientenhülle. Besonders prüfen: der Zusatz zu Lemma 2 bei $d=1,\gamma=0$ (die einzige Ergänzungszeile wird vollständig annulliert), sowie Konstanz des gesamten $R_z$ bei $\Delta=0$. Diese beiden Zusätze vermeiden die m-spezifischen Teile von G16/G17/G18.
5. **hergeleitet.** §4: Ungleichung (FAM) mit dem echten Schlupf und die drei m=16-Grenzfälle; für m=17 der Widerspruch $20\le19$. Kein Gleichheitsfall wurde über eine gerundete Schranke verloren.
6. **offen.** G1 bleibt ein übernommener Repo-Satz. Kein neuer Lean-Build und kein unabhängiger Beweis des linearen Kneser-Satzes. Die dokumentierte Gegenlesung von G20 war ursprünglich für m=10; die jetzt vorgelegte Verallgemeinerung bedarf ihrer eigenen Prüfung. Kein Anspruch auf Literaturpriorität.
