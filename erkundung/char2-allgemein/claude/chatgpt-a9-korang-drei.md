Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, Charakteristik 2: Korang drei – Lokalisierung, Fehlerträger und gemeinsame Kapazität

**Gelesener Commit von main:** [`19ee1c6b76087fd0e920d49bcb4acfd2f5460602`](https://github.com/Justus42/matmul-rank-n2m/commit/19ee1c6b76087fd0e920d49bcb4acfd2f5460602).

**hergeleitet (Prosa)** — Die Modulo-Identität des Begleitchats trägt, aber ihre Interpretation als Lokalisierung mit höchstens ein oder zwei fehlerhaften Geraden braucht eine zusätzliche Inzidenzvoraussetzung: Bei einer Defektwurzel sind mindestens neun beziehungsweise acht Geraden für (3,10) beziehungsweise (3,9) tatsächlich lokalisiert, andernfalls gilt die entsprechende Schranke nur unter den nichtdefekten Geraden. Die gemeinsame Fehlerraumgeometrie, der Produktrang und die kubische Unisolvenz liefern weitere Bedingungen, insbesondere höchstens drei volle Bildblöcke, sämtlich kollinear, sowie höchstens einen gemeinsamen vollen Bildblock zweier verschiedener Korang-drei-Klassen. **offen** — Die klassenübergreifende Abrechnung reicht nicht zum vollständigen Ausschluss; der noch fehlende lokale/globale Kopplungsschritt wird in §4 präzisiert, ohne andere Koränge anzugreifen.

## 0. Lesestand, Rahmen und Notation

**übernommen (Quelle)** — Positivliste auf dem genannten Commit (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-korang-drei.md` | ganz |
| — | `CLAUDE.md` (Repo-Wurzel) | ganz |
| KV | `claude/chatgpt-a9-korang-vier.md` | ganz |
| OKV | `claude/opus-gegenlesung-a9-korang-vier.md` | ganz, auch Anhang |
| PR | `claude/chatgpt-a9-profile.md` | §§1–4, mit §0 für Notation |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§0–6 |

**hergeleitet (Prosa)** — Die ersten Abrufe von KV/OKV und DQ waren in der gemeinsamen Ausgabe teilweise abgeschnitten; die fehlenden Abschnitte wurden gezielt erneut abgerufen. Keine gesperrte Datei geöffnet, keine Repository-Änderung, kein Lean, keine Feldsuche, kein Fremdmodell, kein Subagent. Frühere Gesprächsinhalte waren automatisch eingeblendet; die Eingänge dieser Rechnung sind aus der Positivliste entnommen. Die besondere Lieferform (Justus legt die Datei ab) hat Vorrang vor den allgemeinen Commit-/PR-Anweisungen in CLAUDE.md. Die Herleitungen sind konditional auf den gemeinsamen SC/FE-Rahmen und die übernommenen Spektralidentitäten.

**übernommen (Quelle)** — KV §0, PR §0, DQ (C2)–(C8): Charakteristik 2; $V=\bigoplus_P X_P$, $\dim V=17$, $W=F^3\otimes F^3$, $\dim W=9$, $X_P=P^2\otimes G_P$, $P_0=1$, $d_P=\dim G_P\in\{1,2\}$, $G_P\subseteq(P^{[2]})^\perp$. Hier ist $P^2=P\otimes P$, dagegen $P^{[2]}$ das koordinatenweise Quadrat. $V$ ist der Kern der Diagonalkontraktion im symmetrischen Tensorraum (DQ C7). Es gelten

\[
 \pi_0:V\twoheadrightarrow W,\quad V_\infty=\ker\pi_0,\quad
 B=(\pi_0,\pi_0T,\pi_0N),\quad D=\ker B=Fk.
\]

$T,N$ sind blocktreu. Für eine Linearform $l$ auf dem Punktraum sei $A_l=\sum_P l(P)\operatorname{pr}_P$; $\pi_l=\pi_0A_l$ und $A_l$ kommutiert mit $T,N$. Die 34 Y-Stellen bilden eine Eigenbasis $(z_s,\beta_s z_s)$ der Begleitmatrix. Für die zehn Ω-Geraden $L$ gelten $a_{L,0}=1$, $a_L,b_L$ unabhängig, $\lambda_L\ne0$, $\nu_L=n_L^{[2]}$ mit Normaler $n_L$; die zehn Normalen sind kubisch unisolvent. In den folgenden Formeln ist der Index L teilweise unterdrückt:

\[
 q=\lambda a\otimes\nu,\quad p=\lambda b\otimes\nu,\quad
 (z,Tz,Nz)=\lambda(a^2,a\otimes b+b\otimes a,b^2)\otimes\nu.
\]

Diese Rohpfadform stammt aus DQ (C2)/(C8), nicht aus (C21); $a_0=1$ folgt aus $q=\pi_0z$ und $z=a\otimes q$ (Korrektur OKV §1). $U'=\langle(q_L,p_L)\rangle$ hat Dimension sieben. Für die Lifts $v_L,\hat z_L$ gelten $Bv_L=(0,q_L,p_L)$, $B\hat z_L=(q_L,p_L,0)$.

**übernommen (Quelle)** — PR (E1)/(E2), (P1)/(P2), (A2), KV/OKV: Schreibe $M(x)=x^2I+xT+N$, $E_\beta=\ker M(\beta)$, $m_\beta=\dim E_\beta$, $H_\beta=(\operatorname{im}\pi_0M(\beta))^\perp$, $\delta_\beta=\dim H_\beta$. $\sum\delta_\beta=11$, $m_\beta=3\delta_\beta+\varepsilon_\beta$, $\varepsilon_\beta\ge0$, $\sum\varepsilon_\beta=1$. Für die Klassen dieses Auftrags ist $\delta_\beta=3$, $m_\beta=9+\varepsilon_\beta$ und $\varepsilon_\beta\in\{0,1\}$. Die Definitionen und alle neuen Zahlenabschätzungen unten beziehen sich ausschließlich auf diese Klassen. $\mathcal K_\beta=\langle\beta v_L+\hat z_L\rangle+D$ hat Dimension acht und $\dim(\mathcal K_\beta\cap E_\beta)=m_\beta-3$ nach (A2).

## 1. Teilfrage 1: genaue Lokalisierung modulo Q

### 1.1 Identität, Fehlerraum, Fernpunkt

**hergeleitet (Prosa)** — Setze für einen festen Wert $\beta$

\[
 I_\beta=\operatorname{im}M(\beta),\qquad
 Q_\beta=M(\beta)\mathcal K_\beta,
 \qquad q_\beta=\dim Q_\beta=11-m_\beta.
\]

Damit $\dim I_\beta=17-m_\beta$, $\operatorname{rk}\pi_0M(\beta)=6$. Aus (F8) bzw. PR §1 folgt $Q_\beta\subseteq I_\beta\cap V_\infty$; die Dimension der rechten Seite ist $(17-m_\beta)-6=11-m_\beta=q_\beta$. Also exakt

\[
 \boxed{Q_\beta=I_\beta\cap V_\infty.}\tag{KD1}
\]

Der Fehlerraum ist nicht bloß ein beliebiger Raum derselben Dimension. Für (3,9) gelten $(\dim I_\beta,q_\beta)=(8,2)$, für (3,10) $(7,1)$.

**hergeleitet (Prosa)** — Für jede Ω-Gerade sei $R_L=\beta a_L+b_L\ne0$, $t_L=\beta+b_{L,0}=R_{L,0}$ und $h_L=M(\beta)z_L$. Aus dem Rohpfad folgt

\[
 h_L=\lambda_L R_L^2\otimes\nu_L\ne0.\tag{KD2}
\]

**Charakteristik 2:** Das Plus in $M$, $R$ und den gemischten Pfadtermen ist hier wesentlich. Mit $c_{L,i}=b_{L,i}+a_{L,i}b_{L,0}$ gilt (KV5) und damit

\[
 (A_i-a_{L,i}I)z_L+c_{L,i}v_L\in D,\qquad
 z_L+t_Lv_L\in\mathcal K_\beta.
\]

Da $D\subseteq\mathcal K_\beta$, folgt $t_L(A_i-a_{L,i}I)z_L+c_{L,i}z_L\in\mathcal K_\beta$. Mit Blocktreue erhält man wie vorgeschlagen

\[
 (t_L A_i+R_{L,i}I)h_L\in Q_\beta\quad(i=1,2).\tag{KD3}
\]

**Charakteristik 2:** Hier vereinfacht sich $c_{L,i}+t_La_{L,i}=R_{L,i}$. Die Rechnung setzt weder $c_{L,i}\ne0$ noch $t_L\ne0$ voraus. Es gibt auch eine direkte Kontrolle: $\pi_l h_L=\lambda_L l(R_L)R_L\otimes\nu_L$; daher liegt $A_l h_L$ für $l(R_L)=0$ in $I_\beta\cap V_\infty=Q_\beta$.

**hergeleitet (Prosa)** — Präzisere, projektive Fassung (auch am Fernpunkt):

\[
 \boxed{A_l h_L\in Q_\beta\quad\text{für jedes }l\in R_L^\perp.}\tag{KD4}
\]

Für $t_L\ne0$ liefern (KD3) die beiden Basislinearformen $l_i(P)=t_LP_i+R_{L,i}P_0$ von $R_L^\perp$. Außer am Zielpunkt $[R_L]$ liegt jede Blockkomponente von $h_L$ in $\operatorname{pr}_P Q_\beta$. Das bedeutet ausdrücklich **nicht**, dass $h_L$ modulo $Q_\beta$ durch einen Vektor des Zielblocks repräsentiert wird. Die einzelnen Blockskalare sind verschieden, und $Q_\beta$ ist im Allgemeinen nicht blocktreu.

**hergeleitet (Prosa)** — Ist $t_L=0$, so ist $h_L\in Q_\beta$ bereits wegen $\pi_0h_L=0$; es gibt keinen affinen Zielblock mit $P_0=1$. Die Identität $z_L+t_Lv_L\in\mathcal K_\beta$ gibt dies ebenfalls. In diesem Fall ist (KD3) nur $R_{L,i}h_L\in Q_\beta$, aber (KD4) liefert weiterhin zusätzliche Trägerinformation. Mindestens eines der $R_{L,i}$ ist ungleich null. Anders als in KV darf dieser Fernpunktfall nicht durch $h_L\ne0$ ausgeschlossen werden, weil $Q_\beta\ne0$.

**hergeleitet (Prosa)** — Nenne L bei β **lokalisiert**, wenn $h_L$ genau eine nichtverschwindende Blockkomponente besitzt. Dann ist $[R_L]$ dieser affine Y-Punkt (Kontraktion von KD2 oder Vergleich der ersten Tensorfaktoren), und

\[
 \nu_L\in J_{\beta,P}:=\operatorname{im}M_P(\beta)\subseteq G_P,\qquad P=[R_L].\tag{KD5}
\]

Umgekehrt reicht eine tatsächliche Markierung bei $[R_L]$ aus, denn dann ist der reine Tensor (KD2) bereits in $X_{[R_L]}$; da er zugleich in $I_\beta$ liegt, gilt (KD5). Ein nichtlokalisierter L heißt unten Fehlergerade bei β; das ist nicht dasselbe wie „defekt“ im Sinne von DQ.

### 1.2 Geometrie des Fehlerraums

**hergeleitet (Prosa)** — Sei $S_L=\{P:(h_L)_P\ne0\}$ und $Z_\beta=\operatorname{supp}Q_\beta$ die Vereinigung der Blockträger aller Vektoren aus $Q_\beta$. Definiere $F_L:R_L^\perp\to Q_\beta$, $l\mapsto A_lh_L$. Aus der direkten Blockzerlegung und $\ker F_L=\{l:l(R_L)=0,\ l(P)=0\ \forall P\in S_L\}$ folgt

\[
 \operatorname{rk}F_L=\dim\langle R_L,P:P\in S_L\rangle-1,\qquad
 \operatorname{supp}\operatorname{im}F_L=S_L\setminus\{[R_L]\}.\tag{KD6}
\]

In der zweiten Gleichheit bezeichnet der Träger eines Raums wieder die Vereinigung. Insbesondere liegen alle Nichtzielkomponenten in $Z_\beta$. Rang null bedeutet genaue Lokalisierung, Rang eins eine Gerade, die $R_L$ und alle Trägerpunkte enthält, Rang zwei einen nichtkollinearen Träger zusammen mit $R_L$.

**hergeleitet (Prosa)** — Jeder nichtnullige Vektor von $Q_\beta$ hat mindestens drei verschiedene Trägerpunkte: Auf höchstens zwei verschiedenen Blöcken ist die Kontraktion $\pi_0$ injektiv, da die verschiedenen projektiven Punkte linear unabhängig sind und $\pi_0(P^2\otimes g)=P\otimes g$. Die gleiche Begründung zeigt, dass ein genau dreipunktiger Träger eines solchen Vektors kollinear ist. Diese Aussage benutzt keine zusätzliche Operatorannahme.

**hergeleitet (Prosa)** — Für (3,10), $q_\beta=1$: Sobald es eine Fehlergerade gibt, hat $Q_\beta$ einen kollinearen Träger aus mindestens drei Punkten, auf einer festen Geraden $J$. Für jede weitere Fehlergerade gilt $S_L\setminus\{[R_L]\}=Z_\beta$ und $[R_L]\in J\setminus Z_\beta$ (auch bei einem Fernpunkt). Insbesondere liegt jede nichtlokalisierte Richtung bei $L\ne J$ am Schnittpunkt $L\cap J$. Ist $Z_\beta$ nichtkollinear, sind alle zehn Geraden lokalisiert. Diese Aussagen folgen aus (KD6) mit $\operatorname{rk}F_L=1$ und $\operatorname{im}F_L=Q_\beta$. Sie verbieten nicht, dass derselbe eindimensionale Fehlerraum für mehrere L benutzt wird.

**hergeleitet (Prosa)** — Für (3,9), $q_\beta=2$: Entweder hat die Fehlergerade Rang eins in (KD6) und der Fehler liegt in einer Linie in $Q_\beta$, deren Träger auf einer projektiven Geraden liegt, oder sie hat Rang zwei und $S_L\setminus\{[R_L]\}=Z_\beta$. Es können höchstens zwei verschiedene projektive Geraden Trägergeraden nichtnulliger Fehlervektoren sein. Denn drei Vektoren auf drei verschiedenen Geraden mit je mindestens drei Trägerpunkten sind unabhängig: jeder besitzt mindestens einen Trägerpunkt außerhalb der beiden anderen Geraden. Wenn zwei Trägergeraden $J_1,J_2$ vorkommen, sind ihre Fehlervektoren $q_1,q_2$ eine Basis von $Q_\beta$. Jeder Rang-zwei-Fehler hat dann $[R_L]=J_1\cap J_2$: Wähle $l_i\in R_L^\perp$ mit $F_L(l_i)=q_i$. An mindestens zwei Punkten des Trägers von $q_1$ außerhalb $J_2$ verschwindet $l_2$, da dort $h_L\ne0$ und $q_2=0$. Daher ist $\ker l_2=J_1$; entsprechend $\ker l_1=J_2$. Dies erfasst auch den Fernpunkt. In diesem Zweig liegen somit sämtliche Fehlerzielpunkte auf $J_1\cup J_2$, die Rang-zwei-Zielpunkte sogar in deren Schnitt.

**offen** — Beim zweidimensionalen Fehlerraum mit weniger als zwei solchen Trägergeraden bleibt insbesondere die Lage der Rang-zwei-Fehlerziele zu bestimmen. (KD6) gibt einen gemeinsamen Träger und gemeinsame projektive Auswertungsverhältnisse, aber noch keine Schranke der Form „höchstens zwei Fehlergeraden insgesamt“.

### 1.3 Echte Anzahl lokalisierter Geraden: C21 entscheidet

**übernommen (Quelle)** — DQ (C12)/(C13)/(C21): $A_{n_L}z_L=s_Lk$, wobei $s_L\ne0$ genau auf den defekten Geraden. Setze $t=\#\{L:s_L\ne0\}$, $K=\operatorname{supp}k$. $K$ meidet jede defekte Gerade, $t\ge1$. Für $P\notin L$ gilt die vollständige Blockgleichung des Pfades (C21).

**hergeleitet (Prosa)** — Setze $g_\beta=M(\beta)k\in Q_\beta$. Blocktreue liefert

\[
 A_{n_L}h_L=s_Lg_\beta,\qquad
 (h_L)_P=\frac{s_L}{n_L(P)}(g_\beta)_P\quad(P\notin L).\tag{KD7}
\]

Die zweite Aussage gilt auch für $s_L=0$; sie ist genau die Spezialisierung von C21 auf den Fehlerträger. Bei $g_\beta=0$ ist jedes $h_L$ inzident, d.h. $S_L\subseteq L$. Bei $g_\beta\ne0$ ist jedes nichtdefekte $h_L$ inzident, aber keine defekte Gerade lokalisiert (ein lokalisierter Tensor liegt auf L und hätte $A_{n_L}h_L=0$). Die außerhalb L liegenden Komponenten jeder defekten Geraden besitzen die festen Richtungen $(g_\beta)_P$ und die durch $s_L/n_L(P)$ vorgegebenen Skalare, nicht frei wählbare Fehler.

**hergeleitet (Prosa)** — Für ein inzidentes, nichtlokalisiertes $h_L$ ist $\operatorname{rk}F_L=1$, und ein Erzeuger der Fehlerlinie hat mindestens drei Trägerpunkte auf L. Für $q_\beta\in\{1,2\}$ können daher höchstens $q_\beta$ inzidente Geraden Fehlergeraden sein: $q_\beta+1\le3$ solche Geraden ergäben ebenso viele unabhängige Fehlervektoren nach dem Trägerargument in §1.2. Schreibe $e_\beta=\dim(D\cap E_\beta)$; $e_\beta=1$ ist gleichwertig mit $g_\beta=0$. Es folgt die genaue Form der garantierten Untergrenze:

\[
 N_\beta:=\#\{L\text{ lokalisiert bei }\beta\}
 \ \ge\ \max(0,10-(1-e_\beta)t-q_\beta).\tag{KD8}
\]

| Klasse | Fehlerdimension | Bei Defektwurzel $e_\beta=1$ | Sonst $e_\beta=0$ |
|---|---:|---:|---:|
| (3,9) | 2 | $N_\beta\ge8$ | $N_\beta\ge\max(0,8-t)$, $N_\beta\le10-t$ |
| (3,10) | 1 | $N_\beta\ge9$ | $N_\beta\ge\max(0,9-t)$, $N_\beta\le10-t$ |

**hergeleitet (Prosa)** — Für (3,10) und $g_\beta\ne0$ ist sogar $Q_\beta=Fg_\beta$. Weil mindestens eine defekte Gerade existiert, muss $\operatorname{supp}g_\beta=Z_\beta$ nach §1.2 kollinear sein, auf J. Alle defekten Geraden meiden $Z_\beta\subseteq K$ und haben ihre Fehlerziele auf J. Ein nichtdefekter Fehler kann dann nur L=J sein. Für (3,9) mit zwei inzidenten Fehlergeraden ist deren Trägergeometrie durch §1.2 festgelegt; alle weiteren, nichtinzidenten Fehlerziele sind entsprechend eingeschränkt. Keine Aussage in KD8 setzt voraus, dass die Korang-drei-Klasse eine Defektwurzel ist; diese zusätzliche Annahme darf nicht stillschweigend eingeführt werden.

**hergeleitet (Prosa)** — Noch genauer: Die Skalare des Fehlers hängen linear von den Ω-Paaren ab. Setze $\iota_\beta(q,p)=(q,\beta q+p,\beta p)$ und $\Pi_\beta=\langle(q_s,p_s):s\in Y_\beta\rangle$. Für $u\in U'$ sei $w\in\mathcal K_\beta$ ein Lift von $\iota_\beta(u)$ unter B. Dann ist

\[
 f_\beta:U'\longrightarrow Q_\beta/Fg_\beta,\quad
 u\longmapsto M(\beta)w\bmod Fg_\beta
\tag{KD9}
\]

wohldefiniert und surjektiv (zwei Lifts unterscheiden sich um D). Sein Kern ist $U'\cap\Pi_\beta$: Das Bild verschwindet genau dann, wenn man den Lift um ein Vielfaches von k zu einem Vektor aus $E_\beta$ ändern kann. Dies ist die Urbildrechnung (A2), nicht die stärkere, hier im Allgemeinen falsche Inklusion $\mathcal K_\beta\subseteq E_\beta$. Rang $f_\beta=q_\beta-(1-e_\beta)$, also

| Klasse | $e_\beta=0$ | $e_\beta=1$ |
|---|---:|---:|
| (3,9) | Rang 1, Kerndimension 6 | Rang 2, Kerndimension 5 |
| (3,10) | Rang 0, Kerndimension 7 | Rang 1, Kerndimension 6 |

Modulo $Fg_\beta$ ist die rechte Seite in (KD3) exakt $c_{L,i}f_\beta(q_L,p_L)$, nach der Liftrechnung aus §1.1. **Charakteristik 2:** Hier werden die B-Lifts mit Plus kombiniert. Der Fehler ist damit nicht nur in einem gemeinsamen Raum, sondern durch ein gemeinsames lineares Abbild der sieben-dimensionalen Paarräume gekoppelt. Insbesondere für (3,10) und $e_\beta=0$ gilt $U'\subseteq\Pi_\beta$, aber gerade nicht $D\subseteq E_\beta$; dies ist die entscheidende Korrektur gegenüber einem unzulässigen Transfer von KV (vgl. OKV §2).

## 2. Zusätzlicher Einzelklassenfilter aus P1/P2

**hergeleitet (Prosa)** — Für jede betrachtete Klasse sind $\ell_s(\chi)=\chi(\beta q_s+p_s)=\chi(P_s\otimes T_{P_s}h_s)$ und $z_s=P_s^2\otimes h_s$ für $s\in Y_\beta$. **Charakteristik 2:** Hier wird $\beta q_s+p_s=P_s\otimes T_{P_s}h_s$ aus der Y-Pfadform gewonnen. Nach (P1) haben die $9+\varepsilon_\beta$ Formen $P_s\otimes\ell_s$ Rang genau neun. Definiere

\[
 \eta_{\beta,P}:G_P\to H_\beta^*,\quad g\mapsto[\chi\mapsto\chi(P\otimes g)],\qquad
 \mathcal L_\beta(P^2\otimes g)=P\otimes\eta_{\beta,P}(g).
\]

Letztere Abbildung ist auf der direkten Blocksumme linear fortgesetzt. $\mathcal L_\beta(Tz_s)=P_s\otimes\ell_s$, also Rang $\mathcal L_\beta=9$. Da $H_\beta$ das kontrahierte Operatorbild annihiliert, gilt $I_\beta\subseteq\ker\mathcal L_\beta$. Daher exakt

\[
 \dim(\ker\mathcal L_\beta/I_\beta)=\varepsilon_\beta.\tag{KD10}
\]

Bei (3,9) also $\ker\mathcal L_\beta=I_\beta$ und $\eta_{\beta,P}$ hat Kern $J_{\beta,P}$ an jedem Block; die Bilder $P\otimes\eta_{\beta,P}(G_P)$ summieren sich direkt. Bei (3,10) beträgt die Gesamtsumme aus lokalen zusätzlichen Kerndimensionen und globaler Relationsdimension dieser Bilder genau eins. Das folgt, indem man zuerst durch die direkte Summe der lokalen Kerne faktorisiert und danach die Relationsdimension der Bildsumme abzieht. Dies ist ein konkreter Test für die gemeinsame Auswertungsstruktur, nicht nur (P2) als Zahlenungleichung.

**hergeleitet (Prosa)** — Ein weiterer notwendiger Test: **Drei volle Bildblöcke dürfen nicht nichtkollinear liegen.** Schreibe $r_{\beta,P}=\dim J_{\beta,P}=d_P-m_{\beta,P}$. Angenommen, drei nichtkollineare Punkte $P_1,P_2,P_3$ haben $r_{\beta,P_j}=2$. Dann sind $G_{P_j}=(P_j^{[2]})^\perp$ und die sechs Dimensionen $P_j\otimes G_{P_j}$ summieren sich direkt in $W$. Sie füllen $\pi_0I_\beta$ vollständig aus. Sei $f_j$ die Dualbasis zu $P_j$ und

\[
 \chi_j(P\otimes g)=f_j(P)\,(P_j^{[2]}\cdot g).
\]

Alle drei $\chi_j$ liegen in $H_\beta$, sind unabhängig und bilden wegen $\dim H_\beta=3$ dessen Basis. Für jede Y-Form der betrachteten Klasse gilt jedoch

\[
 \sum_{j=1}^3 f_j(P_s)\ell_s(\chi_j)
 =\sum_j f_j(P_s)^2 (P_j^{[2]}\cdot T_{P_s}h_s)
 =P_s^{[2]}\cdot T_{P_s}h_s=0.\tag{KD11}
\]

**Charakteristik 2:** Die vorletzte Gleichheit ist die Frobeniusidentität zu $P_s=\sum_j f_j(P_s)P_j$; die letzte ist $T_{P_s}h_s\in G_{P_s}\subseteq(P_s^{[2]})^\perp$. Somit annihiliert das nichtnullige Element $\sum_j f_j\otimes\chi_j$ des neun-dimensionalen Dualraums sämtliche Produktformen; dies widerspricht (P1), auch beim Schlupfträger.

**hergeleitet (Prosa)** — Also sind alle vollen Bildblöcke kollinear, falls mindestens drei existieren. Es kann höchstens drei geben: Vier volle Bildblöcke auf einer Geraden J enthielten die vier Tensoren $P_j^2\otimes n_J^{[2]}$ in einem dreidimensionalen Raum, im Widerspruch zur direkten Blockzerlegung. Bei genau drei vollen Bildblöcken auf J liefern die drei kontrahierten Vektoren $P_j\otimes n_J^{[2]}$ einen nichttrivialen Relationsvektor in $Q_\beta$ mit genau diesen drei Trägerpunkten. Für (3,10) ist dies bereits der gesamte Fehlerraum.

**hergeleitet (Prosa)** — Bildkapazität für die tatsächlich lokalisierten Geraden: Setze $b_j=\#\{P:r_{\beta,P}=j\}$, dann $b_1+2b_2=8-\varepsilon_\beta$, $b_2\le3$. Nach KV9/KV10 tragen Rang-eins-Bildblöcke höchstens eine lokalisierte Gerade, volle Blöcke höchstens vier. Die Normalen aller lokalisierten Geraden an den $b_2$ vollen Blöcken liegen in der Vereinigung von $b_2$ dualen Geraden. Wegen kubischer Unisolvenz dürfen dort insgesamt höchstens $c(b_2)$ der zehn Normalen liegen, mit $c(0)=0,c(1)=4,c(2)=7,c(3)=9$: Der Raum der Kubiken, die auf dieser Vereinigung verschwinden, enthält das Produkt der $b_2$ Geradengleichungen mal alle homogenen Formen vom Grad $3-b_2$. Das gibt die jeweilige Dimensionsschranke für die Auswertungen. Folglich

\[
 N_\beta\le b_1+c(b_2).\tag{KD12}
\]

| $b_2$ | (3,9): $b_1$, obere Kapazität | (3,10): $b_1$, obere Kapazität |
|---:|---:|---:|
| 0 | 8, 8 | 7, 7 |
| 1 | 6, 10 | 5, 9 |
| 2 | 4, 11 | 3, 10 |
| 3 | 2, 11 | 1, 10 |

**hergeleitet (Prosa)** — Bei (3,10) und Defektwurzel ist $b_2\ge1$; sind alle zehn Geraden lokalisiert, so $b_2\ge2$. Bei (3,9) und Defektwurzel ist $b_2=0$ nur bei genau acht lokalisierten Geraden, also genau zwei inzidenten Fehlergeraden, möglich. Die Rang- und Kubikkapazitäten schließen nicht sämtliche Zeilen der Tabelle aus. Hier ist (KD11) wesentlich: Die naive Rechnung mit vier vollen Blöcken bei Rang acht wäre bereits wegen des Produktfilters unzulässig.

## 3. Teilfrage 2: Kopplung über mehrere Korang-drei-Klassen

**hergeleitet (Prosa)** — Für jedes feste L ist $[\beta a_L+b_L]$ injektiv in β, weil $a_L,b_L$ unabhängig sind. Projektiv gilt das auch am Fernpunkt; im affinen Teil ist es die vom Begleitchat genannte Möbius-Parametrisierung. Verschiedene **lokalisierte** Klassen liefern folglich verschiedene tatsächliche Y-Punkte auf L. Höchstens drei Klassen können auf derselben Geraden lokalisiert sein: Ihre nichtnulligen Tensoren liegen in verschiedenen Summanden $X_P$ und zugleich im dreidimensionalen Pfadraum $U_L$ (DQ C8). Auf einer defekten Geraden sind ausschließlich Werte mit $g_\beta=0$ lokalisiert (KD7), und eine reguläre defekte Gerade trägt die gemeinsamen Wurzelwerte als Markierungen (DQ C13–C15). Ein Fernpunkt ist keine zusätzliche tatsächliche Markierung.

**hergeleitet (Prosa)** — Für die Gesamtrechnung sei $c$ die Anzahl der Korang-drei-Klassen und $c_0$ die Zahl unter ihnen mit $e_\beta=1$. Wegen der Korangsumme ist $1\le c\le3$, und nach (E2) ist $c_0\le2$. Addition von (KD8) ergibt (die Abschneidung bei null kann diese Untergrenze nur erhöhen)

\[
 c(10-t)+c_0t-\sum_{\beta:\delta_\beta=3}q_\beta
 \le \sum_{\beta:\delta_\beta=3}N_\beta
 \le 3(10-t)+c_0t.\tag{KD13}
\]

Die rechte Seite zählt nur die betrachteten Klassen; die übrigen Koränge werden nicht untersucht. Diese beiden Schranken können schon wegen $c\le3$ allein keinen Widerspruch liefern. Auch darf man aus der Injektivität der Parametrisierung nicht folgern, dass jede andere Spektralklasse auf jeder Geraden eine Markierung besitzt. Das wäre genau die noch zu liefernde Lokalisierungsaussage und ist weder Eingang noch Konsequenz der 34 Stellen.

**hergeleitet (Prosa)** — Eine zweite echte klassenübergreifende Kopplung betrifft die Korangräume. Für verschiedene Werte β,γ gilt $H_\beta\cap H_\gamma=0$. Denn für $\chi$ im Schnitt folgt aus dem in PR §0 übernommenen Annihilator von $U'$ sowohl $\chi(\beta q_L+p_L)=0$ als auch $\chi(\gamma q_L+p_L)=0$, mithin $\chi(q_L)=\chi(p_L)=0$. Schreibe $\chi^{n^{[2]}}(u)=\chi(u\otimes n^{[2]})$. Dieser Kovektor annihiliert bei jeder der zehn Normalen $n_L$ die beiden unabhängigen Rahmenvektoren, also $n_L\wedge\chi^{n_L^{[2]}}=0$. Die Komponenten von $n\wedge\chi^{n^{[2]}}$ sind ternäre Kubiken und verschwinden wegen der Unisolvenz identisch. **Charakteristik 2:** In jeder Komponente $n_i(\chi^{n^{[2]}})_j+n_j(\chi^{n^{[2]}})_i$ für $i\ne j$ sind die sechs Monome $n_i n_k^2,n_j n_k^2$ verschieden; daher verschwinden die beiden zugehörigen Koeffizientenzeilen. Also $\chi=0$.

**hergeleitet (Prosa)** — Speziell für zwei Korang-drei-Klassen folgt

\[
 \dim(\pi_0 I_\beta\cap\pi_0 I_\gamma)=9-(3+3)=3.\tag{KD14}
\]

Zwei verschiedene volle Bildblöcke können nicht beiden Klassen gemeinsam sein: Ihre vier kontrahierten Dimensionen $P\otimes G_P$ würden sich direkt in dem dreidimensionalen Schnitt befinden. Also höchstens ein gemeinsamer voller Bildblock. Allgemeiner

\[
 \sum_P\dim(J_{\beta,P}\cap J_{\gamma,P})
 =\dim(I_\beta\cap I_\gamma)\le3+\dim(Q_\beta\cap Q_\gamma)
 \le 3+\min(q_\beta,q_\gamma).
\tag{KD15}
\]

Die erste Gleichheit benutzt die Blocktreue, die erste Ungleichung die Kontraktion mit Kern $Q_\beta\cap Q_\gamma$. Somit kosten Blöcke, an denen keiner der beiden Werte eine Eigenstelle hat, zusammen höchstens diese Schnittdimension. Für die 34 Y-Stellen gilt blockweise $\sum_\xi m_{\xi,P}=2d_P$ aus der lokalen Begleitmatrixbasis. Die Mengen voller Bildblöcke und die Eigenstellen der Korang-drei-Klassen sind daher nicht unabhängig zu wählen.

**hergeleitet (Prosa)** — Auf regulären nichtdefekten Geraden gibt es noch eine Abrechnung mit Eigenrichtungen: DQ §5.1 beschreibt den Pfad als Interpolation in den drei markierten Quadratrichtungen; jede Markierungsrichtung ist ein gemeinsamer rechter Eigenvektor von T,N am betreffenden Block. Die lokale Koeffizientenquadrik hat die anderen beiden Markierungsparameter als Nullstellen. Der Leitkoeffizient ist nichtnullig, weil $a_L$ nach FE kein Y-Punkt ist. Ist β auf einer solchen Geraden lokalisiert, tragen deshalb die anderen beiden Markierungspunkte je eine nichtnullige Richtung im lokalen $E_\beta$. Schreibe $N_{\beta,\mathrm{reg}}$ für die Zahl dieser regulären nichtdefekten, bei β lokalisierten Geraden. Mit $b^E_j=\#\{P:m_{\beta,P}=j\}$ ergibt die Injektivität der quadrierten Normalenrichtungen und die Kubikschranke je Punkt

\[
 2N_{\beta,\mathrm{reg}}\le b^E_1+4b^E_2=m_\beta+2b^E_2
 \le m_\beta+2\lfloor m_\beta/2\rfloor.\tag{KD16}
\]

Hier werden Markierungen als Inzidenzen $(L,P)$ gezählt, nicht verschiedene Eigenvektoren für jede Inzidenz behauptet. Insbesondere bei (3,9) sind neun solche Geraden unmöglich ($18>17$). Bei (3,10) liefert diese Schranke höchstens zehn. Die voll ausgeschöpften Eigenblöcke und die vollen Bildblöcke derselben Klasse sind disjunkt; dies ist zusätzlich zu (KD12) zu berücksichtigen. Für defekte oder außergewöhnliche Geraden wird diese Interpolation nicht vorausgesetzt.

**offen** — KD13–KD16 reichen nicht zum Ausschluss jedes möglichen Profils mit Korang drei. Beispielsweise lässt KD8 bei einer Defektwurzel mit (3,10) neun Lokalisierungen zu; die Bildkapazität $b_2=1,b_1=5$ ist neun, die Eigenstellenkapazität in KD16 kann zwanzig sein. Bei (3,9) sind acht Lokalisierungen mit $b_2=0,b_1=8$ numerisch möglich, und die nötigen zwei inzidenten Fehlergeraden könnten als Zahlenbedingung zwei unabhängige Fehlerlinien beanspruchen. Das sind ausschließlich Kontrollen der skalaren Ungleichungen, keine Geometrie- oder SC/FE-Modelle; KD6, KD7, KD9, KD10, KD14 und KD15 bleiben gleichzeitig zu erfüllen. Auch die 34 Stellen allein erzwingen keine Markierung der übrigen Spektralwerte. Insbesondere darf man keine Kapazität von 34 mit $10$ mal der Zahl sämtlicher Spektralklassen vergleichen: Dieselbe Stelle kann für mehrere Ω-Geraden relevant sein, und ein nichtlokalisierter Wert benötigt keine einzelne Markierungsstelle.

## 4. Genau fehlender Satz; Bilanz und Abbruch

**offen** — Als nächster, hinreichender Block-/Relationsraumsatz bietet sich folgende präzise Aufgabe an (nur für $\delta_\beta=3$): Schließe eine Bildblocksumme $I=\bigoplus_P(P^2\otimes J_P)$ von Dimension $7$ bzw. $8$ mit $\dim\pi_0 I=6$ und $\dim\ker\mathcal L_\beta/I=1$ bzw. $0$ aus, die alle zehn reinen Tensoren $R_L^2\otimes\nu_L$ enthält **und** folgende zusätzlichen Kompatibilitäten erfüllt:

- Die Nichtzielkomponenten sind nicht unabhängig: Auf jeder Geraden ist ihre Fehlerrelation $l\mapsto A_lh_L$ genau die in (KD6), mit dem gemeinsamen Raum $Q=I\cap\ker\pi_0$, und außerhalb der Geraden gilt (KD7) mit demselben $g_\beta$ und den tatsächlichen $s_L$.
- Im Quotienten $Q/Fg_\beta$ muss der Fehler durch das **eine** lineare Abbild $f_\beta$ auf dem sieben-dimensionalen Ω-Paarraum aus (KD9) entstehen; insbesondere gelten sämtliche drei Ω-Paarrelationen auch für diese Fehlerwerte. Bei Rang eins des Abbildes genügt nicht eine freie Fehlerzahl je L, sondern die zehn Werte müssen Auswertungen desselben Funktionals auf den Paaren sein.
- Die lokalen Kerne und die globalen Relationen der Produktbilder haben das exakte Budget (KD10); an den regulären nichtdefekten Geraden gilt zusätzlich die gemeinsame Eigenrichtungsinterpolation (KD16). Bei weiteren Korang-drei-Klassen muss man denselben Blockraum und dieselben Ω-Rahmen benutzen und (KD14)/(KD15) erfüllen.

**hergeleitet (Prosa)** — Der entscheidende fehlende Übergang ist also nicht eine erneute Summenschranke für $\sum m_\beta$ oder eine weitere freie Zuordnung von Markierungen, sondern ein Widerspruch zwischen den konkreten Fehlerträgern (insbesondere dem festen Geradenträger bei eindimensionalem Q) und den drei gemeinsamen Ω-Paarrelationen **unter** der Produktkern-Gleichung (KD10). In (3,10) mit $e_\beta=0$ ist $f_\beta=0$ bereits gegeben; dort muss der gemeinsame skalare Fehlerträger $Fg_\beta$ mit (KD7) und (KD10) ausgeschlossen werden. In (3,10) mit $e_\beta=1$ bleibt ein eindimensionales $f_\beta$, in (3,9) je nach e ein ein- oder zweidimensionales; die Fälle der inzidenten Fehlergeraden sind in §1.3 begrenzt. Ein solcher Satz wäre stärker als eine individuelle Lokalisierungsabschätzung und würde die tatsächlich noch freien Fehlerdaten treffen. Er wird hier nicht als gültig vorausgesetzt.

**hergeleitet (Prosa)** — Die verwendeten algebraischen Identitäten sind symbolisch und durch die jeweils angegebenen Rang- und Trägerargumente kontrolliert; keine Computerexistenzsuche und keine externe Gegenlesung dieser neuen Schlüsse. Besonders gegenzulesen: (KD6) und die Unabhängigkeit von bis zu drei inzidenten Fehlervektoren; (KD9) mit der notwendigen Behandlung von $D\not\subseteq E_\beta$; (KD10)/(KD11) einschließlich Frobenius und Dualbasis; (KD14) und die genaue Reichweite der Interpolation in (KD16). Die Auftragszahlen (52 verbleibende Profile, darunter 35 mit Korang drei) werden aus dem Auftrag übernommen, nicht neu aufgezählt. Es wird keine weitere Profilstreichung beansprucht.

**hergeleitet (Prosa)** — Kurze Transferbemerkung: Die Modulo-Identität, das Trägerlemma und die Produktkernrechnung haben eine allgemeine Form; bei größerem Fehlerraum wird die Unabhängigkeit der Fehlerträger jedoch deutlich schwächer. Die spezielle niedrige Dimension sowie der neun-dimensionale Produktvollrang sind hier entscheidend. Eine Anwendung auf Korang zwei wird ausdrücklich nicht vorgenommen.

**offen** — Abbruch nach Teilfrage 2: keine vollständige Ausschlussherleitung für (3,9) oder (3,10). Keine Klasse mit Korang zwei untersucht, kein neuer Angriff auf das Referenzprofil, kein Angriff auf den Defektrang $\rho=3$ selbst, keine Änderung von Status oder Repository.
