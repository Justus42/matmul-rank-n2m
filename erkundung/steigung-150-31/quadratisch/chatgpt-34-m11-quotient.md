Außerhalb der Stufen, ungeprüft, kein Status.

# C34 · m=11: Zweite Lesung von A9 und Reichweite des Ausgabequotienten

## §0. Lesestand und Ergebnis

**hergeleitet (Prosa)** — Keiner der in Teil 2 genannten ganzen Zweige fällt durch die Quotientierung: Zwar müssen die Spaltenrichtungen sämtlicher Y-Ausgaben den ganzen rechten Spaltenraum aufspannen, doch ein beliebiger Ausgabekomplementraum enthält nicht automatisch ein vollständiges kleineres Matrixprodukt. Die Raumgleichheit (A9.2), die Kompression (A9.3)–(A9.4) und der Gleichheitsschluss (A9.5)–(A9.7) tragen; ich finde darin keinen algebraischen Fehler.

**übernommen (Quelle)** — Von den neun C32-Verteilungen sind damit sieben durch M=9,10 ausgeschlossen, die achte Alternative $(3,4)+(8,10)$ unter dem in A9 übernommenen Eingang $R(\langle3,2,8\rangle)\ge40$; übrig bleibt $(11,14)$.

**offen** — Für (A9.10) und die Überschusszweige folgt kein allgemeiner weiterer Ausschluss; der fehlende Projektionsschritt wird unten exakt angegeben.

**übernommen (Quelle)** — Lesestand: `Justus42/matmul-rank-n2m`, `main`, SHA `8e193ee4c966d3d61b02376aedcdac9b5b474414`, A9 §§1–4 und die unten bezeichneten Abschnitte von C29–C32, A8 und der Übergabe; derselbe Rahmen SC, FE, $2\ne0$, kein Rahmenwechsel, keine ausgeschlossenen Dateien aufgerufen, kein Lean und keine Repository-Änderung.

## §1. Hauptsache: A9 §1–§3

### 1.1 Voraussetzungen und die volle Bildgleichheit (A9.2)

**übernommen (Quelle)** — A9 ist `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md` (mit Bridge-Kopf vor der Statuszeile). C29 §1, §2.1, §2.7 und §4 liefern im betrachteten d=0-Tupel $m=11,r=54,k=21,|Y|=42,|\Omega|=12,U=D_{\rm err}=0,K'=JP_1$, $Z=F^\Omega$. Die Rohabbildungen $p,q:I\to F^r$ verwenden $I=F^{11}$; $G=F^3$. Alle hier benötigten Rechnungen können auf dem konstanten Körper der Rohdaten (gegebenenfalls nach algebraischer Erweiterung) durchgeführt werden. Schreibe $T_{\rm out}$ für die rohe Ausgabeabbildung nach $G\otimes I$, $C^{out}=\ker T_{\rm out}$ und $W^0=C^{out}|Y$. Wegen $U=0$ ist $C^{out}$ ein Graph mit Abbildung $\Gamma^0:W^0\to F^\Omega$. Die Faseroperatoren $A_i^Y$ erhalten $W^0$. Die Rohpaarabbildung lautet

$$\mathcal L_{\rm roh}:V^3\longrightarrow(F^\Omega)^2,\qquad (f_i)_{i=0}^2\longmapsto\left(\sum_i A_i^{\rm roh} f_i,\sum_i B_i^{\rm roh} f_i\right),\quad V=p_\Omega I+q_\Omega I.\tag{34.1}$$

**hergeleitet (Prosa)** — Nachgerechnet: Die Punktmultiplikation $D_z=A_0+zB_0$ ist im vorhandenen generischen Rahmen invertierbar, und die normierte Paarabbildung mit $a_i=(A_i+zB_i)/D_z$, $b_i=B_i/D_z$ wird aus (34.1) durch die invertierbare punktweise Zweiermatrix mit Zeilen $(D_z^{-1},zD_z^{-1})$ und $(0,D_z^{-1})$ gewonnen. Surjektivität und Kerndimension sind also unverändert. C29 §2.1 leitet den vollen Paar-Rang 24 her, §4 setzt $t=8$ ein. Dann ist $\dim V^3=24$ und die Abbildung tatsächlich bijektiv. Die vierdimensionale Zweiminerlösung aus C29 §4 ist ausdrücklich nicht der Kern von (34.1); ihre Drittminor-Projektion ist injektiv. Kein Rangdefekt wurde in A9 an dieser Stelle unterschlagen.

**hergeleitet (Prosa)** — Nachgerechnet: Bei $t=8,\epsilon_C=0$ hat der rechte Ω-Kern Dimension $22-8=14$ und ist nach C30 (30.2),(30.5) direkte Summe der $(-v_\theta,s_\theta)\otimes E_\theta$. Da $N_\theta\ge3k_\theta$ und $\sum N_\theta=42=3\cdot14$, muss jede Gruppe gesättigt sein. Der Produktraum auf ihrer rechten Eingabe ist $G\otimes E_\theta$, und nur diese Gruppe liefert ihn. Die genau $3k_\theta$ Ausgabespalten bilden daher eine Basis dieses Raumes. Insbesondere ergibt sich (A9.1) ohne zusätzliche Annahme über die Dimension der einzelnen Y-Faser.

**hergeleitet (Prosa)** — Setze $I_*=\sum E_\theta$, $M=\dim I_*$, $V_*=p_\Omega I_*+q_\Omega I_*$. Da der gesamte rechte Ω-Kern in $I_*^2$ enthalten ist, gilt durch Rang-Nullität

$$\dim V_*=2M-14.\tag{34.2}$$

**hergeleitet (Prosa)** — Nachgerechnet, (31.8)–(31.10): Für $e\in E_\theta$ ist $Q(s,v)e|_\Omega$ an der Nullstelle von $D_\theta(s,v)$ null, also $Q(s,v)e|_\Omega=D_\theta(s,v)c_\theta(e)$. Auf Y hat die rohe Quadrik $X=DQ|Y$ ebenfalls den Faktor $D_\theta$, folglich $X(s,v)e=D_\theta(s,v)(sL_{\theta,0}e+vL_{\theta,1}e)$. Die beiden linearen Koeffizienten des Quotienten liegen in $W^0$ (sogar in $C_J$): Die Division durch eine konstante nichtnullige Linearform lässt sich auf dem teilbaren Polynomunterraum durch eine konstante lineare Abbildung auf die Koeffizienten ausführen. Insbesondere funktioniert sie auch an einer Steigung mit $s=0$ oder $v=0$. Da $Q=sq-vp$, sind $q_\Omega e,p_\Omega e$ jeweils skalare Vielfache von $c_\theta(e)$, mindestens einer der beiden Skalare ist nichtnull. Daher ist die Spanne sämtlicher $c_\theta(E_\theta)$ genau $V_*$. Aus (29.15) auf allen drei Rohkoeffizienten, mit Division durch $D_\theta$, folgt

$$\Gamma^0(A_i^Y L_{\theta,0}e)=A_i^{\rm roh}c_\theta(e),\qquad \Gamma^0(A_i^Y L_{\theta,1}e)=B_i^{\rm roh}c_\theta(e)\quad(i=0,1,2).\tag{34.3}$$

