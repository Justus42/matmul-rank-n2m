Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Schlupfträger (3,10) ohne Defektwurzel – Fehlergerade und Polynomsystem

**Gelesener Commit von main:** [`7d374a1ad253ceb8a5fa989329a2047da484f5ad`](https://github.com/Justus42/matmul-rank-n2m/commit/7d374a1ad253ceb8a5fa989329a2047da484f5ad), Repo `Justus42/matmul-rank-n2m`.

**hergeleitet (Prosa)** — Für den Schlupfträger mit $e_\beta=0$ lässt sich der gemeinsame Fehler weiter eingrenzen: Sein Blockträger besteht entweder aus genau drei Punkten mit der quadrierten Normalenrichtung von $J$ oder enthält mindestens fünf Punkte mit nichtverschwindender transversaler Komponente. Im ersten Fall braucht jede defekte Gerade einen tatsächlichen Einerblock auf $J$ außerhalb $K$, im zweiten Fall bleiben höchstens zwei Bilddimensionen außerhalb des Fehlerträgers; eine lokale symbolische Kontrollfamilie zeigt jedoch, dass mehrere Geraden dieselbe Fehlerlinie unter der Kubikschranke benutzen können. **offen** — Der vollständige Ausschluss gelingt nicht; der Rest wird in ein explizites, nach Blockdimensionen parametrisiertes Polynomsystem mit Rangbedingungen über $\mathbb F_2$ überführt, dessen Unerfüllbarkeit über dem algebraischen Abschluss hinreichend wäre.

## 0. Lesestand und Rahmen

**übernommen (Quelle)** — Positivliste am fixierten Commit (Pfade relativ zu `erkundung/char2-allgemein/`, außer `CLAUDE.md`):

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-schlupftraeger.md` | ganz |
| — | `CLAUDE.md` (Repo-Wurzel) | ganz |
| KD | `claude/chatgpt-a9-korang-drei.md` | ganz |
| KV | `claude/chatgpt-a9-korang-vier.md` | ganz |
| OKV | `claude/opus-gegenlesung-a9-korang-vier.md` | ganz, auch Anhang |
| PR | `claude/chatgpt-a9-profile.md` | §§1–4 (Notation aus KD/KV) |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§0–6 |
| SÄ | `claude/chatgpt-a9-saettigung.md` | §0 |

**hergeleitet (Prosa)** — Keine gesperrte Datei geöffnet, keine Repository-Änderung, kein Lean, keine Gröbnerbasisrechnung, kein Fremdmodell und kein Subagent. Frühere Gesprächsinhalte waren automatisch eingeblendet; die mathematischen Eingänge sind aus der Positivliste entnommen. Die besondere Lieferform (Justus legt die Datei ab) hat Vorrang vor den allgemeinen Commit-/PR-Anweisungen. Die neue Rechnung ist konditional auf den gemeinsamen SC/FE-Rahmen. KD ist ungeprüft; die unten verwendeten Kernschritte werden eigens kontrolliert. Keine Aussage über andere Koränge oder andere Schlupfzweige.

**übernommen (Quelle)** — DQ (C2)–(C8), KV §0, KD §0, PR (A2): Körper $F$ der Charakteristik 2, $V=\bigoplus_P X_P$, $X_P=P^2\otimes G_P$, $P_0=1$, $G_P\subseteq(P^{[2]})^\perp$, $d_P=\dim G_P\in\{1,2\}$, $\dim V=17$. Das Quadrat $P^2$ bezeichnet $P\otimes P$, dagegen $P^{[2]}$ die koordinatenweisen Quadrate. Die erste Kontraktion $\pi_0$ ist surjektiv nach $W=F^3\otimes F^3$, $\dim W=9$. Blocktreue $T,N$, $B=(\pi_0,\pi_0T,\pi_0N)$, $D=\ker B=Fk$, $k\ne0$. Schreibe $K=\operatorname{supp}k$, $A_l=\sum_P l(P)\operatorname{pr}_P$. Dann $\pi_l=\pi_0A_l$ und $A_l$ kommutiert mit $T,N$.

**übernommen (Quelle)** — Zehn Ω-Rahmen $(a_L,b_L)$ mit $a_{L,0}=1$, $a_L,b_L$ unabhängig, $n_L$ eine Normale von $L$, $\nu_L=n_L^{[2]}$, $\lambda_L\ne0$:

\[
 q_L=\lambda_L a_L\otimes\nu_L,\quad p_L=\lambda_L b_L\otimes\nu_L,\quad
 (z_L,Tz_L,Nz_L)=\lambda_L(a_L^2,a_L\otimes b_L+b_L\otimes a_L,b_L^2)\otimes\nu_L.
\]

Die Normalen sind kubisch unisolvent, die Ω-Paare spannen einen Raum $U'$ der Dimension sieben. Nach DQ (C12)/(C21) ist $A_{n_L}z_L=s_Lk$, wobei mindestens ein $s_L\ne0$ ist. Genau diese Geraden heißen defekt. Sie meiden K; ihre Zahl sei $t$. Die 34 Y-Stellen bilden die Begleitmatrix-Eigenbasis.

## 1. Teilfrage 1: Kontrolle und Verschärfung der Starrheit

### 1.1 Der Fehlerraum und die Lifts

**hergeleitet (Prosa)** — Fixiere ausschließlich $(\delta_\beta,m_\beta)=(3,10)$, $e_\beta=0$. Schreibe $M=M(\beta)=\beta^2I+\beta T+N$, $E=\ker M$, $I=\operatorname{im}M$, $H=(\pi_0I)^\perp$. Dann $\dim E=10$, $\dim I=7$, $\dim H=3$, $\dim\pi_0I=6$. Die Gleichheit (A2) in PR gibt $\dim(\mathcal K_\beta\cap E)=7$, $\dim\mathcal K_\beta=8$. (F8), wie in PR §1 und KV §1.2 verwendet, liefert $M\mathcal K_\beta\subseteq\ker\pi_0$. Beide Räume $M\mathcal K_\beta$ und $I\cap\ker\pi_0$ haben Dimension eins. Mit $g=Mk\ne0$ folgt exakt

\[
 Q_\beta=M\mathcal K_\beta=I\cap\ker\pi_0=Fg. \tag{ST1}
\]

Außerdem ist $\dim\Pi_\beta=10$, $\dim(\Pi_\beta\cap U')=10-3-0=7$ nach (A2); also $U'\subseteq\Pi_\beta$. Das Abbild (KD9) auf $Q_\beta/Fg$ ist null. **Wichtig:** Das Urbild der Ω-Paare unter B ist nicht in E enthalten, denn es enthält k. Lediglich jeder Ω-Paarlift hat genau eine Korrektur um ein Vielfaches von k, die in E liegt. Dies ist der Unterschied zum vollständig gesättigten Lift in KV (vgl. OKV §2).

**hergeleitet (Prosa)** — Setze $R_L=\beta a_L+b_L\ne0$, $h_L=Mz_L=\lambda_LR_L^2\otimes\nu_L$ (**Charakteristik 2:** Pluszeichen und gemischter Pfadterm). Für $l(R_L)=0$ ist $\pi_0 A_lh_L=\pi_l h_L=0$. Wegen Blocktreue $A_lh_L\in I$, also $A_lh_L\in Fg$. Für $S_L=\operatorname{supp}h_L$ ist der Kern der Abbildung $R_L^\perp\to Fg$, $l\mapsto A_lh_L$, genau der Raum der Linearformen, die $R_L$ und alle Punkte von $S_L$ annihilieren. Ihr Rang ist somit $\dim\langle R_L,P:P\in S_L\rangle-1$. Rang null bedeutet genau einen Zielblock; andernfalls Rang eins und $S_L\setminus\{[R_L]\}=\operatorname{supp}g=:Z$ (an jedem Nichtzielpunkt ist mindestens eine der Linearformen nicht null). Kein Fehlervektor in $\ker\pi_0$ kann auf höchstens zwei verschiedenen Blöcken getragen sein. Daher $|Z|\ge3$.

**hergeleitet (Prosa)** — Für defektes L gilt $A_{n_L}h_L=s_L g$; insbesondere ist L nicht lokalisiert, $Z\subseteq K$, $K\cap L=\varnothing$ und $[R_L]\notin Z$. Die Rang-eins-Aussage erzwingt eine Gerade J durch $Z$ und $[R_L]$. J ist durch $Z$ eindeutig, keine defekte Gerade ist J. Für jede defekte Gerade ist $[R_L]=L\cap J$. Ein nichtdefekter Fehler hat Träger auf L und kann somit nur auf L=J auftreten. Damit sind (KD6)–(KD9) für den vorliegenden Zweig bestätigt; insbesondere

\[
 \max(0,9-t)\le N_\beta\le10-t,
 \qquad (h_L)_P=\frac{s_L}{n_L(P)}g_P\quad(P\notin L).
 \tag{ST2}
\]

Der Fernpunktfall ist eingeschlossen; es wird nicht durch $R_{L,0}$ dividiert. Eine Lokalisierung hat dagegen zwingend einen affinen Y-Punkt als Ziel.

### 1.2 Neuer Trägerfilter: drei oder mindestens fünf

**hergeleitet (Prosa)** — Da $Z$ auf J liegt, liegt der Tensor g in $\Gamma^2(\ker j)\otimes F^3$, wobei j eine Normale von J ist. J ist nicht die Ferngerade, da es affine Blockpunkte enthält. Sei $F_J$ der Fernpunkt von J. Wegen $\pi_0g=0$ und Symmetrie der ersten beiden Faktoren gilt

\[
 g=F_J^2\otimes w,\qquad w\ne0,\quad w\in(F_J^{[2]})^\perp. \tag{ST3}
\]

Denn im zweidimensionalen Richtungsraum von J ist der Kern der ersten affinen Kontraktion auf symmetrischen Tensoren genau die Quadratlinie von $F_J$; die letzte Orthogonalität ist die Frobenius-Diagonalrelation (DQ C7). Dies betrifft den Tensor selbst, nicht seine Blockzerlegung.

**hergeleitet (Prosa)** — Wähle zur Rechnung affine Koordinaten mit J: $P=(1,x,0)$, $\nu_J=(0,0,1)$. Ein solcher Koordinatenwechsel ist möglich, weil J affine Punkte besitzt. Bei $P\mapsto SP$ wird der letzte Faktor durch $(S^{[2]})^{-T}$ transformiert, also bleiben Orthogonalität und direkte Summe erhalten. Für $P\in Z$ schreibe $g_P=P^2\otimes(x_P^2u_P,u_P,v_P)$, mit $(u_P,v_P)\ne(0,0)$. **Charakteristik 2:** Die Bedingung $P^{[2]}\cdot(x_P^2u_P,u_P,v_P)=0$ nutzt die Aufhebung der gleichen Summanden. Die Gleichung $\pi_0g=0$ ist genau

\[
 \sum_{P\in Z}x_P^j u_P=0\quad(j=0,1,2,3),\qquad
 \sum_{P\in Z}v_P=\sum_{P\in Z}x_Pv_P=0. \tag{ST4}
\]

Die vier u-Gleichungen sind eine Vandermonde-Matrix. Ist mindestens ein $u_P\ne0$, gibt es mindestens fünf solche P. Sind alle $u_P=0$, so sind alle Blockrichtungen proportional zu $\nu_J$. Dann können höchstens drei solche Punkte existieren, weil ihre unabhängigen Blockvektoren in $\Gamma^2(\ker j)\otimes F\nu_J$ der Dimension drei liegen. Also genau drei. Dies ergibt die notwendige Alternative

\[
 \boxed{\begin{array}{ll}
 \mathrm{N}:& |Z|=3,\ g_P\text{ in Normalenrichtung }\nu_J\text{ an jedem }P;\\
 \mathrm{T}:& \#\{P\in Z:g_P\text{ nicht in Normalenrichtung }\nu_J\}\ge5.
 \end{array}}\tag{ST5}
\]

Insbesondere ist ein vierpunktiger Fehlerträger unmöglich. In T sind höchstens zwei der sieben Bilddimensionen außerhalb Z verfügbar. In N füllen die drei Normalenrichtungen den gesamten dreidimensionalen Raum $\Gamma^2(\ker j)\otimes F\nu_J$; **kein weiterer Y-Blockpunkt auf J** kann die Richtung $\nu_J$ enthalten, auch dann nicht, wenn er außerhalb des Operatorbildes liegt. Hier wird die Direktheit von V, nicht bloß die von I, benutzt.

### 1.3 Was die defekten Geraden und J zu K erzwingen

**hergeleitet (Prosa)** — Für defektes L definiere den außerhalb L liegenden Anteil

\[
 O_L^\beta=\operatorname{pr}_K h_L
 =s_L(A_{n_L}|_{X_K})^{-1}g
 =\sum_{P\in Z}\frac{s_L}{n_L(P)}g_P\ne0. \tag{ST6}
\]

Das ist (C21) spezialisiert, nicht der gesamte Raum $O_L$ aus (C17). Er liegt sowohl in $\Gamma^2(\ker j)\otimes F^3$ (Träger Z) als auch in $\Gamma^2(\ker n_L)\otimes F^3$: Für Letzteres ist $\pi_{n_L}O_L^\beta=s_L\pi_0g=0$, und man benutzt die Symmetrie der ersten beiden Indizes (DQ §3.2). Der Schnitt der beiden symmetrischen Tensor-Unterräume ist die Quadratlinie des Schnittpunkts. Daher, mit projektiv beliebigem Repräsentanten R von $L\cap J$,

\[
 O_L^\beta=R^2\otimes w_L,\quad 0\ne w_L\in(R^{[2]})^\perp. \tag{ST7}
\]

Der Vektor $w_L$ ist durch ST6 und die gewählte Skalierung von R festgelegt. Ist R ein tatsächlicher Y-Punkt mit $d_R=2$, dann $X_R=R^2\otimes(R^{[2]})^\perp$; ST7 wäre ein nichtnulliger Vektor zugleich in $X_R$ und in $X_K$, obwohl $R\notin K$. Unmöglich. **Jeder tatsächliche defekte Zielpunkt ist also ein Einerblock außerhalb K.** Ist er ein Bildblock, so hat er Rang eins. ST7 schließt nicht aus, dass ein Zielpunkt gar kein Y-Punkt oder ein Fernpunkt ist.

**hergeleitet (Prosa)** — In Alternative N ist $w_L$ proportional zu $\nu_J$. Falls kein tatsächlicher Zielblock mit nichtverschwindender h-Komponente existierte, wäre $h_L=O_L^\beta$ und somit $\nu_L\parallel\nu_J$. Die Frobeniusinjektivität (KV §1.3, OKV §4; **Charakteristik 2**) würde $L=J$ erzwingen. Folglich in N:

\[
 R=L\cap J\text{ ist ein affiner Einerblock außerhalb }K,
 \quad r_R=1,\quad \nu_L\notin G_R. \tag{ST8}
\]

Die letzte Aussage folgt, weil sonst $h_L$ bereits in $X_R$ läge, entgegen der nichtverschwindenden Komponente auf Z. Die lokalen Vektoren $h_L$ sind nicht markierte Einzelblöcke am Ziel; das unterscheidet ST8 von der Lokalisierung in KV.

**hergeleitet (Prosa)** — Allgemein ist $Z\subseteq K$, aber $Z=K$ folgt nicht, da $M_Pk_P$ lokal null sein kann. Wenn $\rho=1$, ist $g$ ein nichtnulliges Vielfaches von k, also $K=Z\subset J$. Bei T gilt dann $|K|\ge5$, bei N $|K|=3$. Für die anderen zulässigen Defektränge ist kein Schluss $K\subset J$ gestattet; die bekannten Einschränkungen aus DQ §§3–6 können übernommen werden, ohne diese Ränge selbst anzugreifen. Insbesondere DQ §4 schließt für $\rho=2$ den kollinearen K-Träger aus. Daraus folgt in diesem Zweig $K\not\subset J$, nicht der Ausschluss einer kollinearen Teilmenge Z. Die Skalare $s_L/n_L(P)$ allein ändern diese Tatsache nicht.

### 1.4 Kapazität und Produktrang

**hergeleitet (Prosa)** — Schreibe $J_P^{\rm im}=\operatorname{im}M_P$, $r_P=\dim J_P^{\rm im}$ und $b_i=\#\{P:r_P=i\}$. Die Produktformen der zehn β-Stellen haben Rang neun nach PR (P1). Für

\[
 \mathcal L(P^2\otimes v)=P\otimes[\chi\mapsto\chi(P\otimes v)]\in F^3\otimes H^*
\]

gilt $\mathcal L(Tz_s)=P_s\otimes\ell_s$; deshalb $\operatorname{rk}\mathcal L=9$ und $\dim(\ker\mathcal L/I)=17-9-7=1$ (KD10). Die lokale Zusatzkerndimension und die Relationsdimension der lokalen Produktbilder summieren sich also zu eins. Dies ist mehr als ein Budget für Markierungen und wird im System durch einen exakten Produktmatrixrang erfasst.

**hergeleitet (Prosa)** — KD11 trägt: Drei nichtkollineare volle Bildblöcke füllen mit ihren kontrahierten Zweierbildern die sechs Dimensionen von $\pi_0I$. Die zu ihren Punkten dualen Formen $f_i$ liefern dann die drei Korangformen $\chi_i=f_i\otimes P_i^{[2]}$. Der nichtnullige Tensor $\sum f_i\otimes\chi_i$ annihiliert alle Produktformen, weil $\sum f_i(P)^2 P_i^{[2]}=P^{[2]}$ (**Charakteristik 2**) und $T_PG_P\subseteq(P^{[2]})^\perp$. Widerspruch zu Rang neun. Drei volle Bildblöcke sind daher kollinear. Sie erzeugen durch ihre Normalenrichtungen einen nichtnulligen Kontraktionskern mit genau drei Trägerpunkten, also ganz Q. Somit gilt bei $b_2=3$ Alternative N; die drei vollen Bildblöcke sind genau Z auf J. Die verbleibende Bilddimension eins muss nach ST8 einen einzigen Einerblock $R\in J\setminus K$ tragen; alle defekten Geraden gehen durch R, also $1\le t\le4$. In diesem Fall ist sogar $I$ vollständig auf J getragen, $\pi_0I=\ker j\otimes F^3$ (Dimension sechs), und $H=j\otimes(F^3)^*$. Die drei vollen Blöcke und R haben keine β-Nullrichtung; ein weiterer Block auf J wäre wegen N ohne Normalenrichtung ein Einerblock. Ein solcher Block, falls vorhanden, hätte Bildrang null und seine β-Stelle würde wegen $H|_{J}=0$ eine Nullzeile im Produktsystem liefern. Deshalb darf höchstens **eine** solche β-Stelle auf J hinzukommen. Die Aussage „alle β-Stellen außerhalb J“ gilt also nur, wenn es keinen solchen zusätzlichen Block gibt; im System wird er nicht ausgeschlossen.

**hergeleitet (Prosa)** — Für tatsächlich lokalisierte Geraden bleibt KD12 korrekt. Die Bildränge erfüllen $b_1+2b_2=7$, $0\le b_2\le3$. Rang-eins-Bildblöcke tragen höchstens eine lokalisierte Normale; die vollen Blöcke insgesamt höchstens $c(b_2)$ mit $c=(0,4,7,9)$, weil die Normalen auf der Vereinigung entsprechender dualer Geraden liegen und das Produkt ihrer Geradengleichungen eine Untermenge der darauf verschwindenden Kubiken erzeugt. Somit $N_\beta\le b_1+c(b_2)$. Zusammen mit ST2 erhält man:

| $b_2$ | $b_1$ | obere Schranke für $N_\beta$ | weitere notwendige Bedingung |
|---:|---:|---:|---|
| 0 | 7 | 7 | $t\ge2$ |
| 1 | 5 | 9 | keine zusätzliche aus ST2 |
| 2 | 3 | 10 | keine zusätzliche aus ST2 |
| 3 | 1 | 10 | N, genau ein defekter Zielpunkt, $t\le4$ |

In N verbrauchen die Z-Punkte mindestens drei Bilddimensionen; bei $b_2=3$ alle sechs dort. Die defekten Zielpunkte werden nicht als lokalisierte Geraden mitgerechnet; an einem einzigen Einerblock können mehrere defekte Geraden zusammentreffen. Für T gilt $b_2\le2$, denn drei volle Blöcke erzwingen N. Die restlichen Bilddimensionen und die Eigenstellenkapazität (KD16) liefern keinen allgemeinen Widerspruch ohne die gemeinsamen Pfadkoeffizienten.

### 1.5 Kleine Kontrolle: Mehrfachverwendung des Fehlers

**hergeleitet (Prosa)** — Folgendes ist eine symbolische lokale Kontrolle, ausdrücklich **kein SC/FE-Modell**. Arbeite über einem unendlichen Körper der Charakteristik 2, J: $P=(1,x,0)$. Wähle vier verschiedene Werte $0,1,u,r$ und $u\notin\{0,1\}$. Setze $P_x=(1,x,0)$, $v=(0,0,1)$, $w=(r^2,1,0)$ und

\[
 I_0=\bigoplus_{x\in\{0,1,u\}} FP_x^2\otimes v,
 \quad I_R=FP_r^2\otimes w,
 \quad g_0=((1+u)P_0^2+uP_1^2+P_u^2)\otimes v.
\]

Hier bezeichnet $P_0$ den Punkt mit x=0, nicht die Koordinate. Die Summe $I_0\oplus I_R$ ist direkt: drei unabhängige binäre Quadratauswertungen in der letzten Richtung v, dazu ein Vektor mit letzter Richtung w außerhalb Fv. Alle vier Richtungen erfüllen die Frobenius-Orthogonalität. $\pi_0g_0=0$, $g_0=(u+u^2)(0,1,0)^2\otimes v\ne0$, und $\ker(\pi_0|_{I_0\oplus I_R})=Fg_0$. Für verschiedene $c\ne0$ sei $n_c=(r,1,c)$ und $L_c=\ker n_c$. Die Geraden gehen durch $P_r$, meiden die drei Trägerpunkte von $g_0$ und haben $\nu_c=w+c^2v$. Für

\[
 h_c=P_r^2\otimes\nu_c=P_r^2\otimes w+c^2 P_r^2\otimes v
\]

ist der erste Summand der Zielblock, der zweite liegt in $I_0$ (binäre Quadrate). $A_{n_c}$ annihiliert den ersten Summanden und ist invertierbar auf $I_0$; zugleich ist $\pi_0 A_{n_c}h_c=\pi_{n_c}h_c=0$. Also $A_{n_c}h_c=s_c g_0$ mit $s_c\ne0$, und die Komponenten auf den drei Trägerpunkten sind exakt $s_c/n_c(P_x)$ mal die von $g_0$. Die Einschränkung von $n_c$ auf J ist unabhängig von c, die Fehlerkoeffizienten skalieren mit $c^2$; dies verletzt keine der lokalen Gleichungen. Bis zu vier verschiedene c geben unabhängige kubische Auswertungen auf der dualen Geraden: in der Koordinate c sind dies binäre Kubiken bzw. $1,c,c^2,c^3$. Eine solche unabhängige Teilmenge kann über einem unendlichen Körper zu zehn kubisch unisolventen Normalen ergänzt werden, indem man jeweils einen Punkt wählt, an dem eine noch nicht identisch erfasste Kubik nicht null ist. Dies behauptet keine Realisierung der zusätzlichen Ω-Pfade.

**offen** — Die Kontrollfamilie besitzt weder die vollständige Blocksumme der Dimension 17 noch die Operatoren, den Defekt k, die zehn Ω-Paare oder die neunrangige Produktmatrix. Sie zeigt genau, weshalb die Behauptung „mehrere verschiedene Skalare auf demselben Fehlerträger sind schon lokal unmöglich“ nicht aus ST1–ST8 und der Kubikschranke folgt. Die Anwendung der gemeinsamen Operatoren und der Ω-Paarrelationen bleibt erforderlich. Teilfrage 1 schließt nicht; gemäß Auftrag folgt das explizite System und danach Abbruch.

## 2. Teilfrage 2: Polynomsystem (Übergabe an Claude Code)

**hergeleitet (Prosa)** — Das folgende System ist ein notwendiges Ein-Klassen-System. Es enthält keine Annahme über die Koränge der anderen Klassen. Die Gleichungen sind so angegeben, dass die Matrizen unmittelbar aus kleinen Blockmatrizen aufgebaut werden können; alle Rangbedingungen sind polynomial zu übersetzen (Anhang A). Ein Zertifikat `1 in ideal` für alle diskreten Fälle schließt den verlangten Zweig unter den Eingängen aus. Eine Lösung des Systems wäre nur ein Kandidat für weitere Prüfung, kein Brent-Zeuge.

### 2.1 Zulässige Reduktionen

**hergeleitet (Prosa)** — (R1) Man darf $\beta=0$ setzen. Ersetze in allen Rahmen $b\mapsto b+\beta a$, $p\mapsto p+\beta q$, $T\mapsto T$, $N\mapsto M(\beta)=N+\beta T+\beta^2 I$. **Charakteristik 2:** Der gemischte Pfad $Tz$ bleibt gleich, der dritte Pfad wird genau das Quadrat des neuen b. Die Y-Eigenwerte werden um β verschoben; die Eigenbasis $(z_s,\beta_s z_s)$ wird durch den invertierbaren Wechsel $(v,w)\mapsto(v,w+\beta v)$ verschoben. B wird durch eine invertierbare Dreiecksoperation auf seinen drei Komponenten geändert, also bleiben D und k. Die Ω-Paare erfahren einen invertierbaren Paarwechsel und behalten Rang sieben. Die Normalen bleiben gleich. Nachfolgend stehen $b,p,N$ für die neuen Variablen; $E=\ker N$, $I=\operatorname{im}N$, $g=Nk$, $H=(\pi_0I)^\perp$. Keine Division durch einen Spektralwert.

**hergeleitet (Prosa)** — (R2) Man darf $n_L=a_L\times b_L$ und $\lambda_L=1$ wählen. Jede andere Normalisierung von n multipliziert $\nu$ mit einem nichtnulligen Quadrat. Die Rohpfad- und Paargleichungen erlauben unabhängige nichtnullige Spaltenskalierung je L, ebenso $s_L$; sämtliche Ränge, Inzidenzen und Unerfüllbarkeitsaussagen bleiben gleich. Wer diese Skalierung vermeiden will, behält die zehn $\lambda_L\ne0$ in allen Rohspalten. Im Folgenden wird $\lambda_L=1$ benutzt.

**hergeleitet (Prosa)** — (R3) Diskrete Fälle: Wähle Anzahl Zweierblöcke $b\in\{0,\ldots,8\}$. Es gibt $17-2b$ Einerblöcke, insgesamt $p=17-b$ Punkte. Nummeriere die Blöcke mit festen $d_i\in\{1,2\}$, $\sum d_i=17$. Wähle $m_i\in\{0,\ldots,d_i\}$, $\sum m_i=10$, und setze $r_i=d_i-m_i$. Dies sind nur die lokalen Multiplizitäten des einen Wertes 0. Blöcke gleicher $(d_i,m_i)$ dürfen umnummeriert werden; keine Profile der anderen Werte werden aufgeteilt. Die Fallunterscheidung ist vollständig; $\sum r_i=7$. Bei Bedarf zusätzlich in N/T, tatsächliche Träger Z und defekte Geraden verzweigen, wie unten beschrieben. Nicht sämtliche Rang- oder Koordinatencharts auf einmal festlegen.

### 2.2 Variablen und Koordinaten

**hergeleitet (Prosa)** — Für jeden diskreten Fall benutze folgende Primärvariablen (Matrizen sind in der angegebenen Dimension vollständig variabel, soweit nicht als abgeleitet bezeichnet):

| Variable | Dimension / Bedeutung |
|---|---|
| $P_i=(1,x_i,y_i)$ | zwei freie Koordinaten pro Y-Block |
| $G_i$ | $3\times d_i$, Spaltenbasis des letzten Faktors |
| $T_i,N_i$ | je $d_i\times d_i$, lokale Operatoren |
| $E_i$ | $d_i\times m_i$, Spaltenbasis des lokalen Nullraums von $N_i$ (leer für $m_i=0$) |
| $k_i$ | $d_i$-Spalte; $k=(k_i)_i\in F^{17}$ |
| $H_0$ | $3\times9$, Zeilenbasis des Korangraums H |
| $a_L=(1,a_{L,1},a_{L,2}), b_L$ | fünf freie Rahmenkoordinaten pro L, $L=1,\ldots,10$ |
| $s_L$ | ein Defektskalar pro L (Rohspaltenskalierung wie R2) |
| $j$ | drei Koordinaten einer Normalen der Fehlergeraden |
| $z_L=(z_{i,L})_i$ | 17 Blockkoordinaten des Ω-Pfads, linear eliminierbar |

**hergeleitet (Prosa)** — Abgeleitet: $T=\operatorname{diag}T_i$, $N=\operatorname{diag}N_i$, $E_0=\operatorname{diag}E_i$ als $17\times10$-Matrix, $g_i=N_i k_i$, $g=(g_i)_i$, $n_L=a_L\times b_L$, $\nu_L=n_L^{[2]}$, $q_L=a_L\otimes\nu_L$, $p_L=b_L\otimes\nu_L$. Alle Produkte werden in fester lexikographischer Koordinatenordnung gebildet. Keine Variablen für $n,\nu,q,p,g$ nötig; man kann sie ausmultiplizieren oder durch definierende Gleichungen niedriggradig halten.

**hergeleitet (Prosa)** — Baue die $18\times17$-Matrix $X^{\rm raw}$ aus den Spalten $(P_i)_a(P_i)_b(G_i)_{c,h}$ mit $0\le a\le b\le2$, $0\le c\le2$, $h=1,\ldots,d_i$. Dies sind die Koordinaten symmetrischer Tensoren (die gemischte Koordinate wird nicht verdoppelt). Die Diagonalkontraktion ist die Summe der Koordinaten $(0,0,0),(1,1,1),(2,2,2)$. Lösche die Koordinate $(2,2,2)$ und nenne die resultierende quadratische Matrix X. Auf dem Trace-Kern ist diese Löschung ein Isomorphismus; die raw-Spalten liegen darin, sobald (S1) unten gilt. Analog bezeichne $[u]$ die 17 Koordinaten eines raw-Pfadtensors nach dieser Löschung. Baue $C=\pi_0X^{\rm raw}$ als $9\times17$-Matrix aus den Spalten $P_i\otimes G_i[:,h]$. Sie repräsentiert $\pi_0$ in Blockkoordinaten. Ferner $B_0=\left[\begin{smallmatrix} C\\ CT\\ CN\end{smallmatrix}\right]$.

### 2.3 Kernsystem: alle Zeilen sind notwendige Bedingungen

**hergeleitet (Prosa)** — Folgende Bedingungen sind die Kernversion. Die rechte Spalte gibt die Fundstelle oder die vorstehende Herleitung. `rank` bedeutet Rang über dem jeweils betrachteten Körper, nicht Rang nach zufälliger Spezialisierung in GF(2). $a^2$ steht weiter für den symmetrischen Tensor, $a^{[2]}$ für Frobenius.

| Nr. | Gleichungen / Nichtnullbedingungen | Fundstelle |
|---|---|---|
| S1 | $(P_i^{[2]})^tG_i=0$, $\operatorname{rk}G_i=d_i$; $P_i\ne P_j$ für $i\ne j$; $\det X\ne0$ | DQ C7, KV §0 |
| S2 | $\operatorname{rk}C=9$; $B_0k=0$, $k\ne0$, $\operatorname{rk}B_0=16$ | DQ C5, KD §0 |
| S3 | $N_iE_i=0$, $\operatorname{rk}E_i=m_i$, $\operatorname{rk}N_i=r_i$; $\operatorname{rk}(CN)=6$; $Nk\ne0$ | ST1, $m_0=10,\delta_0=3,e_0=0$ |
| S4 | $H_0CN=0$, $\operatorname{rk}H_0=3$ | Definition H, KD10 |
| S5 | $n_L\ne0$; $\det\mathcal V_3(n_1,\ldots,n_{10})\ne0$; $\operatorname{rk}U=7$ | DQ C8, PR §0 |
| S6 | $Xz_L=[a_L^2\otimes\nu_L]$, $XTz_L=[(a_L\otimes b_L+b_L\otimes a_L)\otimes\nu_L]$, $XNz_L=[b_L^2\otimes\nu_L]$ | DQ C2/C8, OKV §1 |
| S7 | $n_L(P_i)z_{i,L}=s_L k_i$ für alle i,L; $(s_1,\ldots,s_{10})\ne0$ | DQ C12/C21 |
| S8 | $\operatorname{rk}[z_{i,1},\ldots,z_{i,10}]=d_i$ für jedes i | DQ §6, dort Bedingung (26) |
| S9 | $\operatorname{rk}[F_0\ U]=10$, mit $F_0=\left[\begin{smallmatrix}CE_0\\ CTE_0\end{smallmatrix}\right]$ | PR A2, KD9, ST1 |
| S10 | $\operatorname{rk}\mathcal P=9$, Definition unten | PR P1/P2, KD10 |
| S11 | $j\ne0$, $j(P_i)N_i k_i=0$ für alle i; $s_Lj(b_L)=0$ für alle L | ST2, ST5, Fehlerziele auf J |
| S12 | $a_L\ne P_i$ für alle L,i | DQ §5.1 (FE) |

**hergeleitet (Prosa)** — In S5 ist $\mathcal V_3$ die $10\times10$-Matrix mit Zeile L gleich den zehn Monomen $n_{L,0}^{u}n_{L,1}^{v}n_{L,2}^{w}$ für $u+v+w=3$; $U$ ist die $18\times10$-Matrix mit Spalten $(q_L,p_L)$. In S9 ist $F_0$ die β-Paarmatrix auf einer Basis von E. Ihre Spalten sind unabhängig, weil $E\cap D=0$ aus $Nk\ne0$, $\ker B_0=Fk$ folgt und $NE_0=0$. Also hat $F_0$ Rang zehn, und S9 ist genau $U'\subseteq\Pi_0$. Alternativ nutze eine $10\times10$-Hilfsmatrix $Z_E$ mit $F_0 Z_E=U$; dies ist keine Einschränkung der zulässigen Ω-Paarrelationen. Insbesondere lässt das System alle drei unabhängigen Relationen unter den zehn Ω-Paaren zu, fordert aber ihre Kompatibilität mit demselben E. Keine drei freien, unabhängigen Fehlerdaten.

**hergeleitet (Prosa)** — Die Produktmatrix $\mathcal P$ in S10 hat Größe $9\times10$. Ihre Spalten sind, für $i=1,\ldots,p$ und $h=1,\ldots,m_i$,

\[
 \mathcal P_{i,h}=P_i\otimes\bigl(H_0(P_i\otimes G_iT_iE_i[:,h])\bigr). \tag{ST9}
\]

Das sind die Koordinaten der Produktformen in einer Basis des dreidimensionalen H. Man muss nicht die konkrete Y-Eigenbasis bei 0 wählen: Ein Basiswechsel von $E_i$ wirkt invertierbar auf den Spaltenblock am festen Punkt. **Charakteristik 2:** Nach R1 ist der Wert 0, daher $p_s=P_s\otimes G_i T_i h_s$ für den β-Eigenvektor; die Vorzeichen stimmen mit KD10. Rang neun auf zehn Spalten ist genau das von P1 geforderte Ein-Schlupf-Budget. Es impliziert Rang neun von $\mathcal L$ und $\dim(\ker\mathcal L/I)=1$. Die übrigen Teilmengenabschätzungen P2 und die Zusatzkerne sind Folgen, keine unabhängig frei einstellbaren Parameter. Die eigentlichen Ausgabespalten $\Gamma_s$ können in diesem notwendigen Test weggelassen werden: Vollrang ist äquivalent zur Existenz einer linearen Linksinversen für die eingeschränkte P1-Abbildung (die vollständigen Brent-Gleichungen werden damit **nicht** ersetzt).

**hergeleitet (Prosa)** — S6 und S7 koppeln die **ganzen** Pfade. Aus S7 folgen ohne Division auch $n_L(P_i)T_i z_{i,L}=s_LT_ik_i$ und $n_L(P_i)N_i z_{i,L}=s_Lg_i$; das ist (C21) mit denselben Skalaren. Ist $s_L\ne0$ und $k_i\ne0$, so muss $n_L(P_i)\ne0$ sein, sonst widerspricht die Gleichung S7. Die Fehlerkomponenten in ST6 sind also bereits exakt erzwungen. Weil $C Nk=0$, $Nk\ne0$ und $\operatorname{rk}N-\operatorname{rk}(CN)=1$, ist Q genau $Fg$. S11 fordert die aus KD6 abgeleitete feste Gerade, nicht die stärkere falsche Gleichung $J=\operatorname{span} K$.

**hergeleitet (Prosa)** — Die Modulo-Gleichungen (KD3)/(KD4) können redundant niedriggradig eingebaut werden, etwa mit zwei Skalaren $\alpha_{L,i}$ pro L:

\[
 (b_{L,0}P_{j,i}+b_{L,i})\,N_jz_{j,L}=\alpha_{L,i}\,N_jk_j
 \quad\text{für }i=1,2\text{ und alle Blöcke }j. \tag{S13}
\]

Diese Gleichungen folgen aus S1–S7 und ST1 durch Kontraktion, auch wenn $b_{L,0}=0$; **Charakteristik 2** erklärt die Pluszeichen. In der Schreibweise S13 ist der Blockindex j keine Normale. Für eine defekte Gerade mit $b_{L,0}=0$ folgt bereits $h_L\in Fg$ und keine affine Lokalisierung. Keine künstliche Ungleichung $b_{L,0}\ne0$ einführen.

### 2.4 Weitere notwendige Verstärkungen (stufenweise zuschaltbar)

**hergeleitet (Prosa)** — Die folgenden Bedingungen sind sämtlich notwendig im übernommenen Rahmen; „zuschaltbar“ bedeutet, dass ihr Weglassen einen schwächeren, nicht einen stärkeren Test ergibt. Beginne mit S1–S12 (und gegebenenfalls S13), dann füge bei Bedarf hinzu:

**(S14) Lokale Begleitmatrixbasis.** Für jeden i führe $2d_i$ skalare Werte $\gamma_{i,h}$ und $d_i$-Spalten $v_{i,h}$ ein, setze die ersten $m_i$ Werte gleich null und die übrigen ungleich null. Für die ersten $m_i$ Spalten dürfen direkt die Spalten von $E_i$ benutzt werden. Fordere

\[
 (\gamma_{i,h}^2 I+\gamma_{i,h}T_i+N_i)v_{i,h}=0,
 \qquad \det\begin{bmatrix}v_{i,1}&\cdots&v_{i,2d_i}\\
 \gamma_{i,1}v_{i,1}&\cdots&\gamma_{i,2d_i}v_{i,2d_i}\end{bmatrix}\ne0.
\]

Quelle: KD §0, DQ (23) wie in §6 verwendet, KV §0. **Charakteristik 2:** Das monische Matrixpolynom hat die Pluszeichen. Keine paarweise Verschiedenheit der nichtnulligen Werte verlangen; mehrfach semisimple Eigenwerte sind erlaubt. Die 34 Stellen werden nur durch ihre lokale Eigenbasis erfasst; keine Klassifikation eines weiteren Korangs.

**(S15) Gemeinsame Rahmenhyperfläche und Operatorinterpolation.** SÄ §0 (S0), falls dieser zusätzliche Eingang benutzt werden soll: Unbekannte Linearformen $g_1,g_2$ auf $F^3$, nicht beide null, und eine lineare Abbildung $\Upsilon:F^3\otimes F^3\to F^3$ (Matrix $3\times9$); schreibe $\Upsilon_P(v)=\Upsilon(P\otimes v)$. Fordere für alle L und i

\[
 g_1(a_L)+g_2(b_L)=0,\quad \Upsilon_{a_L}\nu_L=g_1(b_L)\nu_L,
 \quad \Upsilon_{P_i}G_i=G_i\bigl(g_1(P_i)T_i+g_2(P_i)N_i\bigr).
\]

R1 bewahrt (S0): man ersetzt zusätzlich $g_1\mapsto g_1+\beta g_2$, $g_2\mapsto g_2$, $\Upsilon_P\mapsto\Upsilon_P+\beta^2g_2(P)I$. Die Ω-Gleichung bleibt wegen $g_1(a_L)+g_2(b_L)=0$ erhalten (**Charakteristik 2**). Keine Einschränkung auf skalare $\Upsilon$, keine Fixierung des Ranges von $(g_1,g_2)$.

**(S16) Fehlerträgercharts.** Wahl einer Teilmenge Z der Punkte mit $g_i=N_ik_i\ne0$ genau auf Z, $g_i=0$ außerhalb. Z hat mindestens drei Elemente, alle auf J. Setze $\widetilde g_i=G_i g_i$ (letzter Faktor in der äußeren Darstellung). N: genau drei Z-Punkte, $\widetilde g_i\parallel j^{[2]}$ auf Z. T: mindestens fünf Z-Punkte mit $\widetilde g_i$ nicht proportional zu $j^{[2]}$. Proportionalität durch die drei $2\times2$-Minoren, Nichtproportionalität durch Nichtnulligkeit ihrer Liste. Bei N muss für jede defekte Gerade ein Index i mit $d_i=r_i=1$ ausgewählt werden, $k_i=0$, $P_i\in J$, $b_L=b_{L,0}P_i$, $b_{L,0}\ne0$, und $\nu_L\notin G_i$ (letzte Bedingung als Rang zwei von $[G_i\ \nu_L]$). Mehrere L dürfen denselben i wählen. Bei T darf man **nicht** die Existenz eines Zielblocks verlangen. Für jedes tatsächliche defekte Ziel gilt aber $d_i=1$; dies kann durch Verzweigung in „kein Zielblock“ (einschließlich Fernpunkt) und „Zielblock i“ erfasst werden. Quelle ST5–ST8.

**(S17) Einfache kombinatorische Vorfilter.** $b_2\le3$, bei $b_2=3$ muss N gelten, $Z$ sind die drei vollen Bildblöcke, $1\le t\le4$ (ST5/ST8 und §1.4); die Tabelle §1.4 gilt. Die alten notwendigen Bedingungen DQ C13–C16 und §§4–6 können nach Festlegung der Inzidenzcharts verwendet werden. Dazu, falls nötig, $\rho=\operatorname{rk}[k,Tk,Nk]$ ausrechnen, aber **keinen** Rang a priori ausschließen. Diese Zusatzbedingungen folgen aus dem gemeinsamen Rahmen; die lokalen (C13)–(C15) folgen bereits aus S6, S7 und Blockdirektheit. Ein vollständiges erneutes Aufteilen der Defektränge gehört nicht zum Auftrag. Insbesondere bedeutet $e_\beta=0$ nicht, dass es keinen anderen gemeinsamen Nullstellenwert von $K_2$ gibt.

## 3. Bilanz und Grenze des Zertifikats

**hergeleitet (Prosa)** — Das System kann zuerst mit S1–S12, bei Bedarf S13–S17, geprüft werden. Der stärkste neue geometrische Hebel ist die Alternative ST5 zusammen mit ST8: Im Normalenzweig erzwingt der Fehler einen wirklichen, invertierbaren Einerblock als Ziel, während der transversale Zweig wenigstens fünf Bilddimensionen auf J festlegt. Die Produktmatrix S10, dieselben Rohpfade S6/S7 und die Inklusion S9 sind die verbleibende Kopplung, die der reine Kapazitätsfilter nicht ersetzt. Insbesondere wurden keine freien Fehlerzahlen an einzelnen Blöcken zugelassen.

**offen** — Kein vollständiger Widerspruch und kein Realisierbarkeitsnachweis. Das hier angegebene notwendige System erfasst nicht alle Brent-Ausgabegleichungen oder die vollständige globale Spektralprofilklassifikation; auch die FE-Annahmen jenseits der genannten Eingänge werden nicht rekonstruiert. Diese Weglassungen schwächen die Bedingungen und machen einen Kandidaten noch nicht zu einer tatsächlichen Zerlegung. Ein Unerfüllbarkeitszertifikat des schwächeren Systems wäre dagegen unter den übernommenen Eingängen hinreichend, sofern alle zulässigen diskreten Fälle und Charts behandelt sind. Die Auftragszahl von zehn Profilen mit diesem Schlupfträger wird nicht neu aufgezählt; es wird keine Profilstreichung beansprucht.

**hergeleitet (Prosa)** — Gegenlesepunkte: (i) ST3/ST4, insbesondere Transformation des letzten Faktors und vier Vandermonde-Zeilen; (ii) ST7 und Ausschluss voller Zielblöcke, auch bei Fernpunkt; (iii) lokale Kontrollfamilie, deren Reichweite begrenzt ist; (iv) R1 und S9/S10, insbesondere Basiswechsel auf E und die Behandlung der Nichtnullbedingungen. Keine weiteren Rechnungen nach Teilfrage 2. Ausschließlich der verlangte Schlupfträger ohne Defektwurzel bearbeitet; keine Statusänderung.

---

## Anhang A: Konkrete Umsetzung der Rang- und Nichtnullbedingungen

**hergeleitet (Prosa)** — Grundring $\mathbb F_2[\text{Variablen}]$; gesucht wird über $\overline{\mathbb F}_2$, nicht nur unter den zwei rationalen Werten von GF(2). Eine Lösung über einem beliebigen Körper der Charakteristik 2 würde ein über GF(2) definiertes Polynomideal proper machen. Umgekehrt ist ein properes Ideal mit endlich vielen Variablen über dem algebraischen Abschluss nichtleer (Nullstellensatz). Darum ist ein Einheitsideal über GF(2) ein körperunabhängiges Unerfüllbarkeitszertifikat. Ein bloßer Fehlschlag einer GF(2)-Punktsuche ist keines; die Variablen dürfen nicht mit $x^2+x=0$ belegt werden. Insbesondere muss bei msolve zwischen Punktsuche und idealtheoretischer Unerfüllbarkeit unterschieden werden.

**hergeleitet (Prosa)** — Generatorenrezept (mathematischer Pseudocode, dimensionsparametrisiert; `add` fügt alle skalaren Einträge hinzu, `fresh` erzeugt neue Ringvariablen):

```text
nonzero(v):                      # at least one entry nonzero
    u = fresh(len(v))
    add(sum(u[i]*v[i] for i in indices(v)) + 1)

rank_eq(A, r):
    if r == 0:
        add(A); return
    add(all (r+1)-minors of A)   # empty if r is maximal
    nonzero(list of all r-minors of A)

rank_le(A, r):
    add(all (r+1)-minors of A)
```

Für einen einzelnen nichtnulligen Determinantenwert d genügt $ud+1=0$. Große Minorensysteme kann man durch exakte Rangfaktorisierungen vermeiden:

```text
rank_eq_factored(A of size m x n, r):
    if r == 0: add(A); return
    L = fresh_matrix(m,r); R = fresh_matrix(r,n)
    U = fresh_matrix(r,m); V = fresh_matrix(n,r)
    add(A + L*R, U*L + I_r, R*V + I_r)
```

Die Existenz von L und R mit den beiden Inversengleichungen ist äquivalent zu Rang r. Für Rang höchstens r genügt $A=LR$ ohne Inversengleichungen. Für eine Matrix mit bereits nachgewiesenem Rang r kann eine einzige Inklusionsmatrix wie S9 verwendet werden. Alle Pluszeichen sind Addition in Charakteristik 2. Für verschiedene affine Punkte verwende `nonzero([x_i+x_j,y_i+y_j])`; die Forderung, dass beide Koordinaten verschieden sind, wäre falsch. Für nichtproportionale Vektoren verwende `nonzero` auf der Liste der $2\times2$-Minoren. Niemals eine Summe von Quadraten als Norm-Nichtnullbedingung in Charakteristik 2 einsetzen.

**hergeleitet (Prosa)** — Kleine Matrixfabrik für S1–S12 (Pseudocode, keine ausgeführte Gröbnerrechnung):

```text
for each b = 0,...,8:
    d = [2]*b + [1]*(17-2*b)
    for each m with 0 <= m_i <= d_i and sum(m)==10:
        # permutations of identical (d_i,m_i) may be removed
        build P_i, G_i, T_i, N_i, E_i, k_i, H0, a_L, b_L, s_L, j
        Xraw[:,i,h] = tensor_coordinates(P_i,P_i,G_i[:,h])
        X = delete_trace_coordinate(Xraw)
        C[:,i,h] = kron(P_i,G_i[:,h])
        T,N,E0,k = assemble_blocks(T_i,N_i,E_i,k_i)
        B0 = vstack(C,C*T,C*N)
        n_L = cross(a_L,b_L); nu_L = entrywise_square(n_L)
        q_L = kron(a_L,nu_L); p_L = kron(b_L,nu_L)
        U = matrix_of_columns(vstack(q_L,p_L))
        F0 = vstack(C*E0,C*T*E0)
        Product[:,i,h] = kron(P_i,H0*kron(P_i,G_i*T_i*E_i[:,h]))
        impose S1,S2,S3,S4,S5
        for L in 1,...,10:
            z_L = fresh_vector(17)
            impose S6,S7,S12 for L
        impose S8,S9,S10,S11
        optionally impose S13,...,S17
        translate rank/nonzero as above; form ideal J_case
        # handoff only: test groebner basis for 1 in J_case
```

**hergeleitet (Prosa)** — Variablenzahl: Ohne die $z_L$, Rangzeugen und optionale Erweiterungen sind es höchstens $34+51+66+20+17+27+50+10+3=278$ primäre skalare Variablen (grobe gemeinsame Obergrenze, nicht für einen konkreten Typ optimiert). Die 170 $z_L$-Koordinaten sind linear determiniert. Um sie vor einer Gröbnerrechnung zu eliminieren, setze $\Delta=\det X\ne0$, $\bar z_L=\operatorname{adj}(X)[a_L^2\otimes\nu_L]$. Dann $\bar z_L=\Delta z_L$. Ersetze die zweite und dritte Gleichung S6 durch $XT\bar z_L=\Delta[(a_L\otimes b_L+b_L\otimes a_L)\otimes\nu_L]$ und $XN\bar z_L=\Delta[b_L^2\otimes\nu_L]$. Ersetze S7 durch $n_L(P_i)\bar z_{i,L}=\bar s_L k_i$, wobei $\bar s_L=\Delta s_L$ frei als neuer Skalar benutzt wird. S8 behält denselben Rang, S11 ersetzt s durch $\bar s$, S13 ersetzt z durch $\bar z$ und skaliert $\alpha$ entsprechend. Dies ist auf $\Delta\ne0$ exakt, kann aber die Grade stark erhöhen; die Version mit linearen Blockkoordinaten ist für F4/F5-artige Rechnungen möglicherweise günstiger. Die Wahl der Implementation ist keine zusätzliche mathematische Annahme.

**hergeleitet (Prosa)** — Sinnvolle Reihenfolge für eine spätere kleine Suche: (a) zunächst die diskreten $(d_i,m_i)$-Typen mit $b_2=3$ und der erzwungenen N-/Einziel-Struktur; (b) N mit weniger vollen Bildblöcken; (c) T mit wenigstens fünf transversalen Trägerpunkten. In N/T die Z-Punkte durch Umnummerierung innerhalb gleicher Typen zuerst setzen, die defekten L durch Umnummerierung zuerst. Man darf eine vorhandene nichtnullige Koordinate durch einen zulässigen Skalierungswechsel normalisieren, muss aber alle möglichen Nullcharts abdecken. Eine einzelne willkürliche Geometrie, z.B. sämtliche Fehlerziele verschieden oder alle Normalen in einem festen affinen Chart, ist keine zulässige globale Zertifikatsgrundlage. Keine Gröbnerrechnung oder Feldsuche in dieser Sitzung ausgeführt. Ende des Auftrags.
