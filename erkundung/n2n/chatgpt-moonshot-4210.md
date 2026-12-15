Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot 4210: Der Dualspalt ist durch den Yang-Schlupf beschränkt

## 0. Ergebnis zuerst

**hergeleitet — TEILERGEBNIS (neue allgemeine Ungleichung).** Für jede echte Zerlegung von $\langle4,2,m\rangle$ der Länge $r=6m+e$, insbesondere $e=2$, gilt in der generischen Normalform, ohne Veronese-Annahme:

$$\boxed{0\le \dim H^\vee-\dim D^\vee\le \upsilon:=3e+l-h.}\tag{DS}$$

Hier sind $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M\widehat W)$, $M(x\otimes y)=q_x b(y)$ und $\mathcal K=\ker\widehat W$. Der Raum $H^\vee$ hat Dimension $m+l$. Genauer gibt es die exakte Schlupfzerlegung

$$\boxed{\upsilon=(\dim H^\vee-\dim D^\vee)+\eta_1+\eta_2,\qquad \eta_1,\eta_2\ge0.}\tag{SB}$$

Die beiden neuen Defekte messen den Verlust beim Aufmultiplizieren des Produktcodes bzw. der Zusatzdimensionen des Ausgabekerns. Der Beweis verbindet den Stern-Koszul-Rang $h$ mit dem modellfreien Nennerargument aus Astra §2. Damit ist die in der Vorarbeit §4 fehlende kleine Dualspaltschranke für die Profile mit $h\ge l+5$ tatsächlich bewiesen, nicht nur vermutet.

**hergeleitet.** Von den 238 numerisch verbleibenden Profilen für $r=62,D_0=0$ haben 139 den Schlupf $\upsilon=0$, 75 den Schlupf $\upsilon=1$, 24 den Schlupf $\upsilon=2$. Somit haben **214 von 238** einen Dualspalt von höchstens eins. Für die 139 gesättigten Profile ist darüber hinaus der Produktsyzygienraum $\ker M_z\subset X\otimes Y$ über dem Konstantenkörper definiert: $\ker M_z=\ker M_w$ an zwei unabhängigen generischen Schnitten. Der entsprechende Rahmenwechsel ist hier kein angenommener Veronese-Rahmen. Für Schlupf eins erhält man im stabilen Fall Rang höchstens eins für den Wechsel der Produktsyzygien; im nichtstabilen Fall höchstens eine Ausnahmegerade der linken Punkte.

**offen — KEIN NEUER AUSSCHLUSS EINER LÄNGE 62; KEINE NEUE ZERLEGUNG.** Die 214 Profile sind nicht ausgeschlossen. Auch die 24 Profile mit Schlupf zwei sind offen. Keine vollständige neue Profilklasse ist ausgeschlossen. Die alte Aussage über $D_0\ne0$ wird aus der Vorarbeit übernommen. Das Teilergebnis dieses Auftrags ist (DS)/(SB) sowie die daraus abgeleitete generische Zweitschnitt-Starrheit. Der exakte Rang bleibt unbekannt. Drei Ansätze, danach Abbruch (§6); kein Flip-Graph-Lauf und keine numerische Brent-Suche. Die neuen Beweise sind nicht unabhängig gegengelesen oder in Lean formalisiert.

**übernommen (Quelle: N4Large.lean und Literatur, §1).** Der bestverifizierte Literaturstand in dieser Recherche ist

$$62\le R_K(\langle4,2,10\rangle)\le64\quad(\operatorname{char}K\ne2),$$

und $62\le R_K\le65$ in Charakteristik zwei. Die 64 ist bereits bekannt; 64 ist daher über $\mathbb Q$ kein neuer Treffer. Eine bessere veröffentlichte Schranke für Charakteristik zwei habe ich nicht gefunden; das ist keine Vollständigkeitsbehauptung.