**hergeleitet (Prosa)** — Nachgerechnet, (31.11): Die lokale Wurzel-Auswertung $\mathrm{ev}:(W^0)^2\to F^Y$ wendet auf Zeile y den Zweierkoeffizienten $(s_{\theta(y)},v_{\theta(y)})$ an. In einer lokalen Basis $G_P$ ist ihre Matrix zeilenweise proportional zu $[-D_BG_P,D_AG_P]$. Jede Proportionalitätskonstante ist nichtnull, weil $D_y$ eine nichtnullige Linearform ist und $(s_\theta,v_\theta)$ ihre projektive Nullstelle bezeichnet. Die Matrix ist nach (29.14) invertierbar; die Wahl unterschiedlicher Vertreter für die projektiven Nullstellen ändert den Rang nicht. Somit ist ev global ein Isomorphismus von Dimension 42 nach Dimension 42.

**hergeleitet (Prosa)** — Betrachte $\mathcal B$ aus (31.11), also $x\otimes e\mapsto(A^Y(x)L_{\theta,0}e,A^Y(x)L_{\theta,1}e)$ auf der θ-Komponente. Für eine andere Steigung φ gilt auf deren Stelle y: $X_y(s_\phi,v_\phi)e=0$ wegen $D_y(s_\phi,v_\phi)=0$, und $D_\theta(s_\phi,v_\phi)\ne0$. Der dividierte Lift hat dort Wurzelwert null. Für y in derselben Gruppe ist $D_y=d_yD_\theta$ mit $d_y\ne0$, daher lautet sein Wurzelwert $d_yQ_y(\theta)e$. Der θ-Block von $\mathrm{ev}\,\mathcal B$ hat damit genau die Zeilen $d_yP_y\otimes Q_y(\theta)|E_\theta$. Wähle die beiden linken Spalten als feste skalare Vielfache von x so, dass der tatsächliche Produktvektor auf $(-v_\theta,s_\theta)\otimes e$ gleich $x\otimes e$ ist. Die linke Form auf jeder Stelle der Gruppe liefert einen nichtnulligen konstanten Faktor mal $P_y(x)$; die Identitätsfaktorisierung auf $G\otimes E_\theta$ zwingt den Zeilenrang $3k_\theta$. Bei Sättigung ist der Block quadratisch und invertierbar. Weil alle Gruppen gesättigt sind, ist $\mathcal B$ bijektiv. Dies ist eine Blockmatrixrechnung, nicht der Schluss aus der Gleichheit zweier Gesamtdimensionen.

**hergeleitet (Prosa)** — Setze $\mathcal C_0=\sum_\theta c_\theta:\bigoplus E_\theta\to V_*$. Gleichung (34.3) gibt (31.12) auf der ganzen Quelle. Die rechte Seite durchläuft die ganze $\mathcal L_{\rm roh}(V_*^3)$, denn $\mathcal C_0$ ist surjektiv; die linke Seite durchläuft $(\Gamma^0 W^0)^2$, denn $\mathcal B$ ist bijektiv. Also mit $S=\Gamma^0W^0$ (S ist hier Astras Graphbild, nicht die ältere Bezeichnung $S=JP_1$)

$$\boxed{\mathcal L_{\rm roh}(V_*^3)=S\oplus S,\qquad 2\dim S=3(2M-14),\qquad \dim S=3M-21.}\tag{34.4}$$

**hergeleitet (Prosa)** — Unabhängige Dimensionskontrolle: $T_{\rm out}(F^Y)=G\otimes I_*$ nach Sättigung. Der Kern seiner Einschränkung auf Y hat Dimension $21-\dim\Gamma^0W^0$, da er genau der Graphkern mit Ω-Anteil null ist. Der Rang der Y-Ausgabe ist also $42-(21-\dim S)=21+\dim S=3M$. Das stimmt mit (34.4) überein, ersetzt die Raumgleichheit aber nicht. Ergebnis zu A9.2: nachgerechnet, trägt.

### 1.2 Komponentenkompression und (32.4)

**hergeleitet (Prosa)** — Nachgerechnet, C31 §1.3, §§2.2–2.3: Auf einer Faser P, die eine Gruppe θ nicht trifft, hat der dividierte Lift an sämtlichen lokalen Wurzeln den Wert null. Die dortige lineare Auswertungsmatrix ist invertierbar, also ist der ganze dividierte Lift null. Das bedeutet $X_P(s,v)e=0$ identisch für $e\in E_\theta$; weil $D_y$ keine Nullform ist, sind auch beide rechten Rohformen auf P für dieses e null. Der Aufspannschluss gilt damit für alle e einer Komponente. Bei einer Relation zwischen Eingabesummen verschiedener Komponenten kann man die X-Bilder auf jeder Komponente getrennt betrachten; die einzelnen partiellen X-Bilder sind null und wegen des generischen Spaltenrangs von X verschwinden die jeweiligen Eingabesummen. Folglich ist $I_*=\bigoplus_{\mathcal C} I_{\mathcal C}$, und die gesamte rechte Ω-Kerneingabe zerfällt komponentenweise. Für eine Komponente $(m_{\mathcal C},K_{\mathcal C})$ ergibt das $\dim V_{\mathcal C}=2m_{\mathcal C}-K_{\mathcal C}$. Die Gruppenbasisrechnung aus §1.1 beschränkt sich auf diese Komponente; (34.4) gilt entsprechend mit $W^0_{\mathcal C}$ und $V_{\mathcal C}$.

**hergeleitet (Prosa)** — Die Spanne aller Ω-Summandenwertvektoren der eingeschränkten Eingaben ist exakt $\sum_i A_i^{\rm roh}V_{\mathcal C}+B_i^{\rm roh}V_{\mathcal C}=\Gamma^0W^0_{\mathcal C}$. Diese Spanne hat Dimension $a_{\mathcal C}=3m_{\mathcal C}-3K_{\mathcal C}/2$. Ein invertierbarer Koordinatenminor auf dieser Spanne ermöglicht, alle Ω-Summandenwertvektoren linear aus $a_{\mathcal C}$ ausgewählten Koordinaten zu rekonstruieren. Jede ausgewählte Koordinate bleibt das Produkt einer linken und einer rechten Linearform; nur ihre Ausgabespalte wird durch die lineare Rekonstruktion geändert. Die Ausgaben außerhalb des Teilraums $G\otimes I_{\mathcal C}$ können durch eine lineare Retraktion auf diesen Teilraum beseitigt werden (das tatsächliche Produkt liegt darin). Außerhalb der Y-Komponente fallen die rechten Formen weg; innerhalb bleiben $3K_{\mathcal C}$ Terme. Das ergibt als obere Länge, nicht als exakten Tensorrang,

$$r_{\mathcal C}\le 3K_{\mathcal C}+a_{\mathcal C}=3m_{\mathcal C}+\tfrac32 K_{\mathcal C}.\tag{34.5}$$

**hergeleitet (Prosa)** — Nachgerechnet, (32.4): Die normierte Paarabbildung auf $(J|\Omega)^3$ ist injektiv (Unterraum von $V^3$). Ihre erste Projektion hat Bild $K'|\Omega$ wegen $K'=JP_1$. Ihr Kern in dieser ersten Projektion enthält die auf Ω eingeschränkten globalen Syzygientripel, deren zweites Bild den ganzen $Z=F^\Omega$ durchläuft. Der zweite Ausgang hat auf diesem Kern somit Rang zwölf und ist injektiv. Mit $j_\Omega=\dim J|\Omega$ und der Gleichheit der rohen und normierten Graphränge folgt $3j_\Omega=\dim S+12=3M-9$, also $j_\Omega=M-3$. Da $J\subseteq K'$, ist $M-3\le3M-21$, folglich $M\ge9$. Beide Teile von A9 §1 tragen.

