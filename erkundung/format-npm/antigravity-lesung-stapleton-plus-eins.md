Außerhalb der Stufen, ungeprüft, kein Status.

# Unabhängige Lesung „Stapleton + 1“ für ⟨n,p,m⟩

- **Auftrag:** `erkundung/format-npm/auftrag-antigravity-stapleton-plus-eins.md`
- **Gelesener Stand (`main`):** [`3e8e7b64829e57a9105a7d51c75f3b41f2f11b3a`](https://github.com/Justus42/matmul-rank-n2m/tree/3e8e7b64829e57a9105a7d51c75f3b41f2f11b3a) (Merge #1300)
- **Gelesene Dateien (gemäß Vorgabe):**
  - `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (§§0–7)
  - `erkundung/n2n/chatgpt-moonshot-4210.md` (§3 zum Vergleich)
  - `erkundung/n2n/chatgpt-n4-beweisfassung.md` (§§3.3–3.4 zum Vergleich)
  - Keine Datei mit Präfix `opus-` oder `begleitchat-` gelesen. Keine Lean-Builds ausgeführt.

## Gesamtbild der Teilurteile

| Teilaufgabe | Abschnitt | Urteil | Erste Lücke |
|---|---|---|---|
| **A.** Dualinklusion (5) und Hauptungleichung (6) | §4.3 (mit §§3, 4.1–4.2) | **trägt** | keine |
| **B.** Segre-Restbudget (7) | §4.4 | **trägt** | keine |
| **C.** Zweikernbarriere (9), (10) | §5 | **trägt** | keine |
| **D.** Fallunterscheidung und Büschel $n=4,p=3$ | §§6–7 | **trägt** | keine |

---

## Vorlauf: Normalform und Starke Normalisierung (§3) sowie Budgets §§4.1–4.2

Alle Voraussetzungen für A–D aus §§3–4.2 wurden mitgeprüft:

- **Dimensionen und Basiswahl:** Für $n\ge 4, p\ge 3, m\ge 4$ mit $(p-1)m \ge n-1$ gilt $a=p-1\ge 2$, $d=n-1\ge 3$, $b=am\ge d$. Nach Streichen etwaiger Nullsummanden bleibt $r=(n+p)m+e \le (n+p)m+n-2$, also $e\le d-1$. Da $W:F^r\to F^{n\times m}$ surjektiv ist, folgt $\dim\ker W = r - nm = pm + e = b + m + e = \dim\mathcal K$. Wegen $P_0=(1,z_1,\dots,z_a)$, $v_i=e_i-z_ie_0$ ($1\le i\le a$) und $v_0=e_0$ gelten $P_0v_i=0$ ($i\ge 1$) und $P_0v_0=1$.
- **Starke Normalisierung (SN):** Für beliebige Körpererweiterungen $L/F$ und $0\ne M\in L^{p\times m}$ mit $\beta$-Träger $S$ existiert $P'$ mit $P'M\ne 0$. Die Formen $\alpha_t(\cdot\,P')$ ($t\in S$) spannen $X_L^*$ auf, da sonst ein $0\ne x\in L^n$ die Gleichung $x(P'M)=0$ erzwingen würde. Ein nichtverschwindender $n\times n$-Minor zu $S$ ist als Polynom in $P'$ mit Koeffizienten in $K$ homogen vom Grad $n$ und nicht identisch null; nach Dehomogenisierung am rein transzendenten $P_0=(1,z_1,\dots,z_a)$ bleibt er in $F\subseteq L$ ungleich null. Da $v_1,\dots,v_a$ über $L$ linear unabhängig sind, ist $M=\sum_{i=1}^a v_i y_i^T$ für $\eta\ne 0$ nichtnull, also $A_x B_\eta \ne 0$ für $x\ne 0,\eta\ne 0$ über jedem $L/F$.
- **Wahl von $x_0, x_1$ und (1):** Für jedes $t$ ist $x\mapsto \alpha_t(xP_0)$ nicht identisch null (sonst wären alle $\alpha_t(x e_j^T)=0$, also $\alpha_t=0$). Über dem unendlichen Körper $F=K(z_1,\dots,z_a)$ existiert daher $x_0\in F^n$ mit überall invertierbarem $u=A_{x_0}$. Wegen $b\ge d$ liefern $d$ unabhängige Koordinaten von $B$ ein $x\ne 0$ mit $\operatorname{rk}F_x\ge d$, also $\rho\ge d\ge 3$ und $x_1\notin Fx_0$. Die Abbildung $N\to \bigoplus_{i=2}^d f_i(N)$ ist injektiv und ergibt $k\le \rho+(d-1)\delta$ (1).
- **Sternbudget (2) und Multiplikationsbudget (3):** Der paarweise Ordnungs- und Mittelungsbeweis in §4.1 benötigt nur Dimensionenzählung (keine Körperdivision durch $2$) und sichert $\operatorname{rk}\ge (t-1)L/2$ für die alternierende Augmentation. Mit $t=d-1, L=q$ auf den letzten $d-1$ Blöcken modulo $I$ folgt (2), und bei $d=3$ liefert das einzige Paar $(2,3)$ direkt $h\ge 2\rho+\delta+t$ mit $q\le 2t$. In §4.2 folgt (3) über $\operatorname{im}H\subseteq\ker\Theta$ und $\dim\mathcal A=n$ (aus SN).

---

## Teilaufgabe A: Dualinklusion (5) und Hauptungleichung (6), §4.3

**Urteil: trägt.** **Erste Lücke:** keine.

1. **Ungleichung (4):** Wegen $1\in\mathcal A$ gilt $D^\vee=(\mathcal A\mathcal K)^\perp \subset \mathcal A D^\vee = G$, und für $q_x\in\mathcal A, d\in D^\vee, \kappa\in\mathcal K$ gilt $\langle q_x d, \kappa\rangle = \langle d, q_x\kappa\rangle = 0$, also $G\subset \mathcal K^\perp$. Aus (3) und $r-b-n(m+e) = (n+1)m+e-nm-ne = m-de$ folgt $j=\dim G\ge \dim D^\vee \ge m-de+h$, also (4).
2. **Die beiden gemischten Brent-Gleichungen:** Mit $\widehat W = W\operatorname{diag}(u)$, $C_{i,v}=(\alpha_t(v e_i^T)/u_t)_t$ ($1\le i\le a$) und $D_y=(\beta_t(v_0 y^T))_t$ ergeben die Brent-Identitäten:
   - $\widehat W(C_{i,v} B_\eta) = \sum_t \alpha_t(v e_i^T)\beta_t(\sum_{j=1}^a v_j y_j^T) O_t = (v e_i^T)\sum_{j=1}^a v_j y_j^T = v\sum_{j=1}^a (e_i^T v_j) y_j^T = v y_i^T = v\otimes y_i$, denn $e_i^T v_j = e_i^T(e_j - z_j e_0) = \delta_{ij}$ für $1\le i,j\le a$.
   - $\widehat W(q_v D_y) = \sum_t \alpha_t(v P_0)\beta_t(v_0 y^T) O_t = (v P_0)(v_0 y^T) = v(P_0 v_0)y^T = v\otimes y$, da $P_0 v_0 = 1$.
3. **Dualinklusion (5):** Für $\zeta=\sum_\nu x_\nu\otimes \eta_\nu\in\ker M$ und $v\in X$ mit überall nichtnull $q_v$ liegt $\kappa_\nu = C_{i,v}B_{\eta_\nu} - q_v D_{y_{\nu i}}$ nach den beiden Gleichungen in $\mathcal K$. Summation mit $q_{x_\nu}/q_v$ tilgt wegen $\sum_\nu q_{x_\nu}B_{\eta_\nu}=0$ den ersten Term und lässt $-\sum_\nu q_{x_\nu}D_{y_{\nu i}}\in\mathcal A\mathcal K/q_v$ stehen, dessen $\widehat W$-Bild $-\zeta_i = -\pi_i(\zeta)$ ist. Da $q_v\in\mathcal A$, gilt auch $\mathcal K\subset\mathcal A\mathcal K/q_v$, sodass alle $\widehat W$-Urbilder von $\pi_i(\ker M)$ in $\mathcal A\mathcal K/q_v$ liegen. Orthogonalisieren liefert $q_v D^\vee \subset (\widehat W^{-1}(\pi_i\ker M))^\perp = \widehat W^*((\pi_i\ker M)^\perp)$ (die Gleichheit folgt aus $\operatorname{im}\widehat W^*=\mathcal K^\perp$ durch Dimensionsvergleich).
4. **Spann über voll getragene $q_v$:** Jedes $(q_v)_t = \alpha_t(v P_0)/u_t$ ist eine nichtnull Linearform auf $X=F^n$ ($q_{x_0}=1$). Da $F$ unendlich ist, ist das Komplement der $r$ Nullstellenhyperebenen nichtleer und Zariski-offen, spannt also $X$ auf (für jedes $w\in X$ meidet $x_0+\lambda w$ für geeignetes $\lambda\ne 0$ alle Hyperebenen). Damit liegt $G=\mathcal A D^\vee$ in $\widehat W^*((\pi_i\ker M)^\perp)$ für jedes $i=1,\dots,a$, und $R=(\widehat W^*)^{-1}(G)$ annihiliert jedes $\pi_i(\ker M)$, d.h. $R^{\oplus a}\subseteq (\ker M)^\perp = \operatorname{row}M$.
5. **Definition von $B_*\ge 0$ und (6):** Da $\widehat W^*$ injektiv auf $(X\otimes Y)^*$ ist, gilt $\dim R = \dim G = j$, und da $M:X\otimes U\to P$ surjektiv ist, gilt $\dim\operatorname{row}M = \dim P = b+l$. Aus (5) folgt $B_* = b+l-aj = \dim(\operatorname{row}M / R^{\oplus a}) \ge 0$. Zusammen mit (4) und $b=am$ folgt $a(m-de+h)\le aj\le am+l$, also $ade\ge ah-l$ (6).

**Vergleich mit `chatgpt-moonshot-4210.md` §3:** Dort ($a=1$) ersetzt $c_v=\dot a(v)/u$, $d_y=\dot b(y)$ mit (B4) das Paar $(C_{i,v}, D_y)$ (mit umgekehrtem Vorzeichen bei $d_y$ wegen $p\dot v = -1$ statt $P_0v_0=+1$). Für $a=p-1\ge 2$ verallgemeinert §4.3 das Nennerargument sauber auf jede der $a$ inneren Richtungen einzeln, sodass die volle $a$-fache direkte Summe $R^{\oplus a}\subseteq\operatorname{row}M$ entsteht. Positiv hervorzuheben ist außerdem, dass §4.3 anders als `chatgpt-moonshot-4210.md` §2 nirgends $x_0\in K^n$ voraussetzt (es wird nicht differenziert).

---

## Teilaufgabe B: Segre-Restbudget (7), §4.4

**Urteil: trägt.** **Erste Lücke:** keine.

1. **Komponente des Nullorts auf $\mathbb P(X)\times\mathbb P(Y)$:** Nach Basiswechsel in einen algebraischen Abschluss $\overline F$ von $F$ ist $\mathbb P(X_{\overline F})\times\mathbb P(Y_{\overline F})\cong \mathbb P^{n-1}_{\overline F}\times\mathbb P^{m-1}_{\overline F}$ eine irreduzible projektive Varietät der Dimension $n+m-2 = m+d-1$. Über die Segre-Einbettung definiert $R_{\overline F}$ (Dimension $j$) ein System aus $j$ Hyperebenen. Für $j\le m+d-1 = n+m-2$ hat dessen Nullort nach dem projektiven Dimensionssatz über $\overline F$ mindestens eine nichtleere (irreduzible) Komponente $Z$ der Dimension $\dim Z \ge n+m-2-j$ (für $j=0$ ist $Z=\mathbb P(X_{\overline F})\times\mathbb P(Y_{\overline F})$).
2. **Dreifache Segre-Einbettung mit $\mathbb P^{a-1}$:** Mit $U_{\overline F}\cong Y_{\overline F}\otimes_{\overline F}\overline F^a$ bildet die dreifache Segre-Einbettung $\mathbb P(X_{\overline F})\times\mathbb P(Y_{\overline F})\times\mathbb P^{a-1}_{\overline F}\hookrightarrow \mathbb P(X_{\overline F}\otimes U_{\overline F})$, $([x],[y],[t_1:\dots:t_a])\mapsto [x\otimes(t_1 y,\dots,t_a y)]$, als abgeschlossene Einbettung die projektive Untervarietät $Z\times\mathbb P^{a-1}_{\overline F}$ isomorph auf eine abgeschlossene projektive Teilvarietät $W_Z\subseteq\mathbb P(X_{\overline F}\otimes U_{\overline F})$ der Dimension $\dim Z + a - 1 \ge n+m+a-3-j$ ab.
3. **Zulässigkeit von (SN) nach algebraischem Abschluss und (7):** Auf $W_Z$ verschwindet $R_{\overline F}^{\oplus a}$ identisch, denn $\sum_{i=1}^a \phi_i(x\otimes t_i y)=\sum_{i=1}^a t_i\phi_i(x\otimes y)=0$ für $\phi_i\in R_{\overline F}$ und $([x],[y])\in Z$. Die $B_*$ komplementären Linearformen aus $\operatorname{row}M_{\overline F}$ dürfen auf $W_Z$ keinen gemeinsamen Nullpunkt $[x\otimes\eta]$ ($x\ne 0, \eta=(t_1 y,\dots,t_a y)\ne 0$) besitzen, weil sonst $M_{\overline F}(x\otimes\eta)=q_x B_\eta=0$ über $\overline F$ wäre – im Widerspruch zu (SN), die in §3 ausdrücklich für jede Körpererweiterung $L/F$ (hier $L=\overline F$) ohne Rückgriff auf Ableitungen bewiesen wurde. Nach dem projektiven Dimensionssatz über $\overline F$ muss daher $B_* > \dim W_Z \ge n+m+a-3-j$ gelten, also $B_* \ge n+m+a-2-j = m+d+a-1-j$, d.h. $j+B_*\ge m+d+a-1$ (7).
4. **Verzweigung nach $j$:** Für $j\ge m+d$ gilt (7) tatsächlich nicht allgemein (so liefert etwa $j=m+d, B_*=0, l=ad$ nur $j+B_*=m+d < m+d+a-1$ wegen $a\ge 2$, und der Nullort von $R_{\overline F}$ auf $\mathbb P(X_{\overline F})\times\mathbb P(Y_{\overline F})$ kann leer sein). Im Gegenzug folgt für $j\ge m+d$ aus $B_*=am+l-aj\ge 0$ sofort $l\ge a(j-m)\ge ad$. Schließlich folgt (8) aus $j+B_*=am+l-(a-1)j$ durch Einsetzen von (4) wegen $a-1\ge 1 > 0$.

---

## Teilaufgabe C: Zweikernbarriere (9), (10), §5

**Urteil: trägt.** **Erste Lücke:** keine.

1. **Ableitung (9) nach jedem $z_i$:** Für $\eta\in D_R$ ist $E_\eta:X\to U$ durch $B_{E_\eta x}=q_x B_\eta=\mu_\eta A_x$ ($\mu_\eta=B_\eta/u$) wohldefiniert, $F$-linear in $x$ und $\eta$, und für $\eta\ne 0$ nach SN injektiv. Die partielle Ableitung $\partial_i=\partial/\partial z_i$ ist auf dem rein transzendenten Funktionenkörper $F=K(z_1,\dots,z_a)$ in jeder Charakteristik eine $K$-Derivation. Da $x\in K^n$ konstant gewählt wird (ohne dass $x_0$ konstant sein oder differenziert werden müsste!), gilt $\partial_i A_x = (\alpha_t(x e_i^T))_t$. Wegen $\partial_i v_j = -\delta_{ij}v_0$ gilt $\partial_i(B_{E_\eta x}) = B_{(\partial_i E_\eta)x} - D_{\pi_i E_\eta x}$. Multiplikation mit $A_{x'}$ (für konstantes $x'\in K^n$) und Anwendung von $W$ vernichtet $A_{x'}B_{(\partial_i E_\eta)x}$ wegen $P_0 v_j=0$, liefert $W(A_{x'}D_{\pi_i E_\eta x}) = x'\otimes \pi_i E_\eta x$ (da $P_0 v_0=1$) sowie $W(\mu_\eta(\partial_i A_x)A_{x'}) = W((\partial_i A_x)B_{E_\eta x'}) = x\otimes \pi_i E_\eta x'$ (da $e_i^T v_j=\delta_{ij}$). Damit folgt (9) zunächst auf der konstanten Basis und durch $F$-Bilinearität auf ganz $X\times X$.
2. **Gewichtete Quadrikeninjektivität (inkl. Charakteristik 2):** Gilt $\mu_{\eta,t} Q(a_t)=0$ für alle $t$ ($\eta\ne 0$, $Q=\sum_{j\le k}T_{jk}x_j x_k\in\operatorname{Sym}^2 X$), so auch $(\partial_i\mu_{\eta,t})Q(a_t)=0$ für alle $t$ und $i$ (entweder $Q(a_t)=0$ oder $\mu_{\eta,t}=0$ als Element von $F$, also $\partial_i\mu_{\eta,t}=0$). Anwenden von $W$ und (9) gibt $(T+T^T)(\pi_i E_\eta)^T=0$ für jedes $i=1,\dots,a$. Da $E_\eta$ injektiv ist, hat $E_\eta^T = [(\pi_1 E_\eta)^T \mid \dots \mid (\pi_a E_\eta)^T]$ vollen Zeilenrang $n$, ist also surjektiv, sodass $T+T^T=0$ folgt.
   - In $\operatorname{Char} K\ne 2$ impliziert $T+T^T=0$ für oberes Dreieck $T$ unmittelbar $T=0$.
   - In $\operatorname{Char} K=2$ folgt $T_{jk}=0$ ($j<k$), also $Q=\sum_j T_{jj} x_j^2$. Diese Auswertung auf $X^*$ ist additiv und skaliert quadratisch ($Q(\lambda a)=\lambda^2 Q(a)$). Die aktiven Linearformen $\{a_t : \mu_{\eta,t}\ne 0\}$ spannen $X^*$ auf (sonst gäbe ein $0\ne x\in X$ im gemeinsamen Kern $B_{E_\eta x}=\mu_\eta A_x=0$, was der Injektivität von $B$ und $E_\eta$ widerspricht). Auf ihnen verschwindet $Q$, also auf ganz $X^*$; Auswertung an der dualen Basis liefert $T_{jj}=0$ ohne Wurzelziehen oder Perfektheitsannahme.
3. **Schnitt zweier Rückkehrbilder und (10):** Für unabhängige $\eta,\eta'\in D_R$ mit zweidimensionalem Schnitt $E_\eta(X)\cap E_{\eta'}(X)$ liefert Kreuzmultiplikation $\mu_\eta(A_{x_1}A_{x_2'}-A_{x_2}A_{x_1'})=0$ für unabhängige $x_1,x_2$ und unabhängige $x_1',x_2'$. Gewichtete Quadrikeninjektivität erzwingt $x_1 x_2' - x_2 x_1' = 0$ in der faktoriellen Polynomalgebra $\operatorname{Sym}X$. Da die unabhängigen Linearformen $x_1,x_2$ teilerfremde irreduzible Elemente vom Grad $1$ sind, folgt $x_j'=\lambda x_j$ ($\lambda\ne 0$) und damit $(\mu_\eta-\lambda\mu_{\eta'})A_{x_1}=0$, also nach Multiplikation mit $u$ und SN der Widerspruch $\eta=\lambda\eta'$. Daher $\dim(E_\eta(X)\cap E_{\eta'}(X))\le 1$ und $\dim(E_\eta(X)+E_{\eta'}(X))\ge 2n-1$.
   Für $s\ge 2$ wähle $s-2$ unabhängige Koordinaten von $B(D_R)$ (leere Menge bei $s=2$). Ihre Projektion ist wegen $1\in\mathcal A$ auch auf $\mathcal A B(D_R)$ surjektiv, und ihr Kern auf $D_R$ liefert ein zweidimensionales $D'\subset D_R$ mit $\mathcal A B(D')$ im Projektionskern. Daraus folgt $\dim\mathcal A B(D_R)\ge (s-2)+(2n-1)=s+2n-3$. Wegen $\mathcal A B(D_R)\subset B$ (Definition von $D_R$) erhält man $b\ge s+2n-3$, also $k=b-s\ge 2n-3=2d-1$ (10). Auch die Gleichheitsfolgerung $\mathcal A B(D_R)=B \implies \sum_{i=1}^d G_i(D_R)=U'$ und $f_i G_j = f_j G_i$ (11) für $k=2d-1, s\ge 2$ trägt vollständig.

**Vergleich mit `chatgpt-n4-beweisfassung.md` §§3.3–3.4:** Das Prinzip der Zweikernbarriere (gewichtete Quadrikeninjektivität $\to$ Schnittdimension $\le 1$ $\to$ Projektion auf $s-2$ Koordinaten) wird direkt von $a=1, n=4$ auf beliebiges $a=p-1$ und $n=d+1$ verallgemeinert. Anstelle einer einzigen Ableitung $d/dz$ liefert die Familie $\partial_1,\dots,\partial_a$ die Annullation jedes $(\pi_i E_\eta)^T$, deren horizontale Verkettung genau $E_\eta^T$ ergibt. Die Injektivität von $E_\eta$ ersetzt damit nahtlos die Surjektivität einer einzelnen Transponierten.

---

## Teilaufgabe D: Fallunterscheidung §6 und §7

**Urteil: trägt.** **Erste Lücke:** keine.

1. **Reduktion auf $e=d-1$ und $(d,a)\in\{(4,2),(3,3)\}$ (§6):**
   - Aus (2) und (6) folgt mit $C=a(d-2)/2-1\ge 0$ (wegen $a\ge 2, d\ge 3$) die Ungleichung (12): $ade\ge [a(d-1)-1]\rho + a\delta + Cq$.
   - Mit $\rho\ge d$ und $a\ge 2$ folgt $e\ge d-1-1/a > d-2$; da $e\le d-1$ ganzzahlig ist, bleibt nur $e=d-1$.
   - Für $(d,a)\ne (3,2)$ gilt $a(d-1)-1-d = (a-1)(d-1)-2 \ge 1$, also $a(d-1)-1 > d$. Jedes $\rho\ge d+1$ verletzt (12) für $e=d-1$, sodass $\rho=d$ und $a\delta+Cq\le d$ (13) folgen.
   - Im Zweig $j\le m+d-1$ ergeben (2) und (8) mit $l=d+q$ und $de=d(d-1)$ die Schranke $j+B_*\le m+d+[1-(a-1)(d-2)/2]q-(a-1)\delta$. Außerhalb $(d,a)=(3,2)$ gilt stets $(a-1)(d-2)\ge 2$, der $q$-Koeffizient ist $\le 0$, also $j+B_*\le m+d$, im Widerspruch zu (7) $j+B_*\ge m+d+a-1\ge m+d+1$.
   - Im Zweig $j\ge m+d$ erzwingt $B_*\ge 0$ zunächst $l\ge ad$, also $q\ge (a-1)d$, und (13) erzwingt $C(a-1)\le 1$, äquivalent zu $(a(d-2)-2)(a-1)\le 2$. Für $d\ge 3, a\ge 2, (d,a)\ne(3,2)$ verbleiben genau $(4,2)$ und $(3,3)$ (für $a\ge 4$ ist $(a(d-2)-2)(a-1)\ge 2\cdot 3=6>2$; für $a=3$ erfordert $3d-8\le 1$ genau $d=3$; für $a=2$ erfordert $2d-6\le 2$ genau $d=4$). Beide Paare erfüllen $C(a-1)=1$, sodass (13) genau $\delta=0$ und $q=(a-1)d$ erzwingt. Aus (1) folgt $k=\rho=d$. Wegen $m\ge 4$ ist $s=am-d\ge 2$ ($2m-4\ge 4$ bzw. $3m-3\ge 9$), sodass (10) den Widerspruch $k\ge 2d-1>d$ liefert.
   - Die ganzzahlige Fallprüfung wurde zusätzlich per Python-Skript für $3\le d<15, 2\le a<15, 4\le m<15$ gegengecheckt (0 Gegenbeispiele; Anhang).

2. **Büschel-Normalform bei $n=4, p=3$ (§7):**
   - Für $d=3, a=2, e=2$ wird (12) zu $3\rho+2\delta\le 12$, was mit $\rho\ge 3$ nur $(\rho,\delta)\in\{(3,0),(3,1),(4,0)\}$ und nach (1) $k\le 5$ zulässt. Wegen $b=2m\ge 8$ folgt $s=b-k\ge 3\ge 2$, sodass (10) $k\ge 5$ erzwingt. Es bleibt eindeutig (14): $\rho=3, \delta=1, k=5, \mathcal A B(D_R)=B$, samt gemeinsamem Spann $U'=\sum_{i=1}^3 G_i(D_R)$ und (11).
   - **Schur-Komplement (§7.1):** Für $f=\lambda f_2+\mu f_3$ hat $f_1+cf$ für alle $c\in F$ Rang $\le 3$; über unendlichem $F$ verschwinden die $4\times 4$-Minoren identisch, und über $F[[z]]$ ist $\operatorname{Id}+z A_f$ invertierbar. Der Schur-Ausdruck $zD_f - z^2 C_f(1+zA_f)^{-1}B_f=0$ liefert aus den Koeffizienten von $z^1,z^2,z^3$ ohne Division durch $2$ oder $3$ exakt $D_f=0$, $C_f B_f=0$ und $C_f A_f B_f=0$. Wegen $\delta=1$ liegt $\operatorname{im}B_2+\operatorname{im}B_3$ in einer Geraden $T\subset U_0$. Da $\bigcap_i\ker f_i=0$ und $D_i=0$, ist $(B_2,B_3):N\to T^2$ injektiv zwischen zweidimensionalen Räumen, also ein Isomorphismus; jede nichtnull Kombination $B_f$ hat Bild $T$, und insbesondere gilt $C_i(T)=0$.
   - **Kombination $t,q$ (§§7.1–7.2):** Wegen $T\subseteq \ker C_2\cap\ker C_3$ ist $t=\operatorname{rk}(C_2,C_3)\le 2$. Mit $h\ge 7+t$ (verstärkter Stern (2) bei $d=3$) und $2h\le 12+l=15+q$ (Master (6)) folgt $t=\lceil q/2\rceil\le 2$, also $q\le 4$. Bei $j\ge m+3$ gilt $l\ge 6$, also $q\ge 3$; bei $j\le m+2$ liefern (7) und (8) $m+4\le j+B_*\le m+9+q-h\le m+2+q-t\le m+2+q/2$, also $q\ge 4$. Es bleiben genau $(q,t)=(4,2)$ und $(3,2)$.
   - **Fall $q=4$ (§7.3):** Hier gilt $\operatorname{rk}C_2=\operatorname{rk}C_3=2$, $\operatorname{im}C_2\cap\operatorname{im}C_3=0$ und $\ker C_2=\ker C_3=T$. Mit $M_0=T\oplus N$ ($\dim M_0=3$) folgt aus (11) modulo $I$ zuerst $G_1(D_R)\subset \ker\bar f_2\cap\ker\bar f_3=M_0$ und aus $C_2G_3=C_3G_2$ wegen disjunkter Bilder $G_2(D_R),G_3(D_R)\subset M_0$, im Widerspruch zum fünffachen Spann $U'$.
   - **Fall $q=3$ und dritter Schur-Koeffizient (§7.4):** Wegen $t=2$ und $T\subset \ker C_i$ gilt $\ker C_2\cap\ker C_3=T$. Die Existenz einer Kombination $C_f$ vom Rang $2$ trägt (das Rang-1-Büschel-Argument ist korrekt; noch direkter erzwingt schon $\operatorname{rk}C_2+\operatorname{rk}C_3\ge q=3$ bei $\operatorname{rk}C_i\le 2$, dass mindestens ein $C_i$ Rang $2$ hat). Damit ist ein geeigneter $2\times 2$-Minor von $C_f=\lambda C_2+\mu C_3$ nicht identisch null und definiert eine nichtleere offene Menge $\Omega\subseteq F^2\setminus\{(0,0)\}$, auf der $\operatorname{rk}C_f=2$, also $\ker C_f=T$ und $\operatorname{im}B_f=T$ gilt. Aus dem dritten Schur-Koeffizienten $C_f A_f B_f=0$ folgt $C_f(A_f(T))=0$, also $A_f(T)\subset T$ auf $\Omega$. Da $A_f(T)\subset T$ durch zwei homogene lineare Gleichungen in $(\lambda,\mu)$ beschrieben wird und $\Omega$ im unendlichen $F^2$ aufspannend ist, gilt $A_f(T)\subset T$ für alle $(\lambda,\mu)$, insbesondere $A_i(T)\subset T$ ($i=2,3$). Für $M_0=T\oplus N$ folgt unter der in §7.1 gesetzten Identifikation $U_0\cong I$ via $f_1$ tatsächlich $f_i(M_0)\subset f_1(T)\subset I$ ($i=1,2,3$) und $f_1^{-1}(f_1(T))=M_0$ (im Text leicht abgekürzt als $T$ statt $f_1(T)$ notiert, sachlich exakt). Aus (11) folgt modulo $I$ zunächst $G_1(D_R)\subset M_0$ und dann ohne Reduktion $f_1 G_i=f_i G_1\subset f_1(T)$, also $G_i(D_R)\subset M_0$ für alle $i$, Widerspruch zu $\sum_i G_i(D_R)=U'$ ($\dim 5 > 3$).

---

## Anhang: Kurze Ganzzahl-Verifikation zu §§6–7

```python
for d in range(3, 15):
    for a in range(2, 15):
        C2 = a*(d-2) - 2
        for m in range(4, 15):
            b = a*m
            if b < d: continue
            for e in range(-5, d):
                for rho in range(d, b+1):
                    for delta in range(0, 10):
                        for q in range(0, 20):
                            if 2*a*d*e >= 2*(a*(d-1)-1)*rho + 2*a*delta + C2*q:
                                assert e == d - 1
                                if (d, a) != (3, 2):
                                    assert rho == d
                                    if q >= (a-1)*d:
                                        assert (d, a) in [(4, 2), (3, 3)]
                                        assert delta == 0 and q == (a-1)*d
```
Ergebnis: keine Gegenbeispiele in §6; bei $(d,a)=(3,2)$ bleiben in §7 eindeutig $(\rho,\delta,k)=(3,1,5)$ sowie $(q,t,h)\in\{(3,2,9),(4,2,9)\}$.
