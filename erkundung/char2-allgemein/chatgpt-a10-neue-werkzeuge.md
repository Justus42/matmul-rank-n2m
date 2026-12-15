Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0: Kernbuchführung und modellfreie Dualisierung

## 0. Ergebnis zuerst

**hergeleitet.** Die neuen Werkzeuge schließen A₁₀ nicht vollständig aus. Die Kernbuchführung ist im A₁₀-Profil exakt: Für eine hypothetische Zerlegung der Länge 49 gilt in der Sternnotation

\[
\boxed{\sigma=1,\quad s=3,\quad l=9,\quad h=7,\quad \lambda=\upsilon=0,\quad p_*=6,\quad \dim\operatorname{im}\mu_D=9,\quad D_0=0.}
\]

Die Rückkehrabbildung \(\mu_D:X\otimes D\to Y\) ist injektiv. Der gesamte Rückkehrspann hat Dimension neun; zusätzlich bleibt genau eine Ergänzungsdimension in \(Y\). Der Zweig \(D_0\ne0\) ist unmittelbar ausgeschlossen, aber **bereits durch die alte A₁₀-Normalform**, nicht durch Astras neues Veronese-Argument. Er ist kein bisher offener geometrischer Chart. Insbesondere gibt es hier keinen Zweig, in dem der innere Kern einen vollen quadratischen Auswertungsraum erzwingt.

