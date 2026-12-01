# Defektklassifikation bei d = 0: Faseridentität und Büschel-Argument

Archivfassung der ChatGPT-Antwort vom 1. Dezember 2026, nach den Einwänden von Claude präzisiert. Status: Erkundung, kein neuer Lean-Beweis, keine unabhängige Prüfung und kein Ausschluss der Länge 59 oder 64. Die hier hergeleiteten Aussagen sind von den vorhandenen formalisierten Sätzen zu unterscheiden. Die weitere Forschung an dieser Linie wird hier nicht fortgesetzt.

## 1. Voraussetzungen und Notation

Betrachtet werden bilineare Algorithmen für $\langle 3,2,m\rangle$ der Länge $r$, mit der Notation aus `hebel-sol.md` (Zeilen 47–71) und `antwort.md` (Zeilen 94–96). Die Vektormultiplikation ist koordinatenweise. Es seien

$$
\begin{aligned}
x&=5r-24m,\nk&=\dim K'=r-3m,\nz&=\dim J^3_0=6m-r+g,\nd&=\dim K''-k-z,\n\delta&=g+d,\n\dim K''&=3m+\delta,\nn&=\dim D_N,\ns&=\dim V_0,\nv&=n-s,\ne&=3k-3m+n-\dim K'',\nh_*&=z-3n+s.
\end{aligned}
$$

Die Budgetidentitäten lauten

$$x=v+g+2d+2e+h_*,$$

$$s=\frac{3m-8x}{5}+2g+3d+3e+h_*.$$

Für $m=12,r=59,d=0$ folgt

$$
\begin{aligned}
x&=7, &k&=23, &z&=13+g,\\
\dim K''&=36+g, &n&=3+g+e, &s&=n-v,\\
v+g+2e+h_*&=7.
\end{aligned}
$$

Es sei $Y$ die Menge der Rang-eins-Formen und $\Omega$ ihr Komplement (Rang-zwei-Formen im skalierten Rahmen). Die Fasern sind die Fasern von $\xi(t)=(a_1(t),a_2(t))$. Setze

$$D=\{(u,w)\in K'\times K':(b_0u-w)|_Y=0\},\qquad p=\dim D=2k-|Y|.$$

Hier ist $p=e_D$ aus `antwort.md`, Zeile 94, nicht die Koeffizientenabbildung $p$ aus dessen Abschnitt 1. Ferner

$$Z=\Theta(J^3_0),\qquad U=K'\cap K^\Omega.$$

**Rahmenwahl (Klarstellung zu Claudes erstem Einwand).** Der neue Büschel-Hilfssatz wird für einen Algorithmus formuliert, der bereits (SC), (SN2), (FE), (FB) erfüllt. Insbesondere wird (T15) im normalisierten Rahmen benutzt. Es wird keine Invarianz von $d,g,p,s$ unter einem nachträglichen Rahmenwechsel behauptet.

Bei einem hypothetischen Rang-59-Algorithmus (bzw. Rang 64 für $m=13$) kann man zuerst über einen unendlichen Erweiterungskörper gehen und dann `YangBounds.R328.frame_b0` anwenden. Nullformen können wegen der vorhandenen Familienuntergrenzen nicht vorkommen, da man sie sonst entfernen und die Untergrenze verletzen würde. Der Satz `frame_b0` ist für beliebige $m,r$ formuliert; er liefert alle vier Rahmeneigenschaften zugleich. **Erst danach** werden die Defekte des so erhaltenen Algorithmus bestimmt. Es ist nicht erforderlich und nicht gezeigt, dass sie mit denen eines vorherigen Rahmens übereinstimmen.