### 1.3 A9.3–A9.4: ein zulässiges kleineres Verfahren

**hergeleitet (Prosa)** — Nachgerechnet: Identifiziere die Ausgabe als $G\otimes I$, die linke Eingabe als $L=G\oplus G$, die rechte als $I\oplus I$. Die tatsächliche bilineare Abbildung ist $(x_0,x_1;\eta,\xi)\mapsto x_0\otimes\eta+x_1\otimes\xi$. Auf dem Quotienten durch $G\otimes I_*$ verschwinden sämtliche Y-Ausgabespalten, auch für beliebige rechte Eingaben. Schreibe $\bar c_\omega$ für die projizierte rohe Ausgabe und $\alpha_\omega=(A^\omega,B^\omega)\in L^*$. Definiere

$$D:F^\Omega\to (G\otimes(I/I_*))\otimes L^*,\qquad D(e_\omega)=\bar c_\omega\otimes\alpha_\omega.\tag{34.6}$$

**hergeleitet (Prosa)** — Die Identität des Matrixprodukts liefert nach der Ausgabeprojektion auf der rechten Eingabe $(\eta,\xi)$ genau $D(p_\Omega\eta+q_\Omega\xi)$ als lineare Abbildung der linken Eingabe. Für $(\eta,\xi)\in I_*^2$ ist diese Abbildung null. Weil die rechten Ω-Werte solcher Eingaben ganz $V_*$ durchlaufen, gilt $V_*\subseteq\ker D$. Somit $\operatorname{rk}D\le12-(2M-14)=26-2M$.

**hergeleitet (Prosa)** — Rang-eins-Erhaltung: Sei $B_D\subset\Omega$ eine Auswahl von Indizes, deren Spalten $\bar c_j\otimes\alpha_j$ eine Basis von $\operatorname{im}D$ bilden, und $\lambda_j$ die zugehörigen Koeffizientenfunktionale auf diesem Bild. Wähle irgendeine lineare Sektion $s:I/I_*\to I$ der Quotientenabbildung. Für die verkleinerte rechte Eingabe $(\bar\eta,\bar\xi)$ lauten die neuen rechten Formen $\lambda_j(D(p_\Omega s\bar\eta+q_\Omega s\bar\xi))$. Damit ist der projizierte Produktvektor

$$\sum_{j\in B_D}\bar c_j\,\alpha_j(x_0,x_1)\,\lambda_j\big(D(p_\Omega s\bar\eta+q_\Omega s\bar\xi)\big)=x_0\otimes\bar\eta+x_1\otimes\bar\xi.\tag{34.7}$$

**hergeleitet (Prosa)** — Jede Summandenspalte hat also weiterhin genau eine linke Form, eine rechte Form und eine feste Ausgabe; Nullterme darf man entfernen. Beliebige Linearkombinationen der Spalten von D wären dafür nicht geeignet, die Auswahl aus den ursprünglichen zerlegbaren Spalten ist wesentlich. Ein anderer Schnitt s ändert die geliftete rechte Eingabe nur um $I_*^2$; D annulliert deren Ω-Werte, die Koeffizienten in der gewählten Basis ändern sich nicht. Die Sektion ist lediglich eine Realisierung des Quotienteneingaberaums, kein zusätzlicher Rangschritt. Damit

$$R(\langle3,2,11-M\rangle)\le\operatorname{rk}D\le26-2M.\tag{34.8}$$

**hergeleitet (Prosa)** — Bei $M=9$ ist die rechte Breite zwei und die obere Länge acht; S2 aus Übergabe §7 ergibt $\lceil300/31\rceil=10$, also Widerspruch. Bei $M=10$ ist die rechte Breite eins und die obere Länge sechs; der linke Flatteningrang ist sechs, da alle sechs linken Eingabekoordinaten durch Variation des rechten Zweiervektors getrennt werden. Sechs naive Produkte reichen ebenfalls. Der exakte Rang bei Breite eins ist somit sechs, nicht fünf (letzteres wäre nur die S2-Aufrundung). Hier gibt es keinen bloßen Zahlenwiderspruch. Ergebnis A9.3–A9.4: nachgerechnet, trägt.

### 1.4 A9.5–A9.7: Gleichheitsfall M=10, auch mit Nullausgaben

**hergeleitet (Prosa)** — Nachgerechnet: Die aktiven linken Formen ($\bar c_\omega\ne0$) müssen den sechsdimensionalen linken Dualraum aufspannen. Sonst wäre eine nichtnullige linke Eingabe auf allen aktiven Formen null und würde jeden rechten Zweiervektor auf null multiplizieren; das ist unmöglich. Wähle sechs unabhängige solche Formen $\alpha_i$. Ihre Spalten $\bar c_i\otimes\alpha_i$ sind unabhängig, weil Auswertung auf den dualen Basisvektoren jeweils eine nichtnullige $\bar c_i$ isoliert. Aus (34.8) folgt daher exakt

$$\operatorname{rk}D=6,\qquad \ker D=V_*.\tag{34.9}$$

**hergeleitet (Prosa)** — Partitioniere die aktiven Stellen in Blöcke $J_g$ nach $g=F\bar c_\omega\subset G$ und die inaktiven in $J_0$. Für jede weitere aktive Stelle t schreibe $\alpha_t=\sum_i a_i\alpha_i$ und $D(e_t)=\sum_i b_iD(e_i)$ in den beiden Basen. Der Koeffizientenvergleich liefert für jedes i $a_i\bar c_t=b_i\bar c_i$. Ist $b_i\ne0$, so $a_i\ne0$ und $F\bar c_i=F\bar c_t$. Also liegt $D(F^{J_g})$ im Spann genau der zu g gehörenden Teilmenge der D-Basis. Diese Teilspannen sind direkt. Eine Summe über verschiedene Blöcke liegt genau dann im D-Kern, wenn jede aktive Teilsumme im Kern liegt; der Nullblock liegt ohnehin ganz im Kern. Damit ist der von A9 behauptete Kernzerfall exakt, auch für den Nullblock:

$$V_*=\ker D=\bigoplus_{g\text{ einschließlich }0}(V_*\cap F^{J_g}).\tag{34.10}$$

**hergeleitet (Prosa)** — Die Koordinatenprojektionen $\Pi_g$ erhalten daher $V_*$ und kommutieren mit sämtlichen Diagonalmultiplikatoren in (34.1). Auf jedem $(s,0)$ mit $s\in S$ kann man wegen der **Raumgleichheit** (34.4) ein Urbild in $V_*^3$ wählen und darauf $\Pi_g$ anwenden. Somit $(\Pi_gs,0)\in S^2$ und $\Pi_g S\subseteq S$. Eine bloße Dimensionsgleichheit aus (A9.2) hätte diesen Schluss nicht gerechtfertigt.

