Außerhalb der Stufen, ungeprüft, kein Status.

# DK-Bausteine in der GA-Rangrechnung, insbesondere bei 2 ≠ 0

**hergeleitet (Prosa)** — Urteil: **Kein Steigungsgewinn.** Die Erweiterung um zwei Schnittdimensionen und die unten hergeleiteten Kopplungen lässt die exakten rationalen LP-Optima bei `odd` gleich $606/125$ und bei `all` gleich $1347/278$. Das gilt auch bei gesonderter Rechnung für Charakteristik zwei. Es gibt dennoch einen strukturellen Fortschritt: Die drei DK-Bilder lassen sich mit getrennten Definitionsräumen wesentlich verlustärmer zählen. Bei $2\ne0$ kommen zwei Quadratbilder und ein vom ganzen Dreieck unabhängiges Bild aus dem Ω-getragenen Teil von $H$ hinzu. Der resultierende Fünfbilder-Schnitt entfernt die bisherige ungerade Ecke mit $R>0$ und erzwingt auf dem alten optimalen Gesicht $R=0$. Das Gesicht bleibt aber nicht leer. Zwei explizite ganzzahlige skalierte rationale Punkte dokumentieren den Abbruch.

**hergeleitet (Prosa)** — Wesentlicher Vorbehalt zum Transfer: DK4 verwendet in Charakteristik zwei die Gleichheit von $\pi+b_0$ und $\pi-b_0$. Bei $2\ne0$ dürfen diese Abbildungen in der GA-Fehlerrechnung nicht identifiziert werden. Für die Plusabbildung ergibt sich stattdessen eine andere Kopplung, siehe §2. Auch die diagnostische zusätzliche Aufnahme der wörtlichen DK4-Zeile in `odd` ändert das LP-Optimum nicht. Damit hängt das negative LP-Ergebnis nicht von dieser Vorzeichenfrage ab.

