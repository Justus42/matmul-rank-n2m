Außerhalb der Stufen, ungeprüft, kein Status.

# Der B-Anteil des Diagonalkerns: Hasse-Lift und Ω-/Y-Abrechnung

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter Commit [`474740e035fe07c023d39ca56fbcf6c5e0221166`](https://github.com/Justus42/matmul-rank-n2m/commit/474740e035fe07c023d39ca56fbcf6c5e0221166). Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern.md`, Blob `df63dfd21531b6b93248aa0052fd27f1a40d7b42`. Erst den ganzen Auftrag auf `main` gelesen, dann am fixierten Commit abgeglichen. Der erste Abruf vor dem Merge war erfolglos; die Arbeit beginnt am genannten Commit nach dem Merge.

## 0. Urteil

**hergeleitet (Prosa)** — Extensiver Abzug, dritte Zielstufe des Auftrags. In Charakteristik zwei erhält man im gemeinsamen SC/FE-Rahmen die neue homogene Zeile

$$\boxed{\delta_T\le L+\ell_0-3t+3v+6R+7\nu.}\tag{DK}$$

Dabei ist $L=\dim HP_2$ und $\ell_0=g+d_\Omega+q-u$ genau die Variable `ell0` der Grenzanalyse (GA), nicht deren Variable `eta`. Zwei getrennte, etwas schärfere Fassungen sind

$$\begin{aligned}
\delta_T&\le L+\ell_0-3t+3v+7R+6\nu,\tag{DK-a}\\
\delta_T&\le L+\ell_0-3t+3v+5R+8\nu.\tag{DK-b}
\end{aligned}$$

**hergeleitet (Prosa)** — Im vollständigen LP `all` aus GA Anhang A liefern DK-a und DK-b zusammen, ebenso die einzelne gemittelte Zeile (DK), exakt $x/m\ge63/278$. Zusammen mit der stärkeren vorhandenen ungeraden Schranke folgt auf der Basis der übernommenen Rahmenlemmata somit **über jedem Körper**

$$\boxed{278\,r\ge1347\,m,\qquad r/m\ge1347/278=4{,}845323741\ldots .}\tag{DK-Steigung}$$

**hergeleitet (Prosa)** — Der Zugewinn über $591/122$ ist $9/8479=0{,}001061\ldots$ in $r/m$. Die Herleitung schneidet die extensive alte LP-Ecke ab. Sie ist keine Umgewichtung der alten Zeilen und kein bloßer Ausschluss kleiner Profile. Sie erreicht im LP denselben Wert wie die hypothetische Kappe $\delta_T\le3N/2$, setzt diese Kappe aber nicht voraus und behauptet sie auch nicht allgemein. Der neue Beweisweg verknüpft zwei Informationen: einen Hasse-Lift des fehlerfreien Diagonalanteils in $EP_2$ und die Konkurrenz zwischen dessen Ω-Bild und drei unabhängigen Bildern aus dem tiefen Teil von $H$ in $\psi(H)$ modulo $U$. Die Überlappungsdimension $\ell_0$ wird mit der globalen Ω-/Y-Abrechnung identifiziert, ohne Blockdisjunktheit.

**offen** — Die stärkeren Ziele $\delta_T\le2v$, $\delta_T\le h^*+v$, $\delta_T\le N$ und $\delta_T\le d$ sind nicht allgemein hergeleitet. Insbesondere keine neue Aussage $606/125$ über jedem Körper. Der verbleibende Verlust ist präzisiert in §7. Die numerische LP-Kontrolle ist exakt rational, die neuen algebraischen Zeilen sind Prosa und noch nicht unabhängig gegengelesen. Kein Lean-Lauf, keine Statusänderung.

## 1. Rahmen und benutzte Gleichungen

**übernommen (Quelle)** — Kürzel: GA = `quadratisch/chatgpt-grenzanalyse-steigung.md`, CC = `quadratisch/claudecode-606-char2.md`, KU = `chatgpt-kernungleichung.md`, RP = `chatgpt-restprofile-9-11.md`, G = `chatgpt-e11-deltaA-eins-gram.md`, GK = `quadratisch/chatgpt-globale-kopplung.md`, BL = `quadratisch/chatgpt-rangschranke-bloecke.md`. Pfade wie in der Leseliste. Wir benutzen den gemeinsamen bewegten Rahmen über $F=F_0(z)$ und, soweit für die generische Richtung erforderlich, eine Erweiterung des Konstantenkörpers $F_0$. In §§2–6 gilt $2=0$. Keine neue Rahmennormierung. Alle Multiplikationen von Koordinatenvektoren sind diagonal. In den folgenden Rohformeln bezeichne $A_i,B_i$ die konstanten Rohzeilen, $D=A_0+zB_0$, $A_i(z)=A_i+zB_i$, $a_i=A_i(z)/D$, $b_i=B_i/D$, $c_i=b_i-a_i b_0$, $a_0=1$, $c_0=0$. SC: $D$ ist auf jeder Summandenstelle ungleich null im Funktionenkörper. Die rechte Koeffizientenabbildung ist $q_z=q-zp$ (hier ist $q$ ausnahmsweise die rohe Eingabeabbildung), $J=\operatorname{im} q_z$, $\pi(q_z\xi)=p\xi$. Ab jetzt bezeichnet $q$ ohne Index in Dimensionsformeln stets die GA-Dimension $\dim P(F^\Omega)$, nicht die Eingabeabbildung; die rohe Eingabeabbildung wird dort $q_{\rm raw}$ geschrieben.

**übernommen (Quelle)** — (Brent/T7/SC, BL §2.2, GK §2) Setze $K'=\ker\Gamma$ mit der skalierten Ausgabe $\Gamma=W_{\rm out}D$, $K''=K'P_1$, $S=JP_1$. Die volle Brent-Ausgabe liefert für alle $\xi$ und $i=0,1,2$ in der skalierten Fassung

$$\Gamma(a_i q_z\xi)=0,\quad \Gamma(b_i p\xi)=0,\quad \Gamma(a_i p\xi)=\Gamma(b_i q_z\xi)=e_i\otimes\xi.\tag{Br}$$

Hier ist $e_i$ in (Br) der Standardbasisvektor des Ausgabefaktors, nicht eine Komponente eines Diagonaltripels. Daher ist $q_z$ injektiv und

$$F^r=K'\oplus\bigoplus_{i=0}^2 b_iJ.\tag{T7}$$

Auf $Y$ (Rang-eins-Stellen) gilt $b_i=a_i b_0$, und $a_i|_Y$ sind konstant in $z$ (FE/Roh-Rang eins). $\Omega$ sind die Rang-zwei-Stellen. Die Normalen $n_\Omega=a\times b$ sind dort ungleich null; auf $Y$ sind sie null. Wir verwenden $n$ ohne Ortsindex für $\dim H$.

**übernommen (Quelle)** — (RP §0, KU §§1–2, CC §2) $H=\{h\in J:a_1h,a_2h\in J\}$, $W=V_0=\{h\in H:a_1h,a_2h\in H\}$, $n=\dim H$, $s=\dim W$, $v=n-s$. $\psi(j)=(\pi(j)+b_0j)|_\Omega$, $E=\ker(\psi|_H)$, $N=\dim E=n-B$, $B=\dim\psi(H)$, $T=E\cap W$, $t=\dim T$. Ω-Einschränkungen werden erforderlichenfalls durch null auf Y fortgesetzt. $U=K'\cap F^\Omega$, $u=\dim U$, $u_S=\dim(S\cap U)$. Der globale Syzygienraum ist $J^3_0=\ker((j_i)\mapsto\sum a_ij_i)$, Dimension $\rho_J=6m-r+g$, mit $\Theta(j)=\sum b_i j_i$, $Z=\Theta(J^3_0)\subset F^\Omega$, $Z\cap K'=0$, $\Theta$ injektiv. Die Koszulabbildung

$$\Delta(f,g_1,k)=(a_1f+a_2g_1,-f+a_2k,-g_1-a_1k)\tag{1}$$

hat auf $H^3$ Kern $\{(a_2w,-a_1w,w):w\in W\}$ (Vorzeichen unerheblich bei $2=0$), und $h^*=\rho_J-3n+s$. Die c-Paar-Abbildung $(h_1,h_2)\mapsto c_1h_1+c_2h_2$ auf $H^2$ ist injektiv auch modulo $K'$: Dies folgt direkt aus $\Theta$ und $Z\cap K'=0$ auf den Syzygien mit $k=0$. $L=\dim HP_2$, $n\le L\le n+5v$ (Q12).

**hergeleitet (Prosa)** — (Br) Schreibe $\kappa(j)=\pi(j)-b_0j\in K'$; in Charakteristik zwei ist $\psi(j)=\kappa(j)|_\Omega$. Ferner $b_0\pi(J)\subset K'$ und $c_i j-a_i\kappa(j)=b_i j-a_i\pi(j)\in K'$. Für $h\in H$ gilt $c_i h\in Z$ und

$$u_i(h)=\pi(a_i h)-a_i\pi(h)+c_i h\in K',\qquad
\psi(a_i h)=a_i\psi(h)+u_i(h)|_\Omega-c_i h.\tag{2}$$

Alle Aussagen hier sind im gemeinsamen Rahmen; die Identifikation mit der Plus-Definition von $\psi$ benutzt $2=0$. Aus $\kappa(h)=0$ folgt $c_i h\in K'\cap Z=0$, also $h=0$ durch die c-Paar-Injektivität. Somit ist $\kappa|_H$ injektiv. Ebenso kann für $h\ne0$ in $H$ keine Relation $\lambda_0 h+\lambda_1a_1h+\lambda_2a_2h=0$ vorliegen: Lineare Anwendung von $\pi$ und (2) ergibt $(\lambda_1c_1+\lambda_2c_2)h=\lambda_1u_1(h)+\lambda_2u_2(h)\in Z\cap K'$. Der c-Paar-Test liefert $\lambda_1=\lambda_2=0$, dann auch $\lambda_0=0$. Dieser letzte Schritt benutzt ausschließlich lineare Injektivitäten, die unter beliebiger Körpererweiterung erhalten bleiben. Er dient unten anstelle einer ungeprüften Übertragung von K35a auf den algebraischen Abschluss.

**übernommen (Quelle)** — (KU, CC, GA) Für $j\in J^3_0$ seien $u_B(j)=\sum a_i\pi(j_i)-\Theta(j)$, $w_B(j)=\sum b_i\pi(j_i)$ die globalen Brent-Fehler. Bei $u_B(j)=0$ liegt $w_B(j)\in S\cap U$ (T-17′/Hasse-Ersatz, KU §2.1; die Einschränkung auf gerichtete Syzygien ist die dortige (11)). Für die Richtung $\lambda$ gilt $R=\max\operatorname{rk}(u_\lambda|_E)$, $\nu$ der maximale im guten Rahmen benutzte Y-Rang (insbesondere $\operatorname{rk}(u_i|_{H,Y})\le\nu$). Damit $\operatorname{rk}(u_i|_E)\le R$. Q19 ist charakteristikfrei, CC §2.1: $B+R\le\epsilon+\sigma\le2g+4d-\nu$. Die neuen Zeilen benutzen keine Halbierung in L4, kein $p\le t_\lambda$ und keine Zielform (9) aus der vorherigen Erkundung.

## 2. Kontrollpunkt 1: Herkunft des B-Summanden und genaue Definition von δ_T

### 2.1 Der gemischte Koszul-Anteil verschwindet im wirklichen Dreieckszeugen

**hergeleitet (Prosa)** — (KU §1.2, CC (8), RP §2.1) Sei $T_x$ die obere Dreiecksmatrix eines Quadratik-Kernvektors auf $E^6$, $j=T_xa$, $G_x=(T_x+T_x^T)a$. Der Zeuge nimmt die drei Zeilenfehler auf Ω und $u_B(j)|_Y$. Ist er null, so gilt wegen der Kopplung (CC (8)) $u_B(j)=-\Theta(G_x)$, also beides null, und $G_x=0$. In Charakteristik zwei liefern die letzten beiden Zeilen $x_{01}=a_2y$, $x_{02}=a_1y$ mit $y=x_{12}\in E$ und $a_i y\in E$. Die erste Zeile des *Zeugen* (nicht bloß die erste Zeile von $G_x$) liefert zusätzlich

$$0=\big(u_1(a_2y)+u_2(a_1y)\big)|_\Omega=(c_1a_2+c_2a_1)y.\tag{3}$$

Die beiden $\pi(a_1a_2y)$-Beiträge und die beiden $a_1a_2b_0y$-Beiträge fallen weg, gerade weil $2=0$. Auf Y sind die c null. Da $a_i y\in E\subset H$, folgt aus der c-Paar-Injektivität $a_1y=a_2y=0$. Die lineare Unabhängigkeit aus §1 liefert $y=0$. Der vermeintliche Koszul-Zusatz der Zwischenrechnung CC §2.2 ist also für diesen vollständigen Zeugen nicht nötig. Das ist schon in KU §1.2 (6)–(8) enthalten und hier mit den Bedingungen des aktuellen Auftrags abgeglichen. Nur $G_x=0$ allein würde diesen Schluss nicht erlauben.

**hergeleitet (Prosa)** — (KU (8), CC (8)) Wir dürfen folglich den folgenden **exakten** Kern in Charakteristik zwei verwenden:

$$\mathscr D=\{(f_0,f_1,f_2)\in E^3:\ \sum_{i=0}^2a_i^2 f_i=0,\ u_1(f_1)|_\Omega=u_2(f_2)|_\Omega=0,\ u_B(f_0,a_1f_1,a_2f_2)=0\}.\tag{4}$$

$\delta_T=\dim\mathscr D$; der Zugewinn betrifft genau den Verlust in LPQ, nicht eine neue, kleinere Nullität eines ungeeigneten Zeugen. Es gelten weiterhin alle alten GA-Kappen. Für ungerade Charakteristik verwendet GA wie bisher den symmetrischen Zeugen mit Verlust null, nicht die hier analysierte Gleichung (4).

### 2.2 Exakte Stelle, an der B bezahlt wird

**hergeleitet (Prosa)** — (1), (2), (4) Schreibe $j(f)=(f_0,a_1f_1,a_2f_2)\in J^3_0$. Der Übergang zum Unterraum $j(f)\in\Delta(H^3)$ kostet höchstens $h^*$. Dort ist die dritte Koszulkoordinate $k$ modulo $W$ eindeutig; fordere $[k]=0\in H/W$, was höchstens $v$ kostet. Nach Änderung um ein Kernelement von (1) gilt dann $k=0$. Nun sind $a_1f_1,a_2f_2\in H$. Auf diesem reduzierten Teilraum $\mathscr D_{\rm red}$ gilt

$$\psi(a_1f_1+a_2f_2)=-(c_1f_1+c_2f_2).\tag{5}$$

Die rechte Seite ist eine injektive Abbildung auf $\mathscr D_{\rm red}$: c-Paar-Injektivität bestimmt $f_1,f_2$, und (4) bestimmt $f_0$. Das Vorzeichen spielt bei $2=0$ keine Rolle. Also ist die letzte Ausgabe gerade ein Unterraum von $\psi(H)$ (sogar von dessen Schnitt mit $c_1E+c_2E$), nicht von $E$. Ihr Rang kostet höchstens $B$, und genau dies ist der B-Term in $\delta_T\le h^*+v+B$.

**hergeleitet (Prosa)** — (4), (5) Alternativ fordere $f_1,f_2\in W$ von Anfang an. Da $E\subset H$, kostet dies höchstens $2v$. Dann ist (5) ebenfalls anwendbar, woraus $\delta_T\le2v+B$ folgt. Der verbleibende B-Anteil ist weder der Y-Rang allein noch die Zahl der lokalen Rang-zwei-Tripel. Ein Beweis, der (5) durch $\psi(a_1f_1+a_2f_2)=0$ ersetzen wollte, müsste hier eine zusätzliche Bedingung zeigen. Aus $\psi(f_i)=0$ folgt sie gerade nicht: die Terme $c_i f_i$ in (2) sind nicht null. Das lokale Modell in §8 macht diese Stelle konkret sichtbar.

## 3. Kontrollpunkte 2 und 3: zweiter Fehler, Ω-Normalen und der Hasse-Lift

### 3.1 Nullraum des zweiten Fehlers: voller Komponentenrang auch bei s>0

**hergeleitet (Prosa)** — (2), (4), T-17′) Definiere $w(f)=w_B(j(f))$. Auf Ω liefert (2) wegen $f_i\in E$ und der beiden verschwindenden Zeilenfehler