**hergeleitet (Prosa)** — Nachgerechnet, (A9.6): Setze $C(e_\omega)=\bar c_\omega$, nun mit Werten in G. Aus der Produktidentität auf $I_*^2$ folgt für jede linke Eintragsrichtung, dass $C$ alle $A_i^{\rm roh}V_*$ und $B_i^{\rm roh}V_*$ annulliert. Nach (34.4) spannen diese S auf. C ist surjektiv, weil der tatsächliche projizierte Produktvektor ganz G durchläuft und keinen Y-Beitrag hat. Also $\dim\ker C=12-3=9=\dim S$ und $\ker C=S$. Eine zweite Kontrolle benutzt den Rohgraphen: $T_\Omega(f)$ liegt im Y-Ausgaberaum genau dann, wenn man es durch ein Y-Bild annullieren kann, also genau dann, wenn $f\in\Gamma^0 W^0$. Wegen $T_{\rm out}(F^Y)=G\otimes I_*$ ist dies hier gerade $\ker C=S$. Die Graphkontrolle ist nicht auf eine bestimmte Wahl des Koordinatenminors angewiesen.

**hergeleitet (Prosa)** — Weil $\Pi_g$ den C-Kern erhält, sind die nichtnulligen Linien $g=C(F^{J_g})$ direkt: Hebe eine Relation $\sum_g u_g=0$, $u_g\in g$, durch Urbilder $f_g\in F^{J_g}$ zu $\sum_g f_g\in\ker C$. Die Blockprojektionen zeigen $f_g\in\ker C$, also $u_g=0$. Die Linien spannen G auf, da C surjektiv ist, und folglich gibt es genau drei unabhängige nichtnullige Linien. Der Nullblock stellt keine vierte Linie dar.

**hergeleitet (Prosa)** — Wähle die drei Dualformen $\gamma_g$, jede annulliert die beiden anderen Linien und nicht die eigene. Für eine rechte Einheitsrichtung der Breite eins ergibt Anwendung von $\gamma_g$ auf die Produktidentität die linke Form $(\gamma_g,0)$ bzw. $(0,\gamma_g)$. Die rechte Einheitsrichtung wird mittels der Sektion in die alte Eingabe gehoben. Nur Stellen in $J_g$ tragen bei, daher enthält der Spann ihrer linken Formen beide unabhängigen Formen. Andererseits liegt dieser Spann nach dem Koeffizientenvergleich zu (34.10) im Spann der zur Linie gehörenden sechs Basisformen; jede der drei Gruppen benötigt mindestens zwei davon. Also sind es je genau zwei und

$$\operatorname{span}\{\alpha_\omega:\omega\in J_g\}=\operatorname{span}\{(\gamma_g,0),(0,\gamma_g)\}.\tag{34.11}$$

**hergeleitet (Prosa)** — An jeder aktiven Stelle sind somit die beiden linken Spalten $A^\omega,B^\omega$ proportional zu derselben Form $\gamma_g$; ihre $3\times2$-Matrix hat Rang höchstens eins. Das widerspricht der Definition von Ω als Menge der Rang-zwei-Stellen (Übergabe, Rahmen; C29 §1 und §2.1; C30 §1.2 setzt dies bei $sA+vB\ne0$ ausdrücklich ein). Im normierten Rahmen sind $c_i=b_i-a_ib_0$ auf Ω nicht beide null; roh gilt $D_z^2c_i=A_0B_i-A_iB_0$. Damit ist an jeder Ω-Stelle ein Zweiminor nichtnull. Die invertierbare Scher- und Normierungsmatrix ändert den Spaltenrang nicht. Diese Unabhängigkeit gilt auch dann, wenn einzelne rechte Rohwerte oder einzelne projizierte Ausgabespalten null sind. Für $J_0$ wird (34.11) gerade **nicht** behauptet; es genügt, dass wegen der Surjektivität von C aktive Stellen existieren. Ergebnis A9.5–A9.7: nachgerechnet, trägt ohne Nichtnullannahme an allen projizierten Ausgaben.

### 1.5 Die Verteilungen von C32

**hergeleitet (Prosa)** — C32 hat tatsächlich neun Zeilen, davon acht Alternativen zur ungeteilten $(11,14)$; die Formulierung „von den acht Verteilungen“ in A9 §0 ist in dieser Zählweise eine kleine Ungenauigkeit, kein mathematischer Fallverlust. Unabhängig nachgerechnet aus $K\in2\mathbb Z_{>0}$, $m\le K<2m$, $38m\le31K$, $\sum K=14$, $9\le M\le11$: Die neun ungeordneten Zahlenverteilungen sind genau die nachstehenden. Ich habe dafür die Typen und die Summen erneut mit Python (Standardbibliothek) enumeriert, nicht die Y-/Ω-Matrixrealisierung und nicht sämtliche Teilmengenmodelle von C32 §2 erneut geprüft.

| M | Verteilung(en) $(m_{\mathcal C},K_{\mathcal C})$ | Ergebnis |
|---:|---|---|
| 9 | $(9,14)$; $(3,4)+(6,10)$; $(4,6)+(5,8)$ | **hergeleitet (Prosa)** — alle drei durch (34.8), Länge 8 für Breite 2, ausgeschlossen. |
| 10 | $(10,14)$; $(3,4)+(7,10)$; $(4,6)+(6,8)$; $(3,4)+(3,4)+(4,6)$ | **hergeleitet (Prosa)** — alle vier durch (34.9)–(34.11) ausgeschlossen. |
| 11 | $(3,4)+(8,10)$ | **übernommen (Quelle)** — (34.5) liefert 15 und 39; unter dem in A9 ausdrücklich genannten Eingang $R(\langle3,2,8\rangle)\ge40$ entfällt die zweite Komponente. |
| 11 | $(11,14)$ | **offen** — (34.5) gibt 54; kein Quotient mit positiver Breite. |

**übernommen (Quelle)** — Die körperunabhängige Untergrenze 40 für Breite acht wird in A9 §3 als zusätzlicher Auftragseingang angeführt. In den für diese Lesung erlaubten Grundlagen ist sie nicht eigenständig hergeleitet; S2 allein ergibt nur $\lceil1200/31\rceil=39$. Deshalb ist die Streichung $(3,4)+(8,10)$ hier als korrekt **unter diesem Eingang**, nicht als neue unabhängige Herleitung von R(8) markiert. C32s ursprüngliche Kompressionszahlen sind sämtlich nachgerechnet; für seine weitergehenden skalaren Teilmengentests und das konkrete Y-Modell in §3 bleibt der Status nur gelesen.

## §2. Übertragung auf die Überschusszweige

### 2.1 Was trotz Überschuss von der Gruppenbasis übrig bleibt

**übernommen (Quelle)** — Für m=11 gelten C30 (30.10)–(30.11) mit $K=\sum k_\theta=22-t-l$, $l=0$ bei $\epsilon_C=0$ und $l\ge1$ bei $\epsilon_C=1$. Für m=10 Fall 1 liefert A8 den ganzen rechten Kern als Gruppendirektsumme, also $K=20-t$. Sei in diesem Abschnitt $N=|\Omega|$, $E=|Y|-3K=\sum e_\theta$ die Überschusszahl (nicht ein Eingaberaum), $M=\dim I_*$ wie zuvor und $t=\dim V$. Die Paarabbildung hat vollen Rang $2N$ nach C29 §2.1 bzw. C32 §4.

