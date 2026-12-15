Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „⟨4,2,10⟩ bei Länge 62: Ausschluss der sechs Restprofile durch gekoppelte Konduktoren“

## 0. Urteil

**Urteil: trägt.** In `erkundung/n2n/chatgpt-4210-rest6-kopplung.md` habe ich an keinem der Prüfpunkte 1 bis 7 aus §5 des Berichts eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur war nicht nötig. Relativ zu den Eingängen in §9 unten gilt: Keines der sechs Fünftupel
$$(4,6,10,1,4),\ (4,7,11,1,4),\ (5,9,13,1,3),\ (5,10,14,1,3),\ (5,10,14,1,4),\ (6,12,16,1,2)$$
mit $\Delta=2$, $\eta_1=\eta_2=0$ ist Profil einer echten Zerlegung der Länge 62, für jedes $\gamma$ und über jedem Körper. Die Tabelle in §2.6, (R3) und (DM) habe ich für alle sechs Profile nachgerechnet (§8). Sie stimmen. Dazu kommen zehn Präzisierungen (§10). Zwei davon verkürzen den Beweis: Die Körpererweiterung in §3.2 ist entbehrlich (Präzisierung 2). Der Absatz „Zur Reichweite von (SN)“ in §1 wird nicht gebraucht (Präzisierung 1).

**hergeleitet (Reichweite, keine Lücke).** Der Ausschluss benutzt (SN) nur für Paare aus $A\times B$, nie für Elemente von $E_0\setminus B$ oder für die tieferen $E_i$. Er benutzt die Profilwerte, $\Delta=2$, die beiden Sättigungen und den linearen Kneser-Satz von Mirandola–Zémor. (KT), die Komplementarität und $\gamma$ kommen nicht vor. Die Restliste der Schlupf-zwei-Runde ist damit relativ zum 238er-Filter leer. Für $R_K(\langle4,2,10\rangle)\ge63$ fehlen weiterhin die getrennt zu prüfenden Teile der Kette (Filter, Mehrkernschranken, die Vorstufen). Sie waren nicht Gegenstand dieser Lesung.