## 1. Lesestand, Quellen und Obergrenze

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand am 15.12.2026: [`82d2ea04d90b893e079d1b0da918b00162bd7b7c`](https://github.com/Justus42/matmul-rank-n2m/commit/82d2ea04d90b893e079d1b0da918b00162bd7b7c), Merge #1221. Alle Repo-Bezüge in diesem Bericht sind auf diesen Stand zu beziehen. Nur lesender Zugriff.

**übernommen (Quelle: Repo).** Eingänge: [Länge 6m+2, m=10](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/chatgpt-laenge-6m2-m10.md), insbesondere §§1–4 und Profilfilter §2; [Astra Grad zwei](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/grad-zwei-astra/bericht.md), besonders §§1–4; [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/opus-gegenlesung-grad-zwei-astra.md), insbesondere §§0–3; [Fables Grundfragen §§2–3](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/fable-grundfragen.md); [n4-Beweisfassung §3](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/chatgpt-n4-beweisfassung.md); [Moonshot alle m, §§0–1](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/chatgpt-moonshot-n4-alle-m.md). Im Lean-Paket [N4Large.lean](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/lean/paket-n4/N4Large.lean) steht tatsächlich `theorem n4_rank_ge (K : Type u) [Field K] (m : ℕ) (hm : 10 ≤ m) : 6 * m + 2 ≤ tensorRank K 4 2 m`. Ich habe den Satztext gelesen, nicht selbst einen Lean-Build ausgeführt. Die bisherigen mathematischen Eingänge werden übernommen, nicht erneut vollständig bewiesen.

**übernommen (Quelle: externe Literatur).** Hopcroft–Kerr, *On Minimizing the Number of Multiplications Necessary for Matrix Multiplication*, SIAM J. Appl. Math. 20 (1971), 30–36, [DOI](https://doi.org/10.1137/0120004), liefert hier die klassische Obergrenze 65; die Formel $\lceil(3nm+\max(n,m))/2\rceil$ ergibt für 4 und 10 genau 65. Die ternäre 65er-Konstruktion wird zusätzlich in Perminovs Tabelle 5 aufgeführt (unten), also gibt es auch eine charakteristikunabhängige Obergrenze 65.

**übernommen (Quelle: Lille, AlphaEvolve).** Der konkrete [Lille-Eintrag 2×4×10](https://fmm.univ-lille.fr/2x4x10.html) führt **64** Produkte auf und nennt die Konstruktion $\langle1,1,2\rangle\otimes\langle2,4,5\rangle$. Der [32er-Eintrag](https://fmm.univ-lille.fr/2x4x5.html) verweist auf Novikov et al., *AlphaEvolve: A coding agent for scientific and algorithmic discovery*, Mai 2025, [arXiv:2506.13131](https://arxiv.org/abs/2506.13131), Tabelle 2 und Anhang A. [Leaps in Bounds](https://leapsinbounds.org/constants/matmul-rank-2-4-5/) hat dafür seit dem 11.12.2026 ein geprüftes Konstruktionszertifikat. Die [Zertifikatsdatei](https://github.com/daniel-munro/leaps-in-bounds/blob/main/certificates/matmul-rank/matmul-rank-2-4-5-upper-32.yml) enthält rationale Koeffizienten mit Nennern nur 1 oder 2. Zwei 32er-Blöcke für die beiden Fünferspaltenblöcke ergeben damit 64 über jedem Körper mit invertierbarer 2. Die Übertragung ist eine direkte Blockzerlegung und verlangt keine neue Suche. Die bestehende 32er-Konstruktion habe ich nicht nochmals unabhängig an allen Basispaaren nachgerechnet; ich beanspruche keinen neuen 64er-Fund.

**übernommen (Quelle: Flip-Graph-Literatur).** A. I. Perminov, *Fast Matrix Multiplication via Ternary Meta Flip Graphs*, [arXiv:2511.20317v2, Tabelle 5](https://arxiv.org/html/2511.20317v2), 29.11.2025, nennt ausdrücklich für (2,4,10) Bestwert 64 über $\mathbb Q$ und 65 mit ternären ganzzahligen Koeffizienten. Auch die Suche nach neueren Arbeiten (*Fast Matrix Multiplication in Small Formats*, [arXiv:2603.02398](https://arxiv.org/abs/2603.02398), sowie *Applying Reinforcement Learning to Fast Matrix Multiplication via Flip Graphs*, [arXiv:2612.14593](https://arxiv.org/abs/2612.14593)) ergab keinen Nachweis einer 62er- oder 63er-Zerlegung für dieses Format. Bei der erstgenannten neueren Arbeit war die HTML-Volltextfassung nicht abrufbar; ich habe Abstract und Suchtreffer geprüft, keine vollständige Prüfung aller Schemadateien vorgenommen. Daher: beste in dieser Runde belegte Obergrenze, nicht erschöpfende Literatur-Nichtexistenzbescheinigung.

## 2. Ansatz 1 — Rückkehrkern und ein zusätzlicher Defektfilter

**übernommen (Quelle: Vorarbeit §§1–2, n4-Beweisfassung §3, Fable §§2–3).** Arbeite über $F=k(z)$ nach nötigenfalls rein transzendenter Erweiterung des Konstantenkörpers $k/K$. Wähle $x_0\in X=k(z)^4$ konstant so, dass $u=a(x_0)$ überall eine Einheit ist. Setze $q_x=a(x)/u$, $A=q_X$ mit $1\in A$, $\mathcal B=b(Y)$, $Y=F^m$. Alle Raumprodukte sind Spannen komponentenweiser Produkte. In der links normierten Fassung schreibe $P=A\mathcal B$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$ und $Q=\mathcal K/\mathcal B$. Die Sternabbildungen $F_i$ entsprechen $y\mapsto q_{x_i}b(y)\bmod\mathcal B$. Wie zuvor: $D=\bigcap_i\ker F_i$, $s=\dim D$, $U=Y/D$, $k_U=m-s$, $f_i:U\to Q$, $\rho=\operatorname{rk}f_1$ generisch maximal, $N=\ker f_1\subset U$, $j=\dim N=k_U-\rho$, $\delta=\dim(f_2(N)+f_3(N))$. Der Index $k_U$ ersetzt das bisherige $k$ für die Quotientendimension, um ihn vom Konstantenkörper zu trennen. Weiter $I=\operatorname{im}f_1$, $l=\dim L$, $L=\sum_i\operatorname{im}f_i\subset Q$, $t=\operatorname{codim}_U M_*$, $M_*=\ker\bar f_2\cap\ker\bar f_3$ mit Balken modulo $I$. Der Rang $h$ ist der Rang von

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

**übernommen (Quelle: Vorarbeit §3 und Opus-Gegenlesung der Astra-Modellrechnung).** Bei $m=10$ muss $D_0=\{y\in D:E_y(X)\subset D\}=0$ gelten, relativ zur Brücke der Vorarbeit. Nicht mit Fables $D_0=D$ in seiner Schichtennotation verwechseln: dieser Bericht verwendet $D_0$ als **inneren** Rückkehrkern der n4-Beweisfassung. Für $y\in D$ sei $G_i(y)=E_y x_i\bmod D$. Es gilt $f_iG_j=f_jG_i$, $G_1(D)\subset M_*$ und $\bigcap_i\ker G_i=D_0$.

**hergeleitet.** Allgemeiner, mit $d=\dim D_0$, gilt die Abschätzung

$$\dim\ker G_1\le d+2j-\delta,$$

$$\boxed{s-d-2j+\delta\le\operatorname{rk}G_1\le k_U-t.}\tag{RG}$$

Beweis: Für $y\in\ker G_1$ liegen $G_2(y),G_3(y)$ nach Kopplung in $N$. Das Paar liegt im Kern von $N^2\to Q,(v,w)\mapsto f_2w-f_3v$. Diese Abbildung hat Bild $f_2(N)+f_3(N)$ von Dimension $\delta$, also Kernel der Dimension $2j-\delta$. Der Kern der Paarabbildung auf $\ker G_1$ ist genau $D_0$. Dies liefert die erste Ungleichung; die obere ist $G_1(D)\subset M_*$. Insbesondere bei $\delta=0$ ist $j=0$ und $\ker G_1=D_0$, wie in Fable §3.4. Keine Charakteristikbeschränkung.

**hergeleitet.** Im Zweig $D_0=0$ bedeutet (RG) $s-2j+\delta\le k_U-t$. Der vollständige ganzzahlige Test in §5 reproduziert 238 Profile und zeigt: (RG) eliminiert kein weiteres Fünftupel. Dieser Weg bleibt zu schwach. Er wird nicht weiter verfolgt; die Rückkehrabbildungen allein liefern hier keinen neuen Ausschluss.

## 3. Ansatz 2 — Koszul-Wachstum und exakte Dualspaltbilanz

### 3.1 Das fehlende obere Budget für $A\mathcal K$

**hergeleitet. Lemma.** Für eine beliebige echte Zerlegung in der obigen Normalform gilt

$$\boxed{\dim(AP/P)\le3l-h,\qquad \dim A^2\mathcal B\le m+4l-h.}\tag{KW}$$

Beweis: Identifiziere $L=P/\mathcal B$. Der Unterschied zwischen einem Element $v\in L$ und einer Hebung $\tilde v\in P$ liegt in $\mathcal B$. Weil $q_{x_i}\mathcal B\subset P$, ist die Abbildung

$$\Theta:L^3\longrightarrow AP/P,\quad (v_1,v_2,v_3)\longmapsto\sum_{i=1}^3 q_{x_i}\tilde v_i\bmod P$$

wohldefiniert. Sie ist surjektiv, weil $A=\langle 1,q_{x_1},q_{x_2},q_{x_3}\rangle$ und $P\subset AP$. Für $v_i\in U$ wähle Hebungen $y_i\in Y$. Dann ist $\Theta H(v_1,v_2,v_3)$ modulo $P$ gleich

$$q_1q_2 b(y_1)+q_1q_3 b(y_2)-q_2q_1 b(y_1)+q_2q_3 b(y_3)-q_3q_1 b(y_2)-q_3q_2 b(y_3)=0.$$

Hier $q_i=q_{x_i}$. Die Rechnung benutzt nur Kommutativität und gilt auch in Charakteristik zwei. Damit $\operatorname{im}H\subseteq\ker\Theta$. Rang-Nullität gibt $\dim(AP/P)\le3l-h$. Weil $\dim P=m+l$ und $AP=A^2\mathcal B$, folgt die zweite Behauptung. □

**hergeleitet.** Setze $\lambda=m+e-l=\dim(\mathcal K/P)$. Die Abbildung $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ durch Multiplikation ist wohldefiniert und surjektiv. Also

$$\boxed{\dim A\mathcal K\le m+4l-h+4\lambda=5m+4e-h.}\tag{AK}$$

Bei $m=10,e=2$ lautet dies $\dim A\mathcal K\le58-h$. Insbesondere ist für $h\ge l+5$ genau die frühere fehlende Abschätzung $\dim A\mathcal K\le53-l$ erreicht. Der Term $h$ wurde in der Vorarbeit §4 nicht in das Wachstum von $A^2\mathcal B$ eingebaut. Die Herleitung benötigt weder $D_0=0$ noch (V), auch keine Minimalität der Zerlegung. Im Grad-2-Profil $l=10,h=15$ liefert sie $43$, genau Astras bisheriges Quartikbudget.

### 3.2 Die zweite Familie schließt die Bilanz

**übernommen (Quelle: Vorarbeit §4, Astra §2).** Setze $c_x=\dot a(x)/u$, $d_y=\dot b(y)$, $M:X\otimes Y\to P,\ x\otimes y\mapsto q_x b(y)$. Die gemischten Brent-Identitäten lauten

$$\widehat W(q_xb(y))=0,\quad\widehat W(c_xb(y))=x\otimes y,\quad\widehat W(q_xd_y)=-x\otimes y,\quad\widehat W(c_xd_y)=0.\tag{B4}$$

Die Punkte sind Ableitungen der ursprünglichen linearen Pencils, nicht der übergebenen Argumente. Definiere $D^\vee=(A\mathcal K)^\perp$, $H^\vee=\operatorname{row}(M\widehat W)\subset F^r$, und $\mathcal L=\ker M\subset X\otimes Y$. Der obere Index $\vee$ unterscheidet die Dualräume von $D$ und $H$ in §2. Das modellfreie Nennerargument wird der Vollständigkeit halber erneut gegeben: Für $\zeta=\sum_i x_i\otimes y_i\in\mathcal L$ und generisches $v$ mit invertierbarem $q_v$ gilt

$$\sum_i(q_{x_i}/q_v)(c_v b(y_i)+q_v d_{y_i})=\sum_i q_{x_i}d_{y_i}.$$

Die Klammern liegen nach (B4) in $\mathcal K$, der Term $c_v/q_v$ mal $M\zeta$ verschwindet, und die Ausgabe rechts ist $-\zeta$. Somit $\mathcal K\subset (A\mathcal K)/q_v$ und $\ker(M\widehat W)\subset (A\mathcal K)/q_v$, weil Urbilder aller $\zeta\in\mathcal L$ enthalten sind. Dualisieren gibt $q_vD^\vee\subset H^\vee$. Solche $v$ spannen $X$, also

$$D^\vee\subset AD^\vee\subset H^\vee,\quad \dim H^\vee=m+l.\tag{N}$$

Hier geht die zweite Familie tatsächlich ein, insbesondere beide gemischten Gleichungen; das statische Polynommodell ohne $\widehat W,c,d$ rechtfertigt (N) nicht. Die vierte Gleichung ist für diese konkrete Inklusion nicht nötig.

**hergeleitet.** Definiere die nichtnegativen Defekte

$$\eta_1=3l-h-\dim(AP/P),\qquad\eta_2=4\lambda-\dim(A\mathcal K/AP).$$

Mit $\Delta=\dim H^\vee-\dim D^\vee$ und $r=6m+e$ gilt

$$\begin{aligned}
\dim A\mathcal K &=m+l+(3l-h-\eta_1)+(4\lambda-\eta_2)\\
&=5m+4e-h-\eta_1-\eta_2,\\
\Delta&=m+l-r+\dim A\mathcal K\\
&=3e+l-h-\eta_1-\eta_2.
\end{aligned}$$

Wegen (N) ist $\Delta\ge0$. Damit (DS) und (SB). □

**hergeleitet.** Bei $\upsilon=0$ sind beide Multiplikationsbudgets gesättigt: $\ker\Theta=\operatorname{im}H$ und $A\otimes(\mathcal K/P)\to A\mathcal K/AP$ ist ein Isomorphismus. Außerdem $D^\vee=H^\vee$, also ist $H^\vee$ unter $A$ stabil. Bei $\upsilon=1$ ist höchstens einer der drei nichtnegativen Defekte $\Delta,\eta_1,\eta_2$ gleich eins, die anderen null (tatsächlich genau einer ist eins). Die beiden Abbildungen sind damit sehr nahe an der Sättigung. Das ist eine allgemeine neue notwendige Bedingung, auch ohne Rückkehrkernannahmen. Ein Widerspruch folgt aus der Bilanz allein nicht.

## 4. Ansatz 3 — Modellfreie Dualklassifikation und zwei Schnitte

### 4.1 Punktklassen ohne Veronese

**hergeleitet.** Identifiziere $H^\vee$ über $M\widehat W$ mit $P^*$ bzw. mit $R=\mathcal L^\perp\subset (X\otimes Y)^*$. Für $h^\vee=\phi\widehat W$ mit $\phi\in R$ gilt

$$\phi(x\otimes y)=\langle h^\vee,c_xb(y)\rangle,\qquad h^\vee\perp\mathcal K.\tag{F}$$

Die normierten Punktklassen sind die Indexmengen gleicher $p_t\in X^*$, $p_t(x)=q_x(t)$. Eine Klasse ist statisch, wenn ihr gemeinsamer normierter Punkt über dem Konstantenkörper definiert ist. Andernfalls ist die ursprüngliche lineare Zeile projektiv bewegt.

**hergeleitet. Lemma.** Ein nichtnull $h^\vee\in H^\vee$ mit Träger in einer einzigen Punktklasse $C$ erzwingt, dass diese Klasse statisch ist. Außerdem ist $\phi=p_C\otimes\xi$ mit $\xi\in Y^*$.

Beweis: Ist $C$ bewegt, dann haben die ursprünglichen linearen Zeilen zwei unabhängige Koeffizienten. Jede projektiv proportionale lineare Zeile ist ein *konstantes* Vielfaches: in geeigneten Koordinaten müssen $f(z)$ und $zf(z)$ beide vom Grad höchstens eins sein, also ist $f$ konstant. Somit ist $c_x(t)$ innerhalb $C$ konstant, für jedes $x$. Wegen $\mathcal B\subset\mathcal K$ gilt $\langle h^\vee,b(y)\rangle=0$ für alle $y$. Formel (F) liefert $\phi=0$, Widerspruch zur Injektivität $R\to H^\vee$. Für eine statische Klasse gilt dagegen $c_x(t)=c_{x_0}(t)p_C(x)$ (zunächst bei konstantem $x$, dann linear). Setze $\xi(y)=\sum_{t\in C}h^\vee_t c_{x_0}(t)b_t(y)$. Dies gibt die Behauptung. □

### 4.2 Klassifikation für $\Delta\le1$

**hergeleitet (modellfreie Anpassung von Astra §3).** Ist $D^\vee$ oder $H^\vee$ unter $A$ stabil, so zerfällt der stabile Raum nach Punktklassen, durch Interpolation in einem generischen Diagonaloperator mit verschiedenen Werten auf verschiedenen Klassen. Nichtnullsummanden tragen nur statische Klassen (§4.1). Ist $H^\vee$ stabil, gilt dies für den ganzen Raum. Ist nur $D^\vee$ stabil, gibt es mindestens $\dim H^\vee-1$ Dimensionen solcher statisch getragenen Funktionale.

**hergeleitet.** Sind beide Räume nicht stabil, gilt wegen (N) und $\Delta\le1$ genau $\Delta=1$ und $H^\vee=AD^\vee=D^\vee\oplus Fe$. Schreibe $ad\bmod D^\vee=\ell_a(d)e$ für $a\in A,d\in D^\vee$. Kommutativität gibt $\ell_b(d)[ae]=\ell_a(d)[be]$ modulo $H^\vee$. Weil $H^\vee$ nicht stabil ist, gibt es $a$ mit $[ae]\ne0$. Dann ist $\ell_a\ne0$ (sonst alle $\ell_b=0$); alle $\ell_b$ sind proportional. Also ist $B_*:=\{b\in A:\ell_b=0\}$ eine Hyperebene mit $1\in B_*$. Beide Räume sind $B_*$-stabil und zerfallen nach den Fasern gleicher $B_*$-Werte. Genau eine Faser $C_*$ kann wachsen, da die Gesamtdifferenz eins ist; in allen übrigen stimmen die Summanden überein und sind $A$-stabil. Dort folgt die Zerlegung nach statischen Punktklassen aus §4.1. Die Ausnahmefaser liegt in einer projektiven Geraden $\mathbb P(V_*)$ mit $\dim V_*=2$ in $X^*$: die zwei unabhängigen affinen Bedingungen neben $p_t(x_0)=1$ folgen aus $\dim B_*=3$. Alle Restriktionen auf die einzelnen Punktklassen außerhalb $C_*$ und auf ganz $C_*$ bleiben in $H^\vee$.

**hergeleitet.** Auch die linke Richtung des Ausnahmeanteils ist modellfrei kontrolliert. Für $x\in V_*^\perp$ gilt auf $C_*$ die Identität $a_t(x)=0$. Differenziert (einschließlich der rationalen Koeffizienten von $x$) ergibt sie $c_x(t)=-q_{x'}(t)$. Für auf $C_*$ getragenes $h^\vee$ folgt aus (F) und $h^\vee\perp P$ also $\phi(x\otimes y)=0$ für alle $y$. Damit liegt dieser Funktionalanteil in $V_*\otimes Y^*$. Anders als im Veronese-Modell ist $Y$ hier kein symmetrischer Polynomraum.

### 4.3 Neue Zweitschnitt-Aussage im stabilen Fall

**hergeleitet. Satz.** Seien $z,w$ unabhängig transzendent über dem Konstantenkörper. Ersetze in den ursprünglichen Pencils und der Normierung $z$ durch $w$, mit demselben konstanten $x_0$ und demselben konstanten $W$. Alle Unterräume werden über $k(z,w)$ verglichen. Ist $D^\vee$ oder $H^\vee$ stabil, dann gilt

$$\boxed{\operatorname{rk}(M_w|_{\ker M_z})\le\Delta\quad\text{(bei Stabilität von }H^\vee\text{ sogar }0).}\tag{ZS}$$

Insbesondere erzwingt $\upsilon=0$ die Gleichheit $\ker M_z=\ker M_w$.

**hergeleitet. Beweis.** Setze $C_z(x\otimes y)=c_x(z)b_z(y)$ und erweitere linear. Für $\zeta\in\ker M_z$ gilt $\widehat W_z C_z\zeta=\zeta$. Auf jeder statischen linken Klasse $C$ gilt koordinatenweise

$$ (C_z\zeta)|_C = \big(c_{x_0}(z)\,M_z\zeta\big)|_C=0.$$

Sei $S_w$ der stabile Dualraum (entweder $D^\vee_w$ oder $H^\vee_w$). Er wird nach §§4.1–4.2 von Funktionalen mit Träger in statischen Klassen aufgespannt. Die Indexmengen und die Eigenschaft statisch sind bei $z\mapsto w$ unverändert. Für $h_w=\phi_w\widehat W_w\in S_w$ gilt daher

$$\phi_w(\zeta)=h_w\operatorname{diag}(u(z)/u(w))C_z\zeta=0,$$

weil der Diagonalfaktor keine Träger verändert. Hier wird die Konstanz von $W$ verwendet. Die zugehörigen $\phi_w$ bilden einen Raum in $R_w$ von Dimension $\dim S_w\ge\dim H^\vee_w-\Delta$. Folglich ist der Rang von $M_w$ auf $\ker M_z$ höchstens $\Delta$, bei $S_w=H^\vee_w$ null. Sind die beiden Kerne gleichdimensional (sie sind durch Feldumbenennung isomorph), liefert Rang null Gleichheit. □

**hergeleitet.** Bei $\upsilon=0$ ist $\mathcal L_z=\ker M_z$ damit über $k$ definiert: Die eindeutige reduzierte Zeilenstufenform einer Basismatrix von $\mathcal L_z$ hat rationale Einträge in $k(z)$; die Gleichheit mit ihrer Umbenennung nach $k(w)$ zwingt diese Einträge in $k(z)\cap k(w)=k$. Insbesondere sind dann auch $D$ und die Rückkehrabbildung $\mu_D:X\otimes D\to Y$ über $k$ definiert. Denn die Gleichungen $x\otimes y-x_0\otimes E_y x\in\mathcal L_z$ für eine konstante Basis von $X$ bestimmen $D$ und die Rückkehr linear über $k$; die Eindeutigkeit folgt aus der Injektivität von $M_z(x_0\otimes -)=b_z$. Dies verbindet Fables gemeinsame Größe unmittelbar mit dem gesättigten Yang-Budget.

**hergeleitet.** Weitere notwendige Konsequenz im Fall $\upsilon=0$: Jeder Ausgabefaktor $O_t=W(e_t)$ zu einer projektiv bewegten linken Zeile liegt in der konstanten Syzygie $\mathcal L$. Denn alle Zeilen von $M\widehat W$ verschwinden auf dieser Koordinate (§4.1). Umgekehrt wird $\mathcal L$ von diesen bewegten Ausgabefaktoren aufgespannt: für $\zeta\in\mathcal L$ ist $C_z\zeta$ auf allen statischen Koordinaten null und $\widehat W C_z\zeta=\zeta$. Für konstantes $y\in D$ und eine bewegte Zeile gilt außerdem $b_t(z)(y)=\gamma_t(y)u_t(z)$ mit $\gamma_t(y)\in k$, denn $b_t(z)(E_y x)=a_t(z)(x)b_t(z)(y)/u_t(z)$ ist linear in $z$ für alle konstanten $x$ und die beiden Koeffizienten von $a_t$ sind unabhängig. Der konstante $x_0$ kann so generisch gewählt werden, dass $u_t$ an jeder bewegten Zeile Grad eins hat. Teilbarkeit durch $u_t$ folgt durch Wahl einer zu $u_t$ teilerfremden Linearform $a_t(z)(x)$; der Quotient ist konstant. Damit $b_t(z)(E_y x)=\gamma_t(y)a_t(z)(x)$. Diese Aussagen lassen sich direkt an der zweiten Familie prüfen.

### 4.4 Warum der Ausschluss noch nicht folgt

**hergeleitet.** Im nichtstabilen Ausnahmefall von §4.2 bekommt man noch eine modellfreie Zweitschnitt-Schranke. Setze $Z=M_w\widehat W_z$. Jede Zeile entsteht aus einer Zeile von $H^\vee_w$ durch Multiplikation mit $\operatorname{diag}(u(z)/u(w))$. Weil $W$ konstant ist, annulliert $Z$ den Raum $P_z$ und die Restriktionen jedes Elements von $P_z$ auf die einzelnen statischen Klassen außerhalb $C_*$ sowie auf $C_*$: für eine Klassenrestriktion folgt dies durch Einschränken der Zeile von $H^\vee_w$ (sie bleibt in diesem Raum und annulliert $\mathcal K_w$), für $C_*$ durch Subtraktion. Die gleichen Indexmengen ergeben sich bei Feldumbenennung. Für $\zeta\in\mathcal L_z$ ist $M_w\zeta=ZC_z\zeta$. Außerhalb $C_*$ verschwinden statische Klassenbeiträge koordinatenweise; bewegte Klassen tragen keine Zeilen des Dualraums. Auf $C_*$ kann man von $c_x$ eine lineare Abbildung $x\mapsto q_{gx}$ abziehen, die auf $V_*^\perp$ mit $c_x$ übereinstimmt: auf einer Basis dieses Unterraums setze $gx=-x'$, dann linear fortsetzen. Diese Abzugsterme sind restringierte Elemente von $P_z$ und werden von $Z$ annulliert. Der Rest faktorisiert über $\bar X\otimes Y$ mit $\bar X=X/V_*^\perp$ von Dimension 2. Das Bild der Syzygie liegt im Kern der auf $C_*$ restringierten Multiplikation $M_{C_*}:\bar X\otimes Y\to F^{C_*}$. Daher

$$\operatorname{rk}(M_w|_{\mathcal L_z})\le 2m-\operatorname{rk}M_{C_*}.\tag{ZS2}$$

**offen.** Für allgemeines $Y$ ist (ZS2) nicht Astras Rang-2-Schranke; der entsprechende Polynom-Syzygienraum der Dimension zwei existiert nur unter (V). Insbesondere ist hier keine Grundlage für das Rahmenwechsellemma aus Astra §5. Auch im gesättigten Fall (ZS) liefert die Konstanz des Produktsyzygienraums nicht automatisch eine Identifikation von $Y$ mit $\operatorname{Sym}^2 X$ oder eine innere Rückkehr $D_0\ne0$. Die statischen Klassenfunktionale haben rechts nur beliebige $\xi\in Y^*$ statt quadratischer Auswertungen. Die vierte Brent-Gleichung $\widehat W(c_xd_y)=0$ ist für (DS) und (ZS) noch nicht ausgeschöpft. Ein Nachweis, dass sie mit der konstanten Syzygie und $D_0=0$ unverträglich ist, fehlt. Das ist der genaue Punkt des Scheiterns des dritten Ansatzes.

## 5. Exakte Profilrechnung

**hergeleitet.** Reproduktion des ganzzahligen Filters aus der Vorarbeit §2, mit $h\le4k_U-10$ für $D_0=0$. Das Skript zählt Fünftupel, nicht Realisierungen; $t$ wird existenziell quantifiziert. Die neue Schlupfklassifikation ist für alle überlebenden Fünftupel exakt. Zusätzlich wird (RG) geprüft. Rechenblock mit Python 3, nur Ganzzahlarithmetik, ohne Zufall.

```python
from collections import Counter
P=[]
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   s=10-k;j=k-rho;p=5 if s>=2 else 3 if s==1 else 0
   if not (delta<=2*j and j<=2*delta):continue
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q=l-rho
    if delta==1 and s>=2 and q>2*rho-4:continue
    for h in range(2*rho+delta,min(l+6,3*k,4*k-10)+1):
     ts=[t for t in range(rho-max(0,j-delta)+1)
         if q<=2*t and h>=2*rho+delta+t
         and 2*q<=3*t+k-p and p<=3*(k-t)
         and (delta!=1 or t<=rho-1)]
     if ts:P.append((rho,l,h,delta,s,ts))
print('profiles',len(P))
print('slack',sorted(Counter(l+6-h for r,l,h,d,s,t in P).items()))
print('return_filter',sum(any(s-2*(10-s-r)+d<=10-s-t for t in ts)
                          for r,l,h,d,s,ts in P))
print('example slack 2',next(x for x in P if x[1]+6-x[2]==2))
print('example slack 0',next(x for x in P if x[1]+6-x[2]==0))
```

**hergeleitet.** Rohausgabe:

```text
profiles 238
slack [(0, 139), (1, 75), (2, 24)]
return_filter 238
example slack 2 (3, 3, 7, 1, 5, [0])
example slack 0 (3, 3, 9, 1, 5, [0, 1, 2])
```

**hergeleitet.** Die neue Struktur teilt die offene Aufgabe in drei Gruppen:

| Yang-Schlupf | Anzahl | Erzwungene zusätzliche Bedingung |
|---:|---:|---|
| 0 | 139 | $\Delta=\eta_1=\eta_2=0$, statische Dualklassen, konstante Produktsyzygien und Rückkehr |
| 1 | 75 | $\Delta\le1$; entweder konstante Syzygien, stabiler Fall mit Wechselrang höchstens eins oder eine Ausnahmegerade |
| 2 | 24 | $\Delta\le2$, keine vollständige Dualklassifikation in diesem Bericht |
| Summe | 238 | Alle weiterhin numerisch offen |

**offen.** Kein Eintrag dieser Tabelle ist ein Beispiel einer echten Zerlegung. Keine Lösung der Brent-Gleichungen wurde konstruiert. Die Zahlen hängen von den übernommenen notwendigen Profilbedingungen der Vorarbeit ab, deren vollständige Korrektheit ich hier nicht unabhängig überprüft habe.

## 6. Abbruch nach drei Ansätzen und nächster präziser Prüfpunkt

**hergeleitet.** Ansatz 1: Rückkehrfilter (RG) bewiesen, schließt numerisch kein Fünftupel. Ansatz 2: Koszul-Wachstumsbudget (KW) und exakte Schlupfzerlegung (SB) bewiesen; die frühere fehlende obere Schranke für $A\mathcal K$ ist für 214 Profile erreicht. Ansatz 3: Die modellfreie Dualklassifikation sowie die Konstanz der Produktsyzygien im gesättigten Fall bewiesen; ein vollständiger Widerspruch zu (B4) wurde nicht gefunden. Damit ist die Abbruchregel erreicht. Keine Suche an anderen Formaten.

**offen.** Für eine Gegenlesung zuerst §3.1 (Wohldefiniertheit von $\Theta$ und $\operatorname{im}H\subseteq\ker\Theta$) und §3.2 (Bilanz und Nennerargument) prüfen; dann §4.3 (Konstanz von $W$ und statische Klassen). Ein folgender eigenständiger Auftrag könnte sich ausschließlich auf die 139 gesättigten Profile konzentrieren: Kann eine konstante Produktsyzygie $\mathcal L$, deren bewegte Ausgabefaktoren sie aufspannen und deren konstante Rückkehr $D_0=0$ hat, die vierte Gleichung $W(\dot a\dot b)=0$ erfüllen, während beide Multiplikationsbudgets exakt gesättigt sind? Dieser Schritt wurde hier nicht erledigt. Kein Anspruch auf Neuheit außerhalb der gelesenen Repo-Abschnitte, kein Statuswechsel, keine Repo-Änderung, keine Kontaktaufnahme oder Einreichung.
