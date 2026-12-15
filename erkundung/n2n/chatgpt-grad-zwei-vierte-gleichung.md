Außerhalb der Stufen, ungeprüft, kein Status.

# Grad 2: vierte Brent-Gleichung, zweite Kernerzeugung und symmetrische Quotientenidentitäten

## 0. Ergebnis zuerst

**hergeleitet.** Teilfrage 1 liefert zusätzliche notwendige Bedingungen, aber keinen vollständigen Ausschluss. Für einen echten generischen Schnitt des reparierten Veronese-Modells gibt es eine generische Wahl der zweiten inneren Nullrichtung, bei der beide Nullprodukträume je Dimension 20 haben und zusammen den ganzen 22-dimensionalen Ausgabekern erzeugen. Insbesondere schneiden sie sich in **genau 18 Dimensionen**. Die beiden Zusatzrichtungen werden also nicht nur von der gemischten Summe $E$ erzeugt: Sie müssen auch bereits in der zweiten Nullfamilie vorkommen. Für die generisch gewählte zweite Richtung gilt sogar

$$\boxed{\mathcal K=P+C\odot\Delta=P+c_0\odot\Delta,\qquad \dim(P\cap (C\odot\Delta))=18,\quad \dim(P\cap c_0\odot\Delta)=8.}\tag{Z2}$$

**hergeleitet.** Die vierte Gleichung liefert darüber hinaus für jede Wahl der zweiten inneren Richtung die exakte Kopplung

$$\boxed{\mathcal W(c_i\odot E(f))=\mathcal W(c_i\odot c_0\odot b_f).}\tag{E4}$$

Bei invertierbarem $c_0$ folgt, wenn $H_E=\ker(E\bmod P)$ (Dimension 8),

$$\boxed{\operatorname{rk}E\ge5,\qquad \dim E(H_E)\ge3,\qquad \dim\mathcal W(C\odot E(H_E))\ge10.}\tag{RE4}$$

Die Normierung kann so gewählt werden, dass $c_0$ invertierbar ist. Für eine vorgegebene nichtinvertierbare zweite Richtung gilt diese letzte Folgerung nicht ohne Weiteres.

**hergeleitet.** Es gibt ferner eine präzise symmetrische Beschreibung der gesamten zweiten Nullfamilie modulo $P$, unter Beachtung des bewegten rechten Rahmens. Schreibe $U=\mathcal K/P$, $H=J^{-1}J'$, und $M:X\otimes\operatorname{Sym}^2 X\to\operatorname{Sym}^3 X$ für die Polynommultiplikation. Es existieren zwei Abbildungen $\sigma,\tau:\operatorname{Sym}^3 X\to U$, wobei $\sigma$ surjektiv ist, mit

$$\boxed{\begin{aligned}
[c_i b_f+q_i d_f]&=\sigma(x_i f^{\rm hom}),\\
[c_i d_f]&=\tau(x_i f^{\rm hom})-\sigma(x_i H f^{\rm hom}),\\
[E(f)]&=\sigma(x_0 f^{\rm hom}).
\end{aligned}}\tag{S4}
$$

Alle Produkte von Koordinatenvektoren sind Hadamard-Produkte; eckige Klammern stehen hier für Klassen modulo $P$. Diese Formeln benutzen die ursprünglichen linearen Pencils und eine Hasse-Ableitung zweiter Ordnung; sie gelten auch in Charakteristik 2. Die verlangte Ableitungsformel $c_i=q_i'+c_0q_i$ wird in §2 bei bewegtem $J(z)$ bewiesen.

**offen.** Weder (Z2), (RE4) noch (S4) erzwingen in der vorliegenden Herleitung einen Widerspruch. Insbesondere ist nicht gezeigt, dass sie die Zahl der Zusatzrichtungen vermindern oder eine ausreichende lineare Abhängigkeit ihrer Produkte erzwingen. Es wird auch kein widerspruchsfreies vollständiges Restsystem behauptet. **Abbruch in Teilfrage 1 gemäß Auftrag; Teilfrage 2 wird nicht bearbeitet.** Keine Punktlisten, keine Kandidaten, keine Computersuche, keine Folgerung für Tensorrangschranken.