## 0. Lesestand, Notation und Reichweite

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Commit [`46ce862ba5d3495bb8796e62d48d7edf20649687`](https://github.com/Justus42/matmul-rank-n2m/tree/46ce862ba5d3495bb8796e62d48d7edf20649687). Gelesene Auftragsdatei `erkundung/auftrag-chatgpt-dk-bausteine-ungerade.md`, Blob `67629599da8ed6ec9f8ea6fef48e7f17df663b13`. Lesebasis (alle Pfade relativ zum Repository; die Blob-IDs beziehen sich auf diesen Commit):

| Datei | Umfang | Blob |
|---|---|---|
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `versuche/README.md` | ganz | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| `erkundung/char2-allgemein/chatgpt-diagonalkern.md` (DK) | §§1, 4, 5, Anhang A | `ddfcede5f4d1b3de4813a3bbb5c1fe45addffdb8` |
| `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` | ganz, auf dem fixierten Commit | `62b9b1231d70937a3c534fa8c24d550b8afff9d4` |
| `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (GA) | ganz; wiederholte Rohprotokolle bei der Anzeige teilweise komprimiert | `b17c4d415471db8a9a59327f01eabd33f6cbe950` |
| `erkundung/chatgpt-wegekarte-steigung-fuenf.md` | §§1.2, 2.1 | `c6ed2ac1760a5780b7f6ad9753c0070d508f9421` |

**hergeleitet (Prosa)** — Abschnittsgrenzen wurden anhand der zugelassenen Dateien bestimmt; keine weiteren Repository-Dateien wurden geöffnet. Insbesondere keine der ausgeschlossenen Dateien, keine Prüfvermerke, kein LOG und kein STATUS. Keine Änderungen am Repository, kein Lean-Lauf. Die Abgabe ist die vom Auftrag verlangte einzelne lokale Markdown-Datei. Der frühere mathematische Bestand wird entsprechend der Leseliste als Quelle verwendet, nicht erneut vollständig verifiziert. Die LP-Zertifizierung dagegen erfolgt hier unabhängig durch exakte rationale Matrixgleichungen.

**übernommen (Quelle)** — Ein gemeinsamer SC-/FE-Rahmen. Alle Räume und Dimensionen über demselben Arbeitskörper, ggf. der generischen Erweiterung. $P_1=\langle1,a_1,a_2\rangle$, $P_2=P_1P_1$, $S=JP_1$, $K'=\ker\Gamma$, $U=K'\cap F^\Omega$, $U_S=S\cap U$. Es gelten $u=\dim U$, $u_S=\dim U_S$. Ferner $a_0=1$, $c_i=b_i-a_ib_0$, $c_0=0$ und $c_i|_Y=0$. Die Abbildung $\pi$ ist durch $\pi(q_z\xi)=p\xi$ definiert. Mit $j=q_z\xi$ lauten die Brent-Identitäten in der Normierung aus DK §1:

$$\Gamma(a_i j)=0,\qquad \Gamma(b_i\pi(j))=0,\qquad \Gamma(a_i\pi(j))=\Gamma(b_i j)=e_i\otimes\xi.$$

$$F^r=K'\oplus b_0J\oplus b_1J\oplus b_2J.\tag{T7}$$

Die Syzygieabbildung $\Theta((j_i))=\sum b_i j_i$ auf $\{(j_i)\in J^3:\sum a_i j_i=0\}$ ist injektiv und hat Bild $Z\subset F^\Omega$, $Z\cap K'=0$, $\dim Z=\rho_J=6m-r+g$. $H=\{h\in J:a_1h,a_2h\in J\}$, $W=\{h\in H:a_1h,a_2h\in H\}$. $n=\dim H$, $s=\dim W$, $v=n-s$. $E=\ker(\psi|_H)$, $T=E\cap W$, $B=\dim\psi(H)$, $N=n-B$, $t=\dim T$. $L=\dim HP_2$. Richtungsränge $R,\nu$ und gemeinsames Ω-Fehlerbild $e_\Omega$ wie GA; die gute Richtung wird gemeinsam mit den übrigen generischen Bedingungen gewählt. Insbesondere sind die Ränge von $u_i|_E$ höchstens $R$, von $u_i|_{H,Y}$ höchstens $\nu$, von $u_i|_{E,\Omega}$ höchstens $\min(R,e_\Omega)$.

**hergeleitet (Prosa)** — Neue Größen (im Code `A`, `C`, nicht zu verwechseln mit früheren gleichnamigen Räumen):

$$H_\Omega=H\cap F^\Omega,\qquad \alpha=\dim H_\Omega,\qquad \beta=\dim(\psi(H)\cap U).$$

Alle Projektionen auf Ω werden anschließend durch Null auf Y fortgesetzt, wenn sie als Elemente von $F^r$ auftreten. Wir benutzen den charakteristikfreien Kernvektor $k(j)=\pi(j)-b_0j\in K'$; er ist nicht die GA-Dimension $\kappa$. Für die Plusabbildung $\psi(j)=(\pi(j)+b_0j)|_\Omega$ aus DK gilt mit den Fehlerabbildungen

$$u_i(h)=\pi(a_i h)-a_i\pi(h)+c_i h,\quad w_i(h)=b_0\pi(a_i h)-b_i\pi(h)$$

$$\psi(a_i h)=a_i\psi(h)+u_i(h)|_\Omega-c_i h,\qquad w_i(h)-b_0u_i(h)=-c_i\psi(h).\tag{1}$$

Die zweite Formel erklärt, warum das Pluszeichen bei den Nullstellen des Paarfehlers wesentlich ist. Die erste gilt für beide Vorzeichen vor $b_0$ in der Definition von $\psi$. Beide Fehlervektoren liegen nach Brent in $K'$. Auch $u_i(h)\in S$: Schreibt man $h=q_z\xi$, $a_ih=q_z\xi_i$, so liefert formales Differenzieren von $a_iq_z\xi=q_z\xi_i$ bei $a_i'=c_i$ und $q_z'=-p$ gerade $u_i(h)=q_z\xi_i'-a_iq_z\xi'\in S$. Hier wird keine Division durch zwei verwendet. Die Rechnung ist im rationalen bewegten Rahmen gültig.

**hergeleitet (Prosa)** — Zwei elementare Injektivitäten, die wir durchgehend nutzen:

1. Die Abbildung $H^2\to F^\Omega/U$, $(f_1,f_2)\mapsto c_1f_1+c_2f_2+U$ ist injektiv. Denn der Vektor ist das $\Theta$-Bild von $(-a_1f_1-a_2f_2,f_1,f_2)$; liegt er in $K'$, ist er null, und die Syzygie verschwindet.
2. $k|_H$ ist injektiv. Es gilt $c_i h-a_i k(h)=b_i h-a_i\pi(h)\in K'$. Aus $k(h)=0$ folgt $c_i h\in K'$, also $h=0$ nach 1.

Diese Argumente verwenden nur Brent und T7, nicht den in der Opus-Gegenlesung §0 beanstandeten Beweisschritt aus DK §1 (fehlender Term $\ell\pi(h)$). Insbesondere wird keine neue Unabhängigkeit von $h,a_1h,a_2h$ über jenes Argument beansprucht.

## 1. DK3 und elementare Schnitte

**hergeleitet (Prosa)** — Charakteristikfrei. Sei $V=K'|_Y$. T7, $b_i|_Y=a_i b_0|_Y$ und $a_iJ\subseteq K'$ ergeben $V+b_0 V=F^Y$. Die Abbildung $V\to F^Y/V$, $f\mapsto b_0 f+V$, ist surjektiv und hat Kern $O_Y=\{f\in V:b_0f\in V\}$. Es folgt

$$\dim O_Y=2\dim V-|Y|=g+d_\Omega+q-u=\ell_0.\tag{DK3}$$

Dabei wurden $\dim V=r-3m-u$ und $|\Omega|=\rho_J+u+d_\Omega+q$ (GA §1.3) eingesetzt; keine Invertierbarkeit von $b_0$ auf Y ist nötig.

**hergeleitet (Prosa)** — Charakteristikfrei. Die elementaren Schranken lauten

$$0\le\alpha\le\min(n,u_S),\qquad 0\le\beta\le\min(B,u),\qquad \beta\le u_S+g.\tag{2}$$

Denn $H\subseteq J\subseteq S\subseteq K'$ und $u-u_S\le g$ (GA). Insbesondere liegt die Schnittdimension mit $U_S$ zwischen $\max(0,\beta-g)$ und $\min(\beta,u_S)$. Die stärkere Aussage $\psi(H)\cap U\subseteq U_S$ folgt daraus nicht. Wir setzen sie nicht ein.

## 2. DK4: Vorzeichen und zwei neue Ω-Budgets

**hergeleitet (Prosa)** — Charakteristikfrei. Für $h\in H_\Omega$ liegt $\pi(h)|_Y=k(h)|_Y\in V$. Wegen $b_0\pi(h)\in K'$ ist auch $b_0\pi(h)|_Y\in V$. Daher hat die Abbildung $H_\Omega\to O_Y$, $h\mapsto\pi(h)|_Y$, Rang höchstens $\ell_0$. Setze

$$H_\Omega^0=\{h\in H_\Omega:\pi(h)|_Y=0\},\qquad \alpha_0=\dim H_\Omega^0\ge\alpha-\ell_0.\tag{3}$$

Es gilt $k(H_\Omega^0)\subseteq U$ und $k$ ist auf diesem Raum injektiv. Für $2=0$ ist $\psi(h)=k(h)$ auf $H_\Omega^0$. Dies liefert exakt

$$\boxed{\alpha\le\ell_0+\beta}\qquad (2=0).\tag{DK4}$$

Dasselbe Argument funktioniert charakteristikfrei, wenn man ausdrücklich $\psi_-=(\pi-b_0)|_\Omega$ und $\beta_-=\dim(\psi_-(H)\cap U)$ verwendet. Es ist aber dann eine Zeile über $\beta_-$, nicht ohne Weiteres über $\beta$ der Plusabbildung. Aus der Leseliste entnehme ich keine Rechtfertigung, die übrigen GA-Größen $E,B,t,R,\ldots$ unbemerkt auf $\psi_-$ umzustellen. Insbesondere ist der Paarfehler in (1) an $\psi_+$ gekoppelt. Das ist eine Lücke im direkten charakteristikfreien Transfer von DK4, kein Gegenbeispiel zur wörtlichen Ungleichung mit $\psi_+$.

**hergeleitet (Prosa)** — Bei $2\ne0$ erhält man für $h=q_z\xi\in H_\Omega^0$ stattdessen

$$\Gamma(\psi_+(h))=\Gamma(\pi(h)+b_0h)=2e_0\otimes\xi.$$

Somit ist $H_\Omega^0\to\psi(H)/(\psi(H)\cap U)$ injektiv, und

$$\boxed{\alpha+\beta\le\ell_0+B}\qquad (2\ne0).\tag{4}$$

In beiden Charakteristiken folgt daraus bzw. aus DK4 die gemeinsame Zeile $\alpha\le\ell_0+B$. Außerdem ist $\psi$ auf $H_\Omega^0$ in beiden Fällen injektiv. Also $\dim(H_\Omega\cap E)\le\ell_0$ und insbesondere $\dim(H_\Omega\cap T)\le\ell_0$. Aus $H_\Omega,T\subseteq H$ ergibt sich

$$\boxed{\alpha+t\le n+\ell_0}.\tag{5}$$

**hergeleitet (Prosa)** — Neues charakteristikfreies Überlappungsbudget. Tatsächlich sind $H_\Omega$ und $k(H_\Omega^0)$ disjunkt in $U$. Denn ist $k(h)=f\in H_\Omega$, dann $a_i k(h)=a_if\in J\subseteq K'$. Nach der Identität für $c_i h-a_i k(h)$ liegt $c_i h\in K'$. Die c-Paar-Injektivität liefert $h=0$ und somit $f=0$. Daraus folgt $u\ge\alpha+\alpha_0$, also

$$\boxed{2\alpha\le u+\ell_0}.\tag{6}$$

**hergeleitet (Prosa)** — Neues charakteristikfreies Quotientenbudget. Die Abbildung $H_\Omega\to F^\Omega/(U+Z)$, $h\mapsto b_0h+(U+Z)$, ist injektiv. Ist $b_0h=k_0+\Theta(j_0,j_1,j_2)$ mit $k_0\in U$, so erzwingt die direkte Summe T7 $k_0=0$, $(j_0,j_1,j_2)=(h,0,0)$. Die Syzygiebedingung ergibt $h=0$. Mit DK3/GA §1.3 gilt

$$\dim(F^\Omega/(U+Z))=|\Omega|-u-\rho_J=d_\Omega+q,$$

folglich

$$\boxed{\alpha\le d_\Omega+q}.\tag{7}$$

Diese beiden Budgets sind vom gewählten Vorzeichen in $\psi$ unabhängig.

## 3. DK5 mit getrennten Definitionsräumen und fünf Bildern

### 3.1 Drei Bilder in jeder Charakteristik

**übernommen (Quelle)** — DK §4, DK5 und DK5′:

$$\beta+3t\le B+3v+3R+6\nu,\qquad \beta+3t\le B+3v+6R+3\nu.$$

**hergeleitet (Prosa)** — Beide Zeilen lassen sich verschärfen. Statt den gleichen kleinsten Definitionsraum für alle drei Bilder zu verwenden, bilden wir die direkte Summe dreier unterschiedlich eingeschränkter Räume:

$$X_i=\{h\in T:u_i(h)|_Y=0\}\quad(i=1,2),$$

$$X_{12}=\{h\in T:a_2h\in W,\ u_2(h)|_\Omega=0,\ u_1(a_2h)|_Y=0\}.$$

Schreibe $r_0=\min(R,e_\Omega)$. Es gilt $\dim X_i\ge t-\nu$ und $\dim X_{12}\ge t-v-r_0-\nu$: Die Bedingung $a_2h\in W$ kostet höchstens $v=\dim H/W$; die beiden anschließenden Fehlerbedingungen haben die angegebenen Rangschranken. Negative rechte Seiten sind unproblematisch, weil sie lediglich untere Dimensionsschranken darstellen.

**hergeleitet (Prosa)** — Im Quotienten $F^\Omega/U$ sind die drei Abbildungen $h_1\mapsto\psi(a_1h_1)$, $h_2\mapsto\psi(a_2h_2)$ und $h_{12}\mapsto\psi(a_1a_2h_{12})$ gemeinsam injektiv auf $X_1\oplus X_2\oplus X_{12}$. Nach (1) sind ihre Werte modulo U gleich

$$-c_1h_1,\qquad -c_2h_2,\qquad -(a_1c_2+a_2c_1)h_{12}.$$

Wichtig: Für $h_{12}\in X_{12}$ ist $\psi(a_2h_{12})=-c_2h_{12}$ **exakt**, nicht nur modulo U. Der erste Fehler wurde auf Ω vollständig auf null gesetzt. Der zweite Fehler $u_1(a_2h_{12})$ darf modulo U entfernt werden, da sein Y-Teil null ist. Es wird nicht angenommen, dass $a_iU\subseteq U$.

Eine Relation zwischen den drei Werten liefert

$$c_1(h_1+a_2h_{12})+c_2(h_2+a_1h_{12})\in U.$$

Beide Klammern liegen in H. Die c-Paar-Injektivität erzwingt ihr Verschwinden. Da $h_1\in E$, folgt aus der ersten Gleichung und der exakten Formel für $\psi(a_2h_{12})$ die Gleichung $c_2h_{12}=0$. Wiederum per Injektivität $h_{12}=0$, dann $h_1=h_2=0$. Alle Werte stammen aus $\psi(H)$; ihre Quotientenbilder haben zusammen Dimension mindestens $3t-v-r_0-3\nu$. Also

$$\boxed{\beta+3t\le B+v+R+3\nu,\qquad \beta+3t\le B+v+e_\Omega+3\nu}.\tag{8}$$

Charakteristikfrei. Die erste Zeile impliziert sowohl DK5 als auch DK5′. Dies ist eine neue, vom Diagonalkern unabhängige Verbesserung der Verlustrechnung.

### 3.2 Zwei weitere Quadratbilder bei 2 ≠ 0

**hergeleitet (Prosa)** — Sei jetzt $2\ne0$. Ergänze

$$X_{ii}=\{h\in T:a_ih\in W,\ u_i(h)|_\Omega=0,\ u_i(a_ih)|_Y=0\}\quad(i=1,2).$$

Jeder dieser Räume hat Dimension mindestens $t-v-r_0-\nu$. Es gelten exakt $\psi(a_ih)=-c_ih$ und modulo U $\psi(a_i^2h)\equiv-2a_ic_ih$. Wir betrachten die fünf Bilder $a_1,a_2,a_1^2,a_2^2,a_1a_2$ unter $\psi$ auf den fünf entsprechenden Definitionsräumen. Eine Relation modulo U erzwingt nach der c-Paar-Injektivität

$$h_1+2a_1h_{11}+a_2h_{12}=0,\qquad h_2+2a_2h_{22}+a_1h_{12}=0.$$

Anwendung von $\psi$ auf die erste Klammer (mit $\psi(h_1)=0$ und den exakten Formeln auf $X_{11},X_{12}$) ergibt $2c_1h_{11}+c_2h_{12}=0$. Da zwei invertierbar ist, folgt $h_{11}=h_{12}=0$. Die zweite Klammer liefert nach Anwendung von $\psi$ dann $h_{22}=0$. Schließlich $h_1=h_2=0$. Die fünf Quotientenbilder sind also unabhängig. Zählung liefert zunächst $\beta+5t\le B+3v+3r_0+5\nu$.

**hergeleitet (Prosa)** — Die stärkere Fassung bepreist zusätzlich $\alpha$. Für $h_0=q_z\xi_0\in H_\Omega^0$ gilt $\Gamma\psi(h_0)=2e_0\otimes\xi_0$. Für $f=q_z\xi_f\in H$, mit $a_if=q_z\xi_{a_if}$, ist nach Brent

$$\Gamma(c_if)=e_i\otimes\xi_f-e_0\otimes\xi_{a_if}.$$

In einer Relation zwischen den fünf Bildern und $\psi(h_0)$ modulo U liefern die Komponenten $e_1,e_2$ unter $\Gamma$ dieselben beiden verschwindenden Klammern wie oben: Der zusätzliche Term trägt nur zur Komponente $e_0$ bei. Das anschließende Argument mit $\psi$ bleibt unverändert. Sind die fünf Eingabevektoren null, erzwingt $2e_0\otimes\xi_0=0$ auch $h_0=0$. Dieselbe Erweiterung funktioniert bereits für die drei Bilder aus §3.1. Die $\alpha_0$ zusätzlichen Dimensionen sind also wirklich unabhängig, nicht nur separat beschränkt. Wegen (3) erhalten wir die neuen Zeilen

$$\boxed{\begin{aligned}
\alpha+\beta+3t&\le B+\ell_0+v+R+3\nu,\\
\alpha+\beta+3t&\le B+\ell_0+v+e_\Omega+3\nu,\\
\alpha+\beta+5t&\le B+\ell_0+3v+3R+5\nu,\\
\alpha+\beta+5t&\le B+\ell_0+3v+3e_\Omega+5\nu.
\end{aligned}}\tag{9}$$

Nur für $2\ne0$. Die separat hergeleitete Fünfbilder-Abschätzung ohne $\alpha$ und ohne $\ell_0$ wird ebenfalls mitgerechnet: $\beta+5t\le B+3v+3R+5\nu$ bzw. mit $R$ durch $e_\Omega$ ersetzt. Sie ist nicht allgemein aus (9) allein abzulesen, da $\ell_0$ positiv sein kann. Für $2=0$ fallen die Quadratwerte im Quotienten weg und der zusätzliche $e_0$-Test ist nicht verfügbar.

## 4. Kopplung an den Paarraum, N0 und LPQ

### 4.1 Paarraum

**übernommen (Quelle)** — GA §1.3: Der kleinere Paarraum hat Dimension $D_S$; der Kern der ersten Y-Restriktion ist $U_S\times U$. Das erste Y-Bild $I_Y$ hat Dimension zwischen $q_Y$ und $\ell_0$; insbesondere $D_S=u+u_S+\dim I_Y$. Der zweite Y-Eintrag ist das $b_0$-Vielfache des ersten. Der globale erste und zweite Fehler haben den gemeinsamen Rang $\epsilon+\sigma\le D_S$ in der guten Richtung; ferner $B+R\le\epsilon+\sigma$, $R\le a''_S$ und $u-u_S\le g$. Die Paarraumzeile N0 lautet

$$2s+B+R+2a''_S\le3D_S+u_S+3\nu.$$

**hergeleitet (Prosa)** — Charakteristikfrei. Die Paare $(h,0)$ für $h\in H_\Omega$ und $(0,z)$ für $z\in\psi(H)\cap U$ sind unabhängig im Y-Kern des Paarraums. Folglich

$$\boxed{\alpha+\beta+q_Y\le D_S}.\tag{10}$$

Diese Zeile ist bereits aus den elementaren Schranken (2) und der unteren Paarraumschranke ableitbar. Sie wurde dennoch aufgenommen, um die Kopplung explizit zu kontrollieren.

**hergeleitet (Prosa)** — Charakteristikfrei. Betrachte auf dem Paarraum die Abbildung $\Delta_P(f,g)=g-b_0 f$ (nicht die Koszul-Abbildung aus DK). Die Bilder von $(h,0)$, $h\in H_\Omega$, und $(0,z)$, $z\in U$, sind unabhängig: $\Gamma(b_0 h)=e_0\otimes\xi_h$, also $b_0H_\Omega\cap U=0$. Daher hat $\Delta_P$ Rang mindestens $\alpha+u$.

Die Richtungsfehler $(u_\lambda(h),w_\lambda(h))$ gehören in den kleineren Paarraum: Der erste Eintrag liegt in S, der zweite in $K'$, der Y-Teil des zweiten ist $b_0$ mal der des ersten, und der erste Y-Teil liegt im zulässigen ersten Y-Bild $I_Y$ aus GA §1.3. Wählt man ein Paar mit demselben ersten Y-Teil, liegt ihre Differenz in $U_S\times U$, dem dort angegebenen Kern der Restriktion. Auf E gilt nach (1) $w_\lambda=b_0u_\lambda$, und der Rang der Paarabbildung auf E ist damit R. Es folgt $\dim\ker\Delta_P\ge R$. Die neue Rang-Kern-Kopplung ist somit

$$\boxed{\alpha+u+R\le D_S}.\tag{11}$$

**offen** — Die stärkere Version $\alpha+u+a''_S\le D_S$ würde folgen, wenn $a''_S$ exakt die Kerndimension der hier verwendeten $\Delta_P$ auf diesem Paarraum ist. GA §1.3 bezeichnet $a''_S$ als Delta-Kern und gibt die Rangzahl $D_S-a''_S$ an; die genaue Abbildung ist in der zugelassenen Lesebasis nicht nochmals vollständig definiert. Ich identifiziere die beiden Abbildungen daher nicht stillschweigend. Die stärkere Zeile wird lediglich diagnostisch zusätzlich mitgerechnet; sie schneidet beide überlebenden Ecken nicht ab. Auch wird N0 nicht um einen zusätzlichen $\beta$-Summanden ergänzt: Dazu müsste dessen Unabhängigkeit von den bereits dort gezählten Bildern gezeigt werden. Eine bloße Addition von Schnittdimensionen reicht hierfür nicht.

**hergeleitet (Prosa)** — Charakteristikfrei. Aus $\beta\le B$ und Q19 folgt unmittelbar

$$\boxed{\beta+R\le\epsilon+\sigma}.\tag{12}$$

Eine weitere Paarraumkopplung ergibt sich aus der Richtungsabbildung selbst. Wähle die gute Richtung $\lambda$ zugleich so, dass $c_\lambda$ auf allen Ω-Stellen ungleich null ist. Dies ist möglich, weil auf Ω nicht beide $c_i$ null sind und nur endlich viele zusätzliche lineare Ausschlussbedingungen entstehen. Sei $H_\beta=\{h\in H:\psi(h)\in U\}$. Die Abbildung $h\mapsto(u_\lambda(h),w_\lambda(h))$ auf $H_\beta$ hat Rang $\beta+R$: Die Komposition mit $\Delta_P$ hat Bild $-c_\lambda(\psi(H)\cap U)$ der Dimension $\beta$, und der Kern dieser Komposition auf dem Bild ist das R-dimensionale Bild von E. Die erste Y-Projektion auf dem Paarbild hat Rang höchstens $\nu$. Das Paarbild besitzt damit einen mindestens $(\beta+R-\nu)$-dimensionalen Unterraum in $U_S\times U$. Folglich

$$\boxed{\beta+R\le u+u_S+\nu}.\tag{13}$$

Die Rechnungen (10)–(13) benutzen die Paarraumangaben aus GA §1.3; sie erfordern keine zusätzliche Fehlerunabhängigkeit in N0. Sie liefern keine neue alleinige Obergrenze für $\epsilon$ oder $\sigma$, die das optimale Gesicht schneidet.

### 4.2 LPQ und die explizite neue Ω-Dimension

**übernommen (Quelle)** — DK §4.3 und Opus-Gegenlesung: In Charakteristik zwei ergibt DK2 vor Einsetzen von DK4/DK5

$$\delta_T\le N+\min(4R,2R+2\nu)+\operatorname{rk}(w|_{\mathcal D_0}),$$

wobei der letzte Rang höchstens $\dim(HP_2\cap F^\Omega)$ ist. Ferner gilt GA-LPQ, $6(n-B)\le L+q_Y+3e_\Omega+\delta_T$.

**hergeleitet (Prosa)** — Weil $H\subseteq HP_2$, ergibt Quotientieren nach H die Abschätzung $\dim(HP_2\cap F^\Omega)\le\alpha+L-n$. Dadurch erhält man die zwei Lift-Zeilen

$$\boxed{\delta_T\le L-B+\alpha+4R,\qquad \delta_T\le L-B+\alpha+2R+2\nu}.\tag{14}$$

Für $2=0$ folgen sie aus DK2, für $2\ne0$ aus $\delta_T=0$ und $L\ge n\ge B$. Sie gelten damit in der `all`-Relaxation ohne Charakteristikannahme. Einsetzen von DK4/DK5 bzw. DK5′ ergibt in Charakteristik zwei genau die vier alten DK-a,b,c,d-Zeilen:

| Zeile | obere Schranke für $\delta_T$ |
|---|---|
| DK-a | $L+\ell_0-3t+3v+7R+6\nu$ |
| DK-b | $L+\ell_0-3t+3v+5R+8\nu$ |
| DK-c | $L+\ell_0-3t+3v+10R+3\nu$ |
| DK-d | $L+\ell_0-3t+3v+8R+5\nu$ |

**hergeleitet (Prosa)** — Diese vier alten Zeilen darf man auch bei $2\ne0$ verwenden: Nach DK5/DK5′ und $\beta\ge0$ sind ihre rechten Seiten mindestens $L-B+\ell_0+4R$ bzw. $L-B+\ell_0+2R+2\nu$, also nichtnegativ. Die vier alten DK-Zeilen bleiben deshalb in `all` unabhängig von der Vorzeichenfrage zu DK4 gültig. Die gemeinsame Relaxation enthält (14) und die gemeinsame schwächere DK4-Zeile $\alpha\le\ell_0+B$; für die gesonderte `two`-Rechnung kommt DK4 in Originalform hinzu. `odd` verwendet (4) und (9), ohne die von Charakteristik zwei abhängige Begründung von DK4 zu übernehmen. (14) ist in `odd` redundant und wird dort nicht nochmals als LP-Zeile eingetragen.

## 5. Rationale LP-Rechnung und Abbruch

**hergeleitet (Prosa)** — GA Anhang A bleibt in seiner Zeilenorientierung erhalten: Gleichungen $Gz=b_E$, Ungleichungen $Mz\le b_I$ (hier $b_I=0$), $z\ge0$, Normierung $m=1$. Minimiert wird $x=5r-24m$, daher ist $r/m=(24+x/m)/5$. Die zwei neuen nichtnegativen Variablen sind `A=alpha`, `C=beta`; GA-Variablen behalten ihre Namen. Der vollständige Code und die unveränderte Rohausgabe stehen in den Anhängen. SciPy/HiGHS findet lediglich die Stützen; danach werden primaler Punkt, duale Gewichte, alle Ungleichungen und beide Zielfunktionswerte mit SymPy rational rekonstruiert und per exakter Gleichheit kontrolliert. Kein Schluss aus gerundeten Zielfunktionswerten.

| Rechnung | $x/m$ | $r/m$ | Gewinn gegenüber der bisherigen Schranke |
|---|---:|---:|---|
| `all`, GA + DK-a,b,c,d | 63/278 | 1347/278 | Ausgangspunkt |
| `all` + A,C + DK5/DK5′ + (14) + gemeinsame DK4 | 63/278 | 1347/278 | keiner |
| `all` + alle neuen charakteristikfreien Zeilen | 63/278 | 1347/278 | keiner |
| `two` + zusätzlich DK4 in Originalform | 63/278 | 1347/278 | keiner |
| `odd`, GA | 6/25 | 606/125 | Ausgangspunkt |
| `odd` + A,C + DK5/DK5′ + (4) | 6/25 | 606/125 | keiner |
| `odd` + sämtliche neuen Zeilen einschließlich der fünf Bilder | 6/25 | 606/125 | keiner |
| `odd` diagnostisch + DK4 + stärkere bedingte Paarzeile aus §4.1 | 6/25 | 606/125 | keiner |
| `two` diagnostisch + stärkere bedingte Paarzeile aus §4.1 | 63/278 | 1347/278 | keiner |

### 5.1 Zwei gemeinsame überlebende Punkte

**hergeleitet (Prosa)** — Der folgende Punkt `pa` ist eine Erweiterung des DK-Punkts, der Punkt `po` eine andere Ecke im alten optimalen ungeraden Gesicht. Die Zahlen sind die auf $m=278$ bzw. $m=125$ hochskalierten rationalen Werte. Nicht aufgeführte Variablen sind null.

| Größe | `pa` (`all` und `two`) | `po` (`odd`) |
|---|---:|---:|
| m | 278 | 125 |
| r | 1347 | 606 |
| x | 63 | 30 |
| g | 3 | 0 |
| d | 30 | 15 |
| n=s=L | 162 | 72 |
| t | 36 | 12 |
| B | 126 | 60 |
| N=n-B | 36 | 12 |
| R=EE=eΩ | 0 | 0 |
| ε=σ | 63 | 30 |
| δT | 54 | 0 |
| κ | 54 | 36 |
| u | 66 | 30 |
| dΩ | 30 | 15 |
| q | 33 | 15 |
| uS | 63 | 30 |
| DS | 129 | 60 |
| tλ=p | 33 | 15 |
| aU | 30 | 15 |
| α | 18 | 0 |
| β | 18 | 0 |

Die exakte Prüfung im Code benutzt diese beiden fest vorgegebenen Vektoren zusätzlich zu den vom Solver gelieferten Punkten. Jeder der neuen Schnitte wird damit einzeln und gemeinsam geprüft. Zur Orientierung hier die hochskalierten Slacks $\text{RHS}-\text{LHS}$ der neuen Zeilen; der ganze maschinenlesbare Abgleich steht in der Rohausgabe. Ein Strich bezeichnet eine Zeile, die für diese Charakteristik nicht benötigt wird. Die diagnostischen Zeilen sind gesondert markiert.

| Zeile | pa | po |
|---|---:|---:|
| α≤n | 144 | 72 |
| α≤uS | 45 | 30 |
| β≤B | 108 | 60 |
| β≤u | 48 | 30 |
| DK5, DK5′ | 0, 0 | 24, 24 |
| DK4 (bei po nur diagnostisch) | 0 | 0 |
| (4): α+β≤ℓ0+B | — | 60 |
| α≤ℓ0+B | 108 | 60 |
| (5): α+t≤n+ℓ0 | 108 | 60 |
| (6): 2α≤u+ℓ0 | 30 | 30 |
| (7): α≤dΩ+q | 45 | 30 |
| (8): getrennte DK5-Zeilen (R bzw. eΩ) | 0, 0 | 24, 24 |
| β≤uS+g | 48 | 30 |
| (9): drei Bilder mit α (R bzw. eΩ) | — | 24, 24 |
| (9): fünf Bilder mit α (R bzw. eΩ) | — | 0, 0 |
| fünf Bilder ohne α (R bzw. eΩ) | — | 0, 0 |
| (10): α+β+qY≤DS | 93 | 60 |
| (11): α+u+R≤DS | 45 | 30 |
| (12): β+R≤ε+σ | 108 | 60 |
| (13): β+R≤u+uS+ν | 111 | 60 |
| (14): Lift a,b | 0, 0 | 12, 12 (redundant) |
| α+u+a″S≤DS (diagnostisch) | 45 | 30 |

Das ist zugleich der geforderte Abbruchnachweis für jede unwirksame neue Zeile: Nicht nur einzeln, sondern sogar ihre gesamte Konjunktion lässt jeweils einen optimalen Punkt zu. Beispielsweise verlangt DK4 bei `pa` $\alpha\le\beta$; Split-DK5 verlangt $\beta\le126-108=18$; Lift a,b verlangen $54\le162-126+\alpha$, also $\alpha\ge18$. Alle drei zwingen dort $\alpha=\beta=18$, jedoch entsteht kein Widerspruch. Bei `po` sind beide neuen Schnittdimensionen null; der Fünfbilder-Schnitt ist mit $5t=B=60$ exakt saturiert.

### 5.2 Was der Fünfbilder-Schnitt dennoch erreicht

**hergeleitet (Prosa)** — Die in GA genannte frühere optimale ungerade Ecke hat bei $m=125$ die Werte $B=57$, $t=15$, $R=3$, $v=\nu=\ell_0=0$ (und $EE=e_\Omega=6$). Bereits die Version mit R in (9) verlangt $\alpha+\beta+75\le57+9=66$. Das ist wegen Nichtnegativität unmöglich: Slack höchstens −9. Anders als bei den elementaren Schnittzeilen gibt es für diese alte Ecke keine Erweiterung.

Mehr noch: Auf dem gesamten alten optimalen ungeraden Gesicht gilt $v=g=e=h^*=\nu=0$ durch das alte Dual bzw. Q21. Normiert auf $m=125$ folgen $x=30$, $d=15$ und $n=s=L=72$. Aus FP6a mit $d_\Omega\le d$, $t_\lambda\le d_\Omega+g$ folgt $d_\Omega=t_\lambda=d=15$, und wegen $t_\lambda\le q\le g+d$ auch $q=15$. LPQ und $e_\Omega\le2R$ ergeben $B+R\ge60$; die Paarfehler-Schranken geben $B+R\le\epsilon+\sigma\le60$. Also $B+R=60$, $\epsilon=\sigma=30$. Aus $\sigma\le u_S\le u\le g+d_\Omega+q$ folgt $u=u_S=30$, $\ell_0=0$. Die beiden Zeilen $s\le t+B$ und $t+B\le n$ ergeben $t=12+R$. Jetzt liest sich (9) als

$$\alpha+\beta+5(12+R)\le60-R+3R,$$

also $\alpha+\beta+3R\le0$. Daher $\alpha=\beta=R=0$ auf dem überlebenden Teil des optimalen Gesichts. Auch $EE=e_\Omega=0$. Das ist eine qualitative Einschränkung des Gleichheitsfalls, nicht nur eine numerische Beobachtung an einer vom Solver gewählten Ecke. `po` zeigt, dass dieser Rest im LP tatsächlich nicht leer ist.

### 5.3 Exakte Dualzertifikate

**hergeleitet (Prosa)** — Da die neuen LPs die alten Zeilen enthalten, genügt jeweils ein altes Dualzertifikat zusammen mit dem neuen zulässigen optimalen Punkt für die Gleichheit der Optima. Zusätzlich rekonstruiert der Code für jeden einzelnen Lauf ein vollständiges rationales Dual. Um die Kontrolle ohne Solver zu ermöglichen, gebe ich zwei kurze Zertifikate an, in den Zeilennamen des Codes: Die unten angegebenen Gewichte an Gleichungszeilen werden addiert; die Gewichte an Ungleichungszeilen (in der Orientierung LHS≤0) werden subtrahiert. Die resultierende lineare Kombination ist daher mindestens der addierten rechten Gleichungsseite.

**übernommen (Quelle)** — `odd`, GA: Gleichungsgewichte `DIM1:27`, `DIM2:6`, `n=s+v:30`. Subtrahiere `dO-d:144`, `L-n-5v:6`, `tl-dO-g:72`, `p-tl:12`, `FP6a:4`, `FP6b:2`. Das liefert

$$75x-27v-15g-144e-51h^*\ge18m.$$

Also $x/m\ge6/25$; `po` erreicht Gleichheit.

**übernommen (Quelle)** — `all`, DK §5: Gleichungsgewichte `DIM1:220`, `DIM2:42`, `n=s+v:80`, `ell0:-20`. Subtrahiere

| Zeile | Gewicht |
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

Das liefert

$$556x-40v-1070e-430h^*-10a''_S\ge126m.$$

Also $x/m\ge63/278$; `pa` erreicht Gleichheit. Die neuen Zeilen erhalten in diesen beiden Zertifikaten Gewicht null; das ist zulässig und erklärt genau, warum keine Verbesserung möglich ist, solange die angegebenen primalen Punkte zulässig bleiben.

**hergeleitet (Prosa)** — Die in Anhang B ausgegebenen eigenen dualen Stützen sind teilweise anders. Die mathematische Kontrolle ist für jede dieselbe: Für den Nenner D und die ganzzahligen Gewichte $\lambda,y,w$ aus `eq`, `subtract`, `nonneg` gilt exakt $D c=G^T\lambda-M^Ty+w$, $y,w\ge0$, mit $c$ dem Einheitsvektor der x-Koordinate. Das ergibt $D x\ge\lambda^Tb_E-y^Tb_I$. Der rekonstruierte zulässige primale Punkt erreicht diese rechte Seite. Das Zertifikat ist somit auch bei abweichenden numerischen Solver-Stützen rational nachprüfbar.

## 6. Schluss und nächster sinnvoller Kontrollpunkt

**hergeleitet (Prosa)** — DK3 und die Drei-Bilder-Rechnung gehören tatsächlich in einen charakteristikfreien Vorrat. Die neue getrennte Zählung spart erheblich gegenüber DK5/DK5′. Die Quadratbilder sind spezifisch ungerade; ihre saubere Unabhängigkeit mit dem Ω-Kernbild schränkt das alte Gleichheitsgesicht auf $R=0$ ein. Die beiden neuen Schnittdimensionen reichen aber weder mit diesen schärferen Zeilen noch mit den getesteten Paarraumkopplungen aus, um eine extensive Verbesserung zu erzwingen. Nach den Abbruchbedingungen des Auftrags ist hier keine weitere LP-Suche mit denselben Zeilen sinnvoll.

**offen** — Drei präzise Anschlussfragen:

- Vorzeichentransfer: Ist in der zugrunde liegenden ungeraden GA-Rechnung eine andere Definition von $\psi$ vorgesehen, oder existiert eine eigenständige Herleitung von DK4 für $\psi_+$? Die Leseliste reicht für diese Identifikation nicht aus; das negative Ergebnis bleibt selbst bei zusätzlicher Annahme der Originalzeile bestehen.
- Charakteristik zwei: `pa` saturiert DK4, Split-DK5 und den Lift. Um diese Ecke auszuschließen, braucht man eine neue inkompatible Überlappungs- oder Bilddimension, nicht bloß eine schwächere Obergrenze von α oder β. Der von N0 bereits verbrauchte Teil des Paarraums müsste dabei geometrisch von den neu gezählten Bildern getrennt werden.
- Ungerade Charakteristik: Auf dem Restgesicht gilt $R=\alpha=\beta=0$, $t=12m/125$, $B=5t$, $s=n$ und $\epsilon=\sigma=30m/125$. Könnte eine weitere Bildfamilie unabhängig von den fünf bisherigen gezählt werden? Für höhere Produkte müsste der Ω-Fehler auf den Zwischenstufen kontrolliert werden; aus $R=0$ auf E folgt das nicht automatisch auf $a_iT$, und $a_iU\subseteq U$ darf nicht unterstellt werden. Eine extensive sechste Bildfamilie oder eine andere positive Verlustkopplung an diesem Gesicht wäre ein konkretes neues Ziel. Keine solche zusätzliche Zeile ist hier hergeleitet.

**offen** — Beide Ecken sind homogene LP-Profile, keine konstruierten Zerlegungen. Insbesondere $v=0$ bei $s>0$ illustriert die in GA diskutierte Diskrepanz zu den affinen Wachstumsbedingungen. Ein Ausschluss einer solchen ganzzahligen Ecke mittels einer konstanten additiven Schranke allein ist noch kein Gewinn der homogenen Steigung. Die mathematischen Herleitungen dieses Berichts sind Prosa zur Gegenlesung; die exakte LP-Rechnung ist kein Ersatz dafür.

## Anhang A. Vollständiger ausführbarer Python-Code

**hergeleitet (Prosa)** — Benötigt `sympy` und `scipy`. GA-Modell und DK-a,b,c,d sind im Skript vollständig enthalten. Die Zusatzlisten `BASIC`, `LIFT`, `DK4`, `ODD`, `COMMON`, `NEW`, `FIVE`, `PAIR_IF` trennen die neuen Bedingungen; `PAIR_IF` und die Original-DK4 in `odd` sind ausschließlich Diagnostik. Die skalierte Punktprüfung enthält zusätzlich alle diagnostischen Zeilen, sodass auch dafür ein gemeinsamer überlebender Punkt vorliegt.

```python
from sympy import Matrix, Rational as Q, ilcm
from scipy.optimize import linprog
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell A C'.split()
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
    le('B-2t-kap',kap=-1,B=1,t=-2)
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

# A = alpha = dim(H cap F^Omega), C = beta = dim(psi(H) cap U).
# GA's space C=K'' is NOT the variable C used here.
DK=[('DK-a',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-7,nu=-6)),('DK-b',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-5,nu=-8)),('DK-c',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-10,nu=-3)),('DK-d',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-8,nu=-5))]
BASIC=[('A<=n',dict(A=1,n=-1)),('A<=us',dict(A=1,us=-1)),('C<=B',dict(C=1,B=-1)),('C<=u',dict(C=1,u=-1)),('DK5',dict(C=1,B=-1,t=3,v=-3,R=-3,nu=-6)),('DK5prime',dict(C=1,B=-1,t=3,v=-3,R=-6,nu=-3))]
LIFT=[('DK2-lift-a',dict(dT=1,L=-1,B=1,A=-1,R=-4)),('DK2-lift-b',dict(dT=1,L=-1,B=1,A=-1,R=-2,nu=-2))]
DK4=[('DK4',dict(A=1,ell0=-1,C=-1))]
ODD=[('DK4-plus-odd',dict(A=1,C=1,B=-1,ell0=-1))]
COMMON=[('DK4-common',dict(A=1,ell0=-1,B=-1))]
NEW=[('split-DK5',dict(C=1,B=-1,t=3,v=-1,R=-1,nu=-3)),('split-DK5-eO',dict(C=1,B=-1,t=3,v=-1,eO=-1,nu=-3)),('2A-overlap',dict(A=2,u=-1,ell0=-1)),('A-quotient',dict(A=1,dO=-1,q=-1)),('A+t',dict(A=1,t=1,n=-1,ell0=-1)),('C-us-g',dict(C=1,us=-1,g=-1)),('pair-AC-qY',dict(A=1,C=1,qY=1,DS=-1)),('pair-A-u-R',dict(A=1,u=1,R=1,DS=-1)),('pair-C-R',dict(C=1,R=1,eps=-1,sig=-1)),('pair-C-R-Y',dict(C=1,R=1,nu=-1,u=-1,us=-1))]
FIVE=[('five-odd',dict(C=1,B=-1,t=5,v=-3,R=-3,nu=-5)),('five-odd-eO',dict(C=1,B=-1,t=5,v=-3,eO=-3,nu=-5)),('three-odd-A',dict(A=1,C=1,B=-1,t=3,v=-1,R=-1,nu=-3,ell0=-1)),('three-odd-A-eO',dict(A=1,C=1,B=-1,t=3,v=-1,eO=-1,nu=-3,ell0=-1)),('five-odd-A',dict(A=1,C=1,B=-1,t=5,v=-3,R=-3,nu=-5,ell0=-1)),('five-odd-A-eO',dict(A=1,C=1,B=-1,t=5,v=-3,eO=-3,nu=-5,ell0=-1))]
PAIR_IF=[('pair-A-u-aS',dict(A=1,u=1,aS=1,DS=-1))]
def check_point(char,extra,m,profile):
    E,A=model(char,extra); z=Matrix(row(**{k:Q(a,m) for k,a in profile.items()}))
    assert all(a>=0 for a in z)
    assert all((Matrix([r])*z)[0]==b for _,r,b in E)
    assert all((Matrix([r])*z)[0]<=b for _,r,b in A)
    print('fixed point',char,'m=',m,'profile=',profile)
    print('extra slacks scaled by m:',{name:str(m*(b-(Matrix([r])*z)[0])) for name,r,b in A if name in {name for name,_ in extra}})
    return z