**hergeleitet (Prosa)** — Die Identitätsfaktorisierung der θ-Gruppe zwingt weiterhin den Zeilenrang $3k_\theta$ auf der eingeschränkten Eingabe, auch wenn sie jetzt $N_\theta>3k_\theta$ Zeilen besitzt. Folglich bleibt $\mathcal B$ injektiv und (31.12) als Abbildungsgleichung gültig. Aber ihr Zielraum hat Dimension $|Y|$, ihre Quelle Dimension $3K$, also hat ihr Bild exakt die Kodimension E. Das Gleichheitsargument von (34.4) wird nur zur Inklusion $\mathcal L_{\rm roh}(V_*^3)\subseteq S^2$, da die beiden Graphbilder aus der Quelle nicht mehr den ganzen Raum unabhängig durchlaufen müssen. Bei $\epsilon_C=1$ liegt außerdem nicht automatisch der gesamte rechte Ω-Kern in $I_*^2$. Bei t=9,10 für m=11 und t=8,9 für m=10 ist die volle Paarabbildung nicht injektiv. Die drei Verluste sind voneinander zu unterscheiden: ungesättigte Ausgabespanne, fehlende Surjektivität der Gruppenbasis, gegebenenfalls zusätzliche rechte Kette oder Paarabbildungskern.

**hergeleitet (Prosa)** — In C32 §4 bleibt (32.7) für eine abgeschlossene und vollständig gesättigte Komponente von m=10 gültig: Ihre lokale Gruppenbasis ist quadratisch, die Trägertrennung wie in §1.2 gilt ohne globale Sättigung und A8 zerlegt den ganzen rechten Kern nach Steigungsgruppen; daher ist $\dim V_{\mathcal C}=2m_{\mathcal C}-K_{\mathcal C}$. Mit $\nu_{\mathcal C}=\dim\ker(\mathcal L_{\rm roh}|V_{\mathcal C}^3)$ erhält man $2a_{\mathcal C}=3(2m_{\mathcal C}-K_{\mathcal C})-\nu_{\mathcal C}$ und die obere Länge $3m_{\mathcal C}+3K_{\mathcal C}/2-\nu_{\mathcal C}/2$. Das ist keine Aussage für eine ungesättigte Komponente, und es ist ohne die volle Kernzerlegung auch keine automatisch gültige Formel für $\epsilon_C=1$. Die ungeteilte m=10-Komponente muss ungesättigt sein, da 38 kein Vielfaches von drei ist.

### 2.2 Allgemeiner Spaltenquotient: eine stärkere notwendige Aussage

**hergeleitet (Prosa)** — Der geeignete Raum für eine Quotientierung lässt sich ohne Steigungszerlegung beschreiben. Bezeichne die rohe Y-Ausgabespanne mit $\mathcal O_Y\subset G\otimes I$, und definiere zwei verschiedene Spaltenräume:

$$I_{\rm in}=\{e\in I:G\otimes e\subset\mathcal O_Y\},\qquad I_{\rm col}=\operatorname{span}\{c_{y,i}:y\in Y,\ i=0,1,2\}.\tag{34.12}$$

**hergeleitet (Prosa)** — Hier ist $c_{y,i}\in I$ die i-te Zeile der Y-Ausgabematrix. $I_{\rm in}$ ist der größte Spaltenraum, dessen vollständiger G-Tensorraum in der Y-Ausgabe enthalten ist; $I_{\rm col}$ ist der kleinste Spaltenraum, dessen G-Tensorraum alle Y-Ausgaben enthält. Insbesondere $G\otimes I_{\rm in}\subseteq\mathcal O_Y\subseteq G\otimes I_{\rm col}$. Aus den Produkten auf einer Steigungsgruppe folgt $G\otimes E_\theta\subset T_{\rm out}(F^{Y_\theta})$ **auch ohne** Sättigung. Somit $I_*\subseteq I_{\rm in}\subseteq I_{\rm col}$. Anders als im Nullüberschuss müssen diese Räume nicht gleich sein.

**hergeleitet (Prosa)** — Entscheidender Zusatz, auch für die Kette bei $\epsilon_C=1$: Für jede rechte Eingabe $(\eta,\xi)$ im gesamten Ω-Kern $\mathcal K$ wird das Produkt allein durch Y-Stellen geliefert. Durch Wahl der linken Spalten $(x,0)$ und $(0,x)$ mit beliebigem x folgt $G\otimes\eta,G\otimes\xi\subseteq\mathcal O_Y$. Daher

$$\boxed{\mathcal K=\ker[p_\Omega,q_\Omega]\subseteq I_{\rm in}^2\subseteq I_{\rm col}^2.}\tag{34.13}$$

**hergeleitet (Prosa)** — Dies benutzt die Produktidentität und nicht die Invarianz des rechten Kerns. Für jeden Zwischenraum $I_0$ mit $I_{\rm in}\subseteq I_0\subseteq I$ setze $h_0=m-\dim I_0$ und $V_0^{\rm quo}=p_\Omega I_0+q_\Omega I_0$ (nicht der ältere Richtungsraum $V_0$). Die gesamte Kerndimension ist $2m-t$, und (34.13) liefert exakt

$$\dim V_0^{\rm quo}=2(m-h_0)-(2m-t)=t-2h_0.\tag{34.14}$$

**hergeleitet (Prosa)** — Speziell für $I_0=I_{\rm col}$ verschwinden alle Y-Ausgaben modulo $G\otimes I_0$. Die Konstruktion aus §1.3 gilt unverändert und liefert

$$R(\langle3,2,h_0\rangle)\le \operatorname{rk}D\le N-t+2h_0.\tag{34.15}$$

**hergeleitet (Prosa)** — Für die Fälle mit $N-t=2$ oder 3 ist jede positive Breite unmöglich: Bei $h_0=1$ ist die rechte Seite 4 oder 5, kleiner als der linke Flatteningrang 6; bei $h_0\ge2$ ist schon $2h_0+3<\lceil150h_0/31\rceil$. Dies betrifft m=11,t=9 (unabhängig von $\epsilon_C$), m=11,t=10 sowie m=10,t=8 oder9. Der Schluss gilt für den **Spaltenraum aller Y-Ausgaben**, nicht nur für die gesättigten Gruppen.

**hergeleitet (Prosa)** — Für m=11,t=8,$\epsilon_C=1$ ist $N-t=4$. Bei $h_0\ge2$ ist $2h_0+4<\lceil150h_0/31\rceil$. Bei $h_0=1$ bleibt die Gleichheitslänge 6. Auch hier trägt ein Gleichheitsargument **ohne** Sättigung: Sei $C(e_\omega)=\bar c_\omega\in G$ die Spaltenquotientenausgabe. D hat Rang 6, $\ker D=V_0^{\rm quo}$ mit Dimension 6 nach (34.14), C hat Rang 3. Aus der Produktidentität auf $I_0^2$ folgt $\mathcal L_{\rm roh}((V_0^{\rm quo})^3)\subseteq(\ker C)^2$. Weil t=8, ist die Paarabbildung bijektiv; die linke Seite hat Dimension 18, die rechte ebenfalls. Somit gilt die Raumgleichheit, die im ursprünglichen Nullüberschuss aus (31.12) kam:

$$\mathcal L_{\rm roh}((V_0^{\rm quo})^3)=(\ker C)^2.\tag{34.16}$$

**hergeleitet (Prosa)** — Der Blockzerfall von $\ker D$ aus (34.10), die daraus durch (34.16) folgende Invarianz von $\ker C$, der Zerfall in drei unabhängige Ausgabelinien und (34.11) werden wortgleich mit diesen beiden Kernen ausgeführt. Die aktiven linken Formen hätten wieder Rang höchstens eins auf jeder Stelle. Also ist auch die Gleichheitsbreite eins unmöglich. Dies ist eine echte Verallgemeinerung des A9-Arguments, weil (34.16) nur aus den beiden Quotientenrängen und der bijektiven Paarabbildung folgt. Sie braucht weder $\epsilon_C=0$ noch die Identität (31.12).

