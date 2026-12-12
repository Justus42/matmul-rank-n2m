Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Astra 558/115 – §§4–6

**Lesestand:** `main`, Commit `1d8802111fd9ae588da694fb7a0eb8dac891b205`.

**Lesebasis:** [astra-steigung-558-115.md](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/erkundung/steigung-150-31/astra-steigung-558-115.md), das zugehörige Python-Zertifikat sowie die einschlägigen Lean-Satzsignaturen. §3.2 wird auftragsgemäß als bereits gegengelesen übernommen.

## 0. Ergebnis

Ich finde **keine mathematische Lücke in §4 und insbesondere keinen unzulässigen doppelten Dimensionsabzug in §4.2.** Die beiden Abzüge werden auf unterschiedlichen Abbildungen vorgenommen und sind gleichzeitig zulässig, selbst wenn sich $D_a$ und $D_c$ vollständig überlappen sollten.

Auch die anschließenden Steigungsrechnungen sind korrekt.

| Aussage | Charakteristik 2 | Charakteristik ≠ 2 |
|---|---|---|
| Zeile (7) | trägt | trägt |
| Zeile (9) | trägt | trägt |
| Zeile (10) | trägt | trägt |
| Zeile (11) | trägt | trägt |
| Steigungsfolgerung | $558/115$ | $1626/335$ |

Das Urteil gilt unter den übernommenen Eingängen aus §§2–3. Es ist eine mathematische Gegenlesung, keine Lean-Verifikation.

## 1. Zeile (7): Übergang aus §3

Aus (5) und (6) stehen zur Verfügung:

$$f\le b+q_Y\le y,$$

$$B\le\mu\le b+f-T.$$

Unmittelbar folgt

$$
\begin{aligned}
B+T+q_Y
&\le b+f+q_Y\\
&=(b+q_Y)+f\\
&\le 2y.
\end{aligned}
$$

Die Rechnung benutzt den vollen ersten Fehlerraum $\mathcal F$. Es wird keine Faktorisierung über die bloße $\Omega$-Restriktion vorgenommen.

Insbesondere bleibt der gesamte $Y$-Rang berücksichtigt.

**Urteil zu (7): trägt in jeder Charakteristik.**

## 2. Gegenlesung §4.1 – die untere Schranke für die Dimensionsabzüge

### 2.1 Gemischte Syzygie und Vorzeichen in (8)

Für $h\in H$ gilt

$$j_\times=(0,a_2h,-a_1h)\in\mathcal J,$$

weil die koordinatenweisen Multiplikationen kommutieren.

Aus der Definition des ersten Brent-Fehlers folgt

$$
\begin{aligned}
u_B(j_\times)
={}&a_1\pi(a_2h)-a_2\pi(a_1h)\\
&-(b_1a_2-b_2a_1)h.
\end{aligned}
$$

Andererseits ist

$$
\begin{aligned}
a_1u_2(h)-a_2u_1(h)
={}&a_1\pi(a_2h)-a_2\pi(a_1h)\\
&+(a_1c_2-a_2c_1)h.
\end{aligned}
$$

Mit

$$a_1c_2-a_2c_1=a_1b_2-a_2b_1$$

stimmen beide Ausdrücke überein.

Für $\lambda=(1,t)$ gilt zusätzlich

$$a_\lambda u_2-a_2u_\lambda=a_1u_2-a_2u_1.$$

Die $t$-Terme heben sich exakt auf. Weder eine Division durch zwei noch eine charakteristikspezifische Identität wird benötigt.

**Befund:** (8) ist mit den angegebenen Vorzeichen korrekt.

### 2.2 Der Raum $P$

Definiert wird

$$P=\{h\in H:u_\lambda(h)=0,\ u_2(h)|_Y=0\}.$$

Dies ist der Kern der Paarabbildung

$$H\longrightarrow\mathcal F\times\mathcal F|_Y,\qquad h\longmapsto(u_\lambda(h),u_2(h)|_Y).$$

Ihr Rang ist höchstens $f+q_Y$. Folglich

$$\dim P\ge n-f-q_Y.$$

Dabei wird keine Unabhängigkeit der beiden Komponenten vorausgesetzt.

Für $h\in P$ gilt $u_2(h)\in U_S$, weil der erste Fehler in $\mathscr S$ liegt und seine $Y$-Restriktion verschwindet.

Gleichung (8) ergibt

$$a_\lambda u_2(h)=u_B(j_\times)\in\mathscr S.$$