if __name__=='__main__':
    # all = GA common relaxation; no assumption of 2=0 in its added rows.
    a0,z0=solve('all',DK); assert a0==Q(63,278)
    a1,z1=solve('all',DK+BASIC+LIFT+COMMON); assert a1==a0
    af,zf=solve('all',DK+BASIC+LIFT+COMMON+NEW); assert af==a0
    # two = all with the actual characteristic-two DK4 in lifted form.
    tf,tz=solve('two',DK+BASIC+LIFT+COMMON+NEW+DK4); assert tf==a0
    o0,oz0=solve('odd'); assert o0==Q(6,25)
    o1,oz1=solve('odd',BASIC+ODD+COMMON); assert o1==o0
    of,ozf=solve('odd',BASIC+ODD+COMMON+NEW+FIVE); assert of==o0
    # Diagnostics: unlicensed literal DK4 transfer, and identification of aS with Delta kernel.
    solve('odd',BASIC+ODD+COMMON+NEW+FIVE+DK4+PAIR_IF)
    solve('two',DK+BASIC+LIFT+COMMON+NEW+DK4+PAIR_IF)
    pa=dict(x=63,g=3,d=30,n=162,s=162,t=36,B=126,eps=63,sig=63,dT=54,kap=54,u=66,dO=30,q=33,us=63,DS=129,L=162,tl=33,p=33,aU=30,A=18,C=18)
    po=dict(x=30,d=15,n=72,s=72,t=12,B=60,eps=30,sig=30,kap=36,u=30,dO=15,q=15,us=30,DS=60,L=72,tl=15,p=15,aU=15)
    check_point('all',DK+BASIC+LIFT+COMMON+NEW+PAIR_IF,278,pa)
    check_point('two',DK+BASIC+LIFT+COMMON+NEW+DK4+PAIR_IF,278,pa)
    check_point('odd',BASIC+ODD+COMMON+NEW+FIVE+DK4+PAIR_IF,125,po)
    # Former odd point is cut by five-odd-A; no extension in A,C can fix it.
    old=dict(po,t=15,B=57,R=3,EE=6,kap=27,aS=3,eO=6)
    print('old odd five-odd-A LHS (A=C=0, m=125):',5*old['t']-old['B']-3*old['R'])