**hergeleitet.** Die modellfreie Dualisierung liefert dennoch eine scharfe Aussage. Für \(\mathcal A\) den normierten linken Auswertungsraum, \(\mathcal B\) den rechten Auswertungsraum, \(\mathcal K\) den normierten Ausgabekern und \(M'\) die Auswertungsmultiplikation gilt

\[
\boxed{\mathcal K=\mathcal A\mathcal B,\quad
\dim\mathcal A\mathcal K=30,\quad
(\mathcal A\mathcal K)^\perp=\operatorname{row}(M'\widehat W),\quad
\mathcal A(\mathcal A\mathcal K)^\perp=(\mathcal A\mathcal K)^\perp.}
\]

Der Dualspalt ist also **null**, nicht bloß höchstens eins. Das ist der günstigste Fall der modellfreien Astra-Dualisierung. Er liefert aber genau die im bisherigen A₁₀-Rahmen schon vorhandene Invarianz und Punktblockzerlegung des Y-Bereichs. Die anschließende starre quadratische Rahmenidentität (V) fehlt; an ihrer Stelle steht das alte gemischte Modul aus drei linearen Kanälen und einem Ergänzungskanal. Die beiden gemischten Relationen sind dabei wesentlich.

**offen.** Kein bisher offener Chart wird durch diese beiden Ansätze geschlossen. Beide geometrischen Haushalte \((u_\Omega,\dim D_{\mathrm{op}})=(9,0),(8,1)\) bleiben, in der genauen bisherigen Chart-Reichweite. Insbesondere wird **nicht** \(R_K(\langle3,2,10\rangle)=50\) für \(2\ne0\) behauptet. Es bleibt bei \(49\le R_K\le50\) unter den bisherigen Eingängen. Die Abbruchregel ist nach zwei Ansätzen erfüllt.

## 1. Lesestand, Quellen und Notationsabgleich

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand: [`82d2ea04d90b893e079d1b0da918b00162bd7b7c`](https://github.com/Justus42/matmul-rank-n2m/commit/82d2ea04d90b893e079d1b0da918b00162bd7b7c), 15.12.2026. Alle unten verlinkten Dateien wurden an diesem Commit abgerufen, nicht am historischen Commit, den die jeweilige Datei selbst nennt.

**übernommen (Quelle: folgende Repo-Dateien).** Lesebasis:

- [LANDKARTE, Strang 3](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/LANDKARTE.md), Übersicht und Reichweite.
- [A₁₀-Chart-Landkarte](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md), insbesondere §§0–5, 7–8; im Folgenden CL.
- [Zwei Sondergeraden global](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a10-zwei-sondergeraden-global.md), insbesondere §§0, 2–7; im Folgenden NEU.
- [Lesenotiz zum unabhängigen Nachbau](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/begleitchat-lesenotiz-a10-nachbau-landkarte.md), Status des Modellnachbaus und der geometrischen Brücken.
- [Restprofile](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md), insbesondere §§0–2; RP.
- [A-Familie](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), insbesondere §§0–3; AF.
- [A₁₀ ungerade](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), insbesondere §§1, 2.1–2.3; U.
- [Fable, Grundfragen](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/fable-grundfragen.md), §2; B1, B2 und Rückkehrbuchführung.
- [Spektralprinzip n=3](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/chatgpt-spektralprinzip-n3.md), §1; Sternnormalisierung und Rückkehrbilanz.
- [Länge 6m+2, m=10](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/chatgpt-laenge-6m2-m10.md), §§1, 3.1, 4 und zum Anschluss §§3.2–3.3; NW.
- [Astra, Grad zwei](https://github.com/Justus42/matmul-rank-n2m/blob/82d2ea04d90b893e079d1b0da918b00162bd7b7c/erkundung/n2n/grad-zwei-astra/bericht.md), §2; Dualisierung für alle Nenner.

**übernommen (Quelle: RP §0, AF §0, U §1).** Der alte SC/FE-Rahmen des Profils lautet

\[
(v,g,d,e,h^*,n,s)_{\rm alt}=(3,0,0,0,2,3,0),\qquad
\dim J=10,\quad\dim H=3,\quad\dim HP_1=9,
\]
\[
S=K'=JP_1,\quad\dim S=19,\quad C=K'P_1,\quad\dim C=30,
\quad V_0=0,\quad J=HP_1\oplus G_0,\quad\dim G_0=1.
\]

Dabei ist \(H=\{j\in J:a_1j,a_2j\in J\}\), \(V_0=\{j\in H:a_1j,a_2j\in H\}\). \(P_i\) sind die ausgewerteten homogenen Formen vom Grad \(i\) in drei Variablen in der affinen Karte \(a_0=1\). Insbesondere ist \(P_1=\langle1,a_1,a_2\rangle\). Weiter \(C=S\oplus F^\Omega\), \(|\Omega|=11\), \(|Y_{\rm Koord}|=38\). Die Bezeichnung \(Y_{\rm Koord}\) trennt diese Koordinatenmenge vom rechten Eingaberaum \(Y\) der Sternnotation.

**hergeleitet.** Wir verwenden dieselbe affine Karte und dieselbe starke generische Normalisierung wie in NW §1 und im Spektralprinzip §1. Über \(F=K(z)\) (ggf. nach einer rein transzendenten Konstantenkörpererweiterung) seien \(X=F^3\), \(Y=F^{10}\), die ursprünglichen linken und rechten Pencils \(a(x),b(y)\), \(u=a(x_0)\) überall nichtnull. Normiere \(q_x=a(x)/u\), \(\mathcal A=q_X\), \(\mathcal B=b(Y)\), \(\widehat W=W\operatorname{diag}(u)\), \(\mathcal K=\ker\widehat W\). Vorzeichen des rechten Pencils können einheitlich so gewählt werden, dass die gemischten Brent-Identitäten in §3.1 unten gelten. Das ist die Koordinatenfassung, in der \(\mathcal A=P_1,\mathcal B=J,\mathcal K=K'\) im alten SC/FE-Rahmen; eine Skalierung der Produktkoordinaten ist jeweils auf den Ausgabekanal mit anzuwenden. Der Abgleich verwendet ausdrücklich denselben Normierungsvektor, nicht zwei unabhängig gewählte affine Karten.

**hergeleitet.** Setze \(F_x(y)=[q_x b(y)]\in\mathcal K/\mathcal B\). Für eine Ergänzung \(x_1,x_2\) von \(x_0\) seien \(F_i=F_{x_i}\), \(L(y_1,y_2)=F_1y_1+F_2y_2\), \(H_{\rm Stern}(y)=(-F_2y,F_1y)\), \(l=\operatorname{rk}L\), \(h=\operatorname{rk}H_{\rm Stern}\). Der gemeinsame Kern \(D=\bigcap_x\ker F_x\) wird durch \(b\) isomorph auf den alten Raum \(H\) abgebildet. Der innere Kern \(D_0=\{y\in D:E_y(X)\subseteq D\}\) (Fables §2: \(D_1\)) wird auf \(V_0\) abgebildet. Hier ist \(E_y(x)=b^{-1}(q_x b(y))\).

**hergeleitet.** Wichtig: \(D\) und \(D_0\) sind **nicht** der in U (5) vorkommende geometrische Operatorkern \(D_{\rm op}=\ker(\pi_0,\pi_0T,\pi_0N)\subset\mathcal V\) und nicht der Polynomkern \(K_0=\ker(h\mapsto\kappa\cdot h)\). Ebenso ist Fables \(s=\dim D\) nicht \(s_{\rm alt}=\dim V_0\). Diese drei Kernarten dürfen nicht durch ihre Bezeichner identifiziert werden.

## 2. Ansatz 1 — exakte Kernbuchführung und Rückkehrspann

### 2.1 Skalarbilanz

**hergeleitet.** Die Ersparnis ist \(\sigma=50-49=1\), Fables \(e=r-5m=-1\) (nicht der alte nichtnegative Profilparameter \(e_{\rm alt}=0\)). Der Ausgabekanal ist surjektiv auf \(X\otimes Y\), daher

\[
\dim\mathcal K=49-30=19,\qquad \dim(\mathcal K/\mathcal B)=9.
\]

Die alte Gleichheit \(S=K'=JP_1\) ist gerade \(\mathcal A\mathcal B=\mathcal K\). Also ist der Stern-Summenoperator surjektiv auf \(\mathcal K/\mathcal B\), und \(l=9\). Der alte Kern hat Dimension drei, damit \(s=3\) und \(h=10-3=7\).

**hergeleitet.** Fables Schlupfgrößen sind folglich exakt

\[
\lambda=m+e-l=10-1-9=0,\qquad
\upsilon=2e-(h-l)=-2-(7-9)=0.
\]

B1, \(s=3\sigma+\lambda+\upsilon\), liefert also wiederum \(s=3\). Der Rückkehrdefekt \(\Delta=2h-l\) des Spektralprinzips ist fünf. B2 liefert nur

\[
\dim D_0\ge 8\sigma+2\lambda+3\upsilon-m=8-10=-2.
\]

Die nichtnegative Untergrenze null ist hier die stärkere triviale Schranke. Weder B1 noch B2 allein erzwingt einen nichtnulligen inneren Kern. Insbesondere liegt das A₁₀-Profil genau auf der schlupffreien B1-Gleichheit, nicht in einem Gebiet, in dem das Vorhandensein einer Rückkehrkette aus B2 erzwungen wäre.

### 2.2 Der Rückkehrspann ist frei — nicht bloß eine Dimensionsuntergrenze

**hergeleitet.** Definiere die lineare Abbildung

\[
\mu_D:X\otimes D\longrightarrow Y,\qquad x\otimes y\longmapsto E_y(x).
\]

Es gilt \(b\circ\mu_D(x\otimes y)=q_x b(y)\). Nach RP §2 (6) im Null-Defekt-Fall ist die Auswertung \(H^{\oplus3}\to HP_1\), \((h_0,h_1,h_2)\mapsto h_0+a_1h_1+a_2h_2\), injektiv. Alternativ genügt aus AF §0 die Gleichheit \(\dim HP_1=9=3\dim H\). Deshalb hat \(\mu_D\) Bilddimension neun gleich der Dimension seines Definitionsraums; es ist injektiv. Mit \(T_D=\operatorname{im}\mu_D\) erhalten wir

\[
\boxed{T_D=D\oplus E_D(x_1)\oplus E_D(x_2),\qquad
Y=T_D\oplus Fg_0}
\]

für eine geeignete Ergänzung \(g_0\). Dabei bedeutet \(E_D(x_i)=\{E_y(x_i):y\in D\}\). Jede der drei direkten Komponenten hat Dimension drei. Die erste ist \(D\), weil \(q_{x_0}=1\). Modulo \(D\) haben die beiden weiteren Komponenten disjunkte dreidimensionale Bilder. Für Fables Rückkehrspann \(U_*\subset Y/D\) gilt also genau \(p_*=6\), nicht lediglich \(p_*\le6\).

**hergeleitet.** Daraus folgt \(D_0=0\) unmittelbar: Für jedes \(0\ne y\in D\) ist \(E_y(x_1)\notin D\) (Injektivität und Direktheit). Sogar für jede Richtung \(x\notin Fx_0\) ist \(D\to Y/D,\ y\mapsto E_y(x)\bmod D\) injektiv. Die einzige Möglichkeit, dass \(\mu_D(x\otimes y)\in D\) bei \(y\ne0\) gilt, ist \(x\in Fx_0\). Beweis: Schreibe \(x=\sum_{i=0}^2 c_i x_i\) und benutze die direkte Summe; \(c_iE_y(x_i)=0\) für \(i=1,2\) impliziert \(c_1=c_2=0\).

**hergeleitet.** Ein zweiter kurzer Beweis desselben Befunds, ohne Rückkehrspannnotation: Angenommen, \(0\ne v=b(y)\in b(D_0)\). Dann \(\mathcal A v\subset H\). Die drei Produkte eines Nichtnullvektors aus \(J\) mit \(P_1\) sind nach RP §0 unabhängig (auch aus der starken Normalisierung), also \(\dim\mathcal A v=3\). Da \(\dim H=3\), folgt \(H=\mathcal A v\). Somit wäre \(HP_1=\mathcal A^2v\) von Dimension höchstens \(\dim\operatorname{Sym}^2X=6\), während \(\dim HP_1=9\). Widerspruch. Dieser Beweis schließt den hypothetischen inneren-Kern-Zweig vollständig, benutzt aber ausschließlich bereits vorhandene A₁₀-Eingänge. Er ist keine neue Elimination eines CL-Charts.

### 2.3 Tatsächliche Struktur des verbleibenden Produktraums

**übernommen (Quelle: AF §1, U §1).** Die reine quadratische Auswertung \(H\otimes\mathcal P_2\to HP_2\) ist bei \(2\ne0\) injektiv; \(\dim HP_2=18\). Die beiden Relationen in \(S\) sind gemischt, ihre Ergänzungsspalten \(\ell_1,\ell_2\) sind unabhängig. Mit \(\mathcal P_i=\operatorname{Sym}^i X\) (als formaler Polynomraum) lautet die Präsentation

\[
\begin{aligned}
\mathcal M_1&=(H\otimes\mathcal P_1)\oplus G_0, &\dim\mathcal M_1&=10,\\
\mathcal M_2&=(H\otimes\mathcal P_2)\oplus(G_0\otimes\mathcal P_1), &\dim\mathcal M_2&=21,\\
\mathcal M_3&=(H\otimes\mathcal P_3)\oplus(G_0\otimes\mathcal P_2), &\dim\mathcal M_3&=36.
\end{aligned}
\]

Die Auswertungsbilder sind \(J,S,C\). Ist \(\mathscr R=\ker(\mathcal M_2\to S)\), dann \(\dim\mathscr R=2\) und \(\ker(\mathcal M_3\to C)=\mathcal P_1\mathscr R\), wobei der letztere Raum Dimension sechs hat. Die Relationen sind vom Typ \(R_i=(F_i,-\ell_i)\), mit quadratischen H-Koeffizienten und linearem Ergänzungsterm. In dieser Formel bezeichnet \(F_i\) die quadratische Koeffizientenspalte aus AF, nicht die Sternabbildung.

**hergeleitet.** In der neuen Sprache ist also der gesamte rechte Raum ein freier linearer Rückkehrblock von Rang drei plus eine Ergänzungsdimension; der nächste Grad hat zwei gemischte Syzygien. Das ist kein voller quadratischer Auswertungsraum mit einem gemeinsamen Gewicht. Die Zahl neun für den Rückkehrspann und die Zahl achtzehn für \(HP_2\) sind unterschiedliche Stufen, nicht zwei Kandidaten für dieselbe Dimension. Aus dem freien Rückkehrspann lässt sich keine starre Veronese-Rahmenidentität (V) ableiten: \(D_0=0\), und ein einzelner quadratischer Multiplikationsblock über drei Variablen hätte ohnehin höchstens sechs Dimensionen statt der erforderlichen zehn für die gesamte \(\mathcal B\).

**offen. Abbruchpunkt von Ansatz 1.** B1 ist scharf, B2 trivial, die stärkere Rückkehrdirektheit ist bereits Teil von A₁₀. Die hier bewiesene Leere von \(D_0\ne0\) lässt genau den bereits untersuchten Fall \(D_0=0\) übrig, ohne irgendeine der beiden geometrischen Operatordefektalternativen zu eliminieren. Insbesondere darf die im NW-Bericht erfolgreiche Brücke vom inneren Kern zu (V) nicht auf A₁₀ angewendet werden.

## 3. Ansatz 2 — Astras Dualisierung ohne Modell und ihr exakter Gleichheitsfall

### 3.1 Der Nennerbeweis direkt für eine echte Zerlegung

**übernommen (Quelle: NW §§1, 4; Astra §2).** Die gemischten Brent-Identitäten gelten für die ursprünglichen Pencils mit konstantem Ausgabekanal \(W\). Schreibe \(c_x=\dot a(x)/u\), \(b'_y=\dot b(y)\). Der Punkt bedeutet Ableitung der ursprünglichen Pencilmatrix, nicht des eingesetzten (möglicherweise rationalen) Vektors. Mit der obigen Normierung:

\[
\widehat W(q_xb(y))=0,\quad
\widehat W(c_xb(y))=x\otimes y,\quad
\widehat W(q_xb'_y)=-x\otimes y.
\tag{N}
\]

**hergeleitet.** Setze \(P'=\mathcal A\mathcal B\), \(M':X\otimes Y\to P'\), \(x\otimes y\mapsto q_xb(y)\). Dies ist die tatsächliche Auswertungsmultiplikation, kein formaler Polynomraum. Sei \(L'=\ker M'\). Aus \(P'=\mathcal K\) folgt \(\dim P'=19\), \(\dim L'=30-19=11\). Weiter definiere mit der gewöhnlichen Koordinatenpaarung auf \(F^{49}\)

\[
D^\vee=(\mathcal A\mathcal K)^\perp,\qquad
H^\vee=\operatorname{row}(M'\widehat W)=\bigl(\ker(M'\widehat W)\bigr)^\perp.
\]

Diese dualen Räume sind nicht \(D,H\) aus §1. \(M'\widehat W\) ist als Komposition auf dem Ausgaberaum definiert, der mit \(X\otimes Y\) identifiziert wird. Seine Rangzahl ist 19, da \(\widehat W\) surjektiv und \(M'\) surjektiv auf \(P'\) ist.

**hergeleitet.** Wähle eine Richtung \(s_0\in X\), für die \(q_{s_0}\) koordinatenweise invertierbar ist. Für \(\zeta=\sum_i x_i\otimes y_i\in L'\) gilt

\[
\sum_i\frac{q_{x_i}}{q_{s_0}}
       (c_{s_0}b(y_i)+q_{s_0}b'_{y_i})
=\sum_i q_{x_i}b'_{y_i}.
\tag{1}
\]

Der zusätzliche Term ist null, da \(\sum_i q_{x_i}b(y_i)=M'\zeta=0\). Jede Klammer links gehört nach (N) zu \(\mathcal K\); die rechte Seite liegt somit in \((\mathcal A\mathcal K)/q_{s_0}\) und hat Ausgabe \(-\zeta\). Der Raum \((\mathcal A\mathcal K)/q_{s_0}\) enthält ferner \(\mathcal K\), weil \(q_{s_0}\in\mathcal A\). Er enthält folglich alle Urbilder von \(L'\) unter \(\widehat W\), d.h.

\[
\ker(M'\widehat W)\subseteq(\mathcal A\mathcal K)/q_{s_0}.
\tag{2}
\]

Dualisieren ergibt \(q_{s_0}D^\vee\subseteq H^\vee\). Die vollträgerigen Richtungen spannen \(X\): Sie bilden das Komplement endlich vieler echter Hyperebenen über dem unendlichen Arbeitskörper. Daher

\[
\boxed{D^\vee\subseteq\mathcal A D^\vee\subseteq H^\vee.}\tag{3}
\]

Die erste Inklusion folgt aus \(1\in\mathcal A\). Bis hierhin wurde keinerlei Veronese-Struktur oder Annahme über Sondergeraden benutzt.

### 3.2 Warum der Dualspalt hier sogar null ist

**hergeleitet.** Der allgemeine Nennerbeweis liefert bereits \(\dim\mathcal A\mathcal K\ge49-19=30\). In A₁₀ steht die umgekehrte Schranke exakt fest: \(\mathcal A\mathcal K=C\) und \(\dim C=30\) (AF §0). Auch aus der Präsentation in §2.3 ergibt sich \(36-6=30\). Damit

\[
\dim D^\vee=49-30=19=\dim H^\vee.
\]

Die Inklusionen (3) sind folglich sämtlich Gleichheiten. Insbesondere

\[
\boxed{D^\vee=H^\vee=C^\perp,\quad \mathcal A H^\vee=H^\vee.}\tag{4}
\]

Durch erneutes Dualisieren erhält man \(\mathcal A C\subseteq C\): Für \(c\in C,h\in C^\perp,a\in\mathcal A\) gilt \(\langle ac,h\rangle=\langle c,ah\rangle=0\). Weil \(1\in\mathcal A\), gilt sogar \(\mathcal A C=C\). Ferner ist (2) für jeden zulässigen Nenner eine Gleichheit, denn beide Räume haben Dimension 30. In diesem Sinn ist der Nennerbeweis vollständig gesättigt.

**hergeleitet.** Dies ist der konkrete Unterschied zur offenen modellfreien Route aus NW §4: Die dort fehlende obere Schranke des Dualspalts ist in A₁₀ schon durch den alten Defekthaushalt erfüllt, sogar mit Schlupf null. Es wäre falsch, den Abbruch hier mit einer fehlenden Abschätzung von \(\dim\mathcal A\mathcal K\) zu begründen. Der Abbruch kommt erst *nach* der Dualstabilität.

### 3.3 Was die Dualstabilität erzwingt — und warum es die alte Punktblockstruktur ist

**hergeleitet.** Teile die Produktkoordinaten nach identischen normierten linken Punkten \(P_t=q(t)\) in Punktklassen auf. Über dem unendlichen Arbeitskörper kann ein generischer Operator \(q_x\in\mathcal A\) die endlich vielen verschiedenen Punkte trennen. Die Interpolationspolynome in diesem Diagonaloperator sind dann die Projektionen auf die jeweiligen Punktklassen. Aus (4) folgt, dass sie \(H^\vee\) erhalten. Also zerfällt \(H^\vee\) als direkte Summe seiner auf jeweils einer Klasse getragenen Teilräume. Wegen \(C=S\oplus F^\Omega\) ist jedes Element von \(H^\vee=C^\perp\) auf \(\Omega\) null. Die Punktklassen, auf denen dieser Dualraum lebt, liegen im Y-Bereich.

**hergeleitet.** Auch die statische Natur der tragenden linken Punktklassen lässt sich direkt aus dem neuen Dualargument nachvollziehen, ohne (V). Wähle hierzu \(x_0\) konstant nach ggf. Konstantenkörpererweiterung. Schreibe \(h^\vee=\phi M'\widehat W\) mit \(\phi\in(P')^*\); diese Darstellung ist eindeutig. Aus (N) folgt

\[
\phi(M'(x\otimes y))=\langle h^\vee,c_xb(y)\rangle.
\tag{5}
\]

Sei \(0\ne h^\vee\) auf einer einzigen Punktklasse mit normiertem Punkt \(P\) getragen. Wegen \(\mathcal B\subset\mathcal K\subset C\) annihiliert \(h^\vee\) die ganze \(\mathcal B\). Für konstantes \(x\) gilt \(c_x=q'_x+c_{x_0}q_x\), wobei \(q'_x\) auf der Klasse konstant ist. Daher

\[
\phi(M'(x\otimes y))=P(x)\,\langle h^\vee,c_{x_0}b(y)\rangle.
\tag{6}
\]

Die Gleichung gilt durch Linearität auch für rationale \(x,y\). Bei einer projektiv bewegten ursprünglichen linken Zeile sind ihre beiden konstanten Koeffizientenvektoren unabhängig. Zwei über \(F\) proportionale lineare Pencils mit dieser Eigenschaft unterscheiden sich nur durch einen konstanten Faktor: Nach Wahl zweier konstanter Koordinaten mit Einträgen \(1,z\) muss ein rationaler gemeinsamer Faktor sowohl diesen ersten Eintrag als auch den zweiten linear lassen, ist also konstant. In einer bewegten Punktklasse wäre deshalb \(c_{x_0}\) klassenkonstant. Die rechte Seite von (6) wäre null für alle \(x,y\), folglich \(\phi=0\) und \(h^\vee=0\), Widerspruch. Somit tragen nur statische linke Klassen den Dualraum. Dies ist ein modellfreier Nachvollzug des entsprechenden Teils von Astra §2.

**übernommen (Quelle: AF §§3.1–3.2, U §1).** Im alten SC/FE-Rahmen ist der Y-Bereich gerade der linke Rang-eins-Bereich. Dort sind die normierten linken Punkte statisch. \(S|_{Y_{\rm Koord}}\) ist unter den linken Auswertungsoperatoren invariant; mit dem alten rechten Skalarparameter \(\beta\) gilt die direkte Zerlegung

\[
F^{Y_{\rm Koord}}=S|_{Y_{\rm Koord}}\oplus \beta(S|_{Y_{\rm Koord}}).
\]

Für \(W_P=(S|_{Y_{\rm Koord}})\cap F^{Y_P}\) gilt \(\dim W_P=d_P\), \(|Y_P|=2d_P\), \(\sum_P d_P=19\). In der dualen Zeilenform hat \(\mathcal V=(\ker M')^\perp\subset (X\otimes Y)^*\) die Zerlegung \(\mathcal V=\bigoplus_P X_P\). Es gelten die gemischten lokalen Relationsbedingungen AF (21); die Operatoren \(T,N\) sind blocktreu, und die jeweiligen Begleitmatrizen müssen diagonalisierbar sein.

**hergeleitet.** Die genaue Identifikation mit dem neuen Dualargument erfolgt über die Isomorphie \(\phi\mapsto\phi M'\widehat W\) von \((P')^*\) auf \(H^\vee\), und über \(\phi\mapsto\phi M'\) auf \(\mathcal V\). Nach (6) ist das Bild einer punktgetragenen Dualzeile in \(\mathcal V\) von der Form \(P\otimes\eta\), also ein Element des zugehörigen Punktsektors. Diese Sektoren ergeben gerade die bereits bekannte direkte Summe. Man braucht dafür keine Annahme, dass alle rechten Zeilen innerhalb einer linken Punktklasse proportional sind; eine solche Annahme wäre hier unzulässig. Auf Koordinatenebene ist ohnehin \(H^\vee=C^\perp\), und dessen Punktklassen-Zerlegung ist nur die duale Fassung der bereits bekannten Invarianz von \(C\). Die neuen Gleichheiten enthalten keine Bedingung, die \(d_P\), die Zahl der markierten Punkte pro Stelle oder den Operatorkern \(D_{\rm op}\) zusätzlich festlegt.

### 3.4 Die genaue Grenze des Astra-Anschlusses

**hergeleitet.** Der erfolgreiche Veronese-Anschluss aus NW §3.1 benötigt einen Nichtnullvektor im inneren Rückkehrkern und die Gleichheit zwischen der Dimension des gesamten rechten Raums und der Dimension des quadratischen Auswertungsraums. Beides fehlt hier: \(D_0=0\), und die drei linken Variablen haben einen sechsdimensionalen formalen Quadrikenraum. A₁₀ hat stattdessen die in §2.3 ausgeschriebene gemischte Präsentation mit \(\mathcal M_1\) zehn- und \(\mathcal M_2\) einundzwanzigdimensional. Die zwei gemischten Relationen dürfen beim Rahmenwechsel nicht vergessen werden.

**hergeleitet.** Astras weiterer Schluss aus dem stabilen Dualraum im Veronese-Fall identifiziert dessen punktgetragene Funktionale mit skalaren kubischen Auswertungen und erhält daraus statische quadratische Auswertungen als Eigenvektoren eines gemeinsamen Rahmenwechsels \(J_w^{-1}J_z\). Gleichung (6) hier liefert dagegen \(P\otimes\eta\) mit \(\eta\) einer rechten Linearform, nicht \(P\otimes\operatorname{ev}_2(P)\) in einem festen quadratischen Rahmen. Nach AF (21) hat \(\eta\) im A₁₀-Rahmen die Form \((P\otimes h,x)\) mit den gemischten lokalen Bedingungen; bei regulärem \(P\) gibt es bereits einen zweidimensionalen möglichen Raum solcher \(\eta\). Weder die Proportionalität der rechten Zeilen noch ein einzelnes gemeinsames quadratisches Gewicht folgt aus dem stabilen Dualraum.

**hergeleitet.** Auch die Syzygien sind nicht die aus Astras Polynomlemma: \(\ker M'\) hat Dimension elf und besteht nach AF §2.1 aus neun linearen Koszul-Syzygien des Rückkehrblocks und zwei gemischten Lifts. Die neun Koszul-Syzygien gehören zur Multiplikation \(X\otimes X\) in drei H-Kanälen; die gemischten Lifts koppeln diese an die Ergänzungsdimension. Es gibt keinen nachgewiesenen Isomorphismus des rechten Raums mit \(\operatorname{Sym}^2X\), auf dem das Lemma über den Rang des Rahmenwechsels anwendbar wäre. Damit kann weder der polynomiale Rang-eins-Schluss noch die Folgerung eines einzigen gemeinsamen Punkts aller bewegten Geraden übernommen werden.

**offen. Abbruchpunkt von Ansatz 2.** Die Dualisierung selbst trägt vollständig, einschließlich des besten Dualspalts null. Der anschließende Übergang von punktgetragenen Funktionalen zu einem gemeinsamen starren rechten Rahmen mit kontrolliertem Syzygien-Rang ist nicht bewiesen; die vorhandene gemischte Modulstruktur ist gerade der Grund, warum (V) hier nicht verfügbar ist. Die Dualstabilität war im alten A₁₀ bereits enthalten. Kein Widerspruch aus (4)–(6); kein dritter Ansatz und keine Modell- oder Verfahrenssuche.

## 4. Was genau übrig bleibt — Abgleich mit den Sondergeraden

**übernommen (Quelle: CL §§1–5, LANDKARTE Strang 3, NEU §§0, 7 und Lesenotiz).** Bei \(2\ne0\) bleibt \(L_{\rm alt}=\dim HP_2=18\), mit beiden gemischten Relationen. Der Operatordefekthaushalt aus U lautet \(u_\Omega=9-\dim D_{\rm op}\). Beide Werte bleiben. Der Dreipunktbereich ohne Sondergerade ist in beiden Haushalten nach den dort dokumentierten Gegenlesungen im Erkundungssinn ausgeschlossen. Für eine bzw. zwei einfache Sondergeraden im Haushalt U9 (regulär, reine Dreipunktträger, \(K_0=0\)) existieren die bisherigen Prosaausschlüsse bzw. der globale Z7-Ausschluss mit unabhängig nachgebauter Modellrechnung. Die geometrische Herleitung des gesamten Modells und der U8-Transfer sind in der Lesenotiz nicht vollständig als gegengelesen dokumentiert. Die Ausdehnung auf beliebig viele einfache Sondergeraden bleibt konditional. Hier wurde keine neue Gegenlesung dieser kombinatorischen Schlusskette vorgenommen.

**hergeleitet.** Die neue Buchführung liefert in U9 und U8 dieselben Zahlen \(s=3,p_*=6,D_0=0\); der Dualraum hat in beiden Haushalten dieselbe Dimension und Stabilität. Insbesondere folgt aus \(D_0=0\) **nicht** \(D_{\rm op}=0\). Daher bleibt die bisherige Nichtinzidenzgleichung im U8-Zweig unverändert, und die für NEU nötige Geradenlage, Reinheit und Dreipunktannahme werden durch die neuen Werkzeuge nicht verallgemeinert. Die Sondergeradengeometrie wurde nur für diesen Reichweitenabgleich herangezogen.

**offen.** Präzise Restfamilien nach CL, ohne neuen Ausschluss:

| Chart-Familie | U9 | U8 | Was weiterhin fehlt |
|---|---|---|---|
| Nichtinzidenz (F) | entfällt schon alt | offen | Kontrolle des gemeinsamen Defektträgers bei größeren Trägern |
| Basispunkt als Y-Punkt (D) | offen | offen | Ergänzungskoordinate und lokale Blockdimension |
| Andere singuläre Y-Punkte (C) | offen | offen | Blockkopplung, auch ohne große Träger |
| Größere reine bzw. unreine Träger (A/H) | offen | offen | höherer Trägerfilter, keine automatische Dreipunktstarrheit |
| Reguläre Dreipunkte ohne Sondergerade (R3-0) | alter Ausschluss | alter Ausschluss | kein neuer Befund |
| Reguläre Dreipunkte, einfache Sondergeraden, \(K_0=0\) | bisherige Teilausschlüsse/Transfer | konditional | unabhängige Prosaprüfung und Transferreichweite |
| Mehrfach belegte Sondergeraden (R3-mult*) | offen | offen | Sonderteilbarkeit bei Mehrfachbelegung |
| Sondergeraden mit \(K_0\ne0\) (R3-K*) | offen im alten Restbereich | offen im alten Restbereich | Quotientenfaserzählung; kleine Fälle schon alt ausgeschlossen |

**offen.** Nichtprimitive \(\kappa\) bleiben wie in CL eine Querschnittsbedingung. Die Tabelle zählt keine voneinander unabhängigen algebraischen Realisierungen; maßgeblich bleibt die disjunkte Verzweigungsreihenfolge aus CL §2. Ein vollständiger Ausschluss von A₁₀ bei \(2\ne0\) wurde nicht erreicht.

## 5. Reichweite und Offenlegung

**hergeleitet.** Für eine spätere Gegenlesung sind vor allem die expliziten Gleichheiten \(\operatorname{rk}\mu_D=9\), \(D_0=0\) und \(C^\perp=\operatorname{row}(M'\widehat W)\) zu prüfen. Der nützliche neue Befund ist eine saubere Übersetzung zwischen Kernbuchführung und der alten blockgeometrischen Normalform einschließlich des ausgeschriebenen modellfreien Nennerbeweises. Es ist nicht der Ausschluss eines zuvor offenen Charts. Eine weitere Untersuchung müsste am gemischten Rahmenwechsel bzw. der bisherigen globalen Blockkopplung ansetzen, nicht erneut am Vorhandensein eines inneren Kerns oder am Dualspalt.

**offen.** Die übernommenen SC/FE-Eingänge, die Restprofilreduktion und die alten kombinatorischen Ausschlüsse wurden nicht vollständig neu aus Brent bewiesen. Gelesen wurden die für A₁₀ maßgeblichen Strang-3- und Zusatzdateien sowie die genannten Grundlagen, nicht die vollständige historische Ablage oder alle anderen Formate. Ein ergänzender Abruf des in Fables §2 genannten älteren `chatgpt-grenzanalyse-steigung.md` unter zwei naheliegenden Pfaden lieferte 404; der Abgleich wurde deshalb aus den tatsächlich verfügbaren RP/AF/U- und Spektralprinzip-Dateien direkt durchgeführt. Keine unüberprüfte Identifikation der einzelnen alten Schlupfparameter außerhalb des A₁₀-Profils. Keine neue endliche Enumeration, keine Suche nach Verfahren, kein Lean-Lauf. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Zwei Ansätze, Abbruch.