Da koordinatenweise Multiplikation den Träger nicht vergrößert, liegt auch dieses Produkt in $V_\Omega$. Somit

$$a_\lambda u_2(h)\in U_S$$

und daher

$$u_2(P)\subseteq D_a.$$

Die Trägerbedingung ist vollständig erfüllt.

**Befund:** Der erste Rangabzug in §4.1 ist korrekt.

### 2.3 Der Raum $P_0$

Setze

$$P_0=\ker(u_2|_P).$$

Auf $P_0$ verschwinden sowohl $u_\lambda$ als auch $u_2$. Da die Richtungen $\lambda,2$ eine Basis bilden, ist

$$P_0=H\cap\ker u_1\cap\ker u_2.$$

Die Hasse-Rückkehr aus (3) liefert

$$w_\lambda(h),w_2(h)\in U_S.$$

Aus (4) folgt damit

$$c_\lambda\psi(h),c_2\psi(h)\in U_S.$$

Für $x=c_\lambda\psi(h)$ gilt

$$c_2x=c_\lambda(c_2\psi(h))\in c_\lambda U_S.$$

Also

$$c_\lambda\psi(P_0)\subseteq D_c.$$

Da $c_\lambda$ auf $\Omega$ invertierbar ist und $\psi$ auf $\Omega$ getragen wird, ist der Kern der betrachteten Abbildung genau

$$\ker(c_\lambda\psi|_{P_0})=E_0.$$

Hier ist die Gleichheit, nicht lediglich eine Inklusion, gerechtfertigt.

Daraus folgt

$$\dim P_0\le i_c+N-a_*.$$

Zusammen mit der vorhergehenden Rangrechnung:

$$
\begin{aligned}
n-f-q_Y
&\le\dim P\\
&\le i_a+\dim P_0\\
&\le i_a+i_c+N-a_*.
\end{aligned}
$$

Wegen $n-N=B$ erhält man

$$\boxed{i_a+i_c\ge B+a_*-f-q_Y.}$$

**Urteil zu (9): trägt.**

Die mögliche Überlappung von $D_a$ und $D_c$ ist unerheblich. Die Rechnung erfolgt über eine Kernfiltration auf $P$, nicht über die Dimension von $D_a+D_c$.

## 3. Gegenlesung §4.2 – Quotient und gleichzeitige Dimensionsabzüge

Dies ist der entscheidende Abschnitt des Entwurfs.

### 3.1 Dimension von $W'$

Mit

$$W'=\{h\in W:u_\lambda(h)|_Y=0\}$$

ist $W'$ der Kern einer Abbildung von Rang höchstens $q_Y$. Daher

$$\dim W'\ge s-q_Y.$$

Der Verlust von $2q_Y$ bei der anschließenden Paarabbildung ist folglich zulässig.

### 3.2 Injektivität im Quotienten

Betrachtet wird

$$
\begin{aligned}
\Phi:W'\times W'&\longrightarrow V/(c_\lambda U_S),\\
(h,k)&\longmapsto[c_\lambda(c_\lambda h+c_2k)].
\end{aligned}
$$

Angenommen, $\Phi(h,k)=0$. Dann existiert $u\in U_S$ mit

$$c_\lambda(c_\lambda h+c_2k)=c_\lambda u.$$

Auf $\Omega$ darf durch $c_\lambda$ dividiert werden.

Auf $Y$ verschwinden sowohl $u$ als auch $c_\lambda h+c_2k$. Daher gilt im gesamten Umgebungsraum

$$c_\lambda h+c_2k=u\in U_S.$$

Ausgeschrieben:

$$c_1h+c_2(th+k)\in K'.$$

Wegen $h,th+k\in H$ ist die Separation (2) anwendbar. Sie ergibt

$$h=0,\qquad th+k=0,$$

also $k=0$.

**Befund:** Die Quotientenabbildung ist tatsächlich injektiv. Die Division auf $\Omega$ wird nicht unzulässig auf $Y$ ausgedehnt.

### 3.3 Liftgleichung und Bildinklusion

Die Liftgleichung lautet auf $W'$

$$c_\lambda h=a_\lambda\psi(h)-\psi(a_\lambda h)+u_\lambda(h).$$