**hergeleitet (Prosa)** — Zusammengefasst erzwingt die Spaltenquotientierung in **allen** betrachteten Haushalten, einschließlich des Nullüberschusses,

$$\boxed{I_{\rm col}=I.}\tag{34.17}$$

**hergeleitet (Prosa)** — Im Nullüberschuss ist $\mathcal O_Y=G\otimes I_*$ und damit $I_{\rm col}=I_*=I_{\rm in}$; dann ist (34.17) exakt die neue Folgerung $M=11$. Bei Überschuss ist (34.17) schwächer als $I_*=I$ und schwächer als $\mathcal O_Y=G\otimes I$. Sie sagt gerade, dass eine weitere reine Spaltenquotientierung aller Y-Ausgaben nicht möglich ist, nicht, dass die gesamte Y-Ausgabespanne schon alles aufspannt.

### 2.3 Allgemeines Ausgabekomplement: wann bleibt ein vollständiges Teilprodukt?

**hergeleitet (Prosa)** — Prüfe nun die im Auftrag vorgeschlagene weitergehende Projektion auf ein beliebiges Komplement von $\mathcal O_Y$. Äquivalent ist der Quotient $\mathcal O=(G\otimes I)/\mathcal O_Y$. Schreibe $h=m-\dim I_{\rm in}$, $\bar I=I/I_{\rm in}$ und $\mathcal D_Y=\mathcal O_Y/(G\otimes I_{\rm in})\subseteq G\otimes\bar I$ mit $\delta=\dim\mathcal D_Y$. Der Quotient ist $(G\otimes\bar I)/\mathcal D_Y$, nicht automatisch $G\otimes\bar I$. Da jede Gruppen-Ausgabespanne den Raum $G\otimes E_\theta$ enthält und höchstens $e_\theta$ weitere Dimensionen liefert, gilt

$$0\le\delta\le E-3(\dim I_{\rm in}-M)\le E,\qquad \dim\mathcal O=3h-\delta=N-\dim\Gamma^0W^0.\tag{34.18}$$

**hergeleitet (Prosa)** — Die letzte Gleichheit folgt aus $\dim\mathcal O_Y=|Y|-(k-\dim\Gamma^0W^0)=k+\dim\Gamma^0W^0$ und $3m=k+N$. Ferner $h\le\lfloor t/2\rfloor$ aus (34.14). Wenn $h=0$, ist $\mathcal O=0$ und es gibt überhaupt keinen nichttrivialen Ausgabekomplementquotienten. Wenn $h>0$, gilt nach (34.17) notwendig $\delta>0$ (sonst wäre $I_{\rm col}=I_{\rm in}$). Aus einem Komplement von $\mathcal O_Y$ folgt allein nicht, dass $\mathcal D_Y$ eine tensorielle Form hat.

**hergeleitet (Prosa)** — Definiere $D_{\mathcal O}$ wie (34.6) mit Ausgaben in $\mathcal O$. Die lineare Abbildung $D_{\mathcal O}|_V$ hat sogar exakt Rang $2h$: Ihr Rückzug auf die volle rechte Eingabe annulliert genau jene Paare $(\eta,\xi)$, für die das Produkt bei sämtlichen linken Eingaben in $\mathcal O_Y$ liegt. Durch die beiden Einzelspaltenwahlen ist das äquivalent zu $\eta,\xi\in I_{\rm in}$. In Verbindung mit (34.13) folgt $\ker(D_{\mathcal O}|_V)=p_\Omega I_{\rm in}+q_\Omega I_{\rm in}$. Also hat die projizierte bilineare Abbildung (noch nicht unbedingt ein Matrixprodukt!) eine zerlegbare Spaltenbasis-Kompression der Länge höchstens

$$u(h):=\min\{N,\ N-t+2h\}.\tag{34.19}$$

**hergeleitet (Prosa)** — Wann ergibt sich daraus ein echtes kleineres Verfahren? Für die übliche Spalteneinschränkung wähle $J_0\subseteq\bar I$ von Dimension $h'$. Eine lineare Sektion von $\bar I$ nach I liefert die rechte Eingabe für beide Spalten. Auf der tatsächlich erzeugten Ausgabe $G\otimes J_0$ muss die Quotientenabbildung injektiv sein; dann kann man ihr Inverses auf diesem Bild linear auf ganz $\mathcal O$ fortsetzen. Damit bekommt man genau $\langle3,2,h'\rangle$ und eine Länge höchstens $u(h)$, da nur eine lineare Ausgabeabbildung und die rechte Einschränkung hinzukommen. Das benötigte und für diese Konstruktion hinreichende Kriterium ist

