Außerhalb der Stufen, ungeprüft, kein Status.

# Astra-Brücke – Rückkehr in einer Zeilenebene

1. **hergeleitet.** Für ⟨2,2,m⟩ über jedem Körper gilt direkt aus den Brent-Gleichungen
   $b_2\le 2m-\rho_R\le r-3m$. Dieselbe Rechnung liefert $r\ge\lceil7m/2\rceil$ ohne Eingabe einer Rangschranke.
2. **hergeleitet.** Bei innerer Dimension zwei genügt es, die Bewegung auf den Rückkehrrelationen **einer** generischen Richtung zu messen. Mit den Bezeichnungen unten gilt $s\le\operatorname{rk}G_1+2c_1$, wobei $c_1\le g:=nm-\rho_R-\dim\mathfrak L\le2b_2$.
3. **hergeleitet.** Unter den in §4 einzeln genannten Eingängen aus (BUD) folgt für ⟨4,2,m⟩ die bedingte Abschätzung $2m\le31e+6c_1\le31e+12b_2$. Damit genügt in der abgeschwächten Brücke $b_2\le Ce+\delta' m$ jedes $\delta'<1/6$.
4. **Rechnung.** In Fables 389 Zuständen mit innerer Dimension zwei erfüllen die ausgegebenen Werte $s\le r-(n+1)m$ und $2s\le m+2g$. In den 107 Kalibrierungszuständen beträgt das größte Verhältnis $b_2/(r-3m)$ genau 1/4.
5. **offen.** Eine obere Schranke der verlangten Größenordnung für die Bewegung in einem der beiden Zielformate fehlt. Insbesondere ergibt §4 allein keine unbedingte Steigung über sechs.

## 1. Lesestand und Notation