Sie stimmt mit `psi_liftH_eq` in [SlopeTwentyOne.lean](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/lean/YangBounds/SlopeTwentyOne.lean#L117) überein.

Zwei Voraussetzungen sind wichtig: $a_\lambda h\in H$ aufgrund $h\in W$, und $u_\lambda(h)\in U_S$ aufgrund $h\in W'$.

Ausgeschrieben erhält man

$$
\begin{aligned}
&c_\lambda(c_\lambda h+c_2k)\\
={}&a_\lambda\big(c_\lambda\psi(h)+c_2\psi(k)\big)\\
&-\big(c_\lambda\psi(a_\lambda h)+c_2\psi(a_\lambda k)\big)\\
&+c_\lambda u_\lambda(h)+c_2u_\lambda(k).
\end{aligned}
$$

Die vier auftretenden $\psi$-Produkte gehören nach (4) zu $\mathcal M$. Der vorletzte Summand verschwindet im Quotienten, und der letzte gehört zu $c_2U_S$.

Damit ist die behauptete Bildinklusion vollständig hergeleitet:

$$\operatorname{im}\Phi\subseteq p(\mathcal M+a_\lambda\mathcal M+c_2U_S),$$

wobei $p$ die Quotientenprojektion bezeichnet.

Auch hier stimmen die Vorzeichen in Charakteristik ungleich zwei.

### 3.4 Die beiden Dimensionsabzüge

Zur unabhängigen Kontrolle der Tabellenrechnung in §4.2 schreibe ich die verwendete Filtration explizit aus.

**Filtration im Quotienten $V/(c_\lambda U_S)$:**

| Stufe | Raum | Dimensionsschranke | Zuwachs |
|---|---|---|---|
| 1 | $Q_1=p(\mathcal M)$ | $\mu$ | höchstens $\mu$ |
| 2 | $Q_2=Q_1+p(a_\lambda\mathcal M)$ | $2\mu-i_a$ | $\Delta_2\le\mu-i_a$ |
| 3 | $Q_3=Q_2+p(c_2U_S)$ | $2\mu+b-i_a-i_c$ | $\Delta_3\le b-i_c$ |

**Erster Dimensionsabzug $i_a$.**

Betrachte die lineare Abbildung

$$L_a:\mathcal M\longrightarrow (V/(c_\lambda U_S))/Q_1,$$

$$x\longmapsto p(a_\lambda x)+Q_1.$$

Für jedes $x\in D_a$ gilt

$$x\in U_S\subseteq\mathcal M$$

und

$$a_\lambda x\in U_S\subseteq\mathcal M.$$

Somit $D_a\subseteq\ker L_a$. Der Rangsatz ergibt

$$\dim(Q_2/Q_1)=\operatorname{rk}L_a\le\mu-i_a.$$

**Zweiter Dimensionsabzug $i_c$.**

Nun betrachte die andere lineare Abbildung

$$L_c:U_S\longrightarrow (V/(c_\lambda U_S))/Q_2,$$

$$x\longmapsto p(c_2x)+Q_2.$$

Für $x\in D_c$ gilt definitionsgemäß

$$c_2x\in c_\lambda U_S.$$

Also bereits

$$p(c_2x)=0.$$

Folglich $D_c\subseteq\ker L_c$, und wiederum liefert der Rangsatz

$$\dim(Q_3/Q_2)=\operatorname{rk}L_c\le b-i_c.$$

### 3.5 Sind beide Abzüge gleichzeitig zulässig?

**Ja.**

Die beiden Kerne gehören zu verschiedenen linearen Abbildungen:

$$L_a:\mathcal M\longrightarrow\cdots$$

und

$$L_c:U_S\longrightarrow\cdots.$$

Die abzuschätzenden Dimensionen sind aufeinanderfolgende Quotientendimensionen. Es gilt exakt

$$\dim Q_3=\dim Q_1+\dim(Q_2/Q_1)+\dim(Q_3/Q_2).$$

Selbst im Extremfall $D_a=D_c$ bleiben beide Rangabschätzungen gültig. Es wird nicht behauptet, dass ein einzelner Kern die Dimension $i_a+i_c$ habe.

Außerdem kann das Hinzufügen von $a_\lambda\mathcal M$ den Kern der anschließenden Abbildung $L_c$ nur vergrößern, nicht verkleinern.

Somit gilt

$$\dim Q_3\le2\mu+b-i_a-i_c.$$

Wegen der Injektivität von $\Phi$:

$$\boxed{2s-2q_Y\le2\dim W'\le2\mu+b-i_a-i_c.}$$

**Urteil zu (10): trägt ohne zusätzliche Disjunktheitsannahme.**

## 4. Herleitung von Zeile (11)

Aus (9) und (10):

$$
\begin{aligned}
2s-2q_Y
&\le2\mu+b-i_a-i_c\\
&\le2\mu+b-B-a_*+f+q_Y.
\end{aligned}
$$

Umstellen ergibt

$$2s+B+a_*\le2\mu+b+f+3q_Y.$$

Mit $\mu\le b+f-T$ aus (6):

$$
\begin{aligned}
2s+B+a_*+2T
&\le3b+3f+3q_Y\\
&=3(b+q_Y)+3f.
\end{aligned}
$$

Schließlich folgt aus (5)

$$\boxed{2s+B+a_*+2T\le6y.}$$

Dabei ist $y=g+2d$.

Alle verwendeten Ungleichungen haben die richtige Richtung. Insbesondere geht der Verlust $q_Y$ aus beiden Urbildrechnungen mit dem korrekten Gesamtkoeffizienten drei ein.

**Urteil zu (11): trägt in jeder Charakteristik.**

## 5. Gegenlesung §5 – Steigungsfolgerungen

Die übernommenen Dimensionsgleichungen (12) und die Nichtnegativitäten stimmen mit den Satzsignaturen in [SlopeDimensions.lean](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/lean/YangBounds/SlopeDimensions.lean#L56) überein. Auch die Schranke $L\le n+5v$ ist in `quadratic_target_bound` vorhanden.

### 5.1 Charakteristik zwei

Die drei verwendeten Eingänge stimmen mit `quadratic_budget_two`, `ret20` und `ret0_v` überein:

$$6N\le L+q_Y+3T+\delta,$$

$$\delta+r_1+r_2\le k_0+3a_*,$$

$$k_0\le N-a_*+4v+q_Y.$$

Hierzu wurden insbesondere [SlopeSixtyThreeFinal.lean](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/lean/YangBounds/SlopeSixtyThreeFinal.lean#L120) und [SlopeQuadraticReturn.lean](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/lean/YangBounds/SlopeQuadraticReturn.lean#L458) abgeglichen.

Da $a_*$ der Rang des geordneten Paarbildes ist, gilt

$$a_*\le r_1+r_2.$$

Damit

$$\delta\le N+a_*+4v+q_Y.$$

Einsetzen in das quadratische Budget liefert

$$5N\le n+9v+2q_Y+3T+a_*.$$

Mit $N=n-B$ und $n=s+v$:

$$4s\le5B+5v+2q_Y+3T+a_*.$$

Das ist exakt (13).

Die Linearkombination

$$3\cdot(11)+2\cdot(7)+(13)$$

in Restform ergibt

$$10s+2a_*+5T\le22y+5v.$$

Einsetzen beider Dimensionsgleichungen aus (12) ergibt korrekt

$$\boxed{115r-558m\ge5g+2v+44e+17h_*+2a_*+5T.}$$

Alle Koeffizienten der rechten Seite sind nichtnegativ.

**Urteil zu (14): trägt.**

### 5.2 Charakteristik ungleich zwei

Der verwendete Satz `quadratic_dimension_budget` in [SlopeQuadraticBound.lean](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/lean/YangBounds/SlopeQuadraticBound.lean#L20) lautet in der Notation des Entwurfs

$$6N\le L+q_Y+3T.$$

Mit $L\le n+5v$ erhält man

$$5s\le6B+6v+q_Y+3T.$$

Das ist (15).

Die Linearkombination

$$5\cdot(11)+(7)+(15)$$

ergibt in Restform

$$15s+5a_*+8T\le32y+6v.$$

Nach Verdoppeln und Einsetzen aus (12) folgt

$$\boxed{335r-1626m\ge15g+7v+128e+49h_*+10a_*+16T.}$$

Auch hier stimmen sämtliche Koeffizienten.

Es wird kein Eingang benötigt, der ausschließlich in Charakteristik zwei gilt.

**Urteil zu (16): trägt.**

### 5.3 Körpererweiterung und Rückschluss

Die Verwendung eines unendlichen bewegten Körpers für die Wahl von $\lambda$ ist zulässig. Die Körpererweiterung verändert die Charakteristik nicht; ein über dem Ausgangskörper gegebenes Verfahren bleibt nach Erweiterung ein Verfahren derselben Länge.

Das Entfernen von Nullsummanden kann die Länge nur verkleinern. Die reine Längenuntergrenze überträgt sich deshalb korrekt auf das ursprüngliche Verfahren.

Keine Lücke festgestellt.

## 6. Gegenlesung §6 – Zertifikat und Randpunkte

Die beiden reduzierten LP-Punkte wurden durch direktes Einsetzen kontrolliert.

| Rest | Char. 2 | Char. ≠ 2 |
|---|---:|---:|
| Erste Dimensionsgleichung (12) | 0 | 0 |
| Zweite Dimensionsgleichung (12) | 0 | 0 |
| Zeile (7) | 0 | 0 |
| Zeile (11) | 0 | 0 |
| Quadratische Schranke (13)/(15) | 0 | 0 |

Damit werden die behaupteten Werte im jeweiligen reduzierten System tatsächlich erreicht.

**Steigungswerte der beiden Zweige:**

| | Charakteristik 2 | Charakteristik ≠ 2 |
|---|---:|---:|
| Steigung | $558/115\approx 4{,}852174$ | $1626/335\approx 4{,}853731$ |
| Gewinn gegenüber | $354/73$ | $1722/355$ |
| Differenz | $24/8395$ | $72/23785$ |

Auch die negativen Reste der alten LP-Punkte stimmen:

| Vergleichspunkt | Rest von (11) |
|---|---:|
| #1002, normiert auf $m=47$ | −12 |
| #1000, normiert auf $m=355$ | −72 |

Die Bruchdifferenzen, die quantitativen Vergleiche aus §5.3 und die Kontrollwerte für die bekannten Verfahren sind rechnerisch korrekt.

Das [Python-Zertifikat](https://github.com/Justus42/matmul-rank-n2m/blob/1d8802111fd9ae588da694fb7a0eb8dac891b205/erkundung/steigung-150-31/zertifikat_558_115.py) verwendet eine hinreichende Prüfmethode: Da die geprüften Identitäten homogen und linear sind, genügt ihre Auswertung auf den 17 Einheitsvektoren.

Ich habe den Zertifikatscode gelesen und die entscheidenden Identitäten unabhängig algebraisch nachvollzogen, das Originalskript jedoch nicht erneut ausgeführt.

Die Einschränkung auf das reduzierte LP-System wird im Entwurf ausdrücklich genannt. Es liegt keine Verwechslung zwischen einem LP-Punkt und einem realisierbaren bilinearen Verfahren vor.

## 7. Lücken- und Reparaturprotokoll

| Ort | Beanstandung | Reparatur |
|---|---|---|
| §4.1, gemischte Syzygie | Keine | Nicht erforderlich |
| §4.1, Träger von $a_\lambda u_2(h)$ | Keine | Nicht erforderlich |
| §4.1, Kern auf $P_0$ | Keine | Nicht erforderlich |
| §4.2, Quotienteninjektivität | Keine | Nicht erforderlich |
| §4.2, Liftgleichung | Keine | Nicht erforderlich |
| §4.2, gleichzeitige Dimensionsabzüge | Keine | Nicht erforderlich |
| §5.1, quadratisches Budget | Keine | Nicht erforderlich |
| §5.2, Linearkombination | Keine | Nicht erforderlich |
| §6, reduzierte LP-Punkte | Keine | Nicht erforderlich |

Als rein redaktionelle Verbesserung könnte Astra in §4.2 die beiden Abbildungen $L_a$ und $L_c$ explizit angeben. Das würde die entscheidende Frage der gleichzeitigen Abzüge noch leichter formal überprüfbar machen. Eine mathematische Reparatur ist dies nicht.

Die Abbruchregel musste an keiner Stelle angewendet werden.

## 8. Schlussurteil

| Zeile | Char. 2 | Char. ≠ 2 |
|---|---|---|
| (7) $B+T+q_Y\le2(g+2d)$ | **Trägt** | **Trägt** |
| (11) $2s+B+a_*+2T\le6(g+2d)$ | **Trägt** | **Trägt** |

Unter den übernommenen Voraussetzungen bestehen damit nach dieser Gegenlesung beide Steigungsfolgerungen:

$$\boxed{\operatorname{char}K=2:\quad115r\ge558m}$$

$$\boxed{\operatorname{char}K\ne2:\quad335r\ge1626m}$$

**Die zentrale Sorge eines doppelten Dimensionsabzugs ist ausgeräumt.** Ich sehe keinen Reparaturbedarf vor einer Lean-Formalisierung der beiden neuen Zeilen.

Keine neuen Ergebnisse, keine Repo-Änderungen, kein Lean-Bau und keine Statusaufwertung.
