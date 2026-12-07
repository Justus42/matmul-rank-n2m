Außerhalb der Stufen, ungeprüft, kein Status.

# Fable-Bericht: Kappe $\delta_T\le 2v+h^*$ im generischen bewegten Rahmen, Charakteristik 2

Auftrag: `erkundung/char2-allgemein/claude/auftrag-fable-zweiv.md`. Skripte: `fable-zweiv-generisch.py` und `fable-zweiv-lp.py` im selben Ordner.

## 0. Urteil

**offen** — Die Kappe $\delta_T\le 2v+h^*$ ist in diesem Bericht weder hergeleitet noch durch ein Gegenbeispiel getroffen. Auch die Restbedingung $\dim\mathscr D_K\le 2v$ (Z2-2) ist nicht hergeleitet. Der genau benannte offene Schritt ist die Zwei-Scherwert-Trennung des konstanten Rückkehrraums:

> **Schritt S.** Sei $K=F_0(z,z')$ mit zwei unabhängigen Scherparametern. Sei $T_0(z)=\{\xi\in G_0\otimes F_0(z): q_z\xi\in W(z)\}$ der Raum der konstanten vollständig fehlerfreien Eingaben, die am Scherwert $z$ in $W$ liegen. Zu zeigen ist $T_0(z)\otimes K\,\cap\,T_0(z')\otimes K=0$ im gemeinsamen konstanten Eingaberaum $G_0\otimes K$.

**hergeleitet (Prosa)** — Aus Schritt S folgt $2t_0\le N_0$ und daraus die Zeile $2t\le N+2R$ (§3.5). Diese Zeile ist eine andere Zeile im Sinn des Auftrags: Mit dem LP-Code aus `chatgpt-zweiv.md` Anhang A gibt sie allein mit dem GA-LP den Wert $r/m\ge 1392/287\approx 4{,}85017$, also mehr als $606/125=4{,}848$ (§2, Anhang C). Die Kappe selbst folgt aus Schritt S nicht.