```

## Anhang B. Vollständige Rohausgabe des Skripts

**hergeleitet (Prosa)** — Alle folgenden Ausgaben stammen aus einem tatsächlichen Lauf mit erfolgreichem Rückgabecode; die rationalen Assertions sind durchgelaufen.

```text
all ['DK-a', 'DK-b', 'DK-c', 'DK-d'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 110, 'DS-u-us-ell0': 85, 'DS-u-d-q': 30, 'u+us+qY-DS': 10, 'R-aS': 70, 'N0': 35, 'Q24': 10, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 14, 'DK-c': 6} nonneg {'v': 30, 'e': 1070, 'h': 420}
all ['DK-a', 'DK-b', 'DK-c', 'DK-d', 'A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK2-lift-a', 'DK2-lift-b', 'DK4-common'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139', 'A': '9/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d', 'DK2-lift-a', 'DK2-lift-b']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 110, 'DS-u-us-ell0': 85, 'DS-u-d-q': 30, 'u+us+qY-DS': 10, 'R-aS': 70, 'N0': 35, 'Q24': 10, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 14, 'DK-c': 6} nonneg {'v': 30, 'e': 1070, 'h': 420}
all ['DK-a', 'DK-b', 'DK-c', 'DK-d', 'A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK2-lift-a', 'DK2-lift-b', 'DK4-common', 'split-DK5', 'split-DK5-eO', '2A-overlap', 'A-quotient', 'A+t', 'C-us-g', 'pair-AC-qY', 'pair-A-u-R', 'pair-C-R', 'pair-C-R-Y'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139', 'A': '9/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d', 'DK2-lift-a', 'DK2-lift-b']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 110, 'DS-u-us-ell0': 85, 'DS-u-d-q': 30, 'u+us+qY-DS': 10, 'R-aS': 70, 'N0': 35, 'Q24': 10, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 10, 'DK-d': 10} nonneg {'v': 30, 'e': 1070, 'h': 420}
two ['DK-a', 'DK-b', 'DK-c', 'DK-d', 'A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK2-lift-a', 'DK2-lift-b', 'DK4-common', 'split-DK5', 'split-DK5-eO', '2A-overlap', 'A-quotient', 'A+t', 'C-us-g', 'pair-AC-qY', 'pair-A-u-R', 'pair-C-R', 'pair-C-R-Y', 'DK4'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139', 'A': '9/139', 'C': '9/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d', 'DK5', 'DK5prime', 'DK2-lift-a', 'DK2-lift-b', 'split-DK5', 'split-DK5-eO', 'DK4']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 120, 'DS-u-us-ell0': 85, 'DS-u-d-q': 20, 'R-aS': 70, 'N0': 35, 'Q20': 20, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 4, 'DK5prime': 6, 'DK2-lift-a': 16, 'split-DK5': 10, 'DK4': 16} nonneg {'v': 60, 'e': 1070, 'h': 410}
odd [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
odd ['A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK4-plus-odd', 'DK4-common'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
odd ['A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK4-plus-odd', 'DK4-common', 'split-DK5', 'split-DK5-eO', '2A-overlap', 'A-quotient', 'A+t', 'C-us-g', 'pair-AC-qY', 'pair-A-u-R', 'pair-C-R', 'pair-C-R-Y', 'five-odd', 'five-odd-eO', 'three-odd-A', 'three-odd-A-eO', 'five-odd-A', 'five-odd-A-eO'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'five-odd', 'five-odd-eO', 'five-odd-A', 'five-odd-A-eO']
dual denominator 150 eq {'DIM1': 54, 'DIM2': 12, 'n=s+v': 60, 'ell': -30, 'dT=0': -5} subtract {'EE-2R': 15, 'B+R-eps-sig': 30, 'dO-d': 84, 'q-g-d': 144, 'eps+sig-DS': 30, 'DS-u-d-q': 30, 'L-n-5v': 12, 'eO-EE': 15, 'LPQ': 5, 'FPall': 7} nonneg {'v': 54, 'e': 288, 'h': 114, 'qY': 30, 'ell': 30}
odd ['A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK4-plus-odd', 'DK4-common', 'split-DK5', 'split-DK5-eO', '2A-overlap', 'A-quotient', 'A+t', 'C-us-g', 'pair-AC-qY', 'pair-A-u-R', 'pair-C-R', 'pair-C-R-Y', 'five-odd', 'five-odd-eO', 'three-odd-A', 'three-odd-A-eO', 'five-odd-A', 'five-odd-A-eO', 'DK4', 'pair-A-u-aS'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'five-odd', 'five-odd-eO', 'five-odd-A', 'five-odd-A-eO', 'DK4']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30, 'ell': -15, 'dT=0': -5} subtract {'EE-2R': 15, 'B+R-eps-sig': 30, 'nu+sig-g-2d': 15, 'dO-d': 12, 'q-g-d': 57, 'us+nu-d-q': 15, 'eps-nu-us': 15, 'eps+sig-DS': 15, 'DS-u-d-q': 15, 'L-n-5v': 6, 'eO-EE': 15, 'LPQ': 5, 'FPall': 1} nonneg {'v': 27, 'e': 144, 'h': 57, 'nu': 15, 'ell': 15}
two ['DK-a', 'DK-b', 'DK-c', 'DK-d', 'A<=n', 'A<=us', 'C<=B', 'C<=u', 'DK5', 'DK5prime', 'DK2-lift-a', 'DK2-lift-b', 'DK4-common', 'split-DK5', 'split-DK5-eO', '2A-overlap', 'A-quotient', 'A+t', 'C-us-g', 'pair-AC-qY', 'pair-A-u-R', 'pair-C-R', 'pair-C-R-Y', 'DK4', 'pair-A-u-aS'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139', 'A': '9/139', 'C': '9/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d', 'DK5', 'DK5prime', 'DK2-lift-a', 'DK2-lift-b', 'split-DK5', 'split-DK5-eO', 'DK4']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 100, 'DS-u-us-ell0': 85, 'DS-u-d-q': 40, 'u+us+qY-DS': 20, 'R-aS': 70, 'N0': 35, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK5prime': 6, 'DK2-lift-a': 20, 'split-DK5': 14, 'DK4': 20} nonneg {'v': 68, 'e': 1070, 'h': 430, 'nu': 80}
fixed point all m= 278 profile= {'x': 63, 'g': 3, 'd': 30, 'n': 162, 's': 162, 't': 36, 'B': 126, 'eps': 63, 'sig': 63, 'dT': 54, 'kap': 54, 'u': 66, 'dO': 30, 'q': 33, 'us': 63, 'DS': 129, 'L': 162, 'tl': 33, 'p': 33, 'aU': 30, 'A': 18, 'C': 18}
extra slacks scaled by m: {'DK-a': '0', 'DK-b': '0', 'DK-c': '0', 'DK-d': '0', 'A<=n': '144', 'A<=us': '45', 'C<=B': '108', 'C<=u': '48', 'DK5': '0', 'DK5prime': '0', 'DK2-lift-a': '0', 'DK2-lift-b': '0', 'DK4-common': '108', 'split-DK5': '0', 'split-DK5-eO': '0', '2A-overlap': '30', 'A-quotient': '45', 'A+t': '108', 'C-us-g': '48', 'pair-AC-qY': '93', 'pair-A-u-R': '45', 'pair-C-R': '108', 'pair-C-R-Y': '111', 'pair-A-u-aS': '45'}
fixed point two m= 278 profile= {'x': 63, 'g': 3, 'd': 30, 'n': 162, 's': 162, 't': 36, 'B': 126, 'eps': 63, 'sig': 63, 'dT': 54, 'kap': 54, 'u': 66, 'dO': 30, 'q': 33, 'us': 63, 'DS': 129, 'L': 162, 'tl': 33, 'p': 33, 'aU': 30, 'A': 18, 'C': 18}
extra slacks scaled by m: {'DK-a': '0', 'DK-b': '0', 'DK-c': '0', 'DK-d': '0', 'A<=n': '144', 'A<=us': '45', 'C<=B': '108', 'C<=u': '48', 'DK5': '0', 'DK5prime': '0', 'DK2-lift-a': '0', 'DK2-lift-b': '0', 'DK4-common': '108', 'split-DK5': '0', 'split-DK5-eO': '0', '2A-overlap': '30', 'A-quotient': '45', 'A+t': '108', 'C-us-g': '48', 'pair-AC-qY': '93', 'pair-A-u-R': '45', 'pair-C-R': '108', 'pair-C-R-Y': '111', 'DK4': '0', 'pair-A-u-aS': '45'}
fixed point odd m= 125 profile= {'x': 30, 'd': 15, 'n': 72, 's': 72, 't': 12, 'B': 60, 'eps': 30, 'sig': 30, 'kap': 36, 'u': 30, 'dO': 15, 'q': 15, 'us': 30, 'DS': 60, 'L': 72, 'tl': 15, 'p': 15, 'aU': 15}
extra slacks scaled by m: {'A<=n': '72', 'A<=us': '30', 'C<=B': '60', 'C<=u': '30', 'DK5': '24', 'DK5prime': '24', 'DK4-plus-odd': '60', 'DK4-common': '60', 'split-DK5': '24', 'split-DK5-eO': '24', '2A-overlap': '30', 'A-quotient': '30', 'A+t': '60', 'C-us-g': '30', 'pair-AC-qY': '60', 'pair-A-u-R': '30', 'pair-C-R': '60', 'pair-C-R-Y': '60', 'five-odd': '0', 'five-odd-eO': '0', 'three-odd-A': '24', 'three-odd-A-eO': '24', 'five-odd-A': '0', 'five-odd-A-eO': '0', 'DK4': '0', 'pair-A-u-aS': '30'}
old odd five-odd-A LHS (A=C=0, m=125): 9

```