## 1. Lesestand und Voraussetzungen

**übernommen (Quelle: GitHub-Mergediff).** Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`6374834e16a707607321ec228ec5b6fa77399bdf`](https://github.com/Justus42/matmul-rank-n2m/commit/6374834e16a707607321ec228ec5b6fa77399bdf), Merge von PR #1197. Der Diff dieses Commits legt `erkundung/n2n/auftrag-chatgpt-grad-zwei-vierte-gleichung.md` erstmals auf main an (`@@ -0,0 +1,23 @@`). Keine Änderung des Repositorys, keine Kontaktaufnahme, keine Einreichung.

**übernommen (Quelle: folgende Dateien am fixierten Lesestand).** Gelesene Eingänge:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/6374834e16a707607321ec228ec5b6fa77399bdf/erkundung/n2n/auftrag-chatgpt-grad-zwei-vierte-gleichung.md).
- [`chatgpt-grad-zwei.md`](https://github.com/Justus42/matmul-rank-n2m/blob/6374834e16a707607321ec228ec5b6fa77399bdf/erkundung/n2n/chatgpt-grad-zwei.md), insbesondere §§1, 3.1–3.2, 3.4 und 4.
- [`antigravity-gegenlesung-grad-zwei.md`](https://github.com/Justus42/matmul-rank-n2m/blob/6374834e16a707607321ec228ec5b6fa77399bdf/erkundung/n2n/antigravity-gegenlesung-grad-zwei.md), insbesondere die Reparatur von (V) und die Prüfung von (N4), Satz 2 und (Q4).
- [`begleitchat-lesenotiz-grad-zwei.md`](https://github.com/Justus42/matmul-rank-n2m/blob/6374834e16a707607321ec228ec5b6fa77399bdf/erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md), mit Nachtrag zur Gegenlesung.
- [`fable-grundfragen.md`, §3.6](https://github.com/Justus42/matmul-rank-n2m/blob/6374834e16a707607321ec228ec5b6fa77399bdf/erkundung/fable-grundfragen.md#36-das-abgeschnittene-polynommodell).

**übernommen (Quelle: Gegenlesung §1, Grad-zwei-Bericht §3.1).** Es wird ausschließlich der Fall $n=4,m=10,r=62$ betrachtet. Die reparierte Modellbedingung ist: alle $a_t\ne0$, ein invertierbarer bewegter Isomorphismus $J(z):\operatorname{Sym}^2 X\to Y$ mit

$$ b_t(J(z)(xx'))=\mu_t(z)a_t(x)a_t(x'),\qquad \mu_t\ne0,\tag{V}$$

und injektive kubische Veronese-Auswertung. Die Symmetrisierung bezeichnet das gewöhnliche Polynomprodukt im symmetrischen Algebraquotienten; keine Division durch 2.

**hergeleitet.** Für die Ableitungen arbeiten wir nötigenfalls nach rein transzendenter Erweiterung des Konstantenkörpers $K$ zu einem unendlichen Körper $K_c$, dann über $F=K_c(z)$. Das betrifft insbesondere endliche Ausgangskörper; $K(z)$ unendlich allein garantiert keine bezüglich $z$ konstante normierende Richtung. Alle Ränge und Dimensionen der gegebenen Räume bleiben bei dieser Skalarerweiterung erhalten. Weil die endlich vielen $a_t$ über $F$ nichtnull sind, ist ihr Produkt als Polynom in den Koordinaten von $x_0$ nichtnull. Ein nichtnull Polynom über $F$ kann nicht auf dem ganzen Gitter $K_c^4$ verschwinden (Induktion nach der Variablenzahl). Daher kann man $x_0\in K_c^4$ mit $u=a(x_0)$ koordinatenweise nichtnull wählen und zu einer konstanten Basis $(x_0,x_1,x_2,x_3)$ ergänzen. $J(z)$ bleibt beliebig beweglich.

**übernommen (Quelle: Gegenlesung §2).** Setze $v=b(J(z)(x_0^2))=\mu u^2$, $q_i=a(x_i)/u$, $c_i=\dot a(x_i)/u$, $b_f=b(J(z)f^{\rm hom})/v=\operatorname{ev}(f)$ und $d_f=\dot b(J(z)f^{\rm hom})/v$. Hier und im Folgenden bezeichnen Produkte und Divisionen von Vektoren komponentenweise Operationen. Die ursprünglichen Pencils $a,b$ haben Grad höchstens 1 in $z$, die Ableitungsmatrizen $\dot a,\dot b$ und der ursprüngliche Ausgabefaktor $W$ sind konstant. Die normalisierte Ausgabe ist

$$\mathcal W=(\operatorname{id}\otimes J^{-1})\,W\,\operatorname{diag}(uv),$$

wobei die rechte Ausgabe anschließend dehomogenisiert wird. In der Notation des Auftrags gelten damit alle vier Gleichungen

$$\begin{aligned}
\mathcal W(q_i b_f)&=0,&\mathcal W(c_i b_f)&=x_i\otimes f,\\
\mathcal W(q_i d_f)&=-x_i\otimes f,&\mathcal W(c_i d_f)&=0.
\end{aligned}\tag{N4}$$

**übernommen (Quelle: Satz 2 und (Q4), Gegenlesung §3).** Schreibe $R=F^{62}$, $A=\operatorname{ev}(\mathcal P_1)$, $B=\operatorname{ev}(\mathcal P_2)$, $P=\operatorname{ev}(\mathcal P_3)$, $P_4=\operatorname{ev}(\mathcal P_4)$, $\mathcal K=\ker\mathcal W$, $U=\mathcal K/P$. Es gilt

$$\dim P=20,\quad\dim\mathcal K=22,\quad E(f)=d_f+c_0 b_f\in\mathcal K,\quad P+E(\mathcal P_2)=\mathcal K,\quad\dim U=2.$$

Die Abbildung $\bar E:f\mapsto E(f)+P$ ist also surjektiv, und $H_E=\ker\bar E$ hat Dimension 8. Die Voraussetzungen (Q4+) und die Multiplikationsrangbedingung aus §3.2 des alten Berichts werden nicht bestritten. Sie werden hier nicht für einen Angriff im Sinne von Teilfrage 2 eingesetzt.

## 2. Ableitungsformeln im bewegten Rahmen

**hergeleitet.** Beweis der ausdrücklich zu prüfenden Formel. Die gewählte linke Basis ist konstant bezüglich $z$. Daher ist $a(x_i)'=\dot a(x_i)$ und $u'=\dot a(x_0)$. Die Quotientenregel gibt komponentenweise

$$q_i'=\frac{\dot a(x_i)}{u}-\frac{a(x_i)}{u}\frac{\dot a(x_0)}{u}=c_i-q_i c_0.$$

Also gilt $\boxed{c_i=q_i'+c_0q_i}$. Die Wahl oder Ableitung von $J(z)$ kommt in dieser Gleichung überhaupt nicht vor. Der Beweis gilt somit auch bei beliebig bewegtem $J(z)$. Für eine bewegte linke Basis wäre dagegen ein Zusatzterm nötig; deshalb wurde die konstante Basis in §1 gesichert.

**hergeleitet.** Für die rechte Familie darf man nicht analog ohne Zusatzterm differenzieren. Sei $H=J^{-1}J'$ als Endomorphismus von $\operatorname{Sym}^2 X$; bezeichne seine dehomogenisierte Wirkung ebenfalls mit $H$. Für ein konstantes Basismonom $f$ gilt

$$ (v b_f)'=\dot b(J f^{\rm hom})+b(J' f^{\rm hom}),$$

also, mit $s_v=v'/v$,

$$\boxed{d_f=b_f'+s_v b_f-b_{Hf}.}\tag{D}$$

Wegen $v=\mu u^2$ gilt $s_v=\mu'/\mu+2c_0$. Schreibe $h=\mu'/\mu$ und $\nu_i=q_i'$. Für ein Monom oder ein Polynom mit konstanten Koeffizienten ist $b_f'=\sum_{j=1}^3\nu_j b_{\partial_j f}$ (gewöhnliche formale partielle Ableitung). Für allgemeines $f\in\mathcal P_2$ wird diese rechte Seite $F$-linear fortgesetzt, statt die Koeffizienten von $f$ mitzudifferenzieren. Damit erhält man die wohldefinierte $F$-lineare Formel

$$E(f)=(h+3c_0)b_f+\sum_{j=1}^3\nu_j b_{\partial_j f}-b_{Hf}.\tag{DE}$$

**hergeleitet.** Insbesondere, wenn $T_0=1$, $q_0=1$, $\nu_0=0$, so gilt für die zehn Basismonome

$$\begin{aligned}
d_{T_jT_k}&=h q_j q_k+c_j q_k+q_j c_k-b_{H(T_jT_k)},\\
E(T_jT_k)&=(h+c_0)q_j q_k+c_j q_k+q_j c_k-b_{H(T_jT_k)}.
\end{aligned}$$

Diese Beziehungen gelten auch bei $j=k$ und in Charakteristik 2. Für den Quotienten $U$ entfällt der letzte Term von (DE), weil er in $B\subset P$ liegt. Das zeigt, was vom bewegten Rahmen bei der ersten gemischten Summe unsichtbar bleibt. Bei der vierten Gleichung entfällt der Term hingegen nicht vor Anwendung von $\mathcal W$: $\mathcal W(c_i b_{Hf})=x_i\otimes Hf$. Er muss mitgeführt werden.

## 3. Erste Konsequenzen der vierten Gleichung für C, Delta und E

**hergeleitet.** Setze $C=\operatorname{span}_F\{c_0,c_1,c_2,c_3\}$ und $\Delta=\{d_f:f\in\mathcal P_2\}$. Für die beiden gemischten Familien folgt aus (N4) die Injektivität der jeweiligen tensorisierten Produktabbildung $X\otimes\mathcal P_2\to R$: Ihre Komposition mit $\mathcal W$ ist die Identität bzw. die negative Identität. Insbesondere

$$\dim C=4,\quad \dim\Delta=10,\quad \dim(C\odot B)=\dim(A\odot\Delta)=40,$$

und beide Produkträume sind direkte Komplemente von $\mathcal K$ in $R$. Ferner $C\cap A=0$ und $\Delta\cap B=0$: Eine Gleichheit $c_x=q_{x'}$ widerspricht nach Multiplikation mit einem beliebigen $b_f$ und Anwendung von $\mathcal W$ der zweiten Gleichung in (N4), sofern $x\ne0$. Der rechte Fall folgt entsprechend durch Multiplikation mit $q_0=1$.

**hergeleitet.** Die vierte Gleichung besagt $C\odot\Delta\subset\mathcal K$. Für jedes $f$ gilt daher exakt

$$c_i E(f)-c_i c_0 b_f=c_i d_f\in\mathcal K.$$

Anwendung von $\mathcal W$ ergibt (E4). Das ist eine Gleichheit von linearen Abbildungen auf $\mathcal P_2$, nicht lediglich eine Dimensionsungleichung. Insbesondere gilt für $f\in H_E$, dass $E(f)\in P$, also

$$c_0(C\odot b(H_E))\subset\mathcal K+C\odot E(H_E)\subset\mathcal K+C\odot P.\tag{HE4}$$

Hier bedeutet $b(H_E)=\{b_f:f\in H_E\}$, die normierte Auswertung, nicht die ursprüngliche rechte Pencil.

**hergeleitet.** Falls $c_0$ invertierbar ist, hat $c_0(C\odot b(H_E))$ Dimension $4\cdot8=32$: Die gemischte Injektivität liefert die Dimension 32 vor Multiplikation mit $c_0$, und diese Multiplikation ist ein Isomorphismus von $R$. Da der Ausgabekern Dimension 22 hat, muss das Bild dieses Raumes unter $\mathcal W$ mindestens Dimension 10 haben. Nach (E4) ist es genau $\mathcal W(C\odot E(H_E))$. Deshalb

$$10\le\dim\mathcal W(C\odot E(H_E))\le4\dim E(H_E).$$

Somit $\dim E(H_E)\ge3$. Es gilt $E(H_E)=E(\mathcal P_2)\cap P$ (beide Inklusionen folgen direkt aus der Definition von $H_E$). Da $\bar E$ Rang 2 hat, folgt $\operatorname{rk}E=2+\dim E(H_E)\ge5$. Dies beweist (RE4). Äquivalent hat $\ker E$ höchstens Dimension 5. Alternativ folgt diese letzte Behauptung unmittelbar aus $c_0(C\odot b(\ker E))\subset\mathcal K$ und der gemischten Injektivität.

**hergeleitet.** Der gleiche Beweis mit ganz $\mathcal P_2$ zeigt $\dim\mathcal W(C\odot E(\mathcal P_2))\ge18$: Das Bild von $c_0(C\odot B)$ hat vor Ausgabe Dimension 40, daher nach Ausgabe mindestens 18. Eine gültige Einschränkung für die beiden Zusatzrichtungen lautet also: Selbst wenn man zwei beliebige Repräsentanten ihrer Klassen aus $E(\mathcal P_2)$ abspaltet, müssen die übrigen Bilder $E(H_E)$ in $P$ schon mindestens zehn unabhängige Ausgaberichtungen durch Multiplikation mit $C$ erzeugen. Das ist eine Bedingung an die vierte Gleichung und die gemischte Summe, nicht nur an den Raum $P$.

**hergeleitet.** Für eine generische zweite Richtung ist $c_0$ invertierbar; die Wahl wird in §5 ausgeschrieben. Diese Änderung ersetzt $E(f)$ durch $E(f)+2\lambda b_f$, also bleibt $H_E$ unverändert, obwohl $E(H_E)$ als konkreter Raum sich ändern kann. Deshalb darf der Rang von $E$ nach der Änderung nicht ohne Beweis als Rang des alten $E$ ausgegeben werden. In Charakteristik 2 bleibt sogar $E$ selbst unverändert. 

## 4. Symmetrische Quotientenbeschreibung der zweiten Nullfamilie

**hergeleitet.** Die nächste Aussage benutzt nicht nur (N4) an einem Schnitt, sondern auch die Tatsache, dass (V) eine rationale Identität einer echten linearen Brent-Pencil ist. Betrachte die Matrix einer $F$-linearen Abbildung

$$T(z):\operatorname{Sym}^3 X\longrightarrow R,\qquad
T(z)(xx'x'')=\mu\,a(x)a(x')a(x'').$$

Sie ist in einer konstanten monomialen Basis definiert; die rechte Seite ist symmetrisch trilinear. Wegen (V) gilt $T(z)(x_i f^{\rm hom})=a(x_i)b(J(z)f^{\rm hom})$. Insbesondere ist $WT(z)=0$ als rationale Matrixidentität, und $T(z)$ hat Rang 20. Sei $D_{uv}=\operatorname{diag}(uv)$. Dann ist $D_{uv}^{-1}\operatorname{im}T(z)=P$ und $D_{uv}^{-1}\ker W=\mathcal K$.

**hergeleitet.** Um jede Charakteristik abzudecken, verwende die Hasse-Koeffizienten bezüglich eines formalen Parameters $t$:

$$T(z+t)=T(z)+tT^{[1]}(z)+t^2T^{[2]}(z)+\cdots.$$

Rationale Funktionen besitzen diese formale Entwicklung über $F$; Nenner mit nichtnull konstantem Term bezüglich $t$ sind invertierbar. Der erste Koeffizient ist die gewöhnliche Ableitung. Der zweite Koeffizient wird **nicht** als $T''/2$ definiert. Weil $W$ konstant ist, liefert $WT(z+t)=0$ für jeden Koeffizienten $WT^{[j]}(z)=0$. Daher sind die folgenden beiden linearen Abbildungen wohldefiniert:

$$\begin{aligned}
\sigma(p)&=[D_{uv}^{-1}T^{[1]}(z)(p)],\\
\tau(p)&=[D_{uv}^{-1}T^{[2]}(z)(p)],\qquad p\in\operatorname{Sym}^3 X,
\end{aligned}$$

mit Werten in $U=\mathcal K/P$. In diesen Formeln wird **nach** der Ableitung mit dem ursprünglichen $uv$ normiert; kein Differenzieren von $D_{uv}$ oder $\mathcal W$.

**hergeleitet.** Schreibe $S_i(f)=c_i b_f+q_i d_f\in\mathcal K$, $\Gamma_i(f)=[c_i d_f]\in U$ und $H_2=J^{-1}J^{[2]}$. Für konstante Basismonome $f^{\rm hom}$ ergibt der erste Koeffizient von $a(x_i)b(J(z)f^{\rm hom})$ nach Division durch $uv$ die Identität

$$D_{uv}^{-1} T^{[1]}(x_i f^{\rm hom})=S_i(f)+q_i b_{Hf}.$$

Der letzte Term liegt in $P$, also $\sigma(x_i f^{\rm hom})=[S_i(f)]$. Da $S_0(f)=E(f)$, gilt $\sigma(x_0 f^{\rm hom})=\bar E(f)$; insbesondere ist $\sigma$ surjektiv.

**hergeleitet.** Der zweite Koeffizient derselben Identität ist besonders wichtig. Aus $a(z+t)=a(z)+t\dot a$, $b(z+t)=b(z)+t\dot b$ und

$$J(z+t)=J(z)+tJ'(z)+t^2J^{[2]}(z)+\cdots$$

folgt nach Normierung

$$D_{uv}^{-1}T^{[2]}(x_i f^{\rm hom})=c_i d_f+S_i(Hf)+q_i b_{H_2 f}.\tag{H4}$$

Hier wurde nicht angenommen, dass $J'$ oder $J^{[2]}$ verschwindet. Modulo $P$ ergibt sich genau

$$\Gamma_i(f)=\tau(x_i f^{\rm hom})-\sigma(x_i H f^{\rm hom}).$$

Die Formeln gelten zunächst auf konstanten Basismonomen und damit durch $F$-Linearität überall. Zusammen mit der ersten Formel ist (S4) bewiesen.

**hergeleitet.** Eine unmittelbar verwendbare Folgerung: Für eine Produktsyzygie $\zeta=\sum_i x_i\otimes f_i^{\rm hom}\in\ker M$ gilt

$$\boxed{\left[\sum_i c_i d_{f_i}\right]=-\sigma\big(M(\operatorname{id}\otimes H)\zeta\big).}\tag{Sy4}$$

Die zweite Nullfamilie modulo $P$ ist auf dem gesamten Syzygienraum somit nicht frei wählbar. Ihre Abweichung von einer symmetrischen kubischen Abbildung wird durch die erste gemischte Familie und den einen gemeinsamen bewegten Rahmen $H$ kontrolliert. Für $H=0$ verschwindet sie auf allen Syzygien; bei bewegtem $H$ ist dieser vereinfachte Schluss nicht zulässig. Keine Annahme der Separabilität und keine Division durch 2 ist benutzt worden.

**hergeleitet.** Ohne Wahl von Repräsentanten in $R$ können die Quotientenbedingungen deshalb so formuliert werden: Die vier linearen Abbildungen $\Gamma_i$ aus der vierten Gleichung müssen gemeinsam nach Korrektur um $f\mapsto\sigma(x_i Hf^{\rm hom})$ über die kubische Multiplikation faktorisieren. Dieselbe $\sigma$ liefert $\bar E$ durch Kontraktion mit $x_0$. Man darf also nicht vier voneinander unabhängige Abbildungen $\mathcal P_2\to U$ für die zweite Nullfamilie wählen. Zudem ist für jede Normierungsrichtung $x_0$ (nach Anpassung der Normierung) die entsprechende Kontraktion surjektiv. Dies ist eine notwendige Kompatibilitätsbedingung und kein Existenzbeweis für $\sigma,\tau,H$ samt den ursprünglichen Daten.

## 5. Generische zweite Nullrichtung und exakte Schnittdimension

**hergeleitet.** Die vierte Gleichung macht eine Wahl der zweiten inneren Richtung ohne Änderung der ersten möglich. Für einen Skalar $\lambda$ definiere

$$c_i^{(\lambda)}=c_i+\lambda q_i,\qquad d_f^{(\lambda)}=d_f+\lambda b_f.$$

Die erste Nullfamilie bleibt unverändert. Die zwei gemischten Ausgabegleichungen bleiben ebenfalls unverändert, weil die hinzugefügten Terme erste Nullprodukte sind. Ferner

$$c_i^{(\lambda)}d_f^{(\lambda)}=c_i d_f+\lambda S_i(f)+\lambda^2 q_i b_f\in\mathcal K.\tag{Shift}$$

Die vierte Gleichung ist hier wesentlich: Sie liefert die konstante Nullkomponente, sodass (Shift) für alle $\lambda$ gilt. Die neue gemischte Summe ist $E^{(\lambda)}(f)=E(f)+2\lambda b_f$, folglich $\bar E^{(\lambda)}=\bar E$.

**hergeleitet.** Setze $C^{(\lambda)}=\operatorname{span}\{c_i^{(\lambda)}\}$ und $\Delta^{(\lambda)}=\{d_f^{(\lambda)}\}$. Modulo $P$ ergibt (Shift) speziell für $i=0$

$$[c_0^{(\lambda)}d_f^{(\lambda)}]=\Gamma_0(f)+\lambda\bar E(f).\tag{Shift0}$$

Da $\bar E$ Rang 2 hat, gibt es zwei rechte Vektoren, deren $\bar E$-Bilder eine Basis von $U$ sind. Die Determinante der entsprechenden beiden Spalten von $\Gamma_0+\lambda\bar E$ hat als Koeffizienten von $\lambda^2$ eine Nichtnulldeterminante. Sie ist daher für transzendentes $\lambda$ nichtnull (charakteristikfrei). Somit ist die Abbildung in (Shift0) surjektiv. Bereits daraus folgt

$$P+c_0^{(\lambda)}\Delta^{(\lambda)}=\mathcal K=P+C^{(\lambda)}\odot\Delta^{(\lambda)}.\tag{Span2}$$

**hergeleitet.** Für transzendentes $\lambda$ ist $c_0^{(\lambda)}=c_0+\lambda\mathbf1$ invertierbar. Die dritte gemischte Gleichung mit $i=0$ zeigt, dass $d^{(\lambda)}$ injektiv ist. Deshalb hat $c_0^{(\lambda)}\Delta^{(\lambda)}$ Dimension 10. Seine Projektion modulo $P$ hat nach (Shift0) Rang 2; der Schnitt mit $P$ hat folglich Dimension 8. Auch ohne Ausnutzung der vollen zweiten Veronese-Struktur steht somit die letzte Aussage von (Z2) fest.

**hergeleitet.** Für die Dimension der gesamten zweiten Nullfamilie benutzt man zusätzlich die echte generische Identität (V). Wähle die ursprünglichen inneren Richtungen $p(z)=(1,z)$, $v(z)=(-z,1)^T$, $p_1=(0,1)$, $v_1=(-1,0)^T$. Adjungiere eine unabhängige transzendente Variable $w$ und setze $\lambda=(w-z)^{-1}$. Die neuen inneren Richtungen sind

$$p_1+\lambda p(z)=\lambda p(w),\qquad v_1+\lambda v(z)=\lambda v(w).$$

Ihre normierten Koeffizientenauswertungen sind genau $c^{(\lambda)},d^{(\lambda)}$ aus (Shift). Die ursprünglichen Koeffizienten sind konstant, und (V) ist eine Identität in $z$; also gilt dieselbe Identität nach Ersetzung von $z$ durch $w$, mit $J(w)$ statt $J(z)$. Auch die kubische Nichtverschwindung bleibt bei dieser Ersetzung erhalten. Bei der rechten Auswertung im Raum $\Delta^{(\lambda)}$ wird zwar weiterhin $J(z)$ verwendet. Da jedoch sowohl $J(z)$ als auch $J(w)$ invertierbar sind, läuft der rechte Argumentraum in beiden Fällen über ganz $Y$. Der Produktspann ist daher unabhängig davon, welchen der beiden Isomorphismen man zur Parametrisierung benutzt.

**hergeleitet.** Genauer ist $C^{(\lambda)}\odot\Delta^{(\lambda)}$ der durch den invertierbaren Diagonalfaktor $\lambda^2/(uv)$ normierte ursprüngliche Nullproduktraum zur inneren Richtung $w$. Dieser hat nach (V) und kubischer Nichtverschwindung genau Dimension 20: Er ist das Bild der kubischen Veronese-Auswertung, multipliziert mit den nichtnull Gewichten $\mu_t(w)$. Mithin

$$\dim(C^{(\lambda)}\odot\Delta^{(\lambda)})=20.$$

Mit (Span2) folgt aus der Dimensionsformel

$$\dim(P\cap(C^{(\lambda)}\odot\Delta^{(\lambda)}))=20+20-22=18.$$

Dies beweist (Z2), wenn $C,\Delta,c_0$ nun die generisch gewählte zweite Familie bezeichnen. Für eine ursprüngliche, nichtgenerische zweite Richtung wurde diese Schnittdimension nicht bewiesen. Für ein rein statisches System, das lediglich (N4) bei einem einzelnen Schnitt erfüllt, gelten (Shift0) und (Span2) nach Skalarerweiterung, aber nicht automatisch die Dimension 20: Dieser letzte Schritt benutzt die rationale Identität (V) für echte Pencils.

**hergeleitet.** Die Umwahl in diesem Abschnitt ist keine Suche nach einem Kandidaten; sie ist eine symbolische Skalarerweiterung und Basiswahl im inneren zweidimensionalen Raum. Alle Voraussetzungen über den ersten Produktraum und den Ausgabekern bleiben exakt dieselben. Insbesondere ist sie auch eine legitime Wahl zur Anwendung von (RE4).

## 6. Genaue Grenze und Abbruch

**hergeleitet.** Die zusätzliche Information aus Teilfrage 1 liegt auf drei Ebenen: (E4)/(RE4) bindet die vierte Gleichung an die konkrete Abbildung $E$, nicht nur an ihren zweidimensionalen Quotienten; (S4)/(Sy4) koppelt die Quotienten der zweiten Nullfamilie durch zwei symmetrische kubische Abbildungen und den einen bewegten rechten Rahmen; (Z2) erzwingt eine zweite, fast mit $P$ übereinstimmende Kernerzeugung, die beide Zusatzrichtungen enthält.

**offen.** Es fehlt ein Argument, das diese Bedingungen zu einer widersprüchlichen Relation zwischen den beiden Zusatzrichtungen und den Produkten mit $A$ verschärft. Insbesondere enthält (E4) die Multiplikation mit $C$ statt mit $A$; man darf die dabei auftretenden Bildräume nicht miteinander identifizieren. (Sy4) enthält den nicht kontrollierten Term $H=J^{-1}J'$, und die Schnittdimension 18 in (Z2) sagt noch nicht, wie dieser Schnitt unter Multiplikation mit $A$ liegt. Keine dieser offenen Stellen wird durch Weglassen des bewegten Rahmens behoben. Ein statischer Quotient mit zwei formalen Zusatzrichtungen ist umgekehrt noch kein Modell aller vier Brent-Gleichungen. Ich habe weder eine vollständige Ergänzung noch einen vollständigen Ausschluss bewiesen.

**offen.** Abbruch gemäß dem Auftrag an dieser Stelle nach Teilfrage 1. Die Verträglichkeit mit (Q4+) und dem Multiplikationsrang mindestens 5 wurde nicht entschieden und wird hier nicht weiter angegriffen. Eine Gegenlesung sollte zuerst die Quotientenidentitäten (H4)/(Sy4), danach die generische Umwahl (Shift)/(Span2) und insbesondere den Wechsel von $J(z)$ zu $J(w)$ in §5 prüfen. Die elementare Ableitungsregel in §2 und die Rangargumente in §3 können separat geprüft werden. Keine unabhängige Gegenlesung oder Lean-Formalisation dieser neuen Aussagen. Es wurden ausschließlich symbolische Beweise und Dimensionsargumente durchgeführt, keine Rechnungen an Punktlisten, keine Suche, keine Untersuchung anderer Formate und keine Rangschrankenfolgerung.