**hergeleitet (Prosa)** — Neu hergeleitet sind vier Aussagen, die den Schritt einkreisen: die Normalenidentität (FN), nach der Eingabe und Lifts eines Elements von $H$ konstant-linear vom Ω-Quotienten $h/D$ abhängen (§3.2); die Schnittaussage (FE) $E(z)\cap H(z')=G_0\otimes K$ für zwei verschiedene Scherwerte (§3.3); das Pollemma (FP), nach dem polynomiale Eingaben von $J_k$ mindestens den $z$-Grad $k-1$ haben (§3.4, unter einer ausdrücklich genannten Zusatzgenerizität); und das Büschelkriterium (FK), das S aus einer linearen Büschelbeschreibung von $T_0$ gewinnt (§3.5).

**hergeleitet (Prosa)** — Die Rechnungen stützen S und die Kappe an allen untersuchten Familien im generischen Rahmen (§4). Am festen Scherwert 1 verletzt CopyY ab Grad 7 sowohl die Kappe als auch die Zeile $2t\le N$; generisch nicht. Der gezielte Gegenbeispielversuch, eine Kette aus mehr als einem AltS-Block, scheitert bereits am rohen Brent-Test (§5).

**offen** — Ich habe keinen Weg gefunden, S allein aus (Br), T7 und YI zu gewinnen, und auch keine Familie, die S im generischen Rahmen verletzt. §6 nennt genau, was fehlt.

## 1. Rahmen und Bezeichnungen

**übernommen (Quelle)** — Ich arbeite durchgehend in **Charakteristik 2** im bewegten SC/FE-Rahmen über $F=F_0(z)$ mit den Bezeichnungen aus `chatgpt-zweiv.md` (ZV) §1, §3 und `chatgpt-zweiv-2.md` (ZV2) §1: konstante Rohzeilen $A_i,B_i\in F_0^r$ ($i=0,1,2$), $C_i=A_i+zB_i$, $D=C_0$, $a_i=C_i/D$, $b_i=B_i/D$, $c_i=b_i+a_ib_0$; rechte Eingabeabbildungen $p,q_{\rm raw}$, $q_z=q_{\rm raw}+zp$, $J=\operatorname{im}q_z$, $\pi(q_z\xi)=p\xi$, $\kappa=\pi+b_0$, $\psi=\kappa|_\Omega$. Ω sind die Stellen mit Roh-Rang zwei, Y die mit Roh-Rang eins; auf Y ist $A_i=\alpha_iw^1$, $B_i=\alpha_iw^2$, also $a_i=\alpha_i/\alpha_0$ konstant und $c_i=0$. $H=\{h\in J:a_ih\in J\}$, $W=\{h\in H:a_ih\in H\}$, $V=H/W$, $n,s,v$; $E=\ker\psi|_H$, $N=n-B$, $T=E\cap W$, $t$; $u_i(h)=\pi(a_ih)+a_i\pi(h)+c_ih$; $E_0=E\cap\ker u_1\cap\ker u_2$ mit konstantem Eingaberaum $G_0$, $N_0=\dim E_0$, $a_*=N-N_0$; $\mathscr D$, $\delta_T$, $\mathscr D_K$, $F_K$, $h^*$ wie in ZV §1 und ZV2 §1. Ich schreibe $J_1=H$, $J_2=W$ und allgemein $J_{k+1}=\{h\in J_k:a_ih\in J_k\}$.

**übernommen (Quelle)** — Verwendete Eingänge: (Br) und T7 (DK §1), die c-Paar-Injektivität auf $H$ (RET §1.1), K35a über $F$ und über Erweiterungen (RET §1.2, OG), die Beschreibung von $E_0$ durch $G_0$ und $\phi$ (ZV §3.1), YI und ZV1–ZV3 (ZV §3), $a_*\le r_1+r_2\le 2R$ (ZV §3.2), die Kontrollprofile CopyY und AltS (ZV §6, ZV2 Anhang). Dass $v=0$ bei $n>0$ mit K35a unvereinbar ist, steht schon in RET (Abschnitt zum Optimalpunkt); ich leite es nicht neu her.

**hergeleitet (Prosa)** — Rohform von (Br). Mit $W_{\rm out}=\Gamma D^{-1}$ lautet die volle Brent-Ausgabe für alle Eingaben $\xi$ und $i=0,1,2$

$$W_{\rm out}(A_i\,p\xi)=W_{\rm out}(B_i\,q_{\rm raw}\xi)=e_i\otimes\xi,\qquad W_{\rm out}(A_i\,q_{\rm raw}\xi)=W_{\rm out}(B_i\,p\xi)=0.\tag{FB}$$

Das ist dieselbe Zuordnung, die der Brent-Test in ZV Anhang B verwendet, und sie gibt die in ZV §3.1 benutzten Werte $\Gamma(b_iq_z\xi)=e_i\otimes\xi$ und $\Gamma(\pi(q_z\eta))=e_0\otimes\eta$. Drei Folgerungen brauche ich. Erstens ist $\Lambda_q=[W_{\rm out}(B_k\,\cdot)]_k$ für jedes feste $k$ eine konstante Linksinverse von $q_{\rm raw}$ und von $q_z$ bei jedem Scherwert, und $\Lambda_p=[W_{\rm out}(A_k\,\cdot)]_k$ eine von $p$; alle drei Abbildungen sind also injektiv, $q_z$ auch an jedem speziellen Scherwert. Zweitens gilt **in Charakteristik 2** $W_{\rm out}(C_i(z)\,q_z\xi)=z\,(e_i\otimes\xi+e_i\otimes\xi)=0$. Drittens liegt **in Charakteristik 2** für jede Eingabe $\xi$ der Vektor $(A_ip+B_iq_{\rm raw})\xi$ in $K_0=\ker W_{\rm out}$.

## 2. LP-Kontrolle: welche Zeilen den Zielwert geben

**hergeleitet (Prosa)** — `fable-zweiv-lp.py` liest den Python-Block aus ZV Anhang A unverändert ein und fügt je eine Zeile hinzu. Rohausgabe in Anhang C. Der Grundwert ist $591/122$ für das GA-LP und $63/13$ mit DK und RET. Die Zielkappe gibt $606/125$, wie in ZV §2.

| Zusatzzeile | GA-LP | GA-LP mit DK und RET |
|---|---|---|
| $\delta_T\le 2v+h^*$ | 606/125 | 606/125 |
| $\delta_T\le 3v+h^*$, $\delta_T\le 4v+h^*$ | 606/125 | 606/125 |
| $\delta_T\le 8v+h^*$ | 1299/268 | 1299/268 |
| $\delta_T\le 2v+h^*+R+\nu$ | 732/151 | 732/151 |
| $2t\le N$ | 165/34 | 165/34 |
| $2t\le N+2R$ | 1392/287 | 1392/287 |
| $2t\le N+3R-EE$ | 1911/394 | 1911/394 |
| $2t\le N+2R+v$ | 354/73 | 354/73 |
| $2t\le N+2R+2v$ | 223/46 | 223/46 |
| $2t\le N+3R$ | 4227/872 | 4227/872 |
| $2t\le N+2R+2\nu$ | 1944/401 | 1944/401 |
| $2s\le m$ | 931/192 | 931/192 |
| $2s\le m+v$ | 223/46 | 223/46 |
| $2n-N\le m$ | 2103/434 | 1483/306 |

**hergeleitet (Prosa)** — Zum Vergleich: $606/125=4{,}848$, $1392/287\approx4{,}85017$, $931/192\approx4{,}84896$, $354/73\approx4{,}84932$, $223/46\approx4{,}84783$. Drei Beobachtungen folgen. (a) Bei der Kappe geben die Faktoren 3 und 4 vor $v$ denselben Wert wie der Faktor 2, der Faktor 8 nicht mehr; die Faktoren dazwischen habe ich nicht gerechnet. Einen Zusatz in $R+\nu$, $t/2$, $t$ oder $B/4$ verträgt die Kappe nicht (Anhang C). (b) Die Zeile $2t\le N+2R$ übertrifft den Zielwert und verträgt zusätzlich einmal $v$, aber weder $2v$ noch ein drittes $R$ noch $2\nu$. Jede Abrechnung, die S nur bis auf Kosten zeigt, muss also mit diesem engen Budget auskommen. (c) Die Zeile $2s\le m$ übertrifft den Zielwert ebenfalls, die Zeile $2n-N\le m$ nicht.

**offen** — Die Zeilen $2t\le N+2R$ und $2s\le m$ sind hier nicht hergeleitet. Die erste hängt an Schritt S, die zweite an der stärkeren Aussage $W(z)\cap W(z')=0$ (§6).

## 3. Hergeleitete Aussagen

### 3.1 Konstante Normale

**hergeleitet (Prosa)** — Setze $n_{ki}=A_iB_k-A_kB_i\in F_0^r$. Auf Y ist $n_{ki}=0$, und es gilt $B_kC_i-B_iC_k=n_{ki}$ für jeden Scherwert, weil sich die Terme mit $z$ aufheben. Ich schreibe $n_i=n_{0i}$. Aus $N\cdot C=0$ für $N=A\times B$ folgt $n_{12}C_0+n_{20}C_1+n_{01}C_2=0$. **In Charakteristik 2** ist $C_j(z)D(z')+C_j(z')D(z)=(z+z')\,n_j$ und $c_i=n_i/D^2$.

### 3.2 Normalenidentität (FN)

**hergeleitet (Prosa)** — Sei $h=q_z\eta\in H(z)$ mit Lifts $a_ih=q_z\zeta_i$ ($\zeta_0=\eta$) und $\chi=(h/D)|_\Omega$. Dann gilt für $k\ne i$

$$W_{\rm out}(n_{ki}\,\chi)=e_k\otimes\zeta_i+e_i\otimes\zeta_k.\tag{FN}$$

Begründung: $W_{\rm out}(B_k\,a_ih)=W_{\rm out}(B_kq_z\zeta_i)=e_k\otimes\zeta_i$ nach (FB). Der Vektor $B_ka_ih-B_ia_kh=(B_kC_i-B_iC_k)h/D$ verschwindet auf Y und ist auf Ω gleich $n_{ki}\chi$. Das Pluszeichen ist **Charakteristik 2**; sonst steht ein Minus.

**hergeleitet (Prosa)** — Folgerung. Für $i=1$ oder 2 ist $\eta$ die $e_i$-Komponente von $W_{\rm out}(n_{0i}\chi)$ und $\zeta_i$ die $e_0$-Komponente. Eingabe und Lifts eines Elements von $H(z)$ sind also Bilder von $\chi$ unter konstanten, vom Scherwert unabhängigen linearen Abbildungen $F^\Omega\to F^m$. Insbesondere ist $h\mapsto\chi$ auf $H$ injektiv.

### 3.3 Zwei Scherwerte: $E(z)\cap H(z')=G_0\otimes K$ (FE)

**hergeleitet (Prosa)** — Seien $z\ne z'$ zwei Scherwerte in einem Erweiterungskörper $K\supseteq F_0$, an denen der Rahmen gilt. Sei $\eta\in K^m$ mit $q_z\eta\in E(z)$ und $q_{z'}\eta\in H(z')$. Dann liegt $\eta$ in $G_0\otimes K$. Umgekehrt liegt $G_0\otimes K$ in beiden Räumen. Also

$$E(z)\cap H(z')=E(z)\cap E(z')=G_0\otimes K\quad\text{(als Eingaberäume in }K^m).\tag{FE}$$

**hergeleitet (Prosa)** — Begründung in vier Schritten. (1) **Charakteristik 2:** $\psi_z(q_z\eta)=(A_0\,p\eta+B_0\,q_{\rm raw}\eta)/D(z)$ auf Ω. Die Bedingung $\psi_z=0$ lautet also $A_0\,p\eta=B_0\,q_{\rm raw}\eta$ auf Ω und hängt nicht vom Scherwert ab. In ungerader Charakteristik steht ein Minus, die Aussage bleibt. (2) Daraus folgt $q_{\rm raw}\eta=A_0\phi$, $p\eta=B_0\phi$ auf Ω mit einem $\phi\in K^\Omega$, also $q_z\eta/D(z)=q_{z'}\eta/D(z')=\phi$. (3) Nach (FN) mit $(k,i)=(0,i)$ ist $W_{\rm out}(n_i\phi)=e_0\otimes\zeta_i+e_i\otimes\eta$ an beiden Scherwerten, also stimmen die Lifts überein: $\zeta_i(z)=\zeta_i(z')=:\zeta_i$. (4) Aus $q_z\zeta_i=a_i(z)q_z\eta$ und $q_{z'}\zeta_i=a_i(z')q_{z'}\eta$ folgt durch Differenzbildung auf Ω $p\zeta_i=B_i\phi$, $q_{\rm raw}\zeta_i=A_i\phi$ und auf Y $p\zeta_i=a_ip\eta$, $q_{\rm raw}\zeta_i=a_iq_{\rm raw}\eta$. Das Tripel $(\eta,\zeta_1,\zeta_2)$ mit $\phi$ löst damit ein lineares System mit Koeffizienten in $F_0$. Dessen Lösungsraum über $K$ ist die Erweiterung des Lösungsraums über $F_0$, und der ist nach ZV §3.1 genau $G_0$: Jede Lösung über $F_0$ gibt an jedem Scherwert ein Element von $E$ mit $u_1=u_2=0$ (auf Ω ist $u_i=(B_i+a_iB_0+c_iD)\phi=0$, **Charakteristik 2**, auf Y ohnehin), und umgekehrt erfüllt $G_0$ diese Gleichungen.

**hergeleitet (Prosa)** — Folgerungen. $2N-N_0\le m$ und $N+n-N_0\le m$, also $n+a_*\le m$. Das verschärft $n\le m$ um den Abstand $a_*$, ist aber keine LP-Zeile, weil $a_*$ im GA-LP nur nach oben beschränkt ist. Inhaltlich: Was an einem Scherwert in $E$ und an einem zweiten wenigstens in $H$ liegt, ist konstant und vollständig fehlerfrei.

**offen** — (FE) sagt nichts über $H(z)\cap H(z')$ außerhalb von $E$ und nichts über $W(z)\cap W(z')$. Für $\eta\in H(z)\cap H(z')$ ist $\chi-\chi'=(z+z')(A_0p\eta+B_0q_{\rm raw}\eta)/(DD')$; die Rechnung in §4.3 findet in allen Familien $H(z)\cap H(z')=G_0\otimes K$, eine Herleitung habe ich nicht.

### 3.4 Pollemma und Gradschranke (FP)

**hergeleitet (Prosa)** — Zusatzvoraussetzung. (G1) Haben zwei Ω-Stellen $\omega,\omega'$ dieselbe Nullstelle $z_\omega=A_0(\omega)/B_0(\omega)$ von $D$, so sind ihre linken Rohformen proportional: $(A,B)(\omega')=\lambda(A,B)(\omega)$. (G2) $B_0$ verschwindet an keiner Ω-Stelle. Für eine endliche Stellenmenge erfüllt eine generische erste linke Zeile beide Bedingungen. ZV2 §2.3 benutzt dieselbe Zusatzgenerizität der ersten linken Zeile. Ob der SC/FE-Rahmen der Quellen diese Wahl frei lässt, habe ich nicht aus den Rahmenquellen nachgewiesen; (FP) steht deshalb unter (G1), (G2).

**hergeleitet (Prosa)** — Aussage. Sei $\eta\in F_1[z]^m$ eine polynomiale Eingabe über einem Erweiterungskörper $F_1\supseteq F_0$ mit $h=q_z\eta\in J_k(z)$, $k\ge1$. Dann sind alle Lifts polynomial, und an jeder Ω-Stelle teilt $D(\omega,z)^k$ das Polynom $h_\omega(z)$. Ist $h\ne0$, so hat $\eta$ mindestens den Grad $k-1$.

**hergeleitet (Prosa)** — Begründung für $k=1$. Nach §1 ist $\zeta_i=\Lambda_q(a_ih)$; als rationale Funktion hat $\zeta_i$ höchstens einfache Pole an den Nullstellen $z_\omega$. Sei $z^*$ ein solcher Pol, $\rho_i$ das Residuum von $\zeta_i$ und $\Omega^*$ die Menge der Ω-Stellen mit $z_\omega=z^*$. Das Residuum von $q_z\zeta_i=a_ih$ gibt $q_{z^*}\rho_i=[C_i(z^*)h(z^*)/B_0]_{\Omega^*}$. Nach (G1) ist auf $\Omega^*$ $C_i(\omega,z^*)=\lambda_\omega\bar C_i$ mit festen $\bar C_i$, $\bar C_0=0$, $(\bar C_1,\bar C_2)\ne0$ wegen Rang zwei. Also $q_{z^*}(\bar C_2\rho_1-\bar C_1\rho_2)=0$, und weil $q_{z^*}$ injektiv ist, gibt es $\bar\rho$ mit $\rho_i=\bar C_i\bar\rho$ und $q_{z^*}\bar\rho=g$, wobei $g$ auf $\Omega^*$ getragen ist. Alle Vektoren $C_k(z^*)g$ und $B_kg$ sind Vielfache des einen Vektors $\lambda g$. **Charakteristik 2:** $W_{\rm out}(C_k(z^*)q_{z^*}\bar\rho)=0$ gibt $\lambda g\in K_0$, dann ist $e_k\otimes\bar\rho=W_{\rm out}(B_kq_{z^*}\bar\rho)=0$, also $\bar\rho=0$. Die Lifts haben keine Pole. Dann ist $C_ih_\omega/D$ polynomial für $i=1,2$; teilte $D(\omega,\cdot)$ nicht $h_\omega$, so wäre $C_i(\omega,z_\omega)=0$ für alle $i$, also $A(\omega)+z_\omega B(\omega)=0$, im Widerspruch zum Rang zwei.

**hergeleitet (Prosa)** — Induktion und Grad. Ist $h\in J_k$, so ist $a_ih\in J_{k-1}$ mit polynomialer Eingabe $\zeta_i$, also teilt $D^{k-1}$ das Polynom $C_ih_\omega/D$, und wie eben folgt $D^k\mid h_\omega$. Wegen (G2) hat $D(\omega,\cdot)$ den Grad eins und $h_\omega$ höchstens den Grad $\deg\eta+1$. Für $\deg\eta<k-1$ ist also $h|_\Omega=0$, dann $c_ih=0$ und $h=0$ nach der c-Paar-Injektivität.

**hergeleitet (Prosa)** — Folgerungen. (a) $W$ enthält keine konstante Eingabe; das ist ZV2 §2.3, hier als Fall $k=2$. (b) Die konstanten Eingaben von $H$ sind genau $G_0$: Für konstantes $\eta\in H$ ist $h_\omega=D\phi_\omega$ mit konstantem $\phi$, also $\psi=0$; die Lifts haben Grad höchstens eins mit $p\zeta^{(1)}=0$, also $\zeta^{(1)}=0$, weil $p$ injektiv ist; dann ist $u_i=0$. (c) Über $F_1=F_0(z')$ gilt dasselbe für Familien in zwei Scherwerten. (d) Die Gradschranke allein gibt keine Dimensionsschranke; sie wird erst mit einem Büschel wirksam (§3.5).

### 3.5 Von Schritt S zur Zeile, und das Büschelkriterium (FK)

**hergeleitet (Prosa)** — Reduktion (FR). Gilt S, so ist $2t_0\le N_0$, denn $T_0(z)\otimes K$ und $T_0(z')\otimes K$ haben beide die Dimension $t_0$ (Umbenennen der Transzendenten) und liegen in $G_0\otimes K$. Wegen $t\le t_0+a_*$ und $N_0=N-a_*$ folgt $2t\le N+a_*\le N+2R$. Mit der RET-Kappe $a_*\le R+r_1+r_2-EE$ folgt auch $2t\le N+3R-EE$. Beide Zeilen übertreffen im GA-LP den Zielwert (§2).

**hergeleitet (Prosa)** — Spezialisierung. Schnittdimensionen sind oberhalbstetig. S folgt daher schon, wenn für ein einziges Paar verschiedener konstanter Scherwerte $c,c'$ die Grenzräume von $T_0$ trivialen Schnitt haben. Nach einer Möbius-Transformation des Scherparameters darf man $c=0$, $c'=\infty$ nehmen. Dann lautet die hinreichende Aussage ohne Scherparameter: Es gibt kein $\xi\ne0$ in $G_0$, für das zugleich $(A_iA_j/A_0)\phi(\xi)\oplus a_ia_jq_{\rm raw}\xi|_Y\in\operatorname{im}q_{\rm raw}$ und $(B_iB_j/B_0)\phi(\xi)\oplus a_ia_jp\xi|_Y\in\operatorname{im}p$ für alle $i,j\in\{1,2\}$ gilt. Voraussetzung ist, dass die Rohdaten in allgemeiner Lage bezüglich der $GL_2$ auf dem Paar $(A,B)$ sind.

**hergeleitet (Prosa)** — Büschelkriterium (FK). Angenommen, es gibt konstante Matrizen $M_0,M_1$ auf $G_0$ mit $T_0(z)\subseteq\ker(M_0+zM_1)$ und $\ker M_0\cap\ker M_1=0$. Dann gilt $2t_0\le N_0$. Begründung: In der Kronecker-Normalform des Büschels belegt jeder rechte Minimalindex $\varepsilon$ einen Block mit $\varepsilon+1$ Spalten, und die Zahl dieser Blöcke ist die generische Kerndimension. Ein Minimalindex null wäre ein konstanter Vektor im gemeinsamen Kern. Also sind alle $\varepsilon\ge1$, und $N_0\ge\sum(\varepsilon_j+1)\ge2\dim\ker(M_0+zM_1)\ge2t_0$. Die Normalform gilt über jedem Körper, also auch in **Charakteristik 2**.

**offen** — Ein solches Büschel auf $G_0$ selbst habe ich nicht gefunden. Die Bedingung $\xi\in T_0(z)$ verlangt Lifts $\zeta_{ij}$ von $a_ia_jq_z\xi$, und diese hängen über $C_iC_j\phi(\xi)/D$ nicht linear, sondern mit dem Pol von $1/D$ vom Scherwert ab. Mit den Hilfsunbekannten $\chi_j=C_j\phi(\xi)/D$ und $\zeta_{ij}$ wird die Beschreibung zwar ein lineares Büschel, aber auf einem Raum der Dimension $N_0+2|\Omega|+3m$, und die Kronecker-Zählung dort ist wertlos.

### 3.6 Was die Schnittannahme liefert (FG)

**hergeleitet (Prosa)** — Sei $\xi\in T_0(z)\cap T_0(z')$ mit Lifts $q_z\zeta_{ij}=a_ia_jq_z\xi$ und $q_{z'}\zeta'_{ij}=a'_ia'_jq_{z'}\xi$. Setze $\mu=\phi(\xi)/(D(z)D(z'))$ auf Ω. Aus (FN), angewandt auf $a_jq_z\xi\in H(z)$ und auf $a'_jq_{z'}\xi\in H(z')$, und aus $C_jD'+C'_jD=(z+z')n_j$ folgt **in Charakteristik 2**

$$(z+z')\,W_{\rm out}(n_in_j\,\mu)=e_0\otimes(\zeta_{ij}+\zeta'_{ij}),\qquad i,j\in\{1,2\}.\tag{FG}$$

Die $e_1$- und $e_2$-Komponenten von $W_{\rm out}(n_in_j\mu)$ verschwinden also. Nach T7 heißt das $n_in_j\mu\in K_0+B_0J(z)$.

**offen** — (FG) ist kein Widerspruch. Die Wahl $\zeta_{ij}=\zeta'_{ij}$ ist mit allen von mir aufgestellten Identitäten verträglich, solange die Lifts nicht selbst in $G_0$ liegen. Liegen sie in $G_0$ mit passendem Y-Anteil, so greift ZV3 und gibt $\xi=0$. Die Lücke ist also genau der Abstand zwischen $T_0$ und den Quadrat-Rückkehrräumen $P_i$ aus ZV §3.3.

## 4. Rechnungen

### 4.1 Methode

**hergeleitet (Prosa)** — `fable-zweiv-generisch.py` übernimmt die Modelle FullS, CopyY, AltS, PolyD und die Tests aus ZV Anhang B, C und ZV2 Anhang A. Neu ist die Rechnung an einem Scherwert außerhalb von $GF(2)$: Die Koeffizienten liegen in $GF(2^k)$, und $GF(2^k)$-lineare Räume werden durch Skalarrestriktion als $GF(2)$-Räume der $k$-fachen Dimension geführt (Bitvektoren, exakte Elimination). Benutzt sind $z=w\in GF(4)$ und $z=u\in GF(8)$, für Schnitte auch $GF(16)$. Der rohe Brent-Test ist vom Scherwert unabhängig und unverändert der polynomiale Koeffiziententest der Quelle. Das Skript reproduziert die Quellwerte: AltS(1,1) mit $(n,s,v,N,\delta_T,\dim\mathscr D_K,\dim\ker F_K)=(63,27,36,36,27,27,1)$ und `brank=930`, PolyD5 mit $(18,1,17,15,2)$, CopyY7 am Scherwert 1 mit $(n,s,v,N,\delta_T)=(2178,1638,540,792,1134)$.

**hergeleitet (Prosa)** — Generizität. Kerndimensionen sind oberhalbstetig im Scherwert; ein Wert an einem speziellen Scherwert ist also eine obere Schranke für den generischen Wert von $n,s,N,t,\delta_T$ und für Schnittdimensionen. AltS und PolyD sind torusäquivariant: Die Skalierung $B_j\mapsto\lambda B_j$ zusammen mit $w^2\mapsto\lambda w^2$ und passenden Skalierungen der Y-Kanalvariablen führt den Rahmen am Scherwert $z$ in den am Scherwert $\lambda z$ über und wirkt diagonal auf den Eingaben. Für diese Familien ist das Profil an jedem Scherwert ungleich null dasselbe, also gleich dem generischen; die Rechnung bestätigt das an $1,w,u$. Der Scherwert 0 ist ein Fixpunkt und zeigt andere Zahlen. CopyY ist nicht äquivariant; dort ist der Scherwert 1 speziell, und die generischen Werte stützen sich auf die Rechnung an $w$ und $u$ zusammen mit ZV §6.3.

### 4.2 Profile

**hergeleitet (Prosa)** — Auszug aus Anhang B. „gen.“ heißt Scherwert $w\in GF(4)$; bei AltS und PolyD stimmt das mit dem Scherwert 1 überein.

| Familie | Scherwert | $m$ | $n$ | $s$ | $v$ | $N$ | $t$ | $\delta_T$ | $h^*$ | $\delta_T-2v-h^*$ | $2t-N$ | $2s-m$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CopyY(3) | 1 | 210 | 119 | 69 | 50 | 56 | 21 | 57 | 0 | −43 | −14 | −72 |
| CopyY(3) | gen. | 210 | 56 | 0 | 56 | 56 | 0 | 6 | 6 | −112 | −56 | −210 |
| CopyY(5) | 1 | 1008 | 630 | 434 | 196 | 252 | 126 | 322 | 0 | −70 | 0 | −140 |
| CopyY(5) | gen. | 1008 | 252 | 0 | 252 | 252 | 0 | 56 | 56 | −504 | −252 | −1008 |
| CopyY(7) | 1 | 3300 | 2178 | 1638 | 540 | 792 | 462 | 1134 | 0 | +54 | +132 | −24 |
| CopyY(7) | gen. | 3300 | 792 | 0 | 792 | 792 | 0 | 252 | 252 | −1584 | −792 | −3300 |
| CopyY(8) | 1 | 5445 | 3663 | 2838 | 825 | 1287 | 792 | 1914 | 0 | +264 | +297 | +231 |
| AltS(1,1) | gen. | 126 | 63 | 27 | 36 | 36 | 9 | 27 | 0 | −45 | −18 | −72 |
| AltS(2,2) | gen. | 432 | 228 | 108 | 120 | 120 | 36 | 108 | 0 | −132 | −48 | −216 |
| AltS(3,3) | gen. | 1100 | 600 | 300 | 300 | 300 | 100 | 300 | 0 | −300 | −100 | −500 |
| AltS(4,2) | 1 | 1008 | 546 | 270 | 276 | 276 | 90 | 270 | 0 | −282 | −96 | −468 |
| PolyD(7) | gen. | 144 | 67 | 30 | 37 | 40 | 9 | 24 | 0 | −50 | −22 | −84 |
| PolyD(15) | gen. | 1088 | 489 | 231 | 258 | 288 | 67 | 171 | 0 | −345 | −154 | −626 |
| PolyD(23) | 1 | 3168 | 1332 | 577 | 755 | 816 | 168 | 443 | 0 | −1067 | −480 | −2014 |

**hergeleitet (Prosa)** — Beobachtungen. (a) Im generischen Rahmen hält die Kappe in allen gerechneten Fällen mit Abstand. Am nächsten kommt AltS. Alle sieben gerechneten Fälle passen zu $\delta_T=3t$, $v=N$, $t=\binom{a+2}{2}\binom{b+2}{2}$, $N=\binom{a+3}{2}\binom{b+2}{2}+\binom{a+2}{2}\binom{b+3}{2}$. Gelten diese Formeln für alle $(a,b)$, so ist $\delta_T/(2v)=3t/(2N)$ und strebt für $a=b\to\infty$ gegen $3/4$; die Formeln sind an den Fällen abgelesen, nicht hergeleitet. (b) In derselben Familie strebt $2t/N$ unter derselben Annahme gegen 1. Die Zeile $2t\le N$ ist dort asymptotisch scharf, die Kappe nicht. (c) Am festen Scherwert 1 verletzt CopyY ab Grad 7 die Kappe und die Zeile $2t\le N$, ab Grad 8 auch $2s\le m$. Keine dieser Aussagen lässt sich also an einem festen Scherwert herleiten; jede Herleitung muss die Bewegung benutzen. (d) In allen gerechneten Fällen ist $N=N_0$, $t=t_0$, der Raum $P$ der Quadrat-Rückkehrer in $E$ (beide Indizes) gleich $T$, und jede nackte Diagonalrelation $\sum a_i^2f_i=0$ auf $E^3$ liegt schon in $\mathscr D$. (e) An den Scherwerten $w$ und $u$ hat $W$ keine Eingabe mit Koordinaten in $GF(2)$, und die Eingaben von $H$ mit Koordinaten in $GF(2)$ bilden einen Raum der Dimension $N_0$ (Spalten `Wconst`, `Hconst`). Das ist die Aussage von (FP), Folgerungen (a) und (b), an den Modellen; die Modelle erfüllen (G1) nicht wörtlich, die Kontrolle betrifft also die Folgerung, nicht den Weg.

### 4.3 Schnitte an zwei Scherwerten

**hergeleitet (Prosa)** — Block `zwei` in Anhang B. Für CopyY(2), CopyY(3), AltS(1,1), AltS(2,1), AltS(3,3), PolyD(7), PolyD(11), PolyD(15) und die Scherwertpaare $(x,x^2)$ mit dem Erzeuger $x$ von $GF(8)$ und von $GF(16)$ (in der Rohausgabe als `z=2 z'=4` kodiert; die Tripel hinter `H:`, `W:` usw. sind Dimension bei $z$, Dimension bei $z'$, Schnitt) gilt in jedem Fall: $H(z)\cap H(z')$ hat die Dimension $N_0$; $E(z)\cap E(z')$ ebenso; $W(z)\cap W(z')=0$; $T(z)\cap T(z')=0$; $J_3(z)\cap J_3(z')=0$. Beispiel AltS(3,3): $s=300$, $t=100$, $N_0=300$, $m=1100$. Beispiel PolyD(15): $s=231$, $t=67$. Für das Paar aus dem speziellen Scherwert 1 und $w\in GF(4)$ gilt bei CopyY(3): $\dim H(1)=119$, $\dim H(w)=56$, Schnitt 56; bei AltS(1,1): Schnitt 36.

**hergeleitet (Prosa)** — Einordnung. Für die torusäquivarianten Familien ist der Schnitt an einem Paar eine obere Schranke für den generischen Schnitt. Die Null für $W$ und $T$ ist also der generische Wert, und $N_0$ für $H$ ist es zusammen mit der unteren Schranke aus $G_0$. Die Null folgt nicht schon aus der Äquivarianz und dem Fehlen konstanter Eingaben: Zwei Ebenen $\langle e_1+e_2,e_2+e_3\rangle$ und ihr Torusbild schneiden sich in einer Geraden, obwohl keine Gewichtsvektoren darin liegen. Die Rechnung ist also eine echte Kontrolle von S und von $W(z)\cap W(z')=0$, aber nur an Familien dieser Bauart.

### 4.4 Kontrolle jeder Aussage an CopyY und AltS(1,1)

**hergeleitet (Prosa)** — Die Tabelle nennt, was die Rechnung zu jeder Aussage an den drei verlangten Stellen zeigt.

| Aussage | CopyY, Scherwert 1 | CopyY, generisch | AltS(1,1) |
|---|---|---|---|
| roher Brent-Test lösbar | `badbasis=0` für Grad 1 bis 8 | derselbe Test | `brank=930`, `badbasis=0` |
| (FE): $E(z)\cap H(z')=G_0$ | Paar $(1,w)$, Grad 2 und 3: Schnitt $=N_0$ | Paare in $GF(8)$, $GF(16)$: Schnitt $=N_0$ | Schnitt $=36=N_0$ |
| (FP): keine konstante Eingabe in $W$, konstante Eingaben von $H$ gleich $G_0$ | Aussage über Grade, an einem Wert in $GF(2)$ leer; verträglich, weil generisch $s=0$ | `Wconst=0`, `Hconst=N0` | `Wconst=0`, `Hconst=36` |
| Schritt S: $T_0(z)\cap T_0(z')=0$ | am festen Wert ohne Inhalt; $2t\le N$ dort ab Grad 7 verletzt | $t=0$ | Schnitt 0, $2t=18\le36$ |
| $W(z)\cap W(z')=0$, $2s\le m$ | $2s\le m$ ab Grad 8 verletzt | $s=0$ | Schnitt 0, $54\le126$ |
| Kappe $\delta_T\le2v+h^*$ | ab Grad 7 verletzt (ZV §6) | hält, $\delta_T=h^*$ | hält, $27\le72$ |
| Z2-2: $\dim\mathscr D_K\le2v$ | ab Grad 7 verletzt | $\mathscr D_K=0$ | $27\le72$ |

## 5. Suche nach einem Gegenbeispiel

**hergeleitet (Prosa)** — Was ein Gegenbeispiel in der Bauart der Quellen leisten müsste. In AltS liegt $\phi(G_0)$ in zwei benachbarten Bigraden von $F_0[A^2,B^2]$, und $T(z)$ besteht aus den $\phi=D(z)^2\nu=(A_0^2+z^2B_0^2)\nu$ (**Charakteristik 2**) mit $\nu$ im Bigrad darunter. Zwei Scherwerte geben $A_0^2\nu=A_0^2\nu'$ und $z^2B_0^2\nu=z'^2B_0^2\nu'$, also $\nu=0$. Das ist die Trennung der beiden Bigrad-Lifts aus ZV §3.3. Ein Element im Schnitt braucht $\phi=D(z)^2D(z')^2\nu$, also drei benachbarte Bigrade in $\phi(G_0)$. FullS hat sie, verletzt aber (Br) (`badbasis=126` bei Grad 2); CopyY repariert (Br) nur am Scherwert 1 und verliert generisch ganz $W$.

**hergeleitet (Prosa)** — Kettenfamilie. `model_chain(kk,a,b)` setzt $kk$ AltS-Blöcke längs einer Antidiagonale aneinander: Schicht $j$ im Bigrad $(a+kk-j,b+j)$ ist erste Schicht des Blocks $j$ und zweite des Blocks $j-1$; jeder Block bekommt seine eigene Y-Kopie nach dem AltS-Muster. $kk=1$ ist AltS. Für $kk\ge2$ ist der Ω-Teil eine FullS-artige Familie mit drei oder mehr Schichten. Ergebnis (Block `kette`): Der rohe Brent-Test scheitert, `badbasis` ist 5 für (2;0,0), 15 für (2;1,0), 30 für (3;0,0). Außerdem fällt das generische Profil auf $s=0$, wie bei CopyY.

**hergeleitet (Prosa)** — Die verletzten Relationen haben eine feste Gestalt. Für (2;0,0) und das mittlere Monom $A_0^2B_0^2$ lautet eine:

$$(A_0p+B_0q)\,\zeta^{(0)}+(A_0p+B_0q)\,\zeta^{(1)}+B_1\,q\,\xi_2+A_2\,p\,\xi_1=0,$$

mit Zielwert $e_1\otimes\xi_2+e_2\otimes\xi_1\ne0$. Dabei sind $\xi_1,\xi_2$ die Spalten der mittleren Schicht zum Monom $A_0^2B_0^2$ mit Index 1 und 2, und $\zeta^{(0)},\zeta^{(1)}$ die Koszul-Spalten der beiden Blöcke zu den Basismonomen $A_0^2$ und $B_0^2$. Die linke Seite ist der Nullvektor: Die Ω-Teile der beiden Koszul-Summanden sind gleich und heben sich **in Charakteristik 2** auf, ebenso $B_1q\xi_2+A_2p\xi_1$ auf Ω, und die Y-Teile der beiden Blöcke heben sich im Modell gegeneinander auf. Nach (FB) verlangt (Br) aber für die linke Seite den Wert $0+0+e_1\otimes\xi_2+e_2\otimes\xi_1$, denn jeder Summand $(A_0p+B_0q)\zeta$ liegt nach §1 in $K_0$. Das ist die Normalenidentität (FN) für das mittlere Element, einmal über jeden der beiden Blöcke ausgewertet: Der Normalenwert $e_1\otimes\xi_2+e_2\otimes\xi_1$ müsste von beiden Blöcken zugleich getragen werden, und die beiden Träger heben sich in Charakteristik 2 auf.

**offen** — Das ist kein allgemeiner Ausschluss. Die Kette benutzt eine monomiale Y-Kopie je Block. Ein anders gebauter Y-Teil, in dem sich die Y-Anteile der beiden Blöcke nicht aufheben, ist durch meine Identitäten nicht ausgeschlossen. Ob es ihn gibt, ist dieselbe Frage wie Schritt S.

**hergeleitet (Prosa)** — Weitere Durchsicht ohne Treffer: PolyD für ungerade Grade 3 bis 23 (Verhältnis $\delta_T/(2v)$ unter 0,34), AltS bis (4,2) und (3,3) (höchstens 0,5, Grenzwert 3/4), die Ketten oben. Eine generische Familie mit $\delta_T>2v+h^*$ habe ich nicht.

## 6. Der offene Schritt genau

**offen** — Schritt S aus §0. In ausgeschriebener Form: Es gibt kein $\xi\ne0$ in $G_0\otimes K$ und keine Eingaben $\zeta_{ij},\zeta'_{ij}\in K^m$ ($i,j\in\{1,2\}$) mit

$$q_z\zeta_{ij}=\frac{C_i(z)C_j(z)}{D(z)}\phi(\xi)\oplus a_ia_j(q_{\rm raw}+zp)\xi|_Y,\qquad q_{z'}\zeta'_{ij}=\frac{C_i(z')C_j(z')}{D(z')}\phi(\xi)\oplus a_ia_j(q_{\rm raw}+z'p)\xi|_Y.$$

Äquivalent ist die Fassung ohne Scherparameter aus §3.5. Verfügbar sind (FB), T7, YI in der Form $W_{\rm out}(\alpha_i(w^2q_{\rm raw}\xi+w^1p\xi)|_Y)=e_i\otimes\xi+e_0\otimes L_i\xi$ für $\xi\in G_0$, (FN), (FE), (FP) und (FG).

**offen** — Drei Wege, S zu schließen, und wo jeder steht. (1) Über ZV3: Es genügt $T_0\subseteq P_i$ bis auf Kosten. Der Übergang kostet nach meiner Rechnung einmal $v$ je Scherwert (damit $a_i^2h$ in $H$ liegt) und Fehlerränge von $u_i$ auf $a_iT_0$ (wegen $\psi(a_i^2h)=u_i(a_ih)|_\Omega$, **Charakteristik 2**). Das gibt bestenfalls $2t\le N+2v+\dots$, und nach §2 reicht das nicht. (2) Über (FK): ein lineares Büschel notwendiger Bedingungen auf $G_0$ ohne konstanten Kernvektor. (3) Direkt: aus (FG) und den Y-Identitäten einen Vektor in $K_0$ mit nichttrivialem $W_{\rm out}$-Wert bauen, wie ihn die Kettenrechnung in §5 für die monomiale Y-Kopie zeigt.

**offen** — Stärkere Kandidaten, die die Rechnung in §4.3 ebenfalls stützt und die ich nicht herleiten kann: $W(z)\cap W(z')=0$ (gäbe $2s\le m$ und $931/192$) und $H(z)\cap H(z')=G_0\otimes K$. Für beide kenne ich außer (FE) und (FP) keinen Ansatz.

**offen** — Die Kappe $\delta_T\le2v+h^*$ selbst und Z2-2. S entscheidet sie nicht. Die Rechnung zeigt in jedem Fall die Zerlegung $\delta_T=\texttt{rkD2}+\texttt{h2}$: `rkD2` ist der Rang der verdrehten Koszul-Abbildung auf den Quadrat-Rückkehrern und höchstens $3t$, `h2` ist der Rest. Allgemein gilt $v\ge N-t$, weil $W/T$ in $H/E$ einbettet; mit $2t\le N$ wäre also $3t\le 3v$, und nach §2 genügt der Faktor 3. Der Rest `h2` ist aber nicht durch $h^*$ gedeckt: Bei CopyY generisch ist `h2` gleich $h^*$, bei PolyD(5), (9), (13), (17), (21) ist `h2` gleich 2, 6, 21, 20, 57 bei $h^*=0$. Dort hält die Kappe nur, weil $v$ groß ist. Eine Schranke für `h2` durch $v$ und $h^*$ habe ich nicht; das ist neben S der zweite fehlende Teil auf dem Weg zur Kappe.

## 7. Gescheiterte Ansätze

Diese Liste ist so geschrieben, dass sie nach `versuche/` übernommen werden kann. Ich lege dort selbst nichts ab, weil der Auftrag nur diesen Bericht und die Skripte als Zieldateien nennt.

**hergeleitet (Prosa)** — (V1) Kappe über die Filtration $J_k$. Die Abbildungen $\mathscr D^{(k)}/\mathscr D^{(k+1)}\to(J_k/J_{k+1})^2$ sind injektiv, geben aber nur $\delta_T\le2n$. Grund des Scheiterns: $v_{k+1}\le(k+1)v$ ist die beste allgemeine Schranke für die Schichten, die Kettenlänge ist unbeschränkt.

**hergeleitet (Prosa)** — (V2) Homogene Zeilen in $v$ allein ($t\le v$, $s\le cv$, $n\le cv$). Sie gäben im LP viel (§2, Anhang C), sind aber an einem festen Scherwert falsch (CopyY) und generisch ohne Ansatz. Grund: K35a liefert nur $v>0$, keine lineare Schranke.

**hergeleitet (Prosa)** — (V3) Gradargument allein. (FP) gibt Grade, aber ohne Büschel auf $G_0$ keine Dimension. Grund: Die Bedingung für $T_0$ hat den Pol von $1/D$; sie wird erst mit Hilfsunbekannten linear im Scherwert.

**hergeleitet (Prosa)** — (V4) S aus (FG) und den Brent-Atomen. Die bekannten $W_{\rm out}$-Werte der Vektoren $A_l\,p\zeta$, $B_l\,q\zeta$, $A_l\,q\zeta$, $B_l\,p\zeta$ für $\zeta\in\{\xi,L_i\xi,\zeta_{ij}\}$ haben als Ω-Teile paarweise verschiedene quartische Monome in $(A,B)$ mal $\nu$, außer den Koinzidenzen, die schon auf der Stufe von $E_0$ bekannt sind. Grund des Scheiterns: Die Hälften $p\zeta_{ij}$ und $q_{\rm raw}\zeta_{ij}$ sind einzeln nicht bestimmt, nur ihre Kombination $q_z\zeta_{ij}$.

**hergeleitet (Prosa)** — (V5) Gegenbeispiel durch Ketten von AltS-Blöcken. Grund des Scheiterns: roher Brent-Test, Relation in §5.

**hergeleitet (Prosa)** — (V6) Zählung in $F^\Omega$ statt im Eingaberaum. $H(z)\cong\{\chi\}$ ist Kern eines linearen Büschels in $\chi$, und zwei Scherwerte geben $2n-N_0\le|\Omega|$. Grund des Scheiterns: $|\Omega|$ ist von der Größe $r$, nicht $m$; die Zeile ist leer.

## 8. Lesestand und Grenzen

**übernommen (Quelle)** — Gelesen: `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `chatgpt-zweiv.md` und `chatgpt-zweiv-2.md` ganz mit Anhängen, `chatgpt-diagonalkern.md` §0–§3, `chatgpt-diagonalkern-2.md` §0–§3, `opus-gegenlesung-diagonalkern.md`, `opus-gegenlesung-ret.md`, `antigravity-diagonalkern-messung.md` in Auszügen. Für Fundstellen der Rahmenlemmata habe ich in diesen Dateien gesucht.

**übernommen (Quelle)** — Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`, `erkundung/char2-allgemein/openrouter/`. Eine Verzeichnisliste des Ordners `claude/` hat mir die Namen der dortigen `pruefung-*.md` gezeigt; geöffnet habe ich keine. `PROTOKOLL.md` habe ich nicht gelesen; die Leseliste des Auftrags nennt es nicht. Die Skripte der Antigravity-Messung habe ich nicht benutzt.

**hergeleitet (Prosa)** — Grenzen. Keine Subagenten, keine Fremdmodelle. Jeder Rechenblock lief unter einer Minute; der längste Gesamtlauf dauert knapp 50 Sekunden. Alle Ränge sind exakt, es gibt keine Gleitkommarechnung außer im LP-Löser der Quelle, dessen Ergebnis der Quellcode rational nachrechnet. Die Modelle sind symbolische Koeffizientenmodelle wie in ZV; sie sind keine Verfahren kleinen Rangs, und die Kontrollen betreffen nur die Familien CopyY, AltS, PolyD und die Ketten. Die Herleitungen in §3 sind Prosa und nicht formal; (FP) steht unter (G1), (G2). Fremden Code enthält dieser Bericht nicht; die Skripte bauen auf dem Code der Quellberichte im selben Repo auf. Ins Projektgedächtnis habe ich nichts geschrieben.

## Anhang A. Skripte und Aufrufe

```text
python3 -I -B fable-zweiv-generisch.py all
python3 -I -B fable-zweiv-lp.py
```

`fable-zweiv-generisch.py` braucht nur die Standardbibliothek. Einzelne Blöcke: `check`, `copyy`, `alts`, `polyd`, `zwei`, `kette`. `fable-zweiv-lp.py` braucht `sympy` und `scipy` wie der Quellcode und liest `../chatgpt-zweiv.md`. Beide Aufrufe erfolgen im Ordner `erkundung/char2-allgemein/claude/`.

Spalten der Profilzeilen: `n3`, `n4` sind $\dim J_3$, $\dim J_4$; `N0`, `t0` gehören zu $E_0$; `dnaked` ist die Dimension der nackten Diagonalrelationen auf $E^3$; `DK`, `kerFK`, `imFK` wie in ZV2; `rho` ist $\rho_J$ auf $H^3$, `hstar` ist $h^*$; `p` ist die Dimension der Quadrat-Rückkehrer $P=\{\tau\in E:a_1^2\tau,a_2^2\tau\in E\}$, `p2` die von $\{\tau\in P:a_i^2\tau\in P\}$, `pW` die von $P\cap W$; `rkD2` ist der Rang der verdrehten Koszul-Abbildung auf $P^3$, `D2inD` der Anteil ihres Bildes in $\mathscr D$, `h2=dnaked-rkD2`; `Hconst`, `Wconst` sind die $GF(2)$-Dimensionen der Eingaben von $H$ und $W$ mit allen Koordinaten in $GF(2)$ (nur für $k\ge2$).

## Anhang B. Rohausgabe von `fable-zweiv-generisch.py all`

```text
== block check
CopyY(1) raw Brent: brank=168 badbasis=0
CopyY(1) k=1 z=1 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
CopyY(2) raw Brent: brank=606 badbasis=0
CopyY(2) k=1 z=1 m=75 n=39 s=19 n3=9 n4=3 v=20 B=18 N=21 N0=21 t=6 t0=6 dT=17 dnaked=17 DK=17 kerFK=3 imFK=14 rho=98 hstar=0 p=6 p2=1 pW=6 rkD2=17 D2inD=17 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-23 2t-N=-9 2s-m=-37
   time 0.0s
AltS(1,1) raw Brent: brank=930 badbasis=0
AltS(1,1) k=1 z=1 m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
PolyD(3) raw Brent: brank=156 badbasis=0
PolyD(3) k=1 z=1 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
PolyD(5) raw Brent: brank=421 badbasis=0
PolyD(5) k=1 z=1 m=54 n=18 s=1 n3=0 n4=0 v=17 B=3 N=15 N0=15 t=0 t0=0 dT=2 dnaked=2 DK=2 kerFK=1 imFK=1 rho=53 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=2 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-32 2t-N=-15 2s-m=-52
   time 0.0s
FullS(2) raw Brent: brank=425 badbasis=126
FullS(2) k=1 z=1 m=75 n=39 s=19 n3=9 n4=3 v=20 B=18 N=21 N0=21 t=6 t0=6 dT=17 dnaked=17 DK=17 kerFK=3 imFK=14 rho=98 hstar=0 p=6 p2=1 pW=6 rkD2=17 D2inD=17 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-23 2t-N=-9 2s-m=-37
   time 0.0s
== block copyy
CopyY(1) raw Brent: brank=168 badbasis=0
CopyY(1) k=1 z=1 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
CopyY(1) k=1 z=0 m=20 n=6 s=0 n3=0 n4=0 v=6 B=0 N=6 N0=6 t=0 t0=0 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=18 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-12 2t-N=-6 2s-m=-20
   time 0.0s
CopyY(1) k=2 z=w(GF4) m=20 n=6 s=0 n3=0 n4=0 v=6 B=0 N=6 N0=6 t=0 t0=0 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=18 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=6 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-12 2t-N=-6 2s-m=-20
   time 0.0s
CopyY(1) k=3 z=u(GF8) m=20 n=6 s=0 n3=0 n4=0 v=6 B=0 N=6 N0=6 t=0 t0=0 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=18 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=6 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-12 2t-N=-6 2s-m=-20
   time 0.0s
CopyY(2) raw Brent: brank=606 badbasis=0
CopyY(2) k=1 z=1 m=75 n=39 s=19 n3=9 n4=3 v=20 B=18 N=21 N0=21 t=6 t0=6 dT=17 dnaked=17 DK=17 kerFK=3 imFK=14 rho=98 hstar=0 p=6 p2=1 pW=6 rkD2=17 D2inD=17 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-23 2t-N=-9 2s-m=-37
   time 0.0s
CopyY(2) k=1 z=0 m=75 n=21 s=0 n3=0 n4=0 v=21 B=0 N=21 N0=21 t=0 t0=0 dT=1 dnaked=1 DK=0 kerFK=0 imFK=0 rho=64 hstar=1 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=1 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-21 2s-m=-75
   time 0.0s
CopyY(2) k=2 z=w(GF4) m=75 n=21 s=0 n3=0 n4=0 v=21 B=0 N=21 N0=21 t=0 t0=0 dT=1 dnaked=1 DK=0 kerFK=0 imFK=0 rho=64 hstar=1 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=1 Hconst=21 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-21 2s-m=-75
   time 0.0s
CopyY(2) k=3 z=u(GF8) m=75 n=21 s=0 n3=0 n4=0 v=21 B=0 N=21 N0=21 t=0 t0=0 dT=1 dnaked=1 DK=0 kerFK=0 imFK=0 rho=64 hstar=1 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=1 Hconst=21 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-21 2s-m=-75
   time 0.0s
CopyY(3) raw Brent: brank=1656 badbasis=0
CopyY(3) k=1 z=1 m=210 n=119 s=69 n3=39 n4=19 v=50 B=63 N=56 N0=56 t=21 t0=21 dT=57 dnaked=57 DK=57 kerFK=17 imFK=40 rho=288 hstar=0 p=21 p2=6 pW=21 rkD2=57 D2inD=57 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-43 2t-N=-14 2s-m=-72
   time 0.0s
CopyY(3) k=1 z=0 m=210 n=56 s=0 n3=0 n4=0 v=56 B=0 N=56 N0=56 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=174 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-112 2t-N=-56 2s-m=-210
   time 0.0s
CopyY(3) k=2 z=w(GF4) m=210 n=56 s=0 n3=0 n4=0 v=56 B=0 N=56 N0=56 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=174 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=56 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-112 2t-N=-56 2s-m=-210
   time 0.1s
CopyY(3) k=3 z=u(GF8) m=210 n=56 s=0 n3=0 n4=0 v=56 B=0 N=56 N0=56 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=174 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=56 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-112 2t-N=-56 2s-m=-210
   time 0.1s
CopyY(5) raw Brent: brank=7728 badbasis=0
CopyY(5) k=1 z=1 m=1008 n=630 s=434 n3=294 n4=189 v=196 B=378 N=252 N0=252 t=126 t0=126 dT=322 dnaked=322 DK=322 kerFK=147 imFK=175 rho=1456 hstar=0 p=126 p2=56 pW=126 rkD2=322 D2inD=322 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-70 2t-N=0 2s-m=-140
   time 0.5s
CopyY(5) k=2 z=w(GF4) m=1008 n=252 s=0 n3=0 n4=0 v=252 B=0 N=252 N0=252 t=0 t0=0 dT=56 dnaked=56 DK=0 kerFK=0 imFK=0 rho=812 hstar=56 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=56 Hconst=252 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-504 2t-N=-252 2s-m=-1008
   time 0.5s
CopyY(7) raw Brent: brank=24912 badbasis=0
CopyY(7) k=1 z=1 m=3300 n=2178 s=1638 n3=1218 n4=882 v=540 B=1386 N=792 N0=792 t=462 t0=462 dT=1134 dnaked=1134 DK=1134 kerFK=630 imFK=504 rho=4896 hstar=0 p=462 p2=252 pW=462 rkD2=1134 D2inD=1134 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=False rest(DK<=2v)=False dT-2v-h*=54 2t-N=132 2s-m=-24
   time 3.0s
CopyY(7) k=2 z=w(GF4) m=3300 n=792 s=0 n3=0 n4=0 v=792 B=0 N=792 N0=792 t=0 t0=0 dT=252 dnaked=252 DK=0 kerFK=0 imFK=0 rho=2628 hstar=252 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=252 Hconst=792 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-1584 2t-N=-792 2s-m=-3300
   time 3.8s
CopyY(8) raw Brent: brank=40887 badbasis=0
CopyY(8) k=1 z=1 m=5445 n=3663 s=2838 n3=2178 n4=1638 v=825 B=2376 N=1287 N0=1287 t=792 t0=792 dT=1914 dnaked=1914 DK=1914 kerFK=1134 imFK=780 rho=8151 hstar=0 p=792 p2=462 pW=792 rkD2=1914 D2inD=1914 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=False rest(DK<=2v)=False dT-2v-h*=264 2t-N=297 2s-m=231
   time 7.1s
== block alts
AltS(0,0) raw Brent: brank=156 badbasis=0
AltS(0,0) k=1 z=1 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
AltS(0,0) k=1 z=0 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
AltS(0,0) k=2 z=w(GF4) m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=6 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
AltS(0,0) k=3 z=u(GF8) m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=6 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
AltS(1,0) raw Brent: brank=389 badbasis=0
AltS(1,0) k=1 z=1 m=51 n=24 s=9 n3=3 n4=0 v=15 B=9 N=15 N0=15 t=3 t0=3 dT=9 dnaked=9 DK=9 kerFK=0 imFK=9 rho=63 hstar=0 p=3 p2=0 pW=3 rkD2=9 D2inD=9 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-21 2t-N=-9 2s-m=-33
   time 0.0s
AltS(1,0) k=1 z=0 m=51 n=24 s=10 n3=6 n4=3 v=14 B=9 N=15 N0=15 t=3 t0=3 dT=9 dnaked=9 DK=8 kerFK=3 imFK=5 rho=63 hstar=1 p=3 p2=1 pW=3 rkD2=8 D2inD=8 h2=1 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-20 2t-N=-9 2s-m=-31
   time 0.0s
AltS(1,0) k=2 z=w(GF4) m=51 n=24 s=9 n3=3 n4=0 v=15 B=9 N=15 N0=15 t=3 t0=3 dT=9 dnaked=9 DK=9 kerFK=0 imFK=9 rho=63 hstar=0 p=3 p2=0 pW=3 rkD2=9 D2inD=9 h2=0 Hconst=15 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-21 2t-N=-9 2s-m=-33
   time 0.0s
AltS(1,0) k=3 z=u(GF8) m=51 n=24 s=9 n3=3 n4=0 v=15 B=9 N=15 N0=15 t=3 t0=3 dT=9 dnaked=9 DK=9 kerFK=0 imFK=9 rho=63 hstar=0 p=3 p2=0 pW=3 rkD2=9 D2inD=9 h2=0 Hconst=15 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-21 2t-N=-9 2s-m=-33
   time 0.0s
AltS(1,1) raw Brent: brank=930 badbasis=0
AltS(1,1) k=1 z=1 m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
AltS(1,1) k=1 z=0 m=126 n=63 s=30 n3=18 n4=9 v=33 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=24 kerFK=9 imFK=15 rho=162 hstar=3 p=9 p2=3 pW=9 rkD2=24 D2inD=24 h2=3 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-18 2s-m=-66
   time 0.0s
AltS(1,1) k=2 z=w(GF4) m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=36 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
AltS(1,1) k=3 z=u(GF8) m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=36 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
AltS(2,1) raw Brent: brank=1704 badbasis=0
AltS(2,1) k=1 z=1 m=234 n=120 s=54 n3=18 n4=0 v=66 B=54 N=66 N0=66 t=18 t0=18 dT=54 dnaked=54 DK=54 kerFK=3 imFK=51 rho=306 hstar=0 p=18 p2=0 pW=18 rkD2=54 D2inD=54 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-78 2t-N=-30 2s-m=-126
   time 0.0s
AltS(2,1) k=2 z=w(GF4) m=234 n=120 s=54 n3=18 n4=0 v=66 B=54 N=66 N0=66 t=18 t0=18 dT=54 dnaked=54 DK=54 kerFK=3 imFK=51 rho=306 hstar=0 p=18 p2=0 pW=18 rkD2=54 D2inD=54 h2=0 Hconst=66 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-78 2t-N=-30 2s-m=-126
   time 0.1s
AltS(2,2) raw Brent: brank=3096 badbasis=0
AltS(2,2) k=1 z=1 m=432 n=228 s=108 n3=36 n4=0 v=120 B=108 N=120 N0=120 t=36 t0=36 dT=108 dnaked=108 DK=108 kerFK=9 imFK=99 rho=576 hstar=0 p=36 p2=0 pW=36 rkD2=108 D2inD=108 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-132 2t-N=-48 2s-m=-216
   time 0.1s
AltS(2,2) k=2 z=w(GF4) m=432 n=228 s=108 n3=36 n4=0 v=120 B=108 N=120 N0=120 t=36 t0=36 dT=108 dnaked=108 DK=108 kerFK=9 imFK=99 rho=576 hstar=0 p=36 p2=0 pW=36 rkD2=108 D2inD=108 h2=0 Hconst=120 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-132 2t-N=-48 2s-m=-216
   time 0.1s
AltS(3,3) raw Brent: brank=7740 badbasis=0
AltS(3,3) k=1 z=1 m=1100 n=600 s=300 n3=100 n4=0 v=300 B=300 N=300 N0=300 t=100 t0=100 dT=300 dnaked=300 DK=300 kerFK=36 imFK=264 rho=1500 hstar=0 p=100 p2=0 pW=100 rkD2=300 D2inD=300 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-300 2t-N=-100 2s-m=-500
   time 0.3s
AltS(3,3) k=2 z=w(GF4) m=1100 n=600 s=300 n3=100 n4=0 v=300 B=300 N=300 N0=300 t=100 t0=100 dT=300 dnaked=300 DK=300 kerFK=36 imFK=264 rho=1500 hstar=0 p=100 p2=0 pW=100 rkD2=300 D2inD=300 h2=0 Hconst=300 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-300 2t-N=-100 2s-m=-500
   time 0.6s
AltS(4,2) raw Brent: brank=7122 badbasis=0
AltS(4,2) k=1 z=1 m=1008 n=546 s=270 n3=90 n4=0 v=276 B=270 N=276 N0=276 t=90 t0=90 dT=270 dnaked=270 DK=270 kerFK=30 imFK=240 rho=1368 hstar=0 p=90 p2=0 pW=90 rkD2=270 D2inD=270 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-282 2t-N=-96 2s-m=-468
   time 0.3s
== block polyd
PolyD(3) raw Brent: brank=156 badbasis=0
PolyD(3) k=1 z=1 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
PolyD(3) k=1 z=0 m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
PolyD(3) k=2 z=w(GF4) m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=6 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
PolyD(3) k=3 z=u(GF8) m=20 n=9 s=3 n3=1 n4=0 v=6 B=3 N=6 N0=6 t=1 t0=1 dT=3 dnaked=3 DK=3 kerFK=0 imFK=3 rho=24 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=0 Hconst=6 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-9 2t-N=-4 2s-m=-14
   time 0.0s
PolyD(5) raw Brent: brank=421 badbasis=0
PolyD(5) k=1 z=1 m=54 n=18 s=1 n3=0 n4=0 v=17 B=3 N=15 N0=15 t=0 t0=0 dT=2 dnaked=2 DK=2 kerFK=1 imFK=1 rho=53 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=2 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-32 2t-N=-15 2s-m=-52
   time 0.0s
PolyD(5) k=1 z=0 m=54 n=24 s=10 n3=6 n4=3 v=14 B=9 N=15 N0=15 t=3 t0=3 dT=8 dnaked=8 DK=8 kerFK=3 imFK=5 rho=62 hstar=0 p=3 p2=1 pW=3 rkD2=8 D2inD=8 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-20 2t-N=-9 2s-m=-34
   time 0.0s
PolyD(5) k=2 z=w(GF4) m=54 n=18 s=1 n3=0 n4=0 v=17 B=3 N=15 N0=15 t=0 t0=0 dT=2 dnaked=2 DK=2 kerFK=1 imFK=1 rho=53 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=2 Hconst=15 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-32 2t-N=-15 2s-m=-52
   time 0.0s
PolyD(5) k=3 z=u(GF8) m=54 n=18 s=1 n3=0 n4=0 v=17 B=3 N=15 N0=15 t=0 t0=0 dT=2 dnaked=2 DK=2 kerFK=1 imFK=1 rho=53 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=2 Hconst=15 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-32 2t-N=-15 2s-m=-52
   time 0.0s
PolyD(7) raw Brent: brank=1053 badbasis=0
PolyD(7) k=1 z=1 m=144 n=67 s=30 n3=18 n4=10 v=37 B=27 N=40 N0=40 t=9 t0=9 dT=24 dnaked=24 DK=24 kerFK=8 imFK=16 rho=171 hstar=0 p=9 p2=3 pW=9 rkD2=24 D2inD=24 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-50 2t-N=-22 2s-m=-84
   time 0.0s
PolyD(7) k=1 z=0 m=144 n=67 s=30 n3=18 n4=10 v=37 B=27 N=40 N0=40 t=9 t0=9 dT=24 dnaked=24 DK=24 kerFK=8 imFK=16 rho=171 hstar=0 p=9 p2=3 pW=9 rkD2=24 D2inD=24 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-50 2t-N=-22 2s-m=-84
   time 0.0s
PolyD(7) k=2 z=w(GF4) m=144 n=67 s=30 n3=18 n4=10 v=37 B=27 N=40 N0=40 t=9 t0=9 dT=24 dnaked=24 DK=24 kerFK=8 imFK=16 rho=171 hstar=0 p=9 p2=3 pW=9 rkD2=24 D2inD=24 h2=0 Hconst=40 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-50 2t-N=-22 2s-m=-84
   time 0.0s
PolyD(7) k=3 z=u(GF8) m=144 n=67 s=30 n3=18 n4=10 v=37 B=27 N=40 N0=40 t=9 t0=9 dT=24 dnaked=24 DK=24 kerFK=8 imFK=16 rho=171 hstar=0 p=9 p2=3 pW=9 rkD2=24 D2inD=24 h2=0 Hconst=40 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-50 2t-N=-22 2s-m=-84
   time 0.1s
PolyD(9) raw Brent: brank=1779 badbasis=0
PolyD(9) k=1 z=1 m=230 n=72 s=6 n3=1 n4=0 v=66 B=12 N=60 N0=60 t=1 t0=1 dT=9 dnaked=9 DK=9 kerFK=4 imFK=5 rho=210 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=6 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-123 2t-N=-58 2s-m=-218
   time 0.1s
PolyD(9) k=2 z=w(GF4) m=230 n=72 s=6 n3=1 n4=0 v=66 B=12 N=60 N0=60 t=1 t0=1 dT=9 dnaked=9 DK=9 kerFK=4 imFK=5 rho=210 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=6 Hconst=60 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-123 2t-N=-58 2s-m=-218
   time 0.1s
PolyD(11) raw Brent: brank=2977 badbasis=0
PolyD(11) k=1 z=1 m=408 n=168 s=61 n3=27 n4=6 v=107 B=60 N=108 N0=108 t=18 t0=18 dT=53 dnaked=53 DK=53 kerFK=10 imFK=43 rho=443 hstar=0 p=18 p2=1 pW=18 rkD2=53 D2inD=53 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-161 2t-N=-72 2s-m=-286
   time 0.2s
PolyD(11) k=2 z=w(GF4) m=408 n=168 s=61 n3=27 n4=6 v=107 B=60 N=108 N0=108 t=18 t0=18 dT=53 dnaked=53 DK=53 kerFK=10 imFK=43 rho=443 hstar=0 p=18 p2=1 pW=18 rkD2=53 D2inD=53 h2=0 Hconst=108 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-161 2t-N=-72 2s-m=-286
   time 0.3s
PolyD(13) raw Brent: brank=4632 badbasis=0
PolyD(13) k=1 z=1 m=609 n=187 s=9 n3=0 n4=0 v=178 B=30 N=157 N0=157 t=0 t0=0 dT=21 dnaked=21 DK=21 kerFK=9 imFK=12 rho=552 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=21 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-335 2t-N=-157 2s-m=-591
   time 0.3s
PolyD(13) k=2 z=w(GF4) m=609 n=187 s=9 n3=0 n4=0 v=178 B=30 N=157 N0=157 t=0 t0=0 dT=21 dnaked=21 DK=21 kerFK=9 imFK=12 rho=552 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=21 Hconst=157 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-335 2t-N=-157 2s-m=-591
   time 0.6s
PolyD(15) raw Brent: brank=7740 badbasis=0
PolyD(15) k=1 z=1 m=1088 n=489 s=231 n3=157 n4=108 v=258 B=201 N=288 N0=288 t=67 t0=67 dT=171 dnaked=171 DK=171 kerFK=72 imFK=99 rho=1236 hstar=0 p=67 p2=30 pW=67 rkD2=171 D2inD=171 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-345 2t-N=-154 2s-m=-626
   time 0.6s
PolyD(15) k=2 z=w(GF4) m=1088 n=489 s=231 n3=157 n4=108 v=258 B=201 N=288 N0=288 t=67 t0=67 dT=171 dnaked=171 DK=171 kerFK=72 imFK=99 rho=1236 hstar=0 p=67 p2=30 pW=67 rkD2=171 D2inD=171 h2=0 Hconst=288 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-345 2t-N=-154 2s-m=-626
   time 1.0s
PolyD(17) raw Brent: brank=10147 badbasis=0
PolyD(17) k=1 z=1 m=1314 n=378 s=28 n3=6 n4=0 v=350 B=48 N=330 N0=330 t=6 t0=6 dT=38 dnaked=38 DK=38 kerFK=16 imFK=22 rho=1106 hstar=0 p=6 p2=0 pW=6 rkD2=18 D2inD=18 h2=20 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-662 2t-N=-318 2s-m=-1258
   time 0.7s
PolyD(19) raw Brent: brank=13101 badbasis=0
PolyD(19) k=1 z=1 m=1800 n=694 s=240 n3=108 n4=28 v=454 B=234 N=460 N0=460 t=72 t0=72 dT=210 dnaked=210 DK=210 kerFK=38 imFK=172 rho=1842 hstar=0 p=72 p2=6 pW=72 rkD2=210 D2inD=210 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-698 2t-N=-316 2s-m=-1320
   time 1.2s
PolyD(21) raw Brent: brank=16491 badbasis=0
PolyD(21) k=1 z=1 m=2162 n=624 s=27 n3=1 n4=0 v=597 B=84 N=540 N0=540 t=1 t0=1 dT=60 dnaked=60 DK=60 kerFK=25 imFK=35 rho=1845 hstar=0 p=1 p2=0 pW=1 rkD2=3 D2inD=3 h2=57 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-1134 2t-N=-538 2s-m=-2108
   time 1.7s
PolyD(23) raw Brent: brank=22525 badbasis=0
PolyD(23) k=1 z=1 m=3168 n=1332 s=577 n3=363 n4=222 v=755 B=516 N=816 N0=816 t=168 t0=168 dT=443 dnaked=443 DK=443 kerFK=164 imFK=279 rho=3419 hstar=0 p=168 p2=61 pW=168 rkD2=443 D2inD=443 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-1067 2t-N=-480 2s-m=-2014
   time 3.0s
== block zwei
CopyY(2) k=3 z=2 z'=4 m=75 N0=21 H:21,21,cap=21 E:21,21,cap=21 E0:21,21,cap=21 W:0,0,cap=0 J3:0,0,cap=0 T:0,0,cap=0 T0:0,0,cap=0 P:0,0,cap=0
CopyY(2) k=4 z=2 z'=4 m=75 N0=21 H:21,21,cap=21 E:21,21,cap=21 E0:21,21,cap=21 W:0,0,cap=0 J3:0,0,cap=0 T:0,0,cap=0 T0:0,0,cap=0 P:0,0,cap=0
CopyY(3) k=3 z=2 z'=4 m=210 N0=56 H:56,56,cap=56 E:56,56,cap=56 E0:56,56,cap=56 W:0,0,cap=0 J3:0,0,cap=0 T:0,0,cap=0 T0:0,0,cap=0 P:0,0,cap=0
CopyY(3) k=4 z=2 z'=4 m=210 N0=56 H:56,56,cap=56 E:56,56,cap=56 E0:56,56,cap=56 W:0,0,cap=0 J3:0,0,cap=0 T:0,0,cap=0 T0:0,0,cap=0 P:0,0,cap=0
AltS(1,1) k=3 z=2 z'=4 m=126 N0=36 H:63,63,cap=36 E:36,36,cap=36 E0:36,36,cap=36 W:27,27,cap=0 J3:9,9,cap=0 T:9,9,cap=0 T0:9,9,cap=0 P:9,9,cap=0
AltS(1,1) k=4 z=2 z'=4 m=126 N0=36 H:63,63,cap=36 E:36,36,cap=36 E0:36,36,cap=36 W:27,27,cap=0 J3:9,9,cap=0 T:9,9,cap=0 T0:9,9,cap=0 P:9,9,cap=0
AltS(2,1) k=3 z=2 z'=4 m=234 N0=66 H:120,120,cap=66 E:66,66,cap=66 E0:66,66,cap=66 W:54,54,cap=0 J3:18,18,cap=0 T:18,18,cap=0 T0:18,18,cap=0 P:18,18,cap=0
AltS(2,1) k=4 z=2 z'=4 m=234 N0=66 H:120,120,cap=66 E:66,66,cap=66 E0:66,66,cap=66 W:54,54,cap=0 J3:18,18,cap=0 T:18,18,cap=0 T0:18,18,cap=0 P:18,18,cap=0
AltS(3,3) k=3 z=2 z'=4 m=1100 N0=300 H:600,600,cap=300 E:300,300,cap=300 E0:300,300,cap=300 W:300,300,cap=0 J3:100,100,cap=0 T:100,100,cap=0 T0:100,100,cap=0 P:100,100,cap=0
AltS(3,3) k=4 z=2 z'=4 m=1100 N0=300 H:600,600,cap=300 E:300,300,cap=300 E0:300,300,cap=300 W:300,300,cap=0 J3:100,100,cap=0 T:100,100,cap=0 T0:100,100,cap=0 P:100,100,cap=0
PolyD(7) k=3 z=2 z'=4 m=144 N0=40 H:67,67,cap=40 E:40,40,cap=40 E0:40,40,cap=40 W:30,30,cap=0 J3:18,18,cap=0 T:9,9,cap=0 T0:9,9,cap=0 P:9,9,cap=0
PolyD(7) k=4 z=2 z'=4 m=144 N0=40 H:67,67,cap=40 E:40,40,cap=40 E0:40,40,cap=40 W:30,30,cap=0 J3:18,18,cap=0 T:9,9,cap=0 T0:9,9,cap=0 P:9,9,cap=0
PolyD(11) k=3 z=2 z'=4 m=408 N0=108 H:168,168,cap=108 E:108,108,cap=108 E0:108,108,cap=108 W:61,61,cap=0 J3:27,27,cap=0 T:18,18,cap=0 T0:18,18,cap=0 P:18,18,cap=0
PolyD(11) k=4 z=2 z'=4 m=408 N0=108 H:168,168,cap=108 E:108,108,cap=108 E0:108,108,cap=108 W:61,61,cap=0 J3:27,27,cap=0 T:18,18,cap=0 T0:18,18,cap=0 P:18,18,cap=0
PolyD(15) k=3 z=2 z'=4 m=1088 N0=288 H:489,489,cap=288 E:288,288,cap=288 E0:288,288,cap=288 W:231,231,cap=0 J3:157,157,cap=0 T:67,67,cap=0 T0:67,67,cap=0 P:67,67,cap=0
PolyD(15) k=4 z=2 z'=4 m=1088 N0=288 H:489,489,cap=288 E:288,288,cap=288 E0:288,288,cap=288 W:231,231,cap=0 J3:157,157,cap=0 T:67,67,cap=0 T0:67,67,cap=0 P:67,67,cap=0
CopyY(2) k=2 z=1 z'=2 m=75 N0=21 H:39,21,cap=21 E:21,21,cap=21 E0:21,21,cap=21 W:19,0,cap=0 J3:9,0,cap=0 T:6,0,cap=0 T0:6,0,cap=0 P:6,0,cap=0
CopyY(3) k=2 z=1 z'=2 m=210 N0=56 H:119,56,cap=56 E:56,56,cap=56 E0:56,56,cap=56 W:69,0,cap=0 J3:39,0,cap=0 T:21,0,cap=0 T0:21,0,cap=0 P:21,0,cap=0
AltS(1,1) k=2 z=1 z'=2 m=126 N0=36 H:63,63,cap=36 E:36,36,cap=36 E0:36,36,cap=36 W:27,27,cap=0 J3:9,9,cap=0 T:9,9,cap=0 T0:9,9,cap=0 P:9,9,cap=0
== block kette
Chain(1;1,1) raw Brent: brank=930 badbasis=0
Chain(1;1,1) k=1 z=1 m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
Chain(1;1,1) k=1 z=0 m=126 n=63 s=30 n3=18 n4=9 v=33 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=24 kerFK=9 imFK=15 rho=162 hstar=3 p=9 p2=3 pW=9 rkD2=24 D2inD=24 h2=3 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-18 2s-m=-66
   time 0.0s
Chain(1;1,1) k=2 z=w(GF4) m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=36 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
Chain(1;1,1) k=3 z=u(GF8) m=126 n=63 s=27 n3=9 n4=0 v=36 B=27 N=36 N0=36 t=9 t0=9 dT=27 dnaked=27 DK=27 kerFK=1 imFK=26 rho=162 hstar=0 p=9 p2=0 pW=9 rkD2=27 D2inD=27 h2=0 Hconst=36 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-45 2t-N=-18 2s-m=-72
   time 0.0s
Chain(2;0,0) raw Brent: brank=637 badbasis=5
Chain(2;0,0) k=1 z=1 m=75 n=21 s=0 n3=0 n4=0 v=21 B=0 N=21 N0=21 t=0 t0=0 dT=1 dnaked=1 DK=0 kerFK=0 imFK=0 rho=64 hstar=1 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=1 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-21 2s-m=-75
   time 0.0s
Chain(2;0,0) k=1 z=0 m=75 n=30 s=10 n3=6 n4=3 v=20 B=9 N=21 N0=21 t=3 t0=3 dT=9 dnaked=9 DK=8 kerFK=3 imFK=5 rho=81 hstar=1 p=3 p2=1 pW=3 rkD2=8 D2inD=8 h2=1 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-32 2t-N=-15 2s-m=-55
   time 0.0s
Chain(2;0,0) k=2 z=w(GF4) m=75 n=21 s=0 n3=0 n4=0 v=21 B=0 N=21 N0=21 t=0 t0=0 dT=1 dnaked=1 DK=0 kerFK=0 imFK=0 rho=64 hstar=1 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=1 Hconst=21 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-21 2s-m=-75
   time 0.0s
Chain(2;0,0) k=3 z=u(GF8) m=75 n=21 s=0 n3=0 n4=0 v=21 B=0 N=21 N0=21 t=0 t0=0 dT=1 dnaked=1 DK=0 kerFK=0 imFK=0 rho=64 hstar=1 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=1 Hconst=21 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=-21 2s-m=-75
   time 0.0s
   relation: A0*p(S0[A0^2;w1]) + A0*p(S1[B0^2;w0]) + B0*q(S0[A0^2;w1]) + B0*q(S1[B0^2;w0]) + B1*q(L1[A0^2B0^2;2]) + A2*p(L1[A0^2B0^2;1])
   target:   e1(x)L1[A0^2B0^2;2] + e2(x)L1[A0^2B0^2;1]
   relation: B0*q(L1[A1^2B1^2;2]) + A1*p(S0[A1^2;w1]) + A1*p(S1[B1^2;w0]) + B1*q(S0[A1^2;w1]) + B1*q(S1[B1^2;w0]) + A2*p(L1[A1^2B1^2;0])
   target:   e0(x)L1[A1^2B1^2;2] + e2(x)L1[A1^2B1^2;0]
Chain(2;1,0) raw Brent: brank=1413 badbasis=15
Chain(2;1,0) k=1 z=1 m=168 n=46 s=0 n3=0 n4=0 v=46 B=0 N=46 N0=46 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=144 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-92 2t-N=-46 2s-m=-168
   time 0.0s
Chain(2;1,0) k=1 z=0 m=168 n=64 s=21 n3=15 n4=10 v=43 B=18 N=46 N0=46 t=6 t0=6 dT=21 dnaked=21 DK=15 kerFK=8 imFK=7 rho=177 hstar=6 p=6 p2=3 pW=6 rkD2=15 D2inD=15 h2=6 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-71 2t-N=-34 2s-m=-126
   time 0.0s
Chain(2;1,0) k=2 z=w(GF4) m=168 n=46 s=0 n3=0 n4=0 v=46 B=0 N=46 N0=46 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=144 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=46 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-92 2t-N=-46 2s-m=-168
   time 0.0s
Chain(2;1,0) k=3 z=u(GF8) m=168 n=46 s=0 n3=0 n4=0 v=46 B=0 N=46 N0=46 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=144 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=46 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-92 2t-N=-46 2s-m=-168
   time 0.1s
   relation: B0*q(L1[A1^2A2^2B1^2;2]) + A1*p(S0[A1^2A2^2;w1]) + A1*p(S1[A2^2B1^2;w0]) + B1*q(S0[A1^2A2^2;w1]) + B1*q(S1[A2^2B1^2;w0]) + A2*p(L1[A1^2A2^2B1^2;0])
   target:   e0(x)L1[A1^2A2^2B1^2;2] + e2(x)L1[A1^2A2^2B1^2;0]
   relation: B0*q(L1[A1^4B1^2;2]) + A1*p(S0[A1^4;w1]) + A1*p(S1[A1^2B1^2;w0]) + B1*q(S0[A1^4;w1]) + B1*q(S1[A1^2B1^2;w0]) + A2*p(L1[A1^4B1^2;0])
   target:   e0(x)L1[A1^4B1^2;2] + e2(x)L1[A1^4B1^2;0]
Chain(3;0,0) raw Brent: brank=1848 badbasis=30
Chain(3;0,0) k=1 z=1 m=210 n=56 s=0 n3=0 n4=0 v=56 B=0 N=56 N0=56 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=174 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-112 2t-N=-56 2s-m=-210
   time 0.0s
Chain(3;0,0) k=1 z=0 m=210 n=74 s=21 n3=15 n4=10 v=53 B=18 N=56 N0=56 t=6 t0=6 dT=21 dnaked=21 DK=15 kerFK=8 imFK=7 rho=207 hstar=6 p=6 p2=3 pW=6 rkD2=15 D2inD=15 h2=6 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-91 2t-N=-44 2s-m=-168
   time 0.0s
Chain(3;0,0) k=2 z=w(GF4) m=210 n=56 s=0 n3=0 n4=0 v=56 B=0 N=56 N0=56 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=174 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=56 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-112 2t-N=-56 2s-m=-210
   time 0.1s
Chain(3;0,0) k=3 z=u(GF8) m=210 n=56 s=0 n3=0 n4=0 v=56 B=0 N=56 N0=56 t=0 t0=0 dT=6 dnaked=6 DK=0 kerFK=0 imFK=0 rho=174 hstar=6 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=6 Hconst=56 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-112 2t-N=-56 2s-m=-210
   time 0.1s
   relation: B0*q(L1[A1^4B1^2;2]) + A1*p(S0[A1^4;w1]) + A1*p(S1[A1^2B1^2;w0]) + B1*q(S0[A1^4;w1]) + B1*q(S1[A1^2B1^2;w0]) + A2*p(L1[A1^4B1^2;0])
   target:   e0(x)L1[A1^4B1^2;2] + e2(x)L1[A1^4B1^2;0]
   relation: A0*p(S0[A0^2A1^2;w1]) + A0*p(S1[A1^2B0^2;w0]) + B0*q(S0[A0^2A1^2;w1]) + B0*q(S1[A1^2B0^2;w0]) + B1*q(L1[A0^2A1^2B0^2;2]) + A2*p(L1[A0^2A1^2B0^2;1])
   target:   e1(x)L1[A0^2A1^2B0^2;2] + e2(x)L1[A0^2A1^2B0^2;1]
total time 48.6s
```

## Anhang C. Rohausgabe von `fable-zweiv-lp.py`

```text
sources: LP code of chatgpt-zweiv.md appendix A; target 606/125 = 4.848000, 63/13 = 4.846154
GA         base: x/m >= 27/122, r/m >= 591/122 = 4.844262
GA+DK+RET  base: x/m >= 3/13, r/m >= 63/13 = 4.846154
extra row              | GA                                 | GA+DK+RET                         
dT<=2v+h               | 606/125    4.848000 >=target       | 606/125    4.848000 >=target      
dT<=3v+h               | 606/125    4.848000 >=target       | 606/125    4.848000 >=target      
dT<=4v+h               | 606/125    4.848000 >=target       | 606/125    4.848000 >=target      
dT<=8v+h               | 1299/268   4.847015 <target        | 1299/268   4.847015 <target       
dT<=2v+h+R+nu          | 732/151    4.847682 <target        | 732/151    4.847682 <target       
dT<=2v+h+t/2           | 412/85     4.847059 <target        | 412/85     4.847059 <target       
dT<=2v+h+t             | 63/13      4.846154 <target        | 63/13      4.846154 <target       
dT<=2v+h+B/4           | 63/13      4.846154 <target        | 63/13      4.846154 <target       
2t<=N                  | 165/34     4.852941 >=target       | 165/34     4.852941 >=target      
2t<=N+2R               | 1392/287   4.850174 >=target       | 1392/287   4.850174 >=target      
2t<=N+3R-EE            | 1911/394   4.850254 >=target       | 1911/394   4.850254 >=target      
2t<=N+2R+v             | 354/73     4.849315 >=target       | 354/73     4.849315 >=target      
2t<=N+2R+nu+qY+h       | 1944/401   4.847880 <target        | 1944/401   4.847880 <target       
2t<=N+2R+v+nu+qY+h     | 1944/401   4.847880 <target        | 1944/401   4.847880 <target       
2t<=N+2R+2v            | 223/46     4.847826 <target        | 223/46     4.847826 <target       
2t<=N+3R               | 4227/872   4.847477 <target        | 4227/872   4.847477 <target       
2t<=N+2R+2nu           | 1944/401   4.847880 <target        | 1944/401   4.847880 <target       
2s<=m                  | 931/192    4.848958 >=target       | 931/192    4.848958 >=target      
2s<=m+v                | 223/46     4.847826 <target        | 223/46     4.847826 <target       
2s<=m+2R+2nu           | 5293/1092  4.847070 <target        | 4091/844   4.847156 <target       
2n-N<=m                | 2103/434   4.845622 <target        | 1483/306   4.846405 <target       
t<=v                   | 165/34     4.852941 >=target       | 165/34     4.852941 >=target      
s<=3v/2                | 243/50     4.860000 >=target       | 243/50     4.860000 >=target      
s<=3v                  | 301/62     4.854839 >=target       | 301/62     4.854839 >=target      
n<=4v                  | 301/62     4.854839 >=target       | 301/62     4.854839 >=target      
N<=2v                  | 165/34     4.852941 >=target       | 165/34     4.852941 >=target      
dual certificate for GA + row 2t<=N+2R:
all ['2t<=N+2R'] objective= 72/287 r/m= 1392/287
primal {'x': '72/287', 'g': '12/287', 'd': '30/287', 'n': '171/287', 's': '171/287', 't': '54/287', 'B': '117/287', 'R': '27/287', 'EE': '30/287', 'eps': '72/287', 'sig': '72/287', 'dT': '9/41', 'kap': '39/287', 'u': '12/41', 'dO': '30/287', 'q': '6/41', 'us': '72/287', 'DS': '156/287', 'aS': '27/287', 'L': '171/287', 'eO': '30/287', 'tl': '6/41', 'p': '6/41', 'aU': '30/287'}
tight ['s-t-B', 'EE-d', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2t<=N+2R']
dual denominator 1148 eq {'DIM1': 380, 'DIM2': 96, 'n=s+v': -250, 'ell': -255} subtract {'s-t-B': 550, 'EE-d': 30, 'B+R-eps-sig': 245, 'eps-g-2d': 245, 'nu+sig-g-2d': 210, 'R43': 10, 'kap+2t-B-EE': 30, 'q-g-d': 630, 'us+nu-d-q': 85, 'sig-d-p': 35, 'p-q': 35, 'DS-u-d-q': 255, 'R-aS': 170, 'N0': 85, '2t<=N+2R': 250} nonneg {'v': 130, 'e': 2200, 'h': 860, 'ell': 255}
dual certificate for GA + row 2s<=m:
all ['2s<=m'] objective= 47/192 r/m= 931/192
primal {'x': '47/192', 'v': '11/192', 'g': '1/48', 'd': '1/12', 'n': '107/192', 's': '1/2', 't': '1/8', 'B': '3/8', 'eps': '3/16', 'sig': '3/16', 'dT': '1/4', 'kap': '1/8', 'u': '5/24', 'dO': '1/12', 'q': '5/48', 'us': '3/16', 'DS': '19/48', 'L': '27/32', 'tl': '5/48', 'p': '5/48', 'aU': '1/12'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2s<=m']
dual denominator 576 eq {'DIM1': 125, 'DIM2': 47, 'n=s+v': -125, 'ell0': -180} subtract {'s-t-B': 75, 'EE-2R': 45, 'B+R-eps-sig': 60, 'nu+sig-g-2d': 60, 'R43': 15, 'kap+2t-B-EE': 45, 'dO-d': 300, 'q-g-d': 420, 'us+nu-d-q': 240, 'DS-u-us-ell0': 180, 'N0': 60, 'tl-dO-g': 60, 'eps-dO-tl': 60, '2s<=m': 75} nonneg {'e': 1080, 'h': 360, 'R': 30, 'nu': 60, 'aS': 120}
```