$$\boxed{(G\otimes J_0)\cap\mathcal D_Y=0,\qquad \dim J_0=h'.}\tag{34.20}$$

**hergeleitet (Prosa)** — Die Notwendigkeit für diese Konstruktion folgt daraus, dass die tatsächlichen Produkte den ganzen $G\otimes J_0$ aufspannen; eine lineare Rekonstruktion kann auf diesem Spann keinen Kern haben. Bloße Ausgabedimension $\dim\mathcal O\ge3h'$ reicht nicht. Als elementares Gegenbeispiel zur Dimensionsbehauptung wähle $\bar I=F^3$, $\mathcal D_Y=g_1\otimes\bar I$ mit einem Nichtnullvektor $g_1\in G$. Der Quotient hat Dimension 6, aber für jede nichtnullige Eingabelinie J schneidet $G\otimes J$ den Kern in $g_1\otimes J$. Das ist ein Beispiel für den linearen Projektionsschritt, kein Modell der globalen Brent-Gleichungen. Für stärkere Aussagen müsste man die konkrete Lage von $\mathcal D_Y$ kontrollieren. Ich beanspruche keinen Ausschluss allgemeinerer Tensorrestriktionen, welche die beiden rechten Zeilen miteinander mischen oder die linke Eingabe verändern.

**hergeleitet (Prosa)** — Eine nützliche garantierte Mindestbreite ist lediglich $h'\ge\max(0,h-\delta)$: Wähle sukzessive Funktionale auf $\bar I$, deren Kontraktionen $(\operatorname{id}_G\otimes\lambda)$ auf dem bisherigen Restkern in $\mathcal D_Y$ nichtnull sind, solange der Restkern nichtnull ist. Nach höchstens δ Schritten ist der gemeinsame Kern auf $\mathcal D_Y$ null; der gemeinsame Kern der gewählten Funktionale in $\bar I$ hat Dimension mindestens $h-\delta$ und erfüllt (34.20). Der oben genannte Gegenbeispieltyp zeigt, warum man nicht allein aus der Ausgabedimension eine bessere Garantie herleiten darf. Wenn ein größeres $J_0$ aus zusätzlichen Strukturen folgt, ist (34.19) ein sofort anwendbarer Rangtest; ohne eine solche Aussage fehlt der entscheidende Schritt.

### 2.4 Zahlen für jeden Zweig und genaue Grenze

**hergeleitet (Prosa)** — Die Zahlen im Folgenden wurden mit ganzzahliger Python-Arithmetik nachgerechnet. Für m=11 ist $N=12$, $|Y|=42$, für m=10 ist $N=11$, $|Y|=38$. Der Paarabbildungskern ist $3t-2N$. Der h-Bereich bezieht sich auf den maximalen inneren Raum $I_{\rm in}$, nicht bloß auf $I_*$. Für h=0 hat die Projektion keine Ausgabe; für die positive h-Zeile sind alle möglichen Werte von (34.19) angegeben. Bei t=9 mit $\epsilon_C=0$ gilt dieselbe Zahlenzeile für alle drei C29-Haushalte; bei $\epsilon_C=1$ nur für den dortigen $h_K=12$-Haushalt, bei t=8 mit $\epsilon_C=1$ für die beiden $h_K=12$-Haushalte. Für m=10,t=8 sind beide A8-Haushalte erfasst.

| Zweig | K | Überschuss E | $\dim\ker\mathcal L_{\rm roh}$ | $u(1),u(2),u(3),u(4),u(5)$ |
|---|---:|---:|---:|---|
| **hergeleitet (Prosa)** — m=11, t=9, ε=0 | 13 | 3 | 3 | 5, 7, 9, 11, — |
| **hergeleitet (Prosa)** — m=11, t=9, ε=1 | $13-l$ | $3+3l$ | 3 | 5, 7, 9, 11, — |
| **hergeleitet (Prosa)** — m=11, t=10 (ε=0) | 12 | 6 | 6 | 4, 6, 8, 10, 12 |
| **hergeleitet (Prosa)** — m=11, t=8, ε=1 | $14-l$ | $3l$ | 0 | 6, 8, 10, 12, — |
| **hergeleitet (Prosa)** — m=10, t=8 | 12 | 2 | 2 | 5, 7, 9, 11, — |
| **hergeleitet (Prosa)** — m=10, t=9 | 11 | 5 | 5 | 4, 6, 8, 10, — |

**hergeleitet (Prosa)** — Vergleichsuntergrenzen für ein vollständiges Teilprodukt der Breite $h'=1,2,3,4,5$ sind 6,10,15,20,25 (bei eins der exakte linke Flatteningrang, sonst S2). Jede durch (34.20) gewonnene Breite mindestens drei widerspräche schon $N\le12<15$. Bei Breite zwei ist die Zeile genau dann ein Zahlenwiderspruch, wenn der dortige Wert $u(h)<10$ ist. Bei Breite eins ist $u(h)<6$ hinreichend; die Gleichheit bei m=11,t=8,h=1 entfällt zusätzlich durch (34.16), falls die Projektion wirklich alle drei Ausgabereihen einer Eingabelinie erhält. Ein Beispiel für eine bedingte Streichung jenseits der gewöhnlichen Spaltenquotientierung: Bei m=10,t=8,h=3 und $\delta\le1$ liefert (34.20) mindestens Breite zwei und $u(3)=9<10$. Das ist eine bedingte Folgerung, kein ganzer Haushalt-Ausschluss.

**offen** — Die Zahlen erzwingen weder einen nichttrivialen Ausgabekomplementraum noch ein ausreichend großes $J_0$. Insbesondere ist für alle Zeilen mit $l=0$ die Zahlenlage $M=m$ noch erlaubt ($K\ge m$), in der $\mathcal O_Y$ bereits den gesamten Ausgaberaum enthält. Für $\epsilon_C=1$ lässt selbst bei $K<m$ das Budget die volle Y-Ausgabespanne zu: Wähle auf der Ebene der Dimensionszahlen $M=\min(m,K)$; die zur Auffüllung fehlenden $3(m-M)$ Dimensionen sind höchstens E, denn bei t=8 ist $E=3l\ge3\max(0,l-3)$ und bei t=9 ist $E=3+3l\ge3\max(0,l-2)$. Auch die Kette aus (30.9) wird durch (34.13) automatisch in $I_{\rm in}^2$ aufgenommen; sie erzwingt keine positive Quotientenbreite. Diese Rechnung zeigt ausschließlich, dass die Budgets den benötigten echten Quotienten nicht erzwingen, nicht, dass eine solche Vollspanne mit sämtlichen Graphbedingungen realisierbar ist.

**offen** — Präziser Abbruchpunkt für Teil 2: Es fehlt ein Strukturzwang aus den vollständigen Graph- und Relationsgleichungen, der eine Lage von $\mathcal O_Y$ garantiert, bei der (34.20) mit $R(\langle3,2,h'\rangle)>u(h)$ möglich ist. Für einen reinen Spaltenquotienten gibt es diesen Ansatz nicht mehr, weil (34.17) bereits die volle Spaltenunterstützung erzwingt. Für eine beliebige Ausgabeprojektion fehlt der Übergang vom Ausgabekomplement zum vollständigen kleineren Produkt, nicht die Rang-eins-Rekonstruktion nach diesem Übergang. Kein weiterer Versuch mit Listen von Inzidenzbedingungen oder neuen Defektenumerationen.

## §3. Kurz zu (A9.10), ungeteilte Lage (11,14)

**hergeleitet (Prosa)** — Kurzkontrolle der Konstruktion in A9 §4: Die umgruppierte Koeffizientenidentität des ursprünglichen Produkts ist eine quadratische Identitätsmatrix der Größe $6m=66$. Die minimale Rangfaktorisierung der linken $3\times2$-Matrizen hat Zwischenbreite $|Y|+2|\Omega|=66$, daher sind die zwei Faktormatrizen invers. Das Rückprodukt auf den Ω-Blöcken liefert $\beta_u c_t^T[A^u,B^u]=\delta_{tu}I_2$; die beiden Zeilen geben genau (A9.8). Das ist konsistent mit (34.1) und den rohen rechten Zeilen p,q. Für die H-Spalten gilt nach C29 §2.3 $p=-B_i\widetilde h$, $q=A_i\widetilde h$, wie in (A9.9). Bei $I=I_*$ kann eine Eingabebasis aus den $E_\theta$ gewählt werden; ihre rechten Ω-Bilder sind zerlegbare Zweiertensoren. Folglich ist die in A9.10 formulierte Überdeckungsuntergrenze tatsächlich hinreichend für einen Widerspruch.

**offen** — Ein konkreter kurzer Angriff wäre der exakte Rang der $16\times45$-Matrix aus den 36 inversen Zeilenpaaren und den neun H-Paaren (nach Wahl einer V-Basis). Rang mindestens zwölf genügt; in den Rangabfalllagen ist der gesuchte Wert der Tensorrang des zugehörigen Zweischeibenbüschels, nicht sein bloßer Spaltenrang. Die volle Bijektivität von $\mathcal L_{\rm roh}$ macht die inversen Paare berechenbar, erzwingt aber nicht per bloßem Dimensionsvergleich Rang zwölf dieser umgruppierten Matrix. Eine allgemeine Untergrenze oder ein Gegenbeispiel zu (A9.10) liegt mir nicht vor; ich habe keine Suche über Ω-Konfigurationen begonnen.

## §4. Rechenkontrolle und Quellen

**hergeleitet (Prosa)** — Ausgeführte kleine Rechnung mit `python3 -I -B` (Standardbibliothek, keine vollständige Matrix- oder Feldsuche). Sie prüft ausschließlich die neun globalen Zahlenverteilungen, Kompressionslängen und die Quotientenbudgets aus §2.4. Der verwendete Code:

```python
from itertools import combinations_with_replacement
T = [(m,K) for K in range(2,15,2) for m in range(1,12)
     if m <= K < 2*m and 38*m <= 31*K]
rows = []
for n in range(1,4):
    for row in combinations_with_replacement(T,n):
        M = sum(m for m,K in row)
        if sum(K for m,K in row) == 14 and 9 <= M <= 11:
            rows.append((M,row,tuple(3*m+3*K//2 for m,K in row)))
assert len(rows) == 9
for row in sorted(rows):
    print(row)
print('quotient lower bounds:', [6]+[(150*h+30)//31 for h in range(2,6)])
for m,t,N in [(11,8,12),(11,9,12),(11,10,12),(10,8,11),(10,9,11)]:
    Y = 6*m-2*N
    print(m,t,N,2*m-t,Y-3*(2*m-t),3*t-2*N,
          [min(N,N-t+2*h) for h in range(1,t//2+1)])
    for l in range(2*m-t+1):
        K = 2*m-t-l
        E = Y-3*K
        assert 3*(m-min(m,K)) <= E
```

**hergeleitet (Prosa)** — Rohausgabe (Spalten der letzten fünf Zeilen: m,t,N,K bei l=0,E bei l=0,Paar-Kerndimension, obere Längen):

```text
(9, ((3, 4), (6, 10)), (15, 33))
(9, ((4, 6), (5, 8)), (21, 27))
(9, ((9, 14),), (48,))
(10, ((3, 4), (3, 4), (4, 6)), (15, 15, 21))
(10, ((3, 4), (7, 10)), (15, 36))
(10, ((4, 6), (6, 8)), (21, 30))
(10, ((10, 14),), (51,))
(11, ((3, 4), (8, 10)), (15, 39))
(11, ((11, 14),), (54,))
quotient lower bounds: [6, 10, 15, 20, 25]
11 8 12 14 0 0 [6, 8, 10, 12]
11 9 12 13 3 3 [5, 7, 9, 11]
11 10 12 12 6 6 [4, 6, 8, 10, 12]
10 8 11 12 2 2 [5, 7, 9, 11]
10 9 11 11 5 5 [4, 6, 8, 10]
```

**hergeleitet (Prosa)** — Exitcode 0. In der l-Schleife wurden auch die für einzelne Haushalte nicht benötigten l-Werte getestet; die Schleife stellt keine Behauptung ihrer Zulässigkeit auf. Die Rechenkontrolle wiederholt nicht die Matrix- bzw. Gruppen-Teilmenge-Prüfungen aus C32 §2.

**übernommen (Quelle)** — Quellen am Main-SHA aus §0 (nur die vom Auftrag erlaubten Dateien): A9 `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md`, §§1–4; C29 `erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md`, §1, §§2.1,2.3,2.7,3.3,4 (insbesondere (29.14)–(29.16)); C30 `chatgpt-30-m11-rohsteigungen.md`, §§1–2.5; C31 `chatgpt-31-m11-nullueberschuss.md`, §§1.3–1.4,2.1–2.5; C32 `chatgpt-32-m11-komponenten.md`, §§1–4; A8 `erkundung/astra-lage-8/m10-fall1.md`; `erkundung/steigung-150-31/uebergabe-chatgpt.md`, Rahmen und §7. Die Quellenbausteine T7, T8, K1 und S2 werden in den angegebenen Fassungen übernommen, nicht von Grund auf neu hergeleitet. Keine ausgeschlossenen Dateien oder Verzeichnisse aufgerufen; keine Repo-Änderung, kein Lean.

## §5. Abschließende Lesetabelle

| Schritt bzw. Zweig | Ergebnis |
|---|---|
| A9.1, C30 (30.2),(30.5),(30.15) | **hergeleitet (Prosa)** — nachgerechnet: Nullbudget erzwingt Sättigung, rechte Kernzerlegung übernommen und Dimensionsfolge kontrolliert. |
| A9.2, C31 (31.8)–(31.12) | **hergeleitet (Prosa)** — nachgerechnet: Wurzelmatrix invertierbar, jeder gesättigte Block quadratisch; Raumgleichheit (34.4) trägt. |
| C31 (31.13)–(31.14), C32 (32.4) | **hergeleitet (Prosa)** — nachgerechnet: echte Werteraum-Kompression, komponentenweise Trägertrennung, $M\ge9$. |
| A9.3–A9.4 | **hergeleitet (Prosa)** — nachgerechnet: Auswahl zerlegbarer D-Spalten, Sektion zulässig; M=9 ausgeschlossen. |
| A9.5, Zerfall nach $J_g$ | **hergeleitet (Prosa)** — nachgerechnet: Rang 6, Basisvergleich liefert direkte Blockbilder und Kernzerfall einschließlich $J_0$. |
| A9.6, $\Pi_g S\subseteq S$, $\ker C=S$ | **hergeleitet (Prosa)** — nachgerechnet: Raumgleichheit entscheidend; unabhängige Kontrolle über Rohgraph; genau drei nichtnullige Linien. |
| A9.7, Rang zwei auf Ω, $\bar c_\omega=0$ | **hergeleitet (Prosa)** — nachgerechnet: alle aktiven linken Formen hätten Rang höchstens eins, Nullblock unschädlich; M=10 ausgeschlossen. |
| C32-Verteilungen | **hergeleitet (Prosa)** — nachgerechnet: neun Zeilen, sieben durch M=9,10 ausgeschlossen; acht Alternativen zur ungeteilten Zeile, kleine Zählungenauigkeit in A9 §0. |
| $(3,4)+(8,10)$ | **übernommen (Quelle)** — obere Länge 39 nachgerechnet; Streichung benutzt den in A9 übernommenen Eingang R(8)≥40, nicht S2 allein. |
| C32 §2 Teilmengentests und §3 Y-Modell | **übernommen (Quelle)** — nur gelesen, nicht vollständig erneut gerechnet. |
| m=11,t=9,ε=0 (alle drei Haushalte) | **offen** — E=3, Paar-Kern 3; jeder echte Spaltenquotient ausgeschlossen, keine vollständige kleinere Breite aus allgemeinem Ausgabekomplement erzwungen. |
| m=11,t=9,ε=1 ($h_K=12$) | **offen** — E=3+3l; dieselbe Spaltenobstruktion trotz Kette durch (34.13), kein ganzer Ausschluss. |
| m=11,t=10,ε=0 | **offen** — E=6, Paar-Kern 6; dieselbe Spaltenobstruktion, kein ganzer Ausschluss. |
| m=11,t=8,ε=1 (beide $h_K=12$-Haushalte) | **offen** — E=3l; Gleichheitsbreite 1 auch ohne Sättigung durch (34.16) ausgeschlossen, aber kein echter Spaltenquotient erzwungen. |
| m=10 Fall 1,t=8 (beide Haushalte) | **offen** — E=2, Paar-Kern 2; (32.7) auf abgeschlossener gesättigter Komponente kontrolliert; (34.17) gilt, (34.20) nicht erzwungen. |
| m=10 Fall 1,t=9 | **offen** — E=5, Paar-Kern 5; ebenso kein ganzer Ausschluss. |
| (A9.8)–(A9.10), $(11,14)$ | **offen** — inverse Extraktion kurz nachgerechnet, hinreichendes Rangkriterium trägt; allgemeine Ranguntergrenze nicht hergeleitet. |