Die quantifizierte Voraussetzung von `b0_change` (SN1 für den geänderten Algorithmus) wird nicht weggelassen; sie steckt bereits im nachgewiesenen `frame_b0`. (FB) bedeutet ausdrücklich: Für $t,t'\in\Omega$ gilt aus $\xi(t)\ne\xi(t')$ die Folgerung $b_0(t)\ne b_0(t')$. Im folgenden Argument wird nur diese Eigenschaft genutzt, keine Aussage über beliebige invertierbare Basiswechsel.

Quellen: [`R328Frame.lean`, Zeilen 193–219](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328Frame.lean#L193-L219), [`s12_328_bauplan.md`, §6.2, Nachtrag S12-10](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/prosa/s12_328_bauplan.md).

## 2. Dimensionsidentität im Gleichheitsfall (neue Herleitung aus vorhandenen Sätzen)

**Behauptung.** Für beliebige $m,r$ im Rahmen (SC), (FE) gilt bei $d=0$:

$$K^\Omega=U\oplus Z,\qquad \dim U=p-g,\qquad g\le p\le 2g.$$

Wenn zusätzlich $p=2g$, dann $D=U\times U$.

**Beweis.** K1 gibt im Gleichheitsfall $d=0$ die Modulstruktur von $K''$ und die direkte Summe $K''=K'\oplus Z$. Außerdem ist $\Theta$ auf $J^3_0$ injektiv, sodass $\dim Z=z$.

**Trägerinklusion (Klarstellung zu Claudes zweitem Einwand).** Für $j=(j_0,j_1,j_2)\in J^3_0$ gilt per Definition $j_0+a_1j_1+a_2j_2=0$. Daher

$$
\Theta(j)=b_0j_0+b_1j_1+b_2j_2
=(b_1-a_1b_0)j_1+(b_2-a_2b_0)j_2=c_1j_1+c_2j_2.
$$

Auf $Y$ verschwinden $c_1$ und $c_2$ nach (SC), weil die beiden Spalten einer Rang-eins-Form proportional sind und $a_0=1$ ist. Folglich $Z\subseteq K^\Omega$. Dies hängt von keiner numerischen Dimension des Formats $3\times2\times8$ ab. Die Identität ist bereits Teil von `Fam.decomp_gen` für beliebige $m,r$.

Nach (FE) liegt jede Faser entweder ganz in $Y$ oder ganz in $\Omega$; auf einer Faser $T\subseteq\Omega$ sind die skalierten Formen gleich, insbesondere ist $b_0$ konstant. Die Modulstruktur erlaubt die Multiplikation mit dem Faserindikator $\chi_T$ (polynomiale Interpolation auf der endlichen Menge verschiedener $a$-Punkte). Nach (T8) gilt $K^r=K''+b_0K'$; damit

$$K^T=\chi_T K''+b_0(T)\chi_T K'=\chi_T K''\subseteq K''.$$

Die letzte Gleichheit benutzt $K'\subseteq K''$. Summation über die Fasern in $\Omega$ liefert $K^\Omega\subseteq K''$. Für $w\in K^\Omega$ zerlege nun $w=k'+\zeta$ nach K1. Wegen $\zeta\in Z\subseteq K^\Omega$ ist $k'\in U$. Die Summe ist direkt, da $K'\cap Z=0$. Somit $K^\Omega=U\oplus Z$.

Aus (D1) folgt $|\Omega|=r-(2k-p)=6m-r+p$. Deshalb

$$\dim U=|\Omega|-z=(6m-r+p)-(6m-r+g)=p-g.$$

Insbesondere $p\ge g$. Aus (K2) folgt $2(r-\dim K'')\le |Y|$, also $p\le2g$ für $d=0$. Alternativ folgt diese obere Grenze auch aus $U\times U\subseteq D$, denn beide Komponenten eines Paares in $U\times U$ verschwinden auf $Y$. Bei $p=2g$ sind die Dimensionen gleich, und $D=U\times U$. $\square$

Quellen: [`Fam3K1.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K1.lean), [`FamBrent.lean`, `decomp_gen`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/FamBrent.lean), [`Fam3K2.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K2.lean), Bauplan Stufe 12, Schritte (5.1)–(5.7).

Weitere bereits formalisierte Konsequenzen, aus (K3), (E0), (E1):

$$s\le 2p,\qquad p=0\Longrightarrow 3n\le m,\qquad p=1\Longrightarrow s\le1.$$

Quellen: [`Fam3K3.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K3.lean), [`R328E0.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328E0.lean), [`R328E1.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328E1.lean).

## 3. Neuer Hilfssatz: Drei Fasern genügen (Prosabeweis, unter Prüfvorbehalt)

**Behauptung.** Sei ein Algorithmus für beliebige $m,r$ mit (SC), (SN2), (FE), (FB) gegeben. Wenn $d=0$, $g=1$ und $p=2$, dann $s\le1$. Zusammen mit (E1) folgt für $d=0,g=1$ stets $s\le1$.

**Beweis.** Nach §2 gilt $\dim U=1$ und $D=U\times U$. Wähle $w\ne0$ mit $U=Kw$.

### 3.1 Faserlokalisierung

Für $\lambda=(\lambda_1,\lambda_2)\in K^2$ setze

$$\ell=\lambda_1a_1+\lambda_2a_2,\qquad c=\lambda_1c_1+\lambda_2c_2.$$

Die Abbildungen $F_\lambda:D_N\to D$ und $G(u,q)=b_0u-q$ sind diejenigen aus (D2)–(D4). Für $h\in V_0$ liegen $h,\ell h\in D_N$. Schreibe $F_\lambda(h)=(u,q)$ und $F_\lambda(\ell h)=(u',q')$. Die Identität (D3) lautet

$$c^2h=cu+\ell G(F_\lambda(h))-G(F_\lambda(\ell h)).$$

Für jede Faser $T\subseteq\Omega$ wähle $\lambda$ mit $c(T)\ne0$ (mindestens eines von $c_1(T),c_2(T)$ ist nicht null). Da alle Fehlerkomponenten in $U$ liegen und $c,\ell,b_0$ auf $T$ konstant sind, folgt nach Multiplikation mit $\chi_T$ und Division durch $c(T)^2$:

$$\chi_T V_0\subseteq\chi_T U.$$

### 3.2 Existenz von drei geeigneten Auswertungsstellen

Angenommen $s\ge2$, und wähle $0\ne h\in V_0$. Nach (T15) sind $h,a_1h,a_2h$ linear unabhängig. Die drei Tripel

$$
\begin{aligned}
j^{(1)}&=(-a_1h,h,0),\\
j^{(2)}&=(-a_2h,0,h),\\
j^{(3)}&=(0,-a_2h,a_1h)
\end{aligned}
$$

liegen in $J^3_0$. Sie sind linear unabhängig: In einer Nullrelation mit Koeffizienten $\alpha,\beta,\gamma$ ist die zweite Komponente $\alpha h-\gamma a_2h=0$, also $\alpha=\gamma=0$, und die dritte liefert $\beta=0$. Durch die Injektivität von $\Theta$ auf $J^3_0$ sind daher die Bilder

$$c_1h,\qquad c_2h,\qquad \omega_{12}h,\qquad \omega_{12}=a_1b_2-a_2b_1,$$

linear unabhängig. Sie verschwinden auf $Y$ und sind auf jeder Faser $T\subseteq\Omega$ jeweils skalare Vielfache von $\chi_T h$, weil sämtliche skalierten $\alpha$-Koeffizienten dort konstant sind. Ihr Spann liegt also in der Summe der Geraden $K\chi_T h$ über die Fasern mit $\chi_T h\ne0$. Da er Dimension 3 hat, gibt es mindestens drei verschiedene solche Fasern.

Nach §3.1 gilt auf jeder dieser Fasern $\chi_T w\ne0$. Wähle auf jeder der drei Fasern einen Index $t_i$ mit $w(t_i)\ne0$. **Die bereits vorausgesetzte Eigenschaft (FB)** liefert für diese drei Indizes paarweise verschiedene Werte $X_i=b_0(t_i)$, denn ihre $\xi$-Werte sind verschieden. Es erfolgt kein weiterer Basiswechsel und es wird keine neue Behauptung über den Nenner in `b0_change` benötigt.

### 3.3 Das vorhandene Büschel-Lemma

Wegen $D=U\times U$ existieren eindeutige lineare Formen $R_i,S_i:D_N\to K$ mit

$$F_{e_i}(h)=(R_i(h)w,S_i(h)w),\qquad i=1,2.$$

Setze $R=(R_1,R_2)$ und $S=(S_1,S_2)$, also lineare Abbildungen $D_N\to K^2$. Für die drei in §3.2 gewählten Stellen ergibt (D2)

$$X_iR(h)-S(h)=\frac{(\pi(h)+b_0h)(t_i)}{w(t_i)}\,(c_1(t_i),c_2(t_i)).$$

Somit hat $X_iR-S$ für drei verschiedene $X_i$ Rang höchstens eins. `YangBounds.R328.pencil` liefert entweder

- (A1) ein $\lambda\ne0$ mit $\lambda\cdot R=\lambda\cdot S=0$ auf $D_N$;
- (A2) eine Linearform $f\ne0$ auf $D_N$, sodass $R=S=0$ auf $\ker f$.

Die Linearität von $F_\lambda$ in $\lambda$ erlaubt den unveränderten Schluss aus Schritt (5.18) des vorhandenen Bauplans. Im Fall A1 gilt $F_\lambda(h)=F_\lambda(\ell h)=0$ für jedes $h\in V_0$, also $c^2h=0$ durch (D3) und $h=0$ durch (D4). Im Fall A2 wähle wegen $s\ge2$ einen Nichtnullvektor $h\in V_0\cap\ker f$. Die Linearform $\lambda\mapsto\lambda_1f(a_1h)+\lambda_2f(a_2h)$ auf $K^2$ besitzt einen Nichtnullvektor im Kern. Für dieses $\lambda$ liegen $h,\ell h\in\ker f$ und daher $F_\lambda(h)=F_\lambda(\ell h)=0$. Wieder liefern (D3), (D4) den Widerspruch $h=0$. Somit $s\le1$. $\square$

Für $g=1$ ist nach §2 entweder $p=1$ (E1) oder $p=2$ (neuer Hilfssatz). Der Beweis enthält keine Division durch 2. Er ist in Prosa für beliebige Charakteristik formuliert, sofern die Rahmeneigenschaften gelten; die Formalisierung und unabhängige Prüfung stehen aus.

Quellen: [`R328D.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328D.lean), [`R328Buendel.lean`, `pencil`](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/R328Buendel.lean#L79), [`s12_328_bauplan.md`, (5.11), (5.14)–(5.18)](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/prosa/s12_328_bauplan.md), [`ergebnisse/rang-328.md`, §3](https://github.com/Justus42/matmul-rank-n2m/blob/main/ergebnisse/rang-328.md).

## 4. Reproduzierbare Enumeration

Das eigenständige Skript `defektklassifikation_erweitert.py` übernimmt die Basisfilter der vorherigen Enumeration unverändert. Es behandelt ausschließlich $d=0$ im normalisierten Rahmen und gibt nach jedem zusätzlichen Filter die Zahl der Kerntupel $(g,d,e,h_*,v,s)$ sowie der Projektion auf Kerntupel und $p$ aus. Die Stufe `Buendel` ist gesondert als neuer Prosabeweis gekennzeichnet. Die vollständige Ausgabe steht in `defektklassifikation_erweitert_ausgabe.txt`.

```sh
python defektklassifikation_erweitert.py --conditions
python defektklassifikation_erweitert.py --csv-dir restfaelle
```

Die CSV-Dateien enthalten je Stufe die Projektion auf $(g,d,e,h_*,v,s,p)$, nicht sämtliche Hilfsparameter. Keine externen Bibliotheken nötig. Beide Formate wurden am 1.12.2026 mit Python ausgeführt.

| Stufe | m=12: Kerntupel | m=12: mit p | m=13: Kerntupel | m=13: mit p |
|---|---:|---:|---:|---:|
| Basis | 22 | 76 | 32 | 125 |
| Faseridentität | 22 | 64 | 32 | 103 |
| E0 | 22 | 64 | 32 | 103 |
| E1 | 22 | 62 | 32 | 101 |
| Büschel (unter Prüfvorbehalt) | 18 | 58 | 27 | 96 |

Die vier ausgeschlossenen Kerntupel für $m=12$ (nach E1 und neuem Hilfssatz):

| g | d | e | h* | v | s |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 4 | 2 | 2 |
| 1 | 0 | 1 | 1 | 3 | 2 |
| 1 | 0 | 1 | 2 | 2 | 3 |
| 1 | 0 | 2 | 0 | 2 | 4 |

Zusatzrechnung für $m=13$ (gleicher Hilfssatz, keine neue mathematische Annahme):

| g | d | e | h* | v | s |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 5 | 2 | 2 |
| 1 | 0 | 1 | 2 | 3 | 2 |
| 1 | 0 | 1 | 3 | 2 | 3 |
| 1 | 0 | 2 | 0 | 3 | 3 |
| 1 | 0 | 2 | 1 | 2 | 4 |

Diese Zahlen betreffen notwendige numerische Bedingungen, keine existierenden Verfahren. Die erneute Ausführung validiert die Enumeration relativ zu den implementierten Filtern, nicht die mathematischen Voraussetzungen der Filter. Die Basisfilter wurden in dieser Archivfassung nicht unabhängig neu auditiert.

## 5. Grenze der Methode: g=0

Für $m=12,r=59$ und $g=d=0$ folgen $p=s=0$, $n=v=3+e$, $2e+h_*+v=7$. E0 fordert $3n\le12$. Die verbleibenden Tupel sind

| g | d | e | h* | v | s | p | n | dim U |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 4 | 3 | 0 | 0 | 3 | 0 |
| 0 | 0 | 1 | 1 | 4 | 0 | 0 | 4 | 0 |

E0 ergibt $9\le12$ beziehungsweise $12\le12$. E1 ist nicht anwendbar, und der obige Büschel-Hilfssatz greift nicht. Für $m=13,r=64$ bleiben entsprechend die Tupel $(0,0,0,5,3,0)$ und $(0,0,1,2,4,0)$, beide mit $p=0$.

Als unbewiesene Forschungsfrage bleibt, ob sich E0 unter der zusätzlichen Voraussetzung $g=0$ verstärken lässt. Dort ist $K'=JP_1$ und $K''=JP_2$ (mit $P_j$ den Auswertungen von Polynomen vom Gesamtgrad höchstens $j$ in $a_1,a_2$). Für $m=12$ wären die Dimensionen $\dim J=12$, $\dim JP_1=23$, $\dim JP_2=36$. Ein Widerspruch daraus ist nicht hergeleitet.

## 6. Status und Grenzen der Archivfassung

- Die beiden konkreten Einwände Claudes werden in §1 (Rahmenwahl und Quantor) und §2 (allgemeine Trägerinklusion) ausdrücklich behandelt. Das ist eine Präzisierung der Voraussetzungen und der Herleitung, keine unabhängige Bestätigung des gesamten Beweises.
- Die Faseridentität und der neue Büschel-Hilfssatz sind Prosaherleitungen aus vorhandenen Sätzen. Kein neuer Lean-Bau, keine neuen formalen Theoreme, keine unabhängige Prüfung.
- Der Hilfssatz schließt unter Prüfvorbehalt nur vier der 22 bzw. fünf der 32 Kerntupel mit $d=0$ aus. Die Fälle $d>0$ werden nicht bearbeitet. Es wird weder $R_K(\langle3,2,12\rangle)\ge60$ noch $R_K(\langle3,2,13\rangle)\ge65$ beansprucht.
- Keine Änderung am GitHub-Repository und keine Einreichung. Vorgesehener Ablageort (nach Entscheidung des Eigentümers): `erkundung/defektklassifikation/`.