$$w(f)|_\Omega=\sum b_i^2 f_i|_\Omega,\qquad w(f)\in S\cap U.\tag{6}$$

Insbesondere verschwindet $w(f)$ auf Y. Die Formel für $i=0$ benutzt $\pi(f_0)|_\Omega=b_0f_0|_\Omega$; die für $i=1,2$ benutzt $\pi(a_i f_i)|_\Omega=b_i f_i|_\Omega$. Dies ist die Charakteristik-zwei-Form der zweiten Fehlerabbildung. Sie ist linear in den Tripelkomponenten, keine Frobeniusabbildung der Tripel selbst.

**hergeleitet (Prosa)** — (4), (6), FE) Für $f\in\ker w$ liegen die drei Komponenten punktweise auf Ω in der eindimensionalen Lösungsgeraden der beiden Gleichungen mit Koeffizienten $a^{[2]},b^{[2]}$. Da $a,b$ dort unabhängig sind, gilt

$$f(\omega)=\gamma_\omega(a\times b)_\omega^{[2]}.\tag{7}$$

Die hochgestellte eckige 2 bedeutet hier komponentenweises Quadrieren, nicht Ableitung. Dies ist die Ω-Bedingung aus G (G22) und V-Q1. Neu ist, dass man für den Nullraum von w die Komponentenunabhängigkeit auch ohne $s=0$ erhält.

**hergeleitet (Prosa)** — (1), (2), $\Theta$-Injektivität) Angenommen, ein nichtnulliges Tripel in $\ker w$ habe eine Relation $\sum \lambda_i f_i=0$. Für diesen linearen Kerntest erweitere zum algebraischen Abschluss von F, wähle $\mu_i^2=\lambda_i$ und fixiere eine nichtnullte Komponente $f_j$. Alle betrachteten Räume und Injektivitäten sind durch lineare Gleichungen gegeben und bleiben bei Erweiterung erhalten. Aus (7) folgt $\sum n_i\mu_i f_j=0$ auf Ω; auf Y ist $n_i=0$. Nun ist der Kern von $(h_0,h_1,h_2)\mapsto\sum n_i h_i$ auf $H^3$ in Charakteristik zwei, mittels (1) und $\Theta$, genau der Graph

$$\{(w_0,a_1w_0,a_2w_0):w_0\in W\}.\tag{8}$$

Tatsächlich entspricht das Tripel in der Normalenform den Koszulkoordinaten $(f,g_1,k)=(h_2,h_1,h_0)$; alle Minuszeichen sind Plus. Für $(\mu_0 f_j,\mu_1 f_j,\mu_2 f_j)$ impliziert (8) entweder $\mu_0=0$ und damit alle drei $\mu_i=0$, oder $a_i f_j=(\mu_i/\mu_0) f_j$ für $i=1,2$. Letzteres ist nach (2) und §1 ebenfalls unmöglich. Damit hat jedes Nichtnulltripel in $\ker w$ vollen Komponentenrang drei, auch nach Körpererweiterung. Wir mussten $\Delta$ nicht auf ganz $H^3$ injektiv machen; seine exakte Kernform genügt. Dies beseitigt die spezielle in V-Q1 genannte Schwierigkeit für den **Nullraum des zweiten Fehlers**, nicht für den ganzen Diagonalkern.

**hergeleitet (Prosa)** — (8), Rang-Nullität) Ist $\mathscr A\subset\mathscr D$ ein Unterraum mit sämtlichen Komponenten in einem $E'\subset E$, so ist die Projektion von $\mathscr A\cap\ker w$ auf die erste Komponente injektiv. Daher

$$\dim(\mathscr A\cap\ker w)\le\dim E',\qquad \dim\mathscr A\le\dim E'+\operatorname{rk}(w|_{\mathscr A}).\tag{9}$$