**übernommen (Quelle Git).** Erster Commit der Hauptlinie von `main` mit [Auftrag](auftrag-codex-astra-bruecke.md) ist `255771e791fa98d27a203174216d25ac7087a39f` (Merge #1270, Zweigcommit `10fcde732ac03051502ece301a9ec5d29ad13475`). Der Berichtsbranch beginnt bei `d38c26e6144e776f465b170a19ffe117038cc02e`. Die Pflichttexte und Programme sind dazwischen unverändert. Gelesen wurden insbesondere die genannten Regeln in `CLAUDE.md`, [Fables Bericht](fable-bruecke-schnitte.md), [Programme und Ausgaben](bruecke-programme/LIESMICH.md), in `versuche/` die Übersicht, Dateiköpfe und insbesondere V-Q2 und V-M3 sowie [Moonshot-Steigung](n2n/chatgpt-moonshot-steigung-n4.md) §§1–2. Die Warnung aus V-Q2 gilt auch hier. Blockbeispiele testen die für kleine Überschüsse benötigten Schlüsse kaum.

**übernommen (Quelle Fable §§2–3), hier für q = 2 ausgeschrieben.** Es seien $X=K^n,Y=K^m,n\ge2$. Wir dürfen für generische Wahlen rein transzendent erweitern. In §2 dürfen Produkte mit verschwindendem linken Faktor entfallen, weil ihre Schnittzeile stets null ist und die rechte Seite der Längenschranke beim Wiedereinfügen wächst. Ein verschwindender Ausgabefaktor stört dort nicht. Für §4 setzen wir wie in (BR) Zerlegungen ohne Nullfaktoren voraus.

Wähle duale Basen $p,p'$ und $v',v$ der inneren Räume, also $p(v)=p'(v')=0$ und $p(v')=p'(v)=1$. Wähle eine generische Basis $x_0,\ldots,x_{n-1}$ von X. In Koordinate j setze

$$
 u_j=L_j(p)(x_0),\quad
 (A_i)_j=L_j(p)(x_i)/u_j,\quad
 (C_i)_j=L_j(p')(x_i)/u_j,\quad
 B(y)_j=B_j(v)(y),\quad T(y)_j=B_j(v')(y).
$$

Alle $u_j\ne0$ gleichzeitig auf einer nichtleeren offenen Menge. Die Vektoren $A_i,C_i$ wirken diagonal, $A_0=1$. Mit $U=W\operatorname{diag}(u)$ gilt nach Einsetzen in (G)

$$
 U A_i B=0,\quad U C_i B=x_i\otimes -,\quad
 U A_i T=x_i\otimes -,\quad U C_i T=0. \tag{1}
$$

Insbesondere ist B injektiv, U surjektiv und $P=\sum_i A_i B(Y)\subset H=\ker U$ hat Dimension $\rho_R$. Schreibe $D=\{y:A_i B(y)\in B(Y)\ \forall i\}$, $s=\dim D$ und $B(E_i y)=A_i B(y)$ auf D. Die Normalisierung durch u ändert die Kerne der Schnittmatrizen nicht.

## 2. Die Kalibrierung über einen Quotienten

**hergeleitet.** Es genügt zunächst eine Richtung $i=1$. Setze
$D_1=\{y:A_1 B(y)\in B(Y)\}$ und erweitere $E_1$ durch dieselbe Formel auf $D_1$. Die Abbildung

$$
 D_1\longrightarrow H/B(Y),\qquad
 y\longmapsto [C_0 B(y)-T(y)]
 \tag{2}
$$

ist injektiv. Tatsächlich landet die Differenz nach (1) in H. Auf dem Quotienten ist $[h]\mapsto U A_1 h$ wohldefiniert. Auf dem Bild von (2) liefert sie wegen der Kommutativität der Diagonalmatrizen

$$
 U C_0 B(E_1 y)-U A_1 T(y)
 = x_0\otimes E_1 y-x_1\otimes y.
$$

Die $x_1$-Komponente liest $-y$ zurück, auch in Charakteristik zwei. Damit

$$
 s\le\dim D_1\le r-(n+1)m. \tag{3}
$$

Für $n=2$ ist jede Relation des ersten Schnitts eindeutig von der Form
$x_1\otimes y-x_0\otimes E_1y$ mit $y\in D_1=D$, da B injektiv ist. Somit

$$
 b_2\le\dim\ker\Phi(p\otimes v)=s=2m-\rho_R\le r-3m.
$$

Andererseits ist $\rho_R\le\dim H=r-2m$, also $4m-r\le s\le r-3m$. Das ergibt die angekündigte Ranguntergrenze. Der Beweis benutzt nur die ersten drei Identitäten in (1). Er ist eine direkte Herleitung für die Kalibrierung, ohne Neuheitsanspruch für die Ranguntergrenze.

## 3. Zwei aufeinanderfolgende Rückkehren in derselben Ebene

**hergeleitet.** Schreibe $\mathfrak L=\bigcap_{\operatorname{tr}\omega=0}\ker\Phi(\omega)$. Setze

$$
 \ell(y)=x_1\otimes y-x_0\otimes E_1 y,\qquad
 D'=\{y\in D:\ell(y)\in\mathfrak L\},\qquad c_1=s-\dim D'.
$$

Hier wird nur eine der Richtungen aus Moonshot §2.2 verlangt. Da $\ell(D)\subset\ker\Phi(p\otimes v)$, ist $c_1\le g$. Für $g\le2b_2$ genügen drei generische Schnitte. Ihre Koordinaten im spurfreien Raum sind bis auf Basiswahl und Vorzeichen $(1,z,z^2)$, daher spannen sie ihn nach Vandermonde auch in Charakteristik zwei. Jeder der beiden weiteren Schnitte kostet im ersten Kern höchstens $b_2$ Dimensionen.

**Behauptung.** Wenn $y\in D'$ und $E_1 y\in D'$, dann $y=0$.

Zum Nachrechnen sei $y_0=y,y_1=E_1y,y_2=E_1y_1$. Für jede Produktkoordinate j betrachte auf dem ganzen inneren Dualraum die linearen Formen
$a_i(h)=L_j(h)(x_i)$ und $f_k(h)=B_j(Jh)(y_k)$, wobei J in dualen Koordinaten $(a,b)\mapsto(-b,a)$ ist. Aus den beiden Spursyzygien folgt als Polynomidentität

$$
 a_1 f_0=a_0 f_1,\qquad a_1 f_1=a_0 f_2,
 \qquad a_1^2 f_0=a_0^2 f_2. \tag{4}
$$

Die Variable h ist **frisch**. Die $y_k$ dürfen vom Basisschnitt abhängen und werden beim Variieren von h festgehalten. Bei Rang zwei von $L_j$ sind $a_0,a_1$ teilerfremd, denn die generische Zeilenebene trennt die beiden Bildrichtungen für alle endlich vielen solchen j zugleich. Also teilt $a_0^2$ die lineare Form $f_0$, die damit null ist. Insbesondere verschwindet $B(y)_j$. Bei Rang eins gilt direkt $(C_1-A_1 C_0)_j=0$. Somit

$$
 0=U(C_1-A_1 C_0)B(y)=x_1\otimes y-x_0\otimes E_1y.
$$

Das zeigt die Behauptung. Die generische Wahl von $x_1$ ist wesentlich für diesen Schluss.

Sei $G_1:D\to Y/D$ die Reduktion von $E_1$ modulo D. Nach der Behauptung ist $D'\to Y/D',\ y\mapsto E_1y\bmod D'$ injektiv. Nachprojektion auf $Y/D$ kostet höchstens $c_1$ Dimensionen. Folglich

$$
 s-c_1\le\operatorname{rk}G_1+c_1,\qquad
 s\le\operatorname{rk}G_1+2c_1,\qquad 2s\le m+2g. \tag{5}
$$

Die letzte Ungleichung benutzt $\operatorname{rk}G_1\le m-s$. Für eine Messung von $c_1$ genügt es, zwei weitere generische Schnittmatrizen auf $\ell(D)$ zu stapeln und den Rang zu nehmen. Die Spalte `c` bei Fable misst eine andere Größe.

## 4. Einsatz bei ⟨4,2,m⟩

**übernommen (Quelle Moonshot-Steigung §1, (BUD), hier als Voraussetzungen).** Für $m\ge4,\ r=6m+e$ sei $l=\rho_R-m$, $\rho$ der maximale Rang von $y\mapsto A_x B(y)\bmod B(Y)$ für $A_x$ die entsprechende Linearkombination der $A_i$. Setze $\tau=3\rho-l,\ \kappa=m-s-\rho$. Benötigt werden

$$
 \operatorname{rk}G_1\le\tau+\kappa,\qquad
 0\le\kappa\le\tau,\qquad \tau+\kappa\le6e.
$$

Diese Eingänge habe ich nicht unabhängig hergeleitet. Aus $l\le m+e$ und den Definitionen folgt $2m\le e+\tau+3\kappa+3s$.

**hergeleitet.** Mit (5) ergibt sich

$$
 2m\le e+4\tau+6\kappa+6c_1
 \le e+5(\tau+\kappa)+6c_1
 \le31e+6c_1\le31e+6g\le31e+12b_2. \tag{6}
$$

Die Einsparung gegenüber (ZW) kommt an zwei Stellen zustande. Man zahlt für eine Relation statt für drei und verlangt die zweite Rückkehr nur in derselben Richtung. Für $C\ge0$ ergibt sich insbesondere

$$
 b_2\le Ce+\delta' m\quad\Longrightarrow\quad
 r\ge\left(6+\frac{2-12\delta'}{31+12C}\right)m .
$$

Alternativ genügt $c_1\le Ce+\alpha m$ mit $\alpha<1/3$, dann steht im Bruch $(2-6\alpha)/(31+6C)$. Bei $e=o(m)$ müsste also bereits eine generische Richtung mindestens $m/3-o(m)$ Dimensionen an Spursyzygien verlieren, gemessen innerhalb von $\ell(D)$.

## 5. Abgleich mit den Ausgaben

**Rechnung.** Ein kurzer Auswertungsblock unter einer Minute über die drei vollständigen Textausgaben in `bruecke-programme/`. Keine Neuberechnung der modularen Ränge. In jeder auf `| ok` endenden Zeile habe ich den Mittelteil zwischen den Trennstrichen gemäß `COLS` in `bewegung.py` gelesen. Die Dimensionen kommen aus dem linken Teil bzw. beim Flip-Lauf aus der letzten Kopfzeile mit der Orientierung. Für $q=2$ setze $g=nm-\mathrm{rhoR}-\mathrm L$. Die beiden Tests sind (3) für s und die letzte Ungleichung in (5).

| Ausgabe | alle Zeilen mit ok | davon q = 2 | Verletzungen der beiden Tests | davon n = q = 2 | davon mit positivem b₂ |
|---|---:|---:|---:|---:|---:|
| ausgabe-bewegung.txt | 82 | 44 | 0 | 5 | 0 |
| ausgabe-flipwalk.txt | 168 | 120 | 0 | 12 | 0 |
| ausgabe-stoerpaare.txt | 315 | 225 | 0 | 90 | 21 |

Bei $n=q=2$ habe ich zusätzlich $s=2m-\rho_R$ in allen 107 Zeilen abgeglichen. Der Nenner des Verhältnisses ist hier $r-3m$, während die Programmspalte e hier $r-4m$ enthält. Ein Maximum tritt bei $m=4,r=16,\rho_R=7,s=b_2=1$ auf. Bei $n=4,q=2$ haben 122 der 135 Störpaarzeilen positive Bewegung, in 19 davon gilt $g=2b_2$. Somit lässt sich der Faktor zwei für g schon in den ausgegebenen Werten nicht verkleinern. Die Ausgaben enthalten weder $c_1$ noch $\operatorname{rk}G_1$. Wiederholte Zustände zählen als eigene Zeilen. Die Rechnung gibt keine Evidenz für den Bereich $e=o(m)$.

## 6. Gescheiterte Ansätze und Prüfstellen

- **Quotient (2) bei vier Zeilen.** Hier hat das Ziel Dimension $m+e$. Selbst die Injektivität auf ganz Y würde nur $e\ge0$ liefern. Auch die drei Richtungen ergeben keine drei unabhängigen Kopien. Die Klasse in (2) ist für denselben Eingabevektor in allen Richtungen identisch.
- **Nur zwei Schnitte in (4).** Zwei Nullstellen reichen für die quadratische Identität nicht. Beispielsweise erfüllen $a_0=h_0,a_1=h_1,f_0=h_0,f_1=0,f_2=h_1$ beide Gleichungen auf den beiden Koordinatenachsen, obwohl $f_0\ne0$. Das ist nur ein lokaler Einwand gegen den Schluss, keine Zerlegung.
- **Grenze des Arguments.** (1) wurde ohne die letzte Gleichung ausgewertet. Der Übergang von (6) zu einer oberen Bewegungsschranke bleibt damit gerade an der Stelle offen, die Fables §6.4 hervorhebt. Bei innerer Dimension drei ist zudem die Parametrisierung aller Schnitte durch ein einziges J aus (4) nicht verfügbar.

Für eine Gegenlesung sind vor allem die Faktorisierung über den Quotienten in (2), die Unabhängigkeit der frischen Variablen in (4) und die Verwendung von (BUD) für dieselbe generische Richtung in (6) relevant.