**übernommen (Quelle: Git).** Lesestand: `7cd294be20af05ce371a6015ef62ba0fd614d1ff` (Merge #1265 auf `main`). Das ist der erste Commit auf der Erstelternlinie von `main`, der `erkundung/n2n/auftrag-opus-gegenlesung-4210-rest6.md` enthält. Hinzugefügt wurde die Datei im Commit `b833d160d1aeef004fb850d0f6d5fb67de1f2e3e`. Der Bericht hat an beiden Ständen denselben Blob `dbe69dba`, ebenso `chatgpt-moonshot-4210.md` (`e793f4ea`). Der Bericht nennt seinen eigenen Lesestand `9933ab9`. Gelesen habe ich:
- `CLAUDE.md` und die Auftragsdatei;
- `erkundung/n2n/chatgpt-4210-rest6-kopplung.md`, vollständig;
- `erkundung/n2n/auftrag-chatgpt-4210-rest6-kopplung.md`;
- `erkundung/n2n/chatgpt-moonshot-4210.md`, vollständig, für Normalform, (KW), (SB) und die Definitionen von $\eta_1,\eta_2$;
- `erkundung/n2n/opus-gegenlesung-4210-rest14.md`, vollständig;
- aus `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md` die Stellen zu (SN) und zum Kneser-Satz (§4.1, §4.2, §8), aus `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` §1 (SN) und §3.3 (Kneser);
- aus `erkundung/n2n/opus-gegenlesung-ds.md` das Urteil in §0.

Peng–Wu habe ich nicht gelesen. Die einzige Stelle, an der der Bericht sich auf sie beruft, ist (PW\*), und die habe ich direkt hergeleitet (§4). Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status.

**Notation.** Wie im Bericht: $F$ unendlich, $X=F^4$, $Y=F^{10}$, $q_x=a(x)/u$, $A=q_X\ni1$, $B=b(Y)$, $P=AB$, $\mathcal K=\ker\widehat W$ ($\dim22$), $\mathcal N=\mathcal K^\perp$ ($\dim40$), $V=X/Fx_0$, $U=Y/D$, $L=P/B$, $f_x:U\to L$. Für einen Raum $J$ und Multiplikatoren $M$ ist $(J:M)=\{t:Mt\subseteq J\}$. Das Koordinatenskalarprodukt erfüllt $\langle at,k\rangle=\langle t,ak\rangle$. Daraus folgt $(MJ)^\perp=(J^\perp:M)$, und das benutze ich ohne weitere Erwähnung.

## 1. Prüfpunkt 1: (SN), Normalform und Sättigung (§1)

**Erste Lücke: keine.**

**hergeleitet (Konduktor und Dimensionen).** Es gilt $D^\vee=(A\mathcal K)^\perp=(\mathcal N:A)$. Nach (KW)/(SB) aus Moonshot §3 ist bei $\eta_1=\eta_2=0$
$$\dim A\mathcal K=5m+4e-h=58-h=54-l,$$
denn alle sechs Profile haben $h=l+4$. Also ist $\dim D^\vee=8+l=\dim H^\vee-2$. Das ist mit $\Delta=2$ verträglich, und $\upsilon=3e+l-h=2=\Delta+\eta_1+\eta_2$ erzwingt bei $\Delta=2$ gerade $\eta_1=\eta_2=0$. $P\subseteq\mathcal K$ ist (B4), erste Gleichung. $\lambda=\dim\mathcal K-\dim P=22-(10+l)=12-l$.

**hergeleitet ((SAT)).** $\Theta:L^3\to AP/P$ ist wohldefiniert, weil $q_iB\subseteq P$, und surjektiv, weil $A=\langle1,q_1,q_2,q_3\rangle$. Moonshot §3.1 zeigt $\operatorname{im}\mathcal H\subseteq\ker\Theta$. Aus $\eta_1=0$ folgt $\dim\ker\Theta=3l-(3l-h)=h=\dim\operatorname{im}\mathcal H$, also Gleichheit. Aus $\eta_2=0$ folgt, dass die surjektive Abbildung $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ zwischen Räumen gleicher Dimension $4\lambda$ ein Isomorphismus ist. Bei $\lambda=0$ sind beide Seiten null. Beide Aussagen sind basisunabhängig.

**hergeleitet ((SN)).** Die Form „$a\in A\setminus0$, $b\in B\setminus0$ $\Rightarrow$ $ab\ne0$“ ist die Form $M_z(x\otimes y)=a(x)b(y)\ne0$ aus Schlupf zwei §1, geteilt durch $u$ mit nur nichtnullen Koordinaten. Dort und in der Schlupf-zwei-Gegenlesung (§8) ist sie Eingang der Normalform, auch nach Skalarerweiterung. Der Absatz „Zur Reichweite von (SN)“ im Bericht ist eine eigene Skizze dafür. Ich habe ihn nicht nachgeprüft. Er wird nicht gebraucht: Der Bericht benötigt (SN) nur über $F$, wenn man §3.2 wie in Präzisierung 2 führt.

## 2. Prüfpunkt 2: (KL), (H′), (R3) (§§2.1–2.2)

**Erste Lücke: keine.**

**hergeleitet ((KL)).** Für generisches $x$ gilt $v(x)=0$ und $v(V)\subseteq C_x$ für alle $v\in N_x$, also $N_x\subseteq x^\perp\otimes C_x$. Beide Räume haben Dimension zwei, also gilt Gleichheit. Die Auswertung von $S'$ an einem generischen $w$, das zu keinem $x_i$ proportional ist, ist surjektiv auf $C'$. Ihr Kern ist $N_w$, weil $C_w\subseteq C'$. Also ist $\dim S'=c+2\ge2c$ und $c\le2$. Bei $c=2$ ist $S'=(x_1^\perp\otimes C_1)\oplus(x_2^\perp\otimes C_2)$. Diese Zerlegung ist mit $V^*\otimes C'=V^*\otimes C_1\oplus V^*\otimes C_2$ verträglich. Ein Element $\phi\otimes(\alpha c_1+\beta c_2)$ von $N_x$ hat die Komponenten $\alpha\phi\otimes c_1$ und $\beta\phi\otimes c_2$. Bei $\alpha\ne0$ folgt $x^\perp\subseteq x_1^\perp$, also $x\in Fx_1$. Dasselbe gilt für $\beta$. Das ist ein Widerspruch. Bei $c=1$ ist $S'\subseteq V^*\otimes C$, und beide Räume haben Dimension drei.

**hergeleitet ((H′)).** Wegen $U_C\subseteq V^*\otimes C$ gilt $f_x(U_C)\subseteq C$ für **jedes** $x$, nicht nur für generisches. Also sind $f'_x$ und $\mathcal H'$ wohldefiniert (Präzisierung 3). Die Injektivität von $f'_x$ für generisches $x$ folgt aus $f_x(U_C)=C$ und $N_x\subseteq U_C$. Die Auswertungsfunktionale auf $U_C\subseteq V^*\otimes C\cong V^*$ spannen $U_C^*$ auf. Dieser Raum hat Dimension $j+1\ge2$. Die Konstruktion von $C^3\subseteq\operatorname{im}\mathcal H$ stimmt. Ist $f_3|_{U_C}$ ein nichtnulles Vielfaches von $f_1|_{U_C}$, ersetze $x_3$ durch $x_3+x_2$ (Präzisierung 4). Basisfrei lautet die Aussage $C\otimes V\subseteq\operatorname{im}(U\otimes\Lambda^2V\to L\otimes V)$. Wegen $\mathcal H(U_C^3)\subseteq C^3\subseteq\operatorname{im}\mathcal H$ ist $\operatorname{im}\mathcal H'=\operatorname{im}\mathcal H/C^3$, also $\operatorname{rk}\mathcal H'=h-3$.

**hergeleitet ((R3)).** Ein Kerntupel $(v_1,v_2,v_3)$ von $\mathcal H'$ erfüllt $f'_1v_1=f'_3v_3$ und $f'_1v_2=-f'_2v_3$. Also liegt $v_3$ im Kern der gestapelten Abbildung, und $v_1,v_2$ sind durch $v_3$ festgelegt. Daraus folgt $\dim\ker\mathcal H'\le p-\tau$ und $h-3\ge2p+\tau$. Die untere Schranke $q\le r_2+r_3$ gilt mit den Rängen $r_i$ von $f'_i\bmod I'_1$. Bei generischer Basis ist $r_2=r_3=d_0$. Die Nachrechnung in §8 bestätigt, dass bei allen sechs Profilen $\lceil(l-\rho)/2\rceil=l-2\rho+3$ gilt.

**hergeleitet (Gleichzeitigkeit der generischen Wahlen).** Es werden endlich viele nichtleere Zariski-offene Bedingungen an Basen oder Paare in $V$ gestellt. Ihr Schnitt ist nichtleer. Die Sonderwahlen, nämlich $x_3$ in §2.2 und die injektive Richtung in §2.7, dienen nur basisunabhängigen Aussagen ($C\otimes V\subseteq\operatorname{im}\mathcal H$ bzw. $\dim\mathcal S_i$). Sie müssen daher nicht mit der generischen Basis übereinstimmen.

## 3. Prüfpunkt 3: (DM) (§2.3)

**Erste Lücke: keine.**

**hergeleitet ($M\mathcal K\cap AP=MP$).** Sei $e=k_0+q_1k_1+q_2k_2\in AP$ mit $k_i\in\mathcal K$. Der Tensor $1\otimes[k_0]+q_1\otimes[k_1]+q_2\otimes[k_2]\in A\otimes(\mathcal K/P)$ geht auf $[e]=0\in A\mathcal K/AP$. Nach der zweiten Sättigung ist er null. Da $1,q_1,q_2$ in $A$ linear unabhängig sind, folgt $k_i\in P$. Die Umkehrung ist klar. Das Bild von $M\otimes(\mathcal K/P)$ ist $(M\mathcal K+AP)/AP$. Es hat wegen der Injektivität die Dimension $3\lambda$. Bei $\lambda=0$, also $(6,12,16,1,2)$, gilt $\mathcal K=P$, und beide Aussagen sind trivial.

**hergeleitet ($AP/MP\cong L/(I_1+I_2)$).** $MP/P=\Theta(L\oplus L\oplus0)$, und nach der ersten Sättigung ist $AP/P=L^3/\operatorname{im}\mathcal H$. Also ist $AP/MP=L^3/(\operatorname{im}\mathcal H+L\oplus L\oplus0)\cong L/\operatorname{pr}_3\operatorname{im}\mathcal H$. Die dritte Komponente $-f_1v_2-f_2v_3$ durchläuft genau $I_1+I_2$. Die Zuordnung der Komponenten zu $q_1,q_2,q_3$ stimmt mit Moonshot §3.1 überein.

**hergeleitet (Bilanz).** $\dim M\mathcal K=\dim MP+3\lambda=\dim AP-(l-\rho-d_0)+3\lambda$ und $\dim A\mathcal K=\dim AP+4\lambda$. Also ist $d_M=62-\dim M\mathcal K=\dim D^\vee+\lambda+(l-\rho-d_0)=20+l-\rho-d_0=17+\rho$. Für alle sechs Profile nachgerechnet (§8). Der Übergang von $A$ auf $M$ ist in beiden Budgets exakt: Im zweiten Budget fällt genau der Summand $q_3\otimes(\mathcal K/P)$ weg, im ersten genau die Information $L/(I_1+I_2)$.

## 4. Prüfpunkt 4: (PW\*), (E0), (E1) (§2.4)

**Erste Lücke: keine.**

**hergeleitet ($B_*$).** Aus $\Theta(c,0,0)=\Theta(0,c,0)=\Theta(0,0,c)=0$ für $c\in C$ folgt $q_ig\in P$, also $Ag\subseteq P$. Damit gilt $B+Fg\subseteq B_*=(P:A)\subseteq P\subseteq\mathcal K$, und $g\notin B$.

**hergeleitet ((PW\*)).** Die Paarung $\mathcal K/B_*\times B_*^\perp/\mathcal N\to F$ ist wohldefiniert und perfekt, denn $(\mathcal K/B_*)^*=B_*^\perp/\mathcal K^\perp$ und $\mathcal K^\perp=\mathcal N$. Beide Räume haben Dimension $22-\dim B_*$. Die erste gestapelte Abbildung landet in $\mathcal K$, weil $q_iB_*\subseteq P$. Die zweite landet in $B_*^\perp$, weil $\langle q_in,t\rangle=\langle n,q_it\rangle$ und $q_it\in\mathcal K=\mathcal N^\perp$. Die Kerne sind $Z_M=(B_*:M)$ bzw. $(\mathcal N:M)$, denn wegen $1\in M$ liegen beide Konduktoren automatisch in $B_*$ bzw. $\mathcal N$. Die Kreuzpaarung auf $J^2\times(J^\vee)^2$ ist perfekt, und der Wert auf den Bildern ist $\langle q_1q_2t,n\rangle-\langle q_1q_2t,n\rangle=0$. Daraus folgt
$$(\dim B_*-z_M)+(40-d_M)\le2(22-\dim B_*),\qquad d_M+z_M\ge3\dim B_*-4=26+3c_*.$$
In Charakteristik zwei ist das Minuszeichen ein Plus. Die Bilder bleiben trotzdem orthogonal. Peng–Wu wird für diese Ungleichung nicht gebraucht.

**hergeleitet ((E0)).** $Z_x\cap B$ ist das Urbild von $B_*/B\subseteq L$ unter $y\mapsto q_xb(y)\bmod B$. Diese Abbildung hat Rang $\rho$. Also gilt $\dim(Z_x\cap B)\le10-\rho+c_*$ und $\dim Z_x\le10-\rho+2c_*$. Mit $d_M=17+\rho$ folgt $c_*\le1$, also $c_*=1$, und in allen Schritten Gleichheit: $z_M=\dim Z_{x_1}=n=12-\rho$. Hier wird (SN) nicht benutzt.

**hergeleitet ((E1)).** Die Gleichheitskette gilt für jedes Paar $(x,w)$ in der offenen Menge $\Omega\subseteq V\times V$, auf der $\operatorname{rk}f_x=\operatorname{rk}f_w=\rho$ und $\dim(I_x+I_w)=\rho+d_0$ gelten. $\Omega$ ist nichtleer, weil der generische Rang das Maximum ist. Nach (R3) kann ihn kein Paar mit injektivem $f'_x$ überschreiten (Präzisierung 5). Auf $\Omega$ gilt $Z_x=Z_x\cap Z_w=Z_w$. Für $x$ in einer nichtleeren offenen Menge ist die Faser $\{w:(x,w)\in\Omega\}$ nichtleer und offen. $\{w\in X:q_wt\in E_0\}$ ist ein Untervektorraum, der eine nichtleere offene Menge enthält. Er ist daher ganz $X$. Also gilt $Z_x\subseteq(E_0:A)\subseteq Z_x$.

**hergeleitet ($E_0/E_1\cong U'$).** $E_1\cap B=Z_x\cap B$ ist das Urbild von $C$ unter $f_x$. Nach §2.2 ist $\{v\in U:f_x(v)\in C\}=U_C$ für generisches $x$, also $E_1\cap B=b(\pi^{-1}U_C)$ mit Dimension $11-\rho=n-1$. Da $B$ in $E_0$ Kodimension eins hat und $E_1\not\subseteq B$, ist $E_0=B+E_1$ und $E_0/E_1\cong B/(B\cap E_1)\cong U/U_C=U'$. Weiter ist $P/E_0=L/C=L'$. Für $t=b(y)$ ist $[q_jt]=f_j([y])\bmod C=f'_j[y]$. Die Sterne auf $V_1\to V_0$ sind also genau die $f'_j$. (SN) wird in §2.4 an keiner Stelle benutzt, auch nicht für $g$ oder für $E_1$.

## 5. Prüfpunkt 5: (KR), (KQ), (W2), Iteration (§§2.5–2.7, 2.9)

**Erste Lücke: keine.**

**hergeleitet (Indizes).** $E_{-1}=P$, $E_{i+1}=(E_i:A)\subseteq E_i$ und $AE_{i+1}\subseteq E_i$. $V_i=E_{i-1}/E_i$, und $g_{j,i}:V_i\to V_{i-1}$ ist für $i\ge1$ wohldefiniert. Der gemeinsame Kern ist null, die Bildsumme ist $AE_{i-1}/E_{i-1}$. Für $t\in E_i$ liegt $G_k(t)=q_kt\bmod E_i$ in $V_i$, und $g_{j,i}G_k(t)=[q_jq_kt]\in V_{i-1}$ ist symmetrisch in $j,k$. Der gemeinsame Kern der $G_j$ ist $E_{i+1}$. Also gilt (KQ). Die Umordnung $(G_1,G_2,G_3)\mapsto(G_3,-G_2,G_1)$ bildet die Lösungen von (KR) genau auf $\ker\mathcal H(g_{1,i},g_{2,i},g_{3,i})$ ab. Durch Einsetzen erhält man die drei Komponenten $g_2G_3-g_3G_2$, $g_3G_1-g_1G_3$, $g_1G_2-g_2G_1$. Bei injektivem $g_1$ bestimmt $G_1$ das Tupel. Liegt ein Bild außerhalb von $\operatorname{im}g_1$, liegt $G_1$ in einem echten Unterraum.

**hergeleitet ((W)).** Der Induktionsbeweis stimmt: Induktion über $\dim A$ bei festem $B'$. Die Hyperebene $A_0$ der an der Koordinate $e$ verschwindenden Elemente erbt die Nullteilerfreiheit der Paare. $A_0B'$ liegt im Kern der Auswertung an $e$, $AB'$ nicht. Der Anfang $\dim A=1$ ist die Injektivität der Multiplikation. Anders als beim Satz von Hopf braucht man keinen algebraisch abgeschlossenen Körper, weil das Produkt koordinatenweise ist (Präzisierung 8). (SN) wird nur für $B'\subseteq B$ benutzt.

**hergeleitet ((W2), Gleichheitsfall).** Für $i\ge0$ liegt $E_{i+1}$ in $E_0$. Also gilt $\dim(E_{i+1}\cap B)\ge d-1\ge1$ bei $d\ge2$. Bei $\dim E_i=d+2$ erzwingt (W) $\dim(E_{i+1}\cap B)=d-1$ und $A(E_{i+1}\cap B)=E_i$, also $AE_{i+1}=E_i$.

**hergeleitet (Iteration).** Die Mindestdimension zwei ist bei jedem Einsatz von (W2) eingehalten:
- $i=1$: $\dim E_2\ge n-\kappa\ge4$.
- $i=2$: $\dim E_3\ge n-4\ge2$, wegen $n\ge6$. Im Widerspruchszweig gilt sogar $\ge n-3\ge3$.
- $i=3$ bei $(4,6,10,1,4)$: $\dim E_4\ge2$.

Die Rang-eins-Beobachtung stimmt: Jede nichtnulle Abbildung teilt mit der ersten einen Faktor. Gibt es eine, die nur den Bildfaktor teilt, und eine, die nur den Funktionalfaktor teilt, so hat deren Summe Rang zwei. Auf dem zweidimensionalen $V_2$ bzw. $V_3$ schließen gemeinsamer Kern null und eine Bildsumme der Dimension zwei beide Ausnahmefälle aus. Also gibt es eine injektive Richtung. Bei $i=3$ gilt $AE_2/E_2=E_1/E_2$ wegen $AE_2=E_1$ aus (E2). Die Ketten $11,8,6,4,2$ / $11,7,5,3$ / $11,6,4,2$ habe ich nachgerechnet (§8).

**hergeleitet (§2.9).**
- $(6,12)$: $A^2b\subseteq AE_2\subseteq E_1$ mit $\dim E_1=6<7$.
- $(5,9)$: (K7) erzwingt $A^2b=E_1$ für jedes nichtnulle $b$ des zweidimensionalen Raums $E_3\cap B$. Ein $b$ mit $b_e=0$ an einer Koordinate $e$, an der $E_1$ nicht verschwindet, ergibt einen Widerspruch.
- $(4,6)$: $A^2b\subseteq AE_3\subseteq E_2$ mit $\dim E_2=6<7$.

## 6. Prüfpunkt 6: (K7) (§2.8)

**Erste Lücke: keine.**

**übernommen (Quelle: Schlupf-zwei-Gegenlesung §4.1).** Mirandola–Zémor, Theorem 3.3: Für nichtnulle $S,T\subseteq K^n$ gilt $\dim ST\ge\dim S+\dim T-\dim\operatorname{St}(ST)$, mit $\operatorname{St}$ in $K^n$, über jedem Körper. Der Fall eines unendlichen Körpers braucht weder Charakteristik- noch Separabilitätsannahmen.

**hergeleitet.** Angewandt wird der Satz in $F^S$ mit $n=|S|$ und in $F^I$, also in endlichen Produkten von $F$, mit $U=V=A_S$ bzw. $A_I$. Beide sind nichtnull, weil $1_S\in A_S$ bzw. $1_I\in A_I$. Nichtreduzierte Algebren kommen nicht vor. Die Restriktion $A\to A_S$ ist nach (SN) injektiv, weil $ab=0$ bei $a|_S=0$. Multiplikation mit $b$ ist auf $F^S$ injektiv und bildet $T$ auf $A^2b$ ab. $\operatorname{St}(T)$ ist eine unitale Teilalgebra von $F^S$. Über unendlichem $F$ ist sie die Algebra der auf einer Partition konstanten Funktionen, mit $\dim\ge2$, also mindestens zwei Blöcken. Wegen $1_I\in\operatorname{St}(T)$ gilt $T=\bigoplus_I1_IT$ mit $1_IT=A_I^2$.

**hergeleitet (Nullfortsetzung).** Ist $xT_I\subseteq T_I$ mit $x\in F^I$, dann gilt für $x'=x\oplus0$ die Inklusion $x'T=xT_I\subseteq T$. Also liegt $x'$ in $\operatorname{St}(T)$ und ist auf den Blöcken konstant. Da $x'$ auf $I$ getragen ist, folgt $x'\in F1_I$. Kneser auf dem Block ergibt $\dim T_I\ge2\dim A_I-1$.

**hergeleitet (die beiden Schnitte mit $B$).** $bT_I\subseteq bT=A^2b\subseteq E_0$, und $\dim bT_I=\dim T_I$. Bei $\dim T_I\ge2$ hat $bT_I\cap B$ wegen $\dim E_0/B=1$ positive Dimension. Ein nichtnulles $b'$ darin ist auf $I$ getragen. $\dim A_I\le3$ liefert ein nichtnulles $a$ mit $a|_I=0$, also $ab'=0$. Bei lauter eindimensionalen Blöcken ist $\dim A_I=1$. Zwei Blöcke geben einen zweidimensionalen Raum $bT_I\oplus bT_J\subseteq E_0$. Er trifft $B$ in einem nichtnullen $b''$ mit Träger in $I\cup J$, und $\operatorname{rk}A|_{I\cup J}\le2<4$. Beide Schnitte brauchen nur $\dim E_0/B=1$ und (SN) auf $A\times B$. Eine Ausnahme für bestimmte Körper oder Charakteristiken gibt es nicht, weil $F$ unendlich ist.

## 7. Prüfpunkt 7: das Einkernprofil (5,10,14,1,4) (§3)

**Erste Lücke: keine.**

**hergeleitet ((SL)).** Bei $j=1$, $\delta=1$ hat der Kernerzeuger $v_x$ als Abbildung $V\to L$ Rang eins und verschwindet an $x$. Also ist $v_x=\phi_x\otimes c_x$ mit $\phi_x(x)=0$. Die Auswertung an einem generischen $w$ mit $\phi_{x_i}(w)\ne0$ ist auf $S_0$ und auf $S\cap(V^*\otimes C')$ surjektiv nach $C'$, jeweils mit Kern $N_w$. Beide Räume haben also Dimension $c+1$ und sind gleich.

**hergeleitet (Irreduzibilität).** Der Schluss stimmt. Ich schlage eine direkte Fassung vor (Präzisierung 6): Auf einer nichtleeren offenen Menge $\Omega\subseteq V$ ist $v_x$ durch Minoren gegeben, also durch Polynome in $x$. Seine Koordinaten $\gamma_i(x)$ in der Basis $p_i\otimes d_i$ sind dann rational in $x$. Verschwände für jedes $x\in\Omega(F)$ eine Koordinate, dann wäre $\prod_i\gamma_i$ auf der dichten Menge $\Omega(F)$ null, also das Nullpolynom. Dann wäre ein $\gamma_i\equiv0$, und alle $v_x$ lägen in einer Hyperebene von $S_0$. Das widerspricht dem Spann.

**hergeleitet (Sylvester).** $\phi_x\otimes c_x=P\operatorname{diag}(\alpha)D^{\mathsf T}$, und $\operatorname{diag}(\alpha)$ ist wegen $\alpha_i\ne0$ invertierbar. Also ist $\operatorname{rk}(\operatorname{diag}(\alpha)D^{\mathsf T})=\dim\langle d_i\rangle$, und Sylvester ergibt $1\ge\dim\langle p_i\rangle+\dim\langle d_i\rangle-(c+1)$. Die Faktoren jedes nichtnullen reinen Tensors in $\langle p_i\rangle\otimes\langle d_i\rangle$ liegen in den beiden Spannen. Daraus folgen $\langle d_i\rangle=C'$ und $\langle p_i\rangle=\langle\phi_x\rangle$, und die Basis besteht selbst aus Kerntensoren. Also ist $\dim V_0^*\le2$. $\dim V_0^*=1$ ist ausgeschlossen, weil sonst $\phi(x)=0$ für generisches $x$ gälte. Der Schluss auf $c\le2$, nämlich $5=\dim L'/I'_1\le2\dim U'=2(5-c)$, stimmt (§8).

**hergeleitet (§3.2, $c=2$).** Aus $\operatorname{rk}(f'_2\bmod I'_1)+\operatorname{rk}(f'_3\bmod I'_1)\ge5$ bei $\dim U'=3$ folgt, dass einer der beiden Ränge drei ist. Also ist die gestapelte Abbildung injektiv und $\ker\mathcal H'=0$, unabhängig von (H′). Für $y\in D$ ist $Ab(y)\subseteq B$ und $f_iG_k(y)=[q_iq_kb(y)]=f_kG_i(y)$. Modulo $U_C$, $C'$ liegt das Tupel im Lösungsraum, und der ist $\cong\ker\mathcal H'=0$. Also ist $G_x(y)\in U_C$ für alle $x$, denn $G$ ist linear in $x$ und $G_{x_0}=0$. Mit $f_{w_0}(U_C)=0$ folgt $f_xG_{w_0}(y)=f_{w_0}G_x(y)=0$ für alle $x$. Da der gemeinsame Kern der Sterne auf $U$ null ist, folgt $G_{w_0}=0$, also $q_{w_0}b(D)\subseteq b(D)$. Das gilt für jede Hebung von $w_0$. $q_{w_0}-\mu$ ist nichtnull, weil $w_0\notin Fx_0$ und $x\mapsto q_x$ nach (SN) injektiv ist. Der Eigenvektor $b_0$ liegt in $b(D)\subseteq B$. (SN) wird also nur in $A\times B$ benutzt. Die Erweiterung zum algebraischen Abschluss ist zulässig (Schlupf zwei §1), aber unnötig (Präzisierung 2).

**hergeleitet (§3.3, $c=1$).** $S_0\subseteq V_0^*\otimes C$, und beide Räume haben Dimension zwei. Also ist $U_C=V_0^*\otimes C=S\cap(V^*\otimes C)$ mit $\dim U_C=2=j+1$, $N_x\subseteq U_C$ und $f_x(U_C)=C$. Damit gelten alle Voraussetzungen von §2.2. Für §2.4 wird zusätzlich $\{v:f_x(v)\in C\}=U_C$ gebraucht, und das liefert dasselbe Urbildargument. $\dim\mathcal S_1=3\cdot4-11=1$, also $\dim E_2\ge6>5$. Das ist ein Widerspruch zu (W2).

## 8. Nachrechnung: Tabelle §2.6, (R3), (DM)

**hergeleitet.** Ein Rechenblock, Python 3, Ganzzahlarithmetik, Laufzeit unter einer Sekunde. Skript im Anhang. Es rechnet für jedes Profil:
- $k_U,j$ und den Schlupf;
- $\dim D^\vee$ aus (AK) und $\lambda$;
- die beiden Grenzen in (R3);
- $d_M$ auf zwei Wegen: als $\dim D^\vee+\lambda+(l-\rho-d_0)$ und als $62-\dim M\mathcal K$ mit $\dim M\mathcal K=\dim AP-(l-\rho-d_0)+3\lambda$;
- die zulässigen $c_*$ in (PW\*), dazu $n$ und $\kappa$;
- die erzwungene Kette.

```text
rho l h dl s | kU j | slack | dimDv lam | R3: lo up d0 | dM(formula) dM=17+rho | cstar n kappa | verdict
(4, 6, 10, 1, 4) | 6 2 | 2 | 14 6 | 1 1 1 | 21 21 | 1 8 2 | K7 against dim E2=6 | chain [11, 8, 6, 4, 2]
(4, 7, 11, 1, 4) | 6 2 | 2 | 15 5 | 2 2 2 | 21 21 | 1 8 1 | contradiction at E2 (kappa=1) | chain [11, 8]
(5, 9, 13, 1, 3) | 7 2 | 2 | 17 3 | 2 2 2 | 22 22 | 1 7 2 | K7 forces A^2b=E1 for a 2-dim family; coordinate argument | chain [11, 7, 5, 3]
(5, 10, 14, 1, 3) | 7 2 | 2 | 18 2 | 3 3 3 | 22 22 | 1 7 1 | contradiction at E2 (kappa=1) | chain [11, 7]
(5, 10, 14, 1, 4) | 6 1 | 2 | 18 2 | 3 3 3 | 22 22 | 1 7 1 | contradiction at E2 (kappa=1) | chain [11, 7]
(6, 12, 16, 1, 2) | 8 2 | 2 | 20 0 | 3 3 3 | 23 23 | 1 6 2 | K7 against dim E1=6 | chain [11, 6, 4, 2]
sec 3.1 admissible c: [1, 2]
sec 3.3 dim S_1 = 1  E2 >= 6  W2 allows E2 <= 5
```

**hergeleitet.** Die Spalten $j$, $l-\rho$, $d_0$, $d_M$, $n$ und $\kappa$ stimmen in allen sechs Zeilen mit der Tabelle in §2.6 überein. In (R3) fallen bei allen sechs Profilen untere und obere Grenze zusammen. (DM) ergibt auf beiden Wegen $17+\rho$. (PW\*) lässt nur $c_*=1$ zu, mit Gleichheit $d_M+n=29$. Die Zeile für $j=1$ gilt, wie der Bericht sagt, erst nach §3.3.

## 9. Übernommene Eingänge, nicht erneut hergeleitet

**übernommen (Quellen wie angegeben).**
- Normalform, (B4), $P\subseteq\mathcal K$, Surjektivität von $\widehat W$ und (SN) über $F$ (Moonshot §§2–3; Schlupf zwei §1; Schlupf-zwei-Gegenlesung §8).
- (KW), (AK), (SB) mit den Definitionen von $\eta_1,\eta_2$ (Moonshot §3; DS-Gegenlesung §0).
- Die Profilwerte der sechs Fünftupel mit $\Delta=2$, $\eta_1=\eta_2=0$ (Schlupf zwei und Rest14 mit ihren Gegenlesungen).
- Der lineare Kneser-Satz, Mirandola–Zémor Theorem 3.3 (Schlupf-zwei-Gegenlesung §4.1).
- Der 238er-Filter aus Moonshot §5. Er ist nicht gegengelesen, und die Aussage „238 von 238“ hängt von ihm ab.

## 10. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. **§1, „Zur Reichweite von (SN)“.** Der Absatz ist eine Skizze, die ich nicht nachgeprüft habe. Er wird nicht gebraucht. (SN) über $F$ ist Eingang der Normalform, und mit Präzisierung 2 braucht der Bericht keine Erweiterung. Der Absatz sollte als Bemerkung stehen oder gestrichen werden.
2. **§3.2, Eigenvektor ohne Erweiterung.** Multiplikation mit $q_{w_0}$ ist auf $F^{62}$ diagonal mit Eigenwerten in $F$. Ihr Minimalpolynom $\prod_\mu(T-\mu)$ über die verschiedenen Koordinatenwerte zerfällt über $F$ in verschiedene Linearfaktoren. Die Einschränkung auf den invarianten Raum $b(D)\ne0$ ist deshalb über $F$ diagonalisierbar. Ein Eigenvektor $b_0\in b(D)$ mit $\mu\in F$ existiert also schon über $F$.
3. **§2.2.** Ausdrücklich sagen: $f_x(U_C)\subseteq C$ gilt für **jedes** $x$, weil $U_C\subseteq V^*\otimes C$. Erst das macht $f'_x$ und $\mathcal H'$ wohldefiniert. Die Auswertungsfunktionale spannen $U_C^*$ auf, mit Dimension $j+1$.
4. **§2.2, Wahl von $x_3$.** Ist $f_3|_{U_C}$ ein nichtnulles Vielfaches von $f_1|_{U_C}$, ersetze $x_3$ durch $x_3+x_2$. $C^3\subseteq\operatorname{im}\mathcal H$ basisfrei als $C\otimes V\subseteq\operatorname{im}\mathcal H$ schreiben.
5. **§2.4, generische Paare.** Die offene Menge $\Omega\subseteq V\times V$ nennen: $\operatorname{rk}f_x=\operatorname{rk}f_w=\rho$ und $\dim(I_x+I_w)=\rho+d_0$. $\rho+d_0$ ist dort maximal, nach Halbstetigkeit und weil (R3) für jede Basis mit injektivem $f'_1$ gilt. Der Faserschluss lautet: Für $x$ in einer nichtleeren offenen Menge ist $\{w:(x,w)\in\Omega\}$ nichtleer und offen.
6. **§3.1, Irreduzibilität.** Durch das Produktargument aus §7 oben ersetzen, also $\prod_i\gamma_i\equiv0$ und einen Faktor $\gamma_i\equiv0$. Das vermeidet den Umweg über Zariski-Abschluss und Vereinigungen von Hyperebenen.
7. **§2.7.** Die Feststellung $\dim(AE_1/E_1)=2$ wird später nicht benutzt. In §2.9 stützt sich $(4,6,10,1,4)$ auf $AE_2=E_1$ aus (E2). Sie kann als Bemerkung stehen.
8. **§2.5, (W).** Dazuschreiben, dass die Schranke wegen des koordinatenweisen Produkts über jedem Körper gilt. Für allgemeine nichtsinguläre Bilinearformen (Hopf) wäre ein algebraisch abgeschlossener Körper nötig.
9. **§2.4, (PW\*).** Die Ungleichung ist dort vollständig hergeleitet. Der Verweis auf Peng–Wu ist eine Herkunftsangabe, kein Beweiseingang. Der Text sollte das so sagen, denn die Abschnittsnummer bei Peng–Wu ließ sich nach §1 des Berichts nicht zuordnen.
10. **§0 und §1, Lesestand.** Der Bericht nennt `9933ab9`. Der Bericht selbst liegt an `b833d16` und `7cd294b` als Blob `dbe69dba`, Moonshot als `e793f4ea`.

**offen.** Nicht Gegenstand dieser Lesung waren:
- der 238er-Filter und die Mehrkernschranken (Prüfpunkt 8 des Berichts);
- die Vorstufen Schlupf zwei, Rest14 und $\Delta=2$;
- die Profile außerhalb der Auftragsliste.

Eine unbedingte Aussage über $R_K(\langle4,2,10\rangle)\ge63$ folgt aus dieser Lesung nicht.

## Anhang: Skript

Aufruf: `python3 -I rest6.py`.

```python
# Recompute the integer bookkeeping of chatgpt-4210-rest6-kopplung.md, sections 2.2-2.9 and 3.
# Only integers; the inequalities are exactly those stated (and re-derived) in the review.
from math import ceil
PROF=[(4,6,10,1,4),(4,7,11,1,4),(5,9,13,1,3),(5,10,14,1,3),(5,10,14,1,4),(6,12,16,1,2)]
m,e,r=10,2,62
print("rho l h dl s | kU j | slack | dimDv lam | R3: lo up d0 | dM(formula) dM=17+rho | cstar n kappa | verdict")
for (rho,l,h,dl,s) in PROF:
    kU=10-s; j=kU-rho
    slack=3*e+l-h                     # upsilon; with Delta=2 this forces eta1=eta2=0
    dimAK=5*m+4*e-h                   # (AK) with eta1=eta2=0
    dimDv=r-dimAK                     # = 10+l-Delta
    assert dimDv==8+l
    lam=m+e-l
    assert lam==(r-m*4)-(m+l)         # dim K - dim P = 22-(10+l)
    # (R3): ceil((l-rho)/2) <= d0 <= tau <= (h-3)-2(rho-1)
    lo=ceil((l-rho)/2); up=(h-3)-2*(rho-1)
    assert up==l-2*rho+3
    d0=lo if lo==up else None
    # (DM): dM = dim Dv + lam + dim(AP/MP),  dim(AP/MP) = l - (rho+d0)
    dM=dimDv+lam+(l-rho-d0)
    # also directly: dim AP = m+l+3l-h, dim MP = dim AP - (l-rho-d0), dim MK = dim MP + 3 lam
    dimAP=m+l+(3*l-h); dimMP=dimAP-(l-rho-d0); dimMK=dimMP+3*lam
    assert dM==r-dimMK==17+rho
    # (PW*): dM + zM >= 3*dim B* + 3*n*m - 2r with dim B* = 10 + c ;  zM <= 10-rho+2c
    cs=[c for c in range(1,13) if dM+(10-rho+2*c) >= 3*(10+c)+3*4*m-2*r]
    assert cs==[1]
    n=12-rho
    assert dM+n==3*11+120-124        # equality in (PW*)
    kappa=3*rho-h
    # chain E1=n, E2>=n-kappa (R2), (W2): E_{i+1}<=E_i-2 whenever E_{i+1}>=2
    E=[11,n]
    verdict=None
    E2lo=n-kappa
    if E2lo>=2 and E2lo>E[1]-2:
        verdict="contradiction at E2 (kappa=%d)"%kappa
    else:
        E2=E[1]-2; assert E2lo==E2; E.append(E2)
        # i=2: dim S_2 <= 2 -> E3 >= E2-2 ; W2 -> E3 <= E2-2
        E3=E2-2; assert E3>=2; E.append(E3)
        if rho==6:
            # b in E3 cap B (dim E3-1=1), A^2 b in E1, dim E1=n=6 < 7 (K7)
            assert E3-1>=1 and E[1]<7; verdict="K7 against dim E1=%d"%E[1]
        elif rho==5:
            assert E3-1==2 and E[1]==7; verdict="K7 forces A^2b=E1 for a 2-dim family; coordinate argument"
        elif rho==4:
            E4=E3-2; assert E4>=2; E.append(E4)
            assert E4-1>=1 and E2<7; verdict="K7 against dim E2=%d"%E2
    print((rho,l,h,dl,s),"|",kU,j,"|",slack,"|",dimDv,lam,"|",lo,up,d0,"|",dM,17+rho,"|",cs[0],n,kappa,"|",verdict,"| chain",E)
# section 3.1, profile (5,10,14,1,4): dim U'=5-c, dim L'/I'_1 = 5, need 5 <= 2(5-c)
print("sec 3.1 admissible c:",[c for c in range(1,6) if 5<=2*(5-c)])
# section 3.3: c=1 -> U_C dim 2 = j+1, p=rho-1=4, rk H' = h-3 = 11, dim S_1 = 3p - 11
print("sec 3.3 dim S_1 =",3*4-11, " E2 >=",7-(3*4-11)," W2 allows E2 <=",7-2)
```