Sogar die affine Schranke $\dim(\mathscr A\cap\ker w)\le\max(0,\dim E'-2)$ gilt: Über dem algebraischen Abschluss hat die projektive Varietät der Matrizen vom Rang höchstens zwei in der projektiven Menge der $\dim E'\times3$-Matrizen für $\dim E'\ge3$ Kodimension $\dim E'-2$ (Parameterisierung durch eine zweidimensionale Bildfläche, dann freie Abbildung der Quelle in diese Fläche). Ein projektiver linearer Raum, der sie nicht trifft, hat daher Vektordimension höchstens diese Kodimension, nach dem projektiven Dimensionssatz. Für $\dim E'<3$ ist jeder Nichtnullvektor unmöglich. Für den homogenen LP-Schnitt verwenden wir ausschließlich die elementare Schranke (9). Kein algebraischer Abschluss im Hasse-Argument unten.

**offen** — Der Fall $w(f)\ne0$ ist genau der verbliebene Spielraum des Rang-zwei-Arguments. Für einen abhängigen Tripel gilt zwar eine lineare Roh-Normalenrelation auf seinem Träger, aber (7) gilt ohne den zweiten Nullfehler nicht. Eine Kappe $\delta_T\le N$ würde folgen, wenn $w$ auf ganz $\mathscr D$ verschwindet; das ist nicht hergeleitet. Wir behalten deshalb den Rang von w und koppeln ihn an die Multiplikationsräume.

### 3.2 Konstanz des Eingaberaums für vollständig fehlerfreie Vektoren

**hergeleitet (Prosa)** — (Br, SC, FE, (2)) Setze

$$E_0=E\cap\ker u_1\cap\ker u_2,\quad a_* =\operatorname{codim}_E E_0,\quad \mathscr D_0=\mathscr D\cap E_0^3.$$

Alle Kerne in $E_0$ betreffen die **vollen** gerichteten Fehler, nicht nur deren Ω-Restriktion. Der zusätzliche Hebel ist: Der Raum der Eingabevektoren $\xi$ mit $q_z\xi\in E_0$ ist die Skalenerweiterung eines konstanten linearen Raums über $F_0$. Beweis durch Koeffizienten, ohne Annahme der Stabilität von H oder E unter gewöhnlicher Ableitung.

**hergeleitet (Prosa)** — (SC, $2=0$) Aus $\psi(q_z\xi)=0$ auf Ω folgt

$$A_0 p\xi+B_0 q_{\rm raw}\xi=0\quad\text{auf Ω},\tag{10}$$

weil $D p\xi+B_0(q_{\rm raw}-zp)\xi=A_0p\xi+B_0q_{\rm raw}\xi$. Auf jeder Ω-Stelle ist $(A_0,B_0)$ nicht das Nullpaar. Daher gibt es auf dem konstant definierten Lösungsraum von (10) eine konstante lineare Abbildung $F_\Omega:\xi\mapsto F_\Omega(\xi)$ mit

$$p\xi=B_0F_\Omega(\xi),\quad q_{\rm raw}\xi=A_0F_\Omega(\xi),\quad q_z\xi=D F_\Omega(\xi)\quad\text{auf Ω}.\tag{11}$$

Man wählt je Stelle den Quotienten durch denjenigen der beiden **konstanten** Koeffizienten, der nicht null ist. Dies ist keine Division durch einen Vektor mit unbekanntem Träger. Das letzte Gleichheitszeichen verwendet $2=0$.

**hergeleitet (Prosa)** — (2), (11) Schreibe $h=q_z\xi$, $a_i h=q_z\xi_i$. Die beiden Bedingungen $u_i(h)|_\Omega=0$ geben exakt $p\xi_i=B_iF_\Omega(\xi)$ und $q_{\rm raw}\xi_i=A_iF_\Omega(\xi)$ auf Ω. Auf Y gilt wegen FE $c_i=0$, $a_i$ konstant; die volle Fehlernullbedingung zusammen mit $a_i h=q_z\xi_i$ ist dort äquivalent zu

$$p\xi_i=a_i p\xi,\qquad q_{\rm raw}\xi_i=a_i q_{\rm raw}\xi.\tag{12}$$

Somit sind die Bedingungen (10), (11), (12) und die beiden Ω-Liftgleichungen ein lineares System mit konstanten Koeffizienten für das Tripel $(\xi,\xi_1,\xi_2)$. Sie sind notwendig und hinreichend für $q_z\xi\in E_0$ und die genannten Lifts: Aus ihnen erhält man die H-Mitgliedschaft, ψ-Nullheit und beide vollen Fehlernullbedingungen direkt zurück. Wegen Injektivität von $q_z$ sind die Lifts eindeutig. Projektion eines konstanten linearen Lösungsraums und Skalenerweiterung kommutieren. Nenne den so erhaltenen konstanten Eingaberaum $G_0$. Insbesondere ist für jedes $\xi\in G_0\otimes F$ auch jede Hasse-Ableitung $\xi^{(k)}\in G_0\otimes F$. Hier und nachfolgend bezeichnet $(k)$ die Hasse-Ableitung nach z, d.h. den Koeffizienten von $T^k$ in der Entwicklung bei $z+T$, und keine Potenz.

### 3.3 Hasse-Ordnung zwei zahlt den zweiten Fehler aus dem Quadratikraum

**hergeleitet (Prosa)** — ((4), (6), (11), Hasse) Sei $f\in\mathscr D_0$, $f_i=q_z\xi_i$ (in diesem Absatz sind $\xi_i$ die Eingaben der drei Diagonalkomponenten, nicht die Lift-Eingaben des vorigen Absatzes). Auf Ω ist die Diagonalrelation nach Multiplikation mit D äquivalent zu

$$\sum_{i=0}^2 A_i(z)^2F_\Omega(\xi_i)=0.\tag{13}$$

In Charakteristik zwei ist die Hasse-Ableitung erster Ordnung von $A_i(z)^2$ null und die zweiter Ordnung $B_i^2$. Die Hasse-Leibniz-Regel liefert daher

$$\sum_i A_i(z)^2 F_\Omega(\xi_i^{(2)})+\sum_i B_i^2 F_\Omega(\xi_i)=0.\tag{14}$$

Die zweite Summe ist auf Ω genau $D w(f)$ gemäß (6) und (11). Setze $f_i^{\rm lift}=q_z\xi_i^{(2)}\in E_0$ nach §3.2. Das ergibt auf Ω die Identität $w(f)=\sum a_i^2 f_i^{\rm lift}$. Kein Teilen durch 2 und insbesondere kein Schluss aus einer verschwindenden gewöhnlichen Ableitung auf eine verschwindende zweite Hasse-Ableitung.

**hergeleitet (Prosa)** — ((4), (12), FE) Die Identität gilt auch auf Y: Dort sind $a_i$ konstant. Aus $u_B(j(f))=0$ und der vollen Fehlerfreiheit der Komponenten folgt $\sum a_i^2 p\xi_i=0$ auf Y (denn $\Theta=0$ auf Y und $\pi(a_i f_i)|_Y=a_i p\xi_i|_Y$). Zusammen mit der Diagonalrelation folgt $\sum a_i^2 q_{\rm raw}\xi_i=0$. Dies sind wieder konstante lineare Gleichungen, die nach Hasse-Ordnung zwei erhalten bleiben. Also ist $\sum a_i^2 f_i^{\rm lift}=0$ auf Y, ebenso $w(f)=0$ gemäß (6). Es gilt global

$$\boxed{w(\mathscr D_0)\subset E_0P_2\cap S\cap U\subset HP_2\cap F^\Omega.}\tag{DK1}$$

Die Zugehörigkeit zu $S\cap U$ stammt aus T-17′, die Zugehörigkeit zu $E_0P_2$ ist die neue Information. Gerade diese wird in V-K1 (Scheitern der Kette in Charakteristik zwei) nicht durch eine obere Kettenwachstumsformel erreicht. Der Hasse-Lift ist hier eine Auswertung eines **wirklichen konstanten Eingaberaums**, nicht eine formal frei gewählte Jet-Familie.

**hergeleitet (Prosa)** — ((4), (9)) Der Preis des Übergangs zu $\mathscr D_0$ lässt sich genauer als $3a_*$ zählen. Setze $r_i=\operatorname{rk}(u_i|_E)$, $r_i^\Omega=\operatorname{rk}(u_i|_E|_\Omega)$. Für die erste Komponente kostet der Schnitt mit $E_0$ höchstens $a_*$, für die zweite höchstens $a_*-r_1^\Omega$, für die dritte höchstens $a_*-r_2^\Omega$, weil die entsprechenden Ω-Fehler bereits in (4) null sind. Das sind Kodimensionsobergrenzen, keine Unabhängigkeitsannahme über die drei Schnitte. Mit (9) für $\mathscr A=\mathscr D_0$, $E'=E_0$ erhält man

$$\delta_T\le N+2a_*-r_1^\Omega-r_2^\Omega+\operatorname{rk}(w|_{\mathscr D_0}).\tag{DK2}$$

Wegen $a_*\le r_1+r_2\le2R$ und $r_i^\Omega\ge r_i-\nu$ ist

$$2a_*-r_1^\Omega-r_2^\Omega\le\min(4R,2R+2\nu).\tag{15}$$

Insbesondere ist keine neue Fehlergröße im LP erforderlich. Eine grobere Anwendung mit Preis $3a_*$ und der Schranke $N$ statt $N-a_*$ würde einen Teil des extensiven Effekts wieder verlieren.

## 4. Globale Kopplung: Überlappungsraum und drei tiefe ψ-Bilder

### 4.1 GK1 ohne die zusätzliche Annahme d_Y=0

**hergeleitet (Prosa)** — (T7, FE, GK1) Setze $V=K'|_Y$ (Projektion, nicht Schnitt) und

$$O_Y=\{v_0\in V:b_0v_0\in V\}.$$

Projektion von T7 auf Y und $b_i=a_i b_0$ liefern $F^Y\subset V+b_0V$, da $a_iJ\subset K'$. Die Gegeninklusion ist unmittelbar. Aus dem surjektiven Quotientenoperator $V\to F^Y/V$, $v_0\mapsto[b_0v_0]$ folgt $\dim O_Y=2\dim V-|Y|$; dafür muss $b_0$ nicht invertierbar sein. Wegen $\dim V=r-3m-u$, $\rho_J=6m-r+g$ und

$$|\Omega|-q=\dim(K''\cap F^\Omega)=u+\rho_J+d_\Omega$$

(gemeinsame Defektdefinition aus GK/GA) ergibt sich exakt

$$\boxed{\dim O_Y=2(r-3m-u)-(r-|\Omega|)=g+d_\Omega+q-u=\ell_0.}\tag{DK3}$$

Für $d_Y=0$ zerfällt der Raum über die Y-Fasern und dies ist GK1. Die vorliegende Form braucht diese Zerlegung nicht und gilt auch bei $d_Y>0$, $g>0$. Es werden weder Blöcke disjunkt gemacht noch Ränge der Faserprojektionen addiert. Anders als bei GK2 ist keine Surjektivität einer speziellen Liftkarte auf jeden Faserraum erforderlich.

**hergeleitet (Prosa)** — (Br, DK3) Sei $H_\Omega=H\cap F^\Omega$. Für $h\in H_\Omega$ ist $\kappa(h)|_Y=\pi(h)|_Y\in V$. Wegen $b_0\pi(J)\subset K'$ liegt auch $b_0\pi(h)|_Y\in V$. Folglich bildet $h\mapsto\pi(h)|_Y$ diesen Raum nach $O_Y$ ab. In seinem Kern liegt $\kappa(h)$ ganz in $U$, und die Abbildung $h\mapsto\psi(h)=\kappa(h)|_\Omega$ ist dort injektiv (§1). Damit

$$\boxed{\dim H_\Omega\le\ell_0+\dim(\psi(H)\cap U).}\tag{DK4}$$

Dies ist die für den Diagonalkern passende Nutzung der GK1-Ressource. Sie hat einen globalen Träger und funktioniert für beliebig viele Stabilisatorblöcke. Der Faktor $q$ in GK3 ist der gesamte Ω-Quotientenrang, nicht der projizierte Fehler $t_\lambda$.

### 4.2 Drei unabhängige Bilder modulo U statt bloß 2t

**hergeleitet (Prosa)** — (2), (1), $Z\cap K'=0$) Betrachte den Unterraum $X\subset T$, definiert durch

$$a_2h\in W,\quad u_2(h)=0,\quad u_1(h)|_Y=0,\quad u_1(a_2h)|_Y=0.\tag{16}$$

Da $T\subset W$, liegt $a_2h$ zunächst in H; der erste Schnitt kostet höchstens $v$. Der zweite kostet höchstens $R$, die letzten beiden zusammen höchstens $2\nu$, denn $a_2h\in H$ und der gute Y-Rang kontrolliert die Koordinatenrichtungen auf H. Setze $k=\dim X\ge t-v-R-2\nu$ (wenn die rechte Seite negativ ist, bleibt der Schluss gültig). Auf X liegen $a_1h,a_2h,a_1a_2h\in H$. Anwendung von (2) ergibt auf Ω modulo U

$$\begin{aligned}
\psi(a_1h)&\equiv -c_1h,\\
\psi(a_2h)&=-c_2h,\\
\psi(a_1a_2h)&\equiv -(a_1c_2+a_2c_1)h.
\end{aligned}\tag{17}$$

Die letzte Zeile ist die Anwendung von (2) an $a_2h$, wobei $u_2(h)=0$ **vollständig** gilt. Gerade deshalb wird kein unbekanntes $a_1U$ als in U liegend behandelt. Die beiden anderen in (17) verwendeten Fehler sind auf Ω getragen und liegen in U, weil ihre Y-Teile null sind. Die dritte Zeile entspricht in Charakteristik zwei der gemischten Koszul-/Turmstufe aus V-K1, nicht einer der dort verlorenen Quadratstufen.

**hergeleitet (Prosa)** — (17), c-Paar-Injektivität modulo $K'$) Die drei Familien in (17) sind zusammen injektiv in $F^\Omega/U$: Eine Relation für $h_1,h_2,h_3\in X$ bedeutet

$$c_1(h_1+a_2h_3)+c_2(h_2+a_1h_3)\in U.$$

Die beiden Klammern liegen in H. Also gilt $h_1=a_2h_3$, $h_2=a_1h_3$ (Charakteristik zwei). Nun $h_1\in E$, daher $0=\psi(a_2h_3)=-c_2h_3$ nach (17), woraus $h_3=0$ mittels c-Paar-Injektivität folgt. Auch $h_1=h_2=0$. Diese Kontrolle ist eine wirkliche gemeinsame Rangrechnung, nicht Addition dreier Bildränge. Da alle drei ψ-Bilder in $\psi(H)$ liegen, folgt

$$\boxed{\dim(\psi(H)\cap U)\le B-3t+3v+3R+6\nu.}\tag{DK5}$$

Alternativ fordere in (16) statt der beiden Fehlerbedingungen an h die stärkere Bedingung $u_1(h)=u_2(h)=0$. Dann kostet die Fehlerfreiheit an h höchstens $2R$ statt $R+\nu$, und der letzte Y-Test weiterhin höchstens $\nu$. Dieselbe Rechnung liefert

$$\dim(\psi(H)\cap U)\le B-3t+3v+6R+3\nu.\tag{DK5'}$$

Kein Einsatz von $2\ne0$, kein Quadrat-Turmschritt und keine Aussage über höhere Fehler auf beliebigen H-Vektoren. Die Form DK5 ist eine Abrechnung mit der **Dimension des Schnittes** $\psi(H)\cap U$; gerade diese Schnittdimension wird für DK4 benötigt.

### 4.3 Zusammenführung — die neue extensive Zeile

**hergeleitet (Prosa)** — (DK1, DK4, Q12) Da $H\subset HP_2$, liefert die Quotientenprojektion modulo H

$$\begin{aligned}
\operatorname{rk}(w|_{\mathscr D_0})&\le\dim(HP_2\cap F^\Omega)\\
&\le L-n+\dim(H\cap F^\Omega)\\
&\le L-n+\ell_0+\dim(\psi(H)\cap U).
\end{aligned}\tag{18}$$

Einsetzen von (18), DK5 und (15) in DK2, mit $N=n-B$, ergibt exakt DK-a und DK-b. Einsetzen von DK5' stattdessen ergibt noch

$$\begin{aligned}
\delta_T&\le L+\ell_0-3t+3v+10R+3\nu,\tag{DK-c}\\
\delta_T&\le L+\ell_0-3t+3v+8R+5\nu.\tag{DK-d}
\end{aligned}$$

Mittelwert der rechten Seiten von DK-a und DK-b gibt DK. Für den Steigungsertrag genügt DK allein (Anhang A); DK-c,d liefern in diesem LP keinen weiteren Gewinn. Man kann DK ohne L durch Q12 zu $\delta_T\le n+\ell_0-3t+8v+6R+7\nu$ schwächen, braucht das aber nicht, weil L bereits GA-Variable ist. Im Unterschied zur bloßen Verschärfung der Kappe auf $2N-2$ ist DK homogen und behält seinen Effekt bei Streckung aller Dimensionen.

**hergeleitet (Prosa)** — (GA alte Kappe, DK) Explizit in der verlangten Abzugsform ist

$$\delta_T\le2v+B-f,\quad f=\max\{0,B+3t-L-\ell_0-v-6R-7\nu\}.\tag{19}$$

Mit der anderen alten Kappe $h^*+v+B$ kann analog gerechnet werden. Am alten optimalen Punkt GA §2.1, skaliert auf $m=122$, sind $n=s=L=72$, $B=54$, $t=18$, $v=R=\nu=0$, $g=3,d_\Omega=12,q=15,u=30$. Also $\ell_0=0$ und DK verlangt $\delta_T\le18$, statt $\delta_T=36$ in LPQ an diesem Punkt. In (19) ist $f=36$ auf dieser Skalierung, also $36m/122$ entlang der alten Ecke. Der Abzug ist extensiv, aber nicht überall strikt positiv. **Nicht behauptet** ist, dass DK stets $\delta_T\le3N/2$ impliziert; insbesondere ist dies bei großem $v,R,\nu$ nicht die Form der Rechnung.

## 5. Steigung, exaktes LP und Verwendung außerhalb dieses Auftrags

**übernommen (Quelle)** — (GA §1.4) LPQ lautet $6(n-B)\le L+q_Y+3e_\Omega+\delta_T$. In Verbindung mit Q19, Q12, Q20 erhält man Q21₂: $6m+9v+5g+48e+17h^*+4\nu\le25x+2\delta_T$. Die alten Kappen und der neue Schnitt gelten im selben Rahmen. Wir setzen DK **in LPQ und die gesamte alte Buchhaltung**, nicht nur in eine schon aggregierte Steigungszeile, ein. Die Nichtnegativität aller Größen, DIM1/2, R43 und Paarraumzeile N0 (GA) bleiben unverändert.

**hergeleitet (Prosa)** — Die Tabelle des Auftrags ist vollständig reproduziert. Python-Code und ungekürzte Rohausgabe für die unten genannten Läufe stehen in Anhang A. Übernommen wurden das Modell `all`/`odd` und der exakte Primal-Dual-Rekonstruktionsalgorithmus aus GA Anhang A; der Hauptlauf (`__main__`) wurde auf die verlangten Tests und DK geändert. SciPy wird nur zur Ermittlung der Stützen benutzt, danach werden alle Aussagen mit rationalen Zahlen und exakten Gleichungsprüfungen zertifiziert. Normierung $m=1$. Es ist kein reines Gleitkommaergebnis.

| Eingesetzte Zusatzzeile | exaktes $x/m$ | exaktes $r/m$ | Einordnung |
|---|---:|---:|---|
| keine (`all`) | 27/122 | 591/122 | Ausgang |
| $\delta_T\le3N/2$ | 63/278 | 1347/278 | nur hypothetisch |
| $\delta_T\le N$ | 3/13 | 63/13 | nur hypothetisch |
| $\delta_T\le d$ | 3/13 | 63/13 | nur hypothetisch |
| $\delta_T\le N/2$ | 4/17 | 412/85 | nur hypothetisch |
| $\delta_T\le2v$ | 6/25 | 606/125 | nur hypothetisch |
| $\delta_T\le h^*+v$ | 6/25 | 606/125 | nur hypothetisch |
| $\delta_T=0$ | 6/25 | 606/125 | nur hypothetisch in Char. 2 |
| $\delta_T\le B$ | 27/122 | 591/122 | kein Gewinn |
| $\delta_T\le u+N$ | 27/122 | 591/122 | kein Gewinn |
| keine (`odd`) | 6/25 | 606/125 | vorhandene ungerade Zeilen |
| DK-a | 19/84 | 407/84 | neue Prosa |
| DK-a und DK-b | 63/278 | 1347/278 | neue Prosa |
| DK-a,b,c,d | 63/278 | 1347/278 | neue Prosa |
| nur DK (Mittelwert) | 63/278 | 1347/278 | neue Prosa |

**hergeleitet (Prosa)** — Das folgende ganzzahlige Dualzertifikat bezieht sich auf den Lauf mit DK-a,b. Die Gleichungen stehen in der Codeorientierung von GA Anhang A ($\mathrm{DIM2}:5s+8x-10g-15d-15e-5h^*=3m$). Addiere $220\mathrm{DIM1}+42\mathrm{DIM2}+80(n-s-v=0)-20(\ell_0-g-d_\Omega-q+u=0)$. Subtrahiere die folgenden linken Seiten, jeweils mit dem angegebenen nichtnegativen Gewicht:

| Codezeile (≤0) | Gewicht |
|---|---:|
| s-t-B | 60 |
| EE-2R | 60 |
| B+R-eps-sig | 145 |
| eps-g-2d | 145 |
| nu+sig-g-2d | 145 |
| dO-d | 20 |
| q-g-d | 245 |
| u-us-g | 85 |
| us+nu-d-q | 100 |
| DS-u-d-q | 125 |
| u+us+qY-DS | 20 |
| R-aS | 60 |
| N0 | 35 |
| L-n-5v | 40 |
| eO-EE | 60 |
| LPQ | 20 |
| DK-a | 10 |
| DK-b | 10 |

**hergeleitet (Prosa)** — Exakte Koeffizientensumme (einschließlich der nichtnegativen Restterme aus dem Dual):

$$556x-40v-1070e-430h^*-10a''_S\ge126m.\tag{20}$$

Die letzten beiden DK-Zeilen mit Gewicht je 10 können durch die einzelne DK-Zeile mit Gewicht 20 ersetzt werden, da sie deren exakten Mittelwert ergibt. (20) folgt also bereits aus DK. Nichtnegativität führt zu $x/m\ge63/278$; mit $x=5r-24m$ erhält man DK-Steigung. Alle Dualgewichte stammen aus dem ausgeführten rational nachgeprüften Lauf, nicht aus einer Näherung.

**hergeleitet (Prosa)** — Scharfe rationale LP-Ecke für DK-a,b, mit $m=278$ multipliziert (nicht aufgeführte Größen null):

| Größe | Wert |
|---|---:|
| $x,r$ | 63, 1347 |
| $v,g,d,e,h^*$ | 0, 3, 30, 0, 0 |
| $n,s,L$ | 162, 162, 162 |
| $t,B,N$ | 36, 126, 36 |
| $R,EE,\epsilon,\sigma,\nu$ | 0, 0, 63, 63, 0 |
| $\delta_T,\kappa$ | 54, 54 |
| $u,u_S,d_\Omega,q$ | 66, 63, 30, 33 |
| $D_S,a''_S,a_U,\ell_0,\ell$ | 129, 0, 30, 0, 0 |
| $t_\lambda,p$ | 33, 33 |

Beide DK-Kappen sind dort scharf ($54=162-3\cdot36$). LPQ ist ebenfalls scharf ($216=162+54$). Damit ist das Ergebnis für das verwendete LP exakt optimal. Der Punkt ist ein Zahlenzeugnis, kein Brent-Verfahren; insbesondere ist die Kette mit $s=n>0$ und $v=0$ nur die homogene Grenzrelaxation. Das Optimum bleibt auch mit DK-c,d gleich. Man darf daraus nicht auf Existenz einer tatsächlichen großen Nullität schließen.

**hergeleitet (Prosa)** — Andere Verwendung: DK ist eine zusätzliche Kappe für den Kern des wirklichen Dreieckszeugen in Q18′/LPQ. Sie kann in jedem endlichen Profil in Charakteristik zwei mit den bekannten Kappen minimiert werden. Insbesondere ist der neue Beitrag $\ell_0-3t+3v+6R+7\nu$ auch außerhalb der reinen d-Schicht definiert. Für $d=0$ und $s=0$ bleibt die ältere kleine affine Schranke aus §3.1 (RP, G) oft stärker. Für die offenen Ränge $m=9,20$ oder die exakte Yang-plus-eins-Kette aus `bestandsaufnahme.md` ist mit dieser Rechnung kein neuer vollständiger Ausschluss beansprucht: man müsste die betreffenden Profile mit allen zusätzlichen Bedingungen separat abgleichen. Auch im Weg (9) in ungerader Charakteristik wird nichts Neues benötigt. Für jeden Körper folgt die neue einheitliche Steigung, weil dort bereits die stärkere ungerade Schranke zur Verfügung steht. Die LP-Zeilen und Rahmenlemmata aus GA werden als übernommene Eingaben behandelt; keine neue formale Abnahme ihrer gesamten Herleitung.

## 6. Kontrollpunkt 3: Reichweite der anderen Werkzeuge

### 6.1 Split-Flattening und Spurdualität

**hergeleitet (Prosa)** — (G §3, (G5)–(G10)) Die Gram-Identität lässt sich auch für mehr als eine Defektdimension lesen. Mit den dortigen Faktoren $X_A,Y_A$ ist $\mathscr G=Y_A^T\mathscr P^{-1}X_A$ idempotent, $I-\mathscr G$ ein Projektor vom Rang $\Delta_A$ (der Überschuss der gesplitteten Spaltenzahl über die Größe $6m$). Der Schnitt mit den syzygieninduzierten Sandwich-Matrizen ist für $j(f)$ nach (4) von der Form

$$\beta_s\Xi^T\alpha_s=\Theta(j)_s I_2+w_B(j)_s E_{12}.\tag{21}$$

Das folgt aus (G8) wegen $u_B(j)=0$. Es ist ein charakteristikfreier Typ von Fehlerraum; seine Interpretation in diesem Auftrag verwendet (4) in Charakteristik zwei. Die Spur von (21) ist null, auch wenn $w_B(j)$ und $\Theta(j)$ groß sind. Daher lässt sich hier die Diagonalkoordinate nicht durch die Spur und Division durch 2 zurückgewinnen. Die Spurpaarung auf allen $2\times2$-Matrizen ist nicht ausgeartet; der Annullator des Raums der spurfreien Matrizen besteht auch bei $2=0$ aus Skalaren (Teste gegen die beiden außerdiagonalen Matrixeinheiten und $\operatorname{diag}(1,-1)$). Bei $2=0$ gehören die Skalare selbst zum spurfreien Raum. Paarung mit $E_{21}$ erfasst den zweiten Fehler in (21), erzwingt aber nicht sein Verschwinden.

**hergeleitet (Prosa)** — Die natürliche Folgerung von (G9) bei allgemeinem Gram-Überschuss ist eine Faktorisierung des Paarfehlers durch den entsprechenden Gram-Defektraum, nicht eine neue Injektivität des Diagonalzeugen. Im speziellen Fall $\Delta_A=1$ erhält G (G10) den gemeinsamen skalaren Fehlerparameter. Dann hat $w(\mathscr D)$ höchstens Rang eins, und mit (9) folgt schon $\delta_T\le\max(0,N-2)+1$. Die Aufteilung von $\Delta_A$ in alte Profilgrößen in beliebiger Defektschicht ist kein Eingang dieses LP; insbesondere wurde keine allgemeine Kappe $\Delta_A\le d$ unterstellt. Der in §3 entwickelte Hasse-Lift vermeidet einen solchen zusätzlichen Schritt. Die Spurdualität ist hier als Kontrolle der genauen Nullbedingung von (7) nützlich, nicht als Ersatz für die Kontrolle des zweiten Fehlers.

### 6.2 Koszul-Schicht und Hasse

**übernommen (Quelle)** — V-K1 beschreibt die nächste Schicht und die Schranken für $s-i$ sowie $h_1,h_2$. Die reinen Wachstumsidentitäten geben nur obere Kappen durch v. Die Grenzrelaxation erlaubt $v=0$. Das erklärt, warum das Einsetzen von $k_2=0$ in eine weitere Wachstumsidentität keine selbständige untere Defektzeile ergibt.

**hergeleitet (Prosa)** — Die neue Nutzung der nächsten Schicht ist DK5, genauer der gemischte Koszul-Ausdruck $(a_1c_2+a_2c_1)h$ aus (17). Er konkurriert mit den Bildern von $c_1h$ und $c_2h$ im selben Quotienten $F^\Omega/U$. Wir benötigen nur den einen zusätzlichen Tiefenschnitt $a_2h\in W$, Kosten höchstens v; es wird kein größerer Turm mit unkontrollierten Fehlern auf tieferen Vektoren angenommen. Im Gegensatz zur in V-K1 beschriebenen Turm-Zeile allein wird deren Information in DK4 auf **den zweiten Fehler des Diagonalkerns** übertragen. Die charakteristikfreie Koszul-Kernform (1) ersetzt in §3.1 eine globale Injektivität. Das auf diese Weise neu gewonnene Budget nutzt weder eine obere Schranke für $h_2$ als untere noch eine nicht vorliegende Kontrolle des zweiten Turmfehlers. Der Charakteristik-zwei-Schritt ist (14), nicht ein Schluss durch gewöhnliches zweimaliges Differenzieren. Das ist der eigentliche neue Mechanismus.

### 6.3 GK2, GK5 und Rechteckregel BL5

**hergeleitet (Prosa)** — GK1 wurde in DK3 auf beliebiges $d_Y$ erweitert. GK2 identifiziert in der Schicht $d_Y=0$ die Ω-getragenen Ausgaben mit dem Urbild der Y-Überlappungsräume unter der gemeinsamen Ausgabeliftkarte; DK4 benutzt davon gerade die durch T7 kontrollierte Überlappungsdimension. Wir benötigen keine Surjektivität einer Ω-Blockprojektion. GK5 dagegen beschreibt den projizierten **gerichteten** Fehler $F_{\lambda,B}$ über die gemeinsame Y-Liftkarte; $w_B(j(f))$ ist ein anderer, globaler zweiter Fehler und liegt bereits in $S\cap U$. Es fehlt eine Identifikation dieser beiden Fehler, die den GK5-Rang direkt auf w anwenden ließe. Deshalb keine Substitution von $t_\lambda$ oder $\nu$ für den Rang von w. Auch die Einschränkung $g=d_Y=0$ wäre für die alte optimale Ecke mit $g=3$ nicht hinreichend.

**hergeleitet (Prosa)** — BL5 besagt für eine duale Form $l\in\mathcal Q^\perp$ die vollständige Rechteckspanne der konstanten Rohmatrizen auf ihrem Träger. Die zweite Anwendung von IT3 schließt auch bei $2=0$ den Fall einer bloßen Rohrelation aus. Für (7) bei einer angenommenen Komponentenrelation liegt der Ω-Träger auf dem Büschel der Roh-Ebenen, die den festen Richtungsvektor $\mu=(\sqrt{\lambda_i})$ enthalten: $\mu\cdot n_\Omega=0$. Dies ist eine Inzidenzbedingung, nicht schon eine konstante lineare Gleichung auf allen Rohmatrizen einer dualen Form. Insbesondere sind die Komponenten $f_i$ Primärvektoren in H und nicht Formen in $\mathcal Q^\perp$; auch der zweite Fehler ist ein Primärvektor in $U$. Die Voraussetzung der Rechteckregel ist daher für diesen Träger nicht automatisch gegeben. Der zulässige Ersatz ist (8) und die lineare Injektivität aus (Br), §1. Damit ist der Nullraum von w vollständig hinsichtlich des Komponentenrangs kontrolliert. Für $w\ne0$ liefert BL5 hier keine weitere Kappe; eine Konstruktion geeigneter dualer Annullatoren wäre ein zusätzlicher Schritt.

## 7. Restlücke und nächste präzise Ziele

**hergeleitet (Prosa)** — Die Frage ist nun in (DK2) und (18) lokalisiert. Um etwa $\delta_T\le N$ zu erreichen, genügte nicht ein bloßer Rang-drei-Satz auf $\ker w$: Dieser ist bereits in §3.1 für beliebiges W verfügbar. Man müsste die beiden positiven Terme $2a_*-r_1^\Omega-r_2^\Omega$ und $\operatorname{rk}(w|_{\mathscr D_0})$ gemeinsam bezahlen, oder eine schärfere Kappe für den Nullraum als (9) mit einem extensiven Verlust erhalten. Die affine Verbesserung um 2 aus §3.1 reicht asymptotisch nicht. $\delta_T\le d$ würde aus einer entsprechend gemeinsamen Beschränkung der Fehler- und Normalenbilder folgen; sie ist nicht Bestandteil der neuen Rechnung.

**offen** — An der neuen homogenen LP-Ecke (§5) ist $R=\nu=v=0$, $\ell_0=0$ und $E_0=E$ in der zugehörigen Zahlenrechnung. Dort verlangt die Nullitätsbilanz noch $\delta_T=54$, $N=36$ (Skala $m=278$). Der durch DK erlaubte zusätzliche w-Rang ist $B-3t=18$; der zweite Fehler hätte wegen $L=n$ vollständig in H zu liegen. Die noch fehlende Information betrifft also den **Schnitt $w(\mathscr D_0)\cap H$** bzw. sein injektives Bild in $\psi(H)\cap U$ in diesem Grenzregime. Die drei bereits bezahlten ψ-Bilder haben Rang $3t=108$ modulo U. Weitere gemischte Bilder höherer Ordnung würden wieder Fehler auf Vektoren außerhalb von E benötigen (V-K1). Der nächste sinnvolle extensive Schritt ist, für $w(\mathscr D_0)\cap H$ die Abbildung $\kappa$ aus §1 und den quadratischen Hasse-Lift DK1 zusätzlich gemeinsam mit diesen Bildern auszuwerten; oder eine direkte w-Abschätzung für die tiefe Kette zu finden. Ein bloßer Ausschluss $v=0,s>0$ ersetzt dies nicht. Es wird nicht behauptet, dass die numerische Ecke geometrisch realisierbar ist.

**offen** — Eine Identität $w(\mathscr D_0)=0$ selbst bei $R=\nu=0$ ist nicht erreicht. Ebenso wenig folgt aus dem Rank-drei-Argument ohne weitere Arbeit eine allgemeine Kappe durch $2v$ oder $h^*+v$. Der Gewinn in §5 ist die erreichte dritte Zielstufe, die beiden höheren Zielstufen bleiben für die Gegenlesung und einen Folgeauftrag klar getrennt.

## 8. Kontrollpunkt 4: lokales Modell und Brent-Gegenprobe

**hergeleitet (Prosa)** — Obwohl die extensive Kappe erreicht ist, kontrolliere ich auch die stärkeren, noch offenen Kappen durch ein lokales Gegenmodell zur *rein lokalen* Diagonalargumentation. Dies ist ausdrücklich kein Gegenbeispiel zur globalen DK-Zeile oder zu den stärkeren Zielkappen für wirkliche Verfahren. Modell in Charakteristik zwei: Auswertung von Polynomen auf dem Gitter $\mathbb F_{16}^4$ mit unabhängigen Koordinaten $X,Y,b,T$ (hier ist Y nur die zweite Gittervariable; der Rang-eins-Träger Y im vorherigen Abschnitt ist im Modell leer). Alle benutzten Polynomialgrade in den Einzelvariablen sind kleiner als 16, also ist Auswertung injektiv, durch sukzessives univariates Nullstellenargument. Die Rechnung in Anhang B arbeitet direkt mit Monomvektoren, ohne sämtliche Gitterpunkte aufzuschreiben.

**hergeleitet (Prosa)** — Am Spezialwert $z=0$ seien die Rohzeilen

$$A=(1,X,Y),\qquad B=(b,Xb+1,Yb+T).$$

Alle Rohmatrizen haben Rang zwei (der erste Minor ist 1). Generisch gilt SC mit $D=1+zb$, und die a-Punkte der verschiedenen Rohmatrizen sind verschieden: $a_1=X+z/(1+zb)$ und $a_2=Y+zT/(1+zb)$ bestimmen erst X,Y bei $z=0$, dann b aus $a_1$ und T aus $a_2$. FE für die generischen Fasern steht dem Modell damit nicht entgegen. Die folgenden **Raumrechnungen sind jedoch nur am Spezialwert** $z=0$ vorgenommen; ihre generische Fortsetzung als vollständiger Rahmen wird nicht beansprucht.

**hergeleitet (Prosa)** — Wähle $J=\mathcal P_{\le7}(X,Y)$, $H=\mathcal P_{\le6}$, $W=\mathcal P_{\le5}$, $a_1=X,a_2=Y,c_1=1,c_2=T$, und

$$\pi(f)=bf+\partial_X f+T\partial_Y f.$$

Diese rechte Eingabefassung kann mit konstanten Matrizen $q_{\rm raw}$ (Auswertungen der Monombasis), $p$ (Auswertungen der genannten π-Bilder) implementiert werden. Beide haben vollen Rang 36. H und W sind in der lokalen Auswertung genau die definierten inneren Räume, da Multiplikation mit X oder Y die Grade erhöht und keine Aliasrelation auftritt. Die lokale Liftidentität (2) gilt mit $u_1=u_2=0$ auf H durch die Leibnizregel in Charakteristik zwei. Es ist $E=\mathcal P_{\le6}\cap\mathbb F_{16}[X^2,Y^2]$, $N=10$, $n=28$, $s=21$, $v=7$, $B=18$. Der lokale Syzygienrang ist $\rho_J=3\cdot36-45=63$, daher $h^*=0$. Die c-Paar-Abbildung auf H² ist injektiv als reine Auswertung, da $f+Tg=0$ mit $f,g$ Polynomen nur in X,Y beide null macht. Sie ist aber nicht injektiv **modulo dem tatsächlichen erforderlichen Brent-Kern**, siehe unten.

**hergeleitet (Prosa)** — Für $f_i\in E$ gilt $\pi(f_0)=b_0 f_0$, $\pi(a_i f_i)=b_i f_i$ für $i=1,2$. Folglich sind in der lokalen Fassung von (4) die Zeilenfehler und $u_B(j)$ auf jeder Diagonalrelation null. Die nackte Diagonalauswertung $[E\mid X^2E\mid Y^2E]$ hat Rang 15, die Quelle Dimension 30. Der diagonale Teil des lokalen Zeugen hat folglich Nullität 15, und $15>2v+h^*=14$. Der zweite Fehler $w=\sum b_i^2 f_i=f_1+T^2 f_2$ auf diesem Kern ist sogar injektiv. Die Rohausgabe kontrolliert beide Ränge exakt. Das zeigt, warum (7) ohne die w-Nullbedingung keinen allgemeinen Rang-drei-Schluss gibt. Es zeigt auch, warum allein eine lokale, formal fehlerfreie erste Liftidentität keine Zahlung des B-Anteils liefert. Dieser lokale Kern ist nicht als $\delta_T$ eines echten Verfahrens zu lesen.

**hergeleitet (Prosa)** — **Volle Brent-Prüfung, negatives Ergebnis:** Für eine mögliche Ausgabeabbildung müssen alle Vektoren

$$C_{\min}=\langle A_i q_{\rm raw}\xi,\ B_i p\xi,\ B_i q_{\rm raw}\xi+A_i p\xi : i,\xi\rangle$$

im rohen Ausgabekern liegen. Dies sind die ursprünglichen Null- und Gleichheitsrelationen vor der Scherung, äquivalent zu den Nullrelationen in (Br) am Spezialwert. Gleichzeitig müssen die $3\cdot36$ Spalten von $[B_0q_{\rm raw},B_1q_{\rm raw},B_2q_{\rm raw}]$ modulo $C_{\min}$ linear unabhängig sein, denn ihre Bilder sind die vollständigen unabhängigen Matrixausgaben (T7). Schon die konkrete Syzygie $(X,1,0)\in J^3_0$ hat $\Theta(X,1,0)=1\in C_{\min}\cap Z$: Die erste Seite müsste unter der Ausgabe einen Nichtnullvektor ergeben, $1=A_0q_{\rm raw}(\xi_1)$ hingegen null. Die exakte Rechnung ergibt $\dim C_{\min}=125$, $\dim Z=63$, $\dim(C_{\min}\cap Z)=48$ und Ausgaberang modulo $C_{\min}$ nur 60 statt 108. Keine Wahl der Ausgabekoeffizienten kann dieses Modell zu einem Brent-Verfahren machen. Dies ist keine unvollständige Nullprüfung: Die fehlende Unabhängigkeit der vollständigen Ausgaben wird explizit geprüft. Wegen dieses Widerspruchs am Spezialwert ist auch eine Roh-Brent-Fortsetzung mit den angegebenen konstanten Eingabematrizen unmöglich. Die Hasse-Konstanz des fehlerfreien Eingaberaums aus §3.2 wurde für dieses nicht vollständige Modell nicht unterstellt.

**offen** — Ein echtes Verfahren mit $\delta_T>2v+h^*$ ist nicht konstruiert. Selbst ein solches würde nicht automatisch jede alternative Steigungsherleitung ausschließen, wohl aber die entsprechende unbedingte Kappe. Die lokale Gegenprobe bezeichnet genau die fehlende Brent-Trennung, nicht eine Verletzung von DK. Für größere lokale Grade ließe sich der Diagonalkern weiter vergrößern; daraus folgt keine Aussage über asymptotisch realisierbare Defekte.

## 9. Kontrollpunkt 5: die echten Vergleichsprofile

**übernommen (Quelle)** — Die erlaubte Wegekarte §5.2 nennt für HK $m=3,r=15$ bei $2=0$ das Profil $(n,s,v,g,d,e,h^*,L)=(1,0,1,0,0,1,0,6)$. Die Messung `messung-p-delta.md` meldet $N\le3$, $K_2=0$ für ihre gemessenen Verfahren, die allerdings nicht den kritischen großen Kern abdecken. Diese Messung wird nicht mit einer symbolischen Verifikation der neuen Zeilen gleichgesetzt.

**hergeleitet (Prosa)** — Für HK folgt aus $d=0$ die Nullheit der Fehler in der vorhandenen Kette (RP §0, Bestandsaufnahme/P11), insbesondere $B=0$. Schon $N=1$ und K35a, bzw. der lineare Unabhängigkeitstest aus §1 mit Quadratwurzeln, geben keinen nichtnulligen Diagonaltripel. Folglich $\delta_T=0$, $t=0$. DK ist unmittelbar erfüllt; $x=3$ und $r/m=5$ liegen oberhalb der neuen Schranke. Dies ist ein logischer Abgleich des angegebenen Profils, keine neue Messung der Faktoren.

**übernommen (Quelle)** — Die vier Kennungen aus der früheren Charakteristik-zwei-Gegenprobe #3, #6, #8, #16 und die Familie `4Om+k·HK` sind im Auftrag genannt. Die im früheren Gespräch bereits verfügbaren Daten der vier Profile waren wie folgt (kein neuer Abruf der Antigravity-Quelldateien außerhalb der Leseliste):

| Profil | m | r | n | $\dim H_\lambda$ | $t_\lambda$ |
|---|---:|---:|---:|---:|---:|
| #3 | 5 | 26 | 1 | 1 | 0 |
| #6 | 6 | 31 | 0 | 1 | 0 |
| #8 | 6 | 32 | 1 | 1 | 0 |
| #16 | 8 | 41 | 2 | 2 | 0 |

Alle vier sind aus der reinen d-Schicht mit $d=d_\Omega=1$, $g=d_Y=0$. Die Familie im Auftrag hat $\dim H_\lambda=k$ bis 3; die dort nicht angegebenen Größen $B,R,\nu,L,\ell_0$ und $\delta_T$ werden nicht geschätzt. Die frühere Gesprächsinformation zu den vier Profilen dient nur der verlangten Vergleichskontrolle, nicht der Herleitung der neuen Zeilen.

**hergeleitet (Prosa)** — Tatsächlich kann man die DK-Kompatibilität sämtlicher dieser kleinen Profile **ohne Kenntnis ihrer ungenannten Größen** feststellen. Es gilt $H\subset H_\lambda$, somit $n\le3$. Aus der linearen Unabhängigkeit von $h,a_1h,a_2h$ für $h\ne0$ in W und dem bekannten positiven Wachstumsdefekt (K39/RP) gilt $s>0\Rightarrow v\ge2$. Also entweder $s=t=0,v=n$ oder $n=3,s\le1,t\le1,v\ge2$. Wegen $\delta_T\le2N\le2n$, $L\ge n$ und Nichtnegativität der übrigen Terme ist DK, DK-a,b,c,d in beiden Fällen erfüllt: im ersten ist die rechte Seite mindestens $4n$, im zweiten mindestens $3-3+6=6$. Für #3, #6, #8 folgt darüber hinaus $\delta_T=0$, da $N\le1$; ein Rang-eins-Tripel in (4) würde nach Skalarerweiterung und Quadratwurzeln eine verbotene lineare Relation auf einem Nichtnullvektor in H liefern (§1). Für #16 und die Familie wird keine nicht angegebene tatsächliche Nullität postuliert. Die Prüfung deckt auch den Fall $H_\lambda\ne H$ ab, insbesondere #6. Die neue Zeile ist also mit allen genannten kleinen Positivkontrollen verträglich, aber an ihnen ist der neue extensive Mechanismus nicht messbar.

**offen** — Keine erneute Brent-Faktorprüfung oder numerische Messung der echten Vergleichsverfahren in diesem Auftrag, da ihre Skripte und Faktorlisten nicht zur Positivliste gehören. Die arithmetischen und linearen Modellrechnungen in den Anhängen sind exakt und davon getrennt. Zur unabhängigen Empirie bräuchte man ein tatsächliches Verfahren mit großem $E\cap W$ und nichtnulligem Diagonalkern; die früheren Messungen melden gerade keine solche Kontrolle.

## 10. Leseprotokoll und Abgabegrenzen

**übernommen (Quelle)** — Gelesene Eingaben am fixierten Commit; die Blobs dienen der Wiederholbarkeit. Pfad `Q/` steht für `erkundung/steigung-150-31/quadratisch/`, `C2/` für `erkundung/char2-allgemein/`.

| Datei | Umfang | Blob |
|---|---|---|
| `C2/auftrag-chatgpt-diagonalkern.md` | ganz, zuerst | `df63dfd21531b6b93248aa0052fd27f1a40d7b42` |
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `versuche/README.md` | ganz | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| `versuche/V-Q1-diagonalkern-rang-drei.md` | ganz | `0d1bbcd4139da6c8e54d14bd6955f206bdce358c` |
| `versuche/V-K1-koszul-kette-untere-schranke.md` | ganz | `1c2f5cdad0216d3f69a874498fb33dec4580fed4` |
| `Q/claudecode-606-char2.md` | ganz | `f6d3a792981934cba0f227ae0be8dda1a798f5d9` |
| `Q/chatgpt-grenzanalyse-steigung.md` | §§0,1.4,2, Anhang A (Modell, Code, Ergebnisse) | `b17c4d415471db8a9a59327f01eabd33f6cbe950` |
| `C2/bestandsaufnahme.md` | ganz | `de61a64d4c68d8af91e46582150b7a106cc64318` |
| `C2/chatgpt-kernungleichung.md` | ganz | `9e59c35d933c8ef5f51b64e11d6b3066d47d200e` |
| `C2/chatgpt-restprofile-9-11.md` | §§0,2.1 | `10ebea5591342bb266e09d2c31850e46e205096a` |
| `C2/chatgpt-e11-deltaA-eins-gram.md` | §§3,6.2 | `e8095209400b79fd3a36e29cf9173c281b051cc6` |
| `C2/messung-p-delta.md` | ganz | `e1ab8e2dc667c54581fa2e242fed4d77a988fa2b` |
| `erkundung/chatgpt-wegekarte-steigung-fuenf.md` | §§1.2,2.1,5 | `c6ed2ac1760a5780b7f6ad9753c0070d508f9421` |
| `Q/chatgpt-globale-kopplung.md` | §§2,3 | `c3d02c61e8e3888d2457514913e78605a537c42e` |
| `Q/chatgpt-rangschranke-bloecke.md` | §2.2 | `b8a7419e2419fd831aefcf6e5c82e4ea7e5ca4c4` |

**hergeleitet (Prosa)** — Die längeren freigegebenen Dateien wurden technisch über ihren vollständigen Inhalt abgerufen und für die vorgeschriebenen Abschnitte bzw. die Überschriften aufgeteilt; bei der langen historischen Rohausgabe der GA war die Tooldarstellung teilweise gekürzt, der vollständige Modellcode wurde verwendet und die benötigten Läufe selbst ausgeführt. Es wurde keine der gesperrten Dateien geöffnet, keine weiteren Lean-Dateien und kein `PROTOKOLL.md` außerhalb der Positivliste nachgeladen. Kein Schreibzugriff auf GitHub, keine Subagenten, kein Fremdmodell. Die vier Profilnummern und Familienangaben aus dem Gespräch waren vorhanden; die neuen Rechnungen verwenden nur den zugelassenen mathematischen Rahmen. Das Ergebnis ist diese eine Markdown-Datei. Offen bleiben die unabhängige Gegenlesung der neuen Hasse- und Schnittargumente, die vollständige empirische Kontrolle an echten Verfahren im kritischen Bereich und die stärkeren Zielkappen.

## Anhang A. Vollständiger LP-Code und Rohausgabe der eigenen Läufe

**hergeleitet (Prosa)** — Der folgende Code ist das vollständige ausgeführte Modell aus GA Anhang A mit geänderter Testliste im Hauptlauf. Alle neuen und hypothetischen Zusatzzeilen stehen dort separat. Die Codevariable `dT` ist $\delta_T$, `ell0` ist $\ell_0=\dim O_Y$, `eta` die alte andere Größe. Der rationale Primal-Dual-Abgleich ist durch die `assert`-Anweisungen vollständig enthalten. Die Rohausgabe im Anschluss enthält auch die jeweilige optimale Ecke und die gesamten Gewichte des exakten Duals. Die alte Modellorientierung bleibt unverändert.

```python
from sympy import Matrix, Rational as Q, ilcm
from scipy.optimize import linprog
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell'.split()
def row(**kw):
    assert set(kw)<=set(V),kw
    return [Q(kw.get(k,0)) for k in V]
def model(char, extra=()):
    E=[]; A=[]
    def eq(name,b=0,**kw): E.append((name,row(**kw),Q(b)))
    def le(name,**kw): A.append((name,row(**kw),Q(0)))
    eq('DIM1',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
    eq('DIM2',3,s=5,x=8,g=-10,d=-15,e=-15,h=-5)
    eq('n=s+v',n=1,s=-1,v=-1)
    eq('ell0',ell0=1,g=-1,dO=-1,q=-1,u=1)
    eq('ell',ell=1,g=-1,d=-1,q=-1,u=1)
    le('s-t-B',s=1,t=-1,B=-1)
    le('2t-B-EE',t=2,B=-1,EE=-1)
    le('2t-B-2nu',t=2,B=-1,nu=-2)
    le('2t-B-2R',t=2,B=-1,R=-2)
    le('EE-d',EE=1,d=-1)
    le('EE-2R',EE=1,R=-2)
    le('R-EE',R=1,EE=-1)
    le('B+R-eps-sig',B=1,R=1,eps=-1,sig=-1)
    le('eps-g-2d',eps=1,g=-1,d=-2)
    le('nu+sig-g-2d',nu=1,sig=1,g=-1,d=-2)
    le('nu-eps',nu=1,eps=-1)
    le('t-s',t=1,s=-1)
    le('t+B-n',t=1,B=1,n=-1)
    le('B+R-n',B=1,R=1,n=-1)
    le('R-eps',R=1,eps=-1)
    le('R43',s=1,t=-1,kap=-3,nu=-4)
    le('kap-B',kap=1,B=-1)
    le('B-2t-kap',B=1,t=-2,kap=-1)
    le('kap+2t-B-EE',kap=1,t=2,B=-1,EE=-1)
    le('s-3g-6d',s=1,g=-3,d=-6)
    le('s-2pair',s=1,eps=-2,sig=-2)
    le('dO-d',dO=1,d=-1)
    le('q-g-d',q=1,g=-1,d=-1)
    le('us-u',us=1,u=-1)
    le('u-us-g',u=1,us=-1,g=-1)
    le('us+nu-d-q',us=1,nu=1,d=-1,q=-1)
    le('sig-us',sig=1,us=-1)
    le('eps-nu-us',eps=1,nu=-1,us=-1)
    le('sig-d-p',sig=1,d=-1,p=-1)
    le('sig-dO-p',sig=1,dO=-1,p=-1)
    le('p-q',p=1,q=-1)
    le('p-sig',p=1,sig=-1)
    le('aU-dO',aU=1,dO=-1)
    le('aU-us',aU=1,us=-1)
    le('d-aU-ell',d=1,aU=-1,ell=-1)
    le('p+aU-us',p=1,aU=1,us=-1)
    le('sig-p-aU',sig=1,p=-1,aU=-1)
    le('eps+sig-DS',eps=1,sig=1,DS=-1)
    le('DS-u-us-ell0',DS=1,u=-1,us=-1,ell0=-1)
    le('DS-u-d-q',DS=1,u=-1,d=-1,q=-1)
    le('u+us+qY-DS',u=1,us=1,qY=1,DS=-1)
    le('R-aS',R=1,aS=-1)
    le('aS-d',aS=1,d=-1)
    le('N0',s=2,B=1,R=1,aS=2,DS=-3,us=-1,nu=-3)
    le('nu-qY',nu=1,qY=-1)
    le('qY-ell0',qY=1,ell0=-1)
    le('Q20',qY=1,nu=-4,h=-1)
    le('Q24',qY=1,nu=-2,v=-1,h=-1)
    le('L-n-5v',L=1,n=-1,v=-5)
    le('n-L',n=1,L=-1)
    le('n-m',n=-2,x=-3,g=5,d=5,e=5)
    # dim S = (9m+x)/5-g = 3n-s? use m via DIM3: 9m=15n+9x-15g-15d-15e
    le('L-dimS',L=1,n=-3,x=-2,g=4,d=3,e=3)
    le('eO-EE',eO=1,EE=-1)
    le('eta-eO',eta=1,eO=-1)
    le('eta-2nu',eta=1,nu=-2)
    le('EE-eO-2nu',EE=1,eO=-1,nu=-2)
    le('2t-B-eO',t=2,B=-1,eO=-1)
    le('LPQ',n=6,B=-6,L=-1,qY=-1,eO=-3,dT=-1)
    le('new-kernel',n=6,B=-9,L=-1,h=-1,eta=-3,s=1)
    le('dT-h-v-B',dT=1,h=-1,v=-1,B=-1)
    le('dT-2v-B',dT=1,v=-2,B=-1)
    le('dT-2N',dT=1,n=-2,B=2)
    le('dT-2(N-t)-B',dT=1,n=-2,B=1,t=2)
    le('tl-dO-g',tl=1,dO=-1,g=-1)
    le('tl-q',tl=1,q=-1)
    le('eps-dO-tl',eps=1,dO=-1,tl=-1)
    if char=='odd':
        eq('dT=0',dT=1)
        le('sig-eps+nu',sig=1,eps=-1,nu=1)
        le('p-tl',p=1,tl=-1)
        le('global-pair',eps=1,sig=1,qY=1,dO=-2,q=-2)
        le('FPall',n=6,L=-1,dO=-12,q=-12,qY=5)
        le('FP6a',n=6,L=-1,dO=-12,tl=-12,h=-1,nu=2)
        le('FP6b',n=6,L=-1,dO=-12,tl=-6,p=-6,h=-1,nu=-4)
    for name,kw in extra: le(name,**kw)
    return E,A

def solve(char,extra=(),objective=None,verbose=True):
    E,A=model(char,extra); c=Matrix(row(x=1) if objective is None else row(**objective)); G=Matrix([r for _,r,_ in E]); H=Matrix([b for _,_,b in E]); M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A]);
    f=linprog(list(c),A_ub=M.tolist(),b_ub=list(b),A_eq=G.tolist(),b_eq=list(H),bounds=(0,None),method='highs')
    if not f.success: raise ValueError(f.message)
    J=[i for i,w in enumerate(f.x) if abs(w)>1e-8]; I=[i for i,w in enumerate(f.ineqlin.residual) if abs(w)<1e-8]
    K=G.col_join(M[I,:]); bb=H.col_join(b[I,:]); sol,pars=K[:,J].gauss_jordan_solve(bb); assert not pars
    z=Matrix.zeros(len(V),1)
    for i,w in zip(J,sol): z[i]=w
    assert G*z==H and all(w>=0 for w in z) and all(w>=0 for w in b-M*z)
    C=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
    weights=list(f.eqlin.marginals)+list(-f.ineqlin.marginals)+list(f.lower.marginals)
    J=[i for i,w in enumerate(weights) if abs(w)>1e-8]; sol,pars=C[:,J].gauss_jordan_solve(c); assert not pars
    w=Matrix.zeros(C.cols,1)
    for i,a in zip(J,sol): w[i]=a
    lam=w[:len(E),0]; y=w[len(E):len(E)+len(A),0]; rest=w[len(E)+len(A):,0]
    assert all(a>=0 for a in y) and all(a>=0 for a in rest) and C*w==c
    val=(c.T*z)[0]; assert (H.T*lam-b.T*y)[0]==val
    D=ilcm(*[a.q for a in w],1)
    if verbose:
        print(char, [name for name,_ in extra], 'objective=',val,'r/m=',(24+z[V.index('x')])/5)
        print('primal', {k:str(a) for k,a in zip(V,z) if a})
        print('tight', [name for (name,_,_),a in zip(A,b-M*z) if not a])
        print('dual denominator',D,'eq',{name:int(a*D) for (name,_,_),a in zip(E,lam) if a},'subtract',{name:int(a*D) for (name,_,_),a in zip(A,y) if a},'nonneg',{k:int(a*D) for k,a in zip(V,rest) if a})
    return val,z

# All original model rows and exact reconstruction above are GA Anhang A.
# Only this driver is new.
if __name__=='__main__':
    tests=[('base',[]),('3N/2',[('3N/2',dict(dT=1,n=-Q(3,2),B=Q(3,2)))]),('N',[('N',dict(dT=1,n=-1,B=1))]),('d',[('d',dict(dT=1,d=-1))]),('N/2',[('N/2',dict(dT=1,n=-Q(1,2),B=Q(1,2)))]),('2v',[('2v',dict(dT=1,v=-2))]),('h+v',[('h+v',dict(dT=1,h=-1,v=-1))]),('0',[('0',dict(dT=1))]),('B',[('B',dict(dT=1,B=-1))]),('u+N',[('u+N',dict(dT=1,u=-1,n=-1,B=1))])]
    for label,extra in tests: solve('all',extra)
    solve('odd')
    # ell0 = eta_Y in GK1 (not eta in GA!)
    new=[('DK-a',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-7,nu=-6)),('DK-b',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-5,nu=-8)),('DK-c',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-10,nu=-3)),('DK-d',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-8,nu=-5))]
    for k in range(1,len(new)+1):solve('all',new[:k])
    solve('all',[('DK',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-6,nu=-7))])

```

**hergeleitet (Prosa)** — Ungekürzte Rohausgabe der oben angegebenen Läufe:

```text
all [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}
all ['3N/2'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '3N/2']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 140, 'ell0': -40, 'ell': -65} subtract {'EE-2R': 120, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 40, 'q-g-d': 245, 'us+nu-d-q': 35, 'DS-u-d-q': 105, 'R-aS': 60, 'N0': 35, 'qY-ell0': 40, 'L-n-5v': 40, 'eO-EE': 120, 'LPQ': 40, '3N/2': 40} nonneg {'v': 160, 'e': 1070, 'h': 430, 'nu': 75, 'aS': 10, 'ell': 65}
all ['N'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'N']
dual denominator 78 eq {'DIM1': 30, 'DIM2': 6, 'n=s+v': 20, 'ell': -15} subtract {'EE-2R': 15, 'B+R-eps-sig': 20, 'eps-g-2d': 20, 'nu+sig-g-2d': 20, 'q-g-d': 35, 'DS-u-d-q': 20, 'u+us+qY-DS': 5, 'R-aS': 5, 'N0': 5, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'N': 5} nonneg {'v': 25, 'e': 150, 'h': 60, 'nu': 5, 'aS': 5, 'ell': 15}
all ['d'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'd']
dual denominator 91 eq {'DIM1': 35, 'DIM2': 7, 'n=s+v': 25, 'ell': -15} subtract {'EE-2R': 15, 'B+R-eps-sig': 25, 'eps-g-2d': 25, 'nu+sig-g-2d': 25, 'q-g-d': 35, 'DS-u-d-q': 20, 'u+us+qY-DS': 5, 'N0': 5, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'd': 5} nonneg {'v': 35, 'g': 5, 'e': 175, 'h': 70, 'nu': 10, 'aS': 10, 'ell': 15}
all ['N/2'] objective= 4/17 r/m= 412/85
primal {'x': '4/17', 'd': '2/17', 'n': '49/85', 's': '49/85', 't': '2/17', 'B': '39/85', 'R': '1/85', 'EE': '2/85', 'eps': '4/17', 'sig': '4/17', 'dT': '1/17', 'kap': '19/85', 'u': '4/17', 'dO': '2/17', 'q': '2/17', 'us': '4/17', 'DS': '8/17', 'aS': '1/85', 'L': '49/85', 'eO': '2/85', 'tl': '2/17', 'p': '2/17', 'aU': '2/17'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'N/2']
dual denominator 51 eq {'DIM1': 19, 'DIM2': 4, 'n=s+v': 18, 'ell0': -4} subtract {'EE-2R': 12, 'B+R-eps-sig': 21, 'eps-g-2d': 20, 'nu+sig-g-2d': 20, 'dO-d': 4, 'q-g-d': 9, 'us+nu-d-q': 1, 'eps+sig-DS': 1, 'DS-u-d-q': 4, 'R-aS': 2, 'N0': 1, 'qY-ell0': 4, 'L-n-5v': 4, 'eO-EE': 12, 'LPQ': 4, 'N/2': 4} nonneg {'v': 17, 'g': 6, 'e': 98, 'h': 39, 'nu': 18}
all ['2v'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v']
dual denominator 125 eq {'DIM1': 45, 'DIM2': 10, 'n=s+v': 50, 'ell': -25} subtract {'EE-2R': 30, 'B+R-eps-sig': 60, 'nu+sig-g-2d': 20, 'dO-d': 70, 'q-g-d': 65, 'sig-d-p': 15, 'p-q': 15, 'eps+sig-DS': 25, 'DS-u-d-q': 25, 'Q24': 10, 'L-n-5v': 13, 'n-L': 3, 'eO-EE': 30, 'LPQ': 10, 'tl-dO-g': 35, 'eps-dO-tl': 35, '2v': 10} nonneg {'e': 240, 'h': 85, 'ell': 25}
all ['h+v'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'h+v']
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'nu+sig-g-2d': 12, 'q-g-d': 2, 'eps-nu-us': 2, 'DS-u-d-q': 2, 'u+us+qY-DS': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'h+v': 2} nonneg {'v': 7, 'g': 5, 'e': 48, 'h': 17, 'nu': 10}
all ['0'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '0']
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'ell0': -2} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'nu+sig-g-2d': 10, 'dO-d': 2, 'q-g-d': 4, 'eps+sig-DS': 2, 'DS-u-d-q': 2, 'qY-ell0': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, '0': 2} nonneg {'v': 9, 'g': 3, 'e': 48, 'h': 19, 'nu': 10}
all ['B'] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -5, 'ell': -40} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 5, 'q-g-d': 105, 'us+nu-d-q': 20, 'DS-u-us-ell0': 5, 'DS-u-d-q': 40, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'aS': 30, 'ell': 40}
all ['u+N'] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 732 eq {'DIM1': 300, 'DIM2': 54, 'n=s+v': 150, 'ell0': -135} subtract {'s-t-B': 25, 'EE-2R': 165, 'B+R-eps-sig': 195, 'eps-g-2d': 195, 'R43': 5, 'kap+2t-B-EE': 15, 'dO-d': 135, 'q-g-d': 510, 'us+nu-d-q': 155, 'sig-us': 25, 'sig-d-p': 170, 'p-q': 170, 'DS-u-us-ell0': 135, 'DS-u-d-q': 50, 'u+us+qY-DS': 50, 'R-aS': 90, 'N0': 45, 'L-n-5v': 50, 'eO-EE': 150, 'LPQ': 50, 'dT-2N': 50} nonneg {'v': 200, 'e': 1410, 'h': 570}
odd [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
all ['DK-a'] objective= 19/84 r/m= 407/84
primal {'x': '19/84', 'g': '1/28', 'd': '2/21', 'n': '25/42', 's': '25/42', 't': '1/6', 'B': '3/7', 'R': '1/42', 'EE': '1/21', 'eps': '19/84', 'sig': '19/84', 'dT': '11/42', 'kap': '1/7', 'u': '11/42', 'dO': '2/21', 'q': '11/84', 'us': '19/84', 'DS': '41/84', 'aS': '1/42', 'L': '25/42', 'eO': '1/21', 'tl': '11/84', 'p': '11/84', 'aU': '2/21'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a']
dual denominator 1512 eq {'DIM1': 600, 'DIM2': 114, 'n=s+v': 200, 'ell0': -215, 'ell': -70} subtract {'s-t-B': 175, 'EE-2R': 165, 'B+R-eps-sig': 395, 'eps-g-2d': 395, 'nu+sig-g-2d': 395, 'R43': 5, 'kap+2t-B-EE': 15, 'dO-d': 215, 'q-g-d': 665, 'us+nu-d-q': 210, 'DS-u-us-ell0': 165, 'DS-u-d-q': 170, 'u+us+qY-DS': 50, 'R-aS': 190, 'N0': 95, 'L-n-5v': 100, 'eO-EE': 150, 'LPQ': 50, 'DK-a': 50} nonneg {'v': 150, 'e': 2910, 'h': 1170, 'ell': 70}
all ['DK-a', 'DK-b'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -20} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 20, 'q-g-d': 245, 'u-us-g': 85, 'us+nu-d-q': 100, 'DS-u-d-q': 125, 'u+us+qY-DS': 20, 'R-aS': 60, 'N0': 35, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-a': 10, 'DK-b': 10} nonneg {'v': 40, 'e': 1070, 'h': 430, 'aS': 10}
all ['DK-a', 'DK-b', 'DK-c'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 135, 'dO-d': 105, 'q-g-d': 255, 'us+nu-d-q': 100, 'sig-d-p': 10, 'p-q': 10, 'DS-u-us-ell0': 85, 'DS-u-d-q': 40, 'u+us+qY-DS': 20, 'R-aS': 70, 'N0': 35, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 14, 'DK-c': 6} nonneg {'v': 40, 'e': 1070, 'h': 430}
all ['DK-a', 'DK-b', 'DK-c', 'DK-d'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 110, 'DS-u-us-ell0': 85, 'DS-u-d-q': 30, 'u+us+qY-DS': 10, 'R-aS': 70, 'N0': 35, 'Q24': 10, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 14, 'DK-c': 6} nonneg {'v': 30, 'e': 1070, 'h': 420}
all ['DK'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '21/139', 'B': '60/139', 'eps': '63/278', 'sig': '57/278', 'nu': '3/139', 'dT': '42/139', 'kap': '18/139', 'u': '30/139', 'dO': '15/139', 'q': '33/278', 'us': '57/278', 'ell0': '3/139', 'DS': '123/278', 'L': '81/139', 'qY': '3/139', 'tl': '33/278', 'p': '33/278', 'aU': '12/139', 'ell': '3/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 100, 'DS-u-us-ell0': 65, 'DS-u-d-q': 40, 'R-aS': 60, 'N0': 35, 'qY-ell0': 20, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK': 20} nonneg {'v': 40, 'e': 1070, 'h': 430, 'aS': 10}

```

## Anhang B. Lokales Modell: exakte Rechnung über GF(2)

**hergeleitet (Prosa)** — Vollständig ausgeführter Python-Code für §8. Die Polynome sind Mengen von Monomen, Addition ist symmetrische Differenz, Elimination erfolgt exakt in Charakteristik zwei. Die Auswertung auf dem genannten endlichen Gitter ändert die Ränge nicht.

```python
# GF(2) polynomial arithmetic; evaluation is injective on the box
# degrees <16 on GF(16)^4, in variables x,y,b,T.
from itertools import product

def m(*v):return frozenset([tuple(v)])
zero=frozenset(); one=m(0,0,0,0)
x=m(1,0,0,0); y=m(0,1,0,0); b=m(0,0,1,0); T=m(0,0,0,1)
def add(*ps):
    z=zero
    for p in ps:z=z^p
    return z
def mul(p,q):
    r=zero
    for u,v in product(p,q):r=r^m(*(a+c for a,c in zip(u,v)))
    return r
def der(p,i):
    r=zero
    for v in p:
        if v[i]%2:
            w=list(v);w[i]-=1;r=r^m(*w)
    return r
def pol(k,even=False):
    return [m(i,j,0,0) for i in range(k+1) for j in range(k+1-i)
            if not even or (i%2==0 and j%2==0)]
def rank(cols):
    piv={}
    for c in cols:
        while c:
            p=max(c)
            if p in piv:c=c^piv[p]
            else:piv[p]=c;break
    return len(piv)
def pi(f):return add(mul(b,f),der(f,0),mul(T,der(f,1)))
A=[one,x,y]; BB=[b,add(mul(x,b),one),add(mul(y,b),T)]
J=pol(7); H=pol(6); W=pol(5); E=pol(6,True)
S=[mul(a,j) for a,j in product(A,J)]
assert all(add(pi(mul(a,h)),mul(a,pi(h)),mul(c,h))==zero
           for a,c,h in ((a,c,h) for a,c in [(x,one),(y,T)] for h in H))
print('dim J,S,H,W,E =',len(J),rank(S),len(H),len(W),len(E))
sy=3*len(J)-rank(S); v=len(H)-len(W); hs=sy-3*len(H)+len(W)
print('rho_J,v,h*,B =',sy,v,hs,len(H)-len(E))
P=[mul(a,a) for a in A]; Q=[mul(bb,bb) for bb in BB]
D=[mul(a,e) for a,e in product(P,E)]
F=[mul(bb,e) for bb,e in product(Q,E)]
# direct-sum stack: prepend a tag to each monomial
stack=[frozenset([(0,)+v for v in p]+[(1,)+v for v in q]) for p,q in zip(D,F)]
print('rank diagonal eval, rank stacked (eval,w), delta, rank w on kernel =',rank(D),rank(stack),3*len(E)-rank(D),rank(stack)-rank(D))
Cmin=S+[mul(bb,pi(j)) for bb,j in product(BB,J)]+[add(mul(bb,j),mul(a,pi(j))) for a,bb in zip(A,BB) for j in J]
O=[mul(bb,j) for bb,j in product(BB,J)]
Z=[mul(c,h) for c,h in product([one,T,add(mul(x,T),y)],H)]
print('rank p,q =',rank([pi(j) for j in J]),rank(J))
print('rank Z, rank Cmin, dim Z intersect Cmin =',rank(Z),rank(Cmin),rank(Z)+rank(Cmin)-rank(Z+Cmin))
print('output rank modulo Cmin =',rank(Cmin+O)-rank(Cmin),'required =',3*len(J))
assert one in J and add(mul(b,x),BB[1])==one
print('explicit obstruction: Theta(x,1,0)=1 belongs to Cmin and Z')
print('delta > 2v+h*:',3*len(E)-rank(D)>2*v+hs)

```

**hergeleitet (Prosa)** — Rohausgabe:

```text
dim J,S,H,W,E = 36 45 28 21 10
rho_J,v,h*,B = 63 7 0 18
rank diagonal eval, rank stacked (eval,w), delta, rank w on kernel = 15 30 15 15
rank p,q = 36 36
rank Z, rank Cmin, dim Z intersect Cmin = 63 125 48
output rank modulo Cmin = 60 required = 108
explicit obstruction: Theta(x,1,0)=1 belongs to Cmin and Z
delta > 2v+h*: True

```
