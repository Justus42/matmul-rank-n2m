Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ in Charakteristik 2: Spektralbudget für allgemeines u_Ω

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`a79e43a72eb8653227ec88d098fac0c3b7e6c0a9`](https://github.com/Justus42/matmul-rank-n2m/commit/a79e43a72eb8653227ec88d098fac0c3b7e6c0a9). Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-uomega-budget.md` vollständig gelesen; `CLAUDE.md` und `claude/chatgpt-a9-lean-bruecke.md` vollständig (Brücke), `chatgpt-a10-ungerade.md` §§0, 2.2–2.4 (A10), `claude/fable-querschnitt-9-11.md` §3.3 (K3), `chatgpt-a9-uomega7-defektgerade.md` §§1–2 (DQ), jeweils unter `erkundung/char2-allgemein/`, sofern nicht anders angegeben. Frühere Gesprächsinformationen waren eingeblendet; die Ableitung verwendet ausschließlich die genannte Lesebasis. Keine gesperrten Dateien, kein Lean, keine numerische Suche, keine Repo-Änderung. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor.

**hergeleitet (Prosa)** — Ergebnis unter dem Rahmen der Brücke: (9)–(14) übertragen sich. Der einzige zusätzliche Herleitungsschritt ist die Identität $S^{(1)}=J$; hierfür reichen die Dimension des kubischen H-Auswertungsraums und die reine Frobenius-Relation. Es gilt für allgemeines $u_\Omega$ sogar $\sum_\beta\delta_\beta=18-u_\Omega$ sowie $m_\beta\ge 3\delta_\beta$. Damit folgt $u_\Omega\ge7$. Die früheren Eingänge der Brücke und DQ werden nicht nochmals gegengelesen.

## 1. Übertrag von A10 (9)–(14)

**übernommen (Quelle)** — F ist der gemeinsame Körper der Brücke, $\operatorname{char}F=2$, $m=9$, $r=44$. Schreibe $W_0=F^9$, $\mathcal V$ für den geometrischen Zeilenraum (Dimension 17), $S=K'$ für seinen über Zeilenevaluation identifizierten Dualraum. Nach Brücke §§2.1–2.4 gilt

$$
J=HP_1,\quad \dim H=3,\quad \dim J=9,\quad S=HP_2,\quad
C=SP_1=K'\oplus F^\Omega,\quad \dim C=27,
\quad |Y|=34,\quad |\Omega|=10.
$$

Hier bezeichnet $HP_d$ den ausgewerteten Raum der homogenen Formen vom Grad d mit Koeffizienten in H, mit $a_0=1$. Es gibt genau eine quadratische Relation, in der gewählten H-Basis $R=(X_0^2,X_1^2,X_2^2)$. Es gibt keine Ergänzungskoordinaten $G_0$. Die Y-Zeilen $z_t=a_t\otimes q_t$ spannen $\mathcal V$; die Y-Paare $(z_t,b_{0,t}z_t)$ bilden eine Basis von $\mathcal V^2$. Auf allen Stellen gilt $Tz_t=b_t\otimes q_t-a_t\otimes p_t$, $Nz_t=-b_t\otimes p_t$. T,N erhalten die Blöcke $X_P$. Alle diese Eingänge sind unabhängig von $u_\Omega$.

### 1.1 Fehlendes Bindeglied vor (9): $S^{(1)}=J$

**hergeleitet (Prosa)** — Definiere $S^{(1)}=\{f\in S:a_1f,a_2f\in S\}$. Die Inklusion $J\subseteq S^{(1)}$ folgt aus $S=JP_1$. Für die Umkehrung verwende die homogenen H-Formen in der H-Basis der Brücke. Der kubische Auswertungsraum ist $HP_3=SP_1=C$, also von Dimension 27. Der formale kubische Raum hat Dimension $3\cdot10=30$. Sein Kern hat Dimension drei und enthält die unabhängigen Formen $X_iR$ ($i=0,1,2$); folglich besteht der Kern genau aus $\ell R$ mit homogener Linearform $\ell$.

Für $f\in S^{(1)}$ wähle quadratische Vektorformen $F_2,G_2$ mit Auswertungen $f,a_1f$. Dann ist $X_1F_2-X_0G_2=\ell R$. Reduktion modulo $X_0$ ergibt

$$X_1\overline F_2=\overline\ell(0,X_1^2,X_2^2).$$

Die dritte Komponente erzwingt $X_1\mid\overline\ell$, da $X_1$ und $X_2^2$ teilerfremd sind. Also $\overline\ell=cX_1$ mit $c\in F$ (auch c=0 möglich). Nach Kürzen ist $\overline F_2=c\overline R$. Somit $F_2-cR=X_0L_1$ mit linearer H-Form $L_1$. Auswertung bei $a_0=1$ liefert $f\in HP_1=J$. Das ist die in A10 §2.3 über (4) benutzte Identität, hier neu und ohne Verwendung von A10 §2.1 hergeleitet. Keine Division durch 2 und keine Annahme über den Paar-Rang.

### 1.2 (9): Ranggleichheit statt bloßer Schranke

**hergeleitet (Prosa)** — Setze $V_\infty=\ker\pi_0$, $B=(\pi_0,\pi_0T,\pi_0N)$, $D=\ker B$. Nach Brücke §2.5 ist $\pi_0$ surjektiv und $\dim V_\infty=8$. Ferner $A_i=\bigoplus_P P_i I_{X_P}$, $\pi_i=\pi_0 A_i$, und $A_i$ kommutiert mit T,N. Für Ω-Stellen setze $w_{\omega,i}=(A_i-a_{\omega,i}I)z_\omega$ und $c_{\omega,i}=b_{\omega,i}-a_{\omega,i}b_{\omega,0}$.

Wie in A10 §2.3 gilt unter $\mathcal V^*\cong S$ (Auswertung $f_t=\eta(z_t)$): $a_if\in S$ genau dann, wenn $\eta(w_{\omega,i})=0$ für alle ω. Denn auf Y ist das darstellende Funktional zwingend $\eta A_i$, da die Y-z die ganze $\mathcal V$ spannen. Der gemeinsame Annihilator ist nach §1.1 gerade J. Zudem ist J der Annihilator von $V_\infty$ (die q-Koordinaten sind $\pi_0z_t$). Durch Dualität folgt $\operatorname{span}_{\omega,i}w_{\omega,i}=V_\infty$.

Setze $U'=\operatorname{span}\{(q_\omega,p_\omega):\omega\in\Omega\}\subset W_0^2$, $u=u_\Omega=\dim U'$. DQ (C4) ergibt $Bw_{\omega,i}=c_{\omega,i}(0,q_\omega,-p_\omega)$. Auf jeder Ω-Stelle gibt es ein $c_{\omega,i}\ne0$. Wähle $v_\omega=w_{\omega,i}/c_{\omega,i}$ für einen solchen Index und $\hat z_\omega=z_\omega-b_{\omega,0}v_\omega$. In Charakteristik 2 lesen sich A10 (7),(9) daher

$$Bv_\omega=(0,q_\omega,p_\omega),\qquad B\hat z_\omega=(q_\omega,p_\omega,0),$$
$$B(V_\infty)=0\times U',\qquad \boxed{u=8-\dim D},\qquad V_\infty=\operatorname{span}\{v_\omega\}+D.\tag{9A}$$

Die Lifts sind nur modulo D kanonisch; der Beweis braucht keine Wahl eines gemeinsamen Defektgenerators. Bis hierher ersetzen nur die Dimension 8 und §1.1 die A10-spezifischen Eingänge. Der Rangtest an GF(7) aus A10 §2.3 gehört nicht zur Herleitung und wird nicht wiederholt.

### 1.3 (10): Spektrale Schnittrechnung

**hergeleitet (Prosa)** — Schreibe $M(x,y)=x^2 I+xyT+y^2N$ und für $(x,y)\ne(0,0)$

$$\mathcal K(x,y)=\operatorname{span}\{xv_\omega+y\hat z_\omega:\omega\in\Omega\}+D.$$

Das B-Bild ist das Bild von $U'$ unter $(q,p)\mapsto(yq,xq+yp,xp)$; diese Abbildung ist injektiv für jedes Parameterpaar (bei $y\ne0$ aus erster und zweiter, sonst aus zweiter und dritter Komponente). Also $\dim\mathcal K(x,y)=u+\dim D=8$ nach (9A). Ferner ist

$$\pi_0M(x,y)(xv+y\hat z)=x^2yq+xy(xq+yp)+y^2xp=0$$

in Charakteristik 2, und $\pi_0M(x,y)D=0$ nach Definition von D. Somit $M(x,y)\mathcal K(x,y)\subseteq V_\infty$.

Sei $\mathcal B=\{b_{0,t}:t\in Y\}$ die endliche Menge tatsächlich vorkommender Y-Eigenwerte. Für $\beta\in\mathcal B$ definiere

$$M_\beta=M(\beta,1),\ E_\beta=\ker M_\beta,\quad Y_\beta=\{t\in Y:b_{0,t}=\beta\},\quad m_\beta=|Y_\beta|,$$
$$H_\beta=\{\chi\in W_0^*: \chi\pi_0M_\beta=0\},\qquad \delta_\beta=\dim H_\beta=9-\operatorname{rk}(\pi_0M_\beta).$$

Die Begleitmatrix-Eigenbasis der Brücke gibt $\dim E_\beta=m_\beta$: $v\mapsto(v,\beta v)$ identifiziert $E_\beta$ mit dem zugehörigen Eigenraum, dessen Basis die Y-Paare mit Wert β sind. Insbesondere bilden deren z-Vektoren eine Basis von $E_\beta$. Für $\mathcal K_\beta=\mathcal K(\beta,1)$ folgt aus Rang-Nullität

$$\dim(V_\infty\cap\operatorname{im} M_\beta)=8-m_\beta+\delta_\beta,$$
$$\dim(\mathcal K_\beta\cap E_\beta)\ge m_\beta-\delta_\beta.\tag{10A}$$

Letzteres verwendet $\dim\mathcal K_\beta=8$ und die vorherige Bildinklusion. Weder einfache Eigenwerte noch $\dim D=1$ werden benötigt.

### 1.4 (11)–(13): Untergrenze und sogar Gleichheit

**hergeleitet (Prosa)** — Setze $\Pi_\beta=\operatorname{span}\{(q_t,p_t):t\in Y_\beta\}$. Mit der injektiven Abbildung $\iota_\beta(q,p)=(q,\beta q+p,\beta p)$ gilt $B(E_\beta)=\iota_\beta(\Pi_\beta)$ und $B(\mathcal K_\beta)=\iota_\beta(U')$. Die erste Aussage folgt aus der z-Basis von $E_\beta$, die zweite aus den Liftformeln. Der Kern von B auf $E_\beta$ und auf $\mathcal K_\beta\cap E_\beta$ ist jeweils $D\cap E_\beta$, da $D\subseteq\mathcal K_\beta$. Also liefert (10A)

$$\dim(\Pi_\beta\cap U')\ge\dim\Pi_\beta-\delta_\beta,\qquad \dim((\Pi_\beta+U')/U')\le\delta_\beta.\tag{11A}$$

Tatsächlich spannen alle gepaarten Y-Zeilen $W_0^2$. Denn $(v,w)\mapsto(\pi_0v,\pi_0w-\pi_0Tv)$ ist surjektiv wegen der Surjektivität von $\pi_0$ und nimmt auf der Y-Paarbasis $(z_t,\beta_t z_t)$ die Werte $(q_t,p_t)$ an. Die Quotienten in (11A) spannen somit gemeinsam $W_0^2/U'$. Dies liefert den ersten verlangten Baustein:

$$\boxed{\sum_{\beta\in\mathcal B}\delta_\beta\ge18-u}.\tag{12A}$$

**hergeleitet (Prosa)** — Auch die Gegenrichtung aus A10 (13) trägt. Für $\chi\in H_\beta$ sei $f_{\beta,\chi}(q,p)=\chi(\beta q+p)$ und $\mathcal A_\beta$ der Raum dieser Funktionale. Auf Ω folgt das Verschwinden aus $\pi_0M_\beta v_\omega=\beta q_\omega+p_\omega$. Für Y-Stellen mit Eigenwert $\gamma\ne\beta$ gilt

$$\pi_0M_\beta z_t=(\beta+\gamma)(\beta q_t+p_t),$$

also verschwindet $f_{\beta,\chi}$ auch auf $\Pi_\gamma$. Somit $\mathcal A_\beta\subseteq(U')^\perp$; die Summe der $\mathcal A_\beta$ ist direkt: Eine Nullsumme verschwindet nach Auswertung auf $\Pi_\gamma$ für den γ-Summanden allein, der schon auf allen anderen Klassen null ist, also auf dem ganzen Paarraum. Die Abbildung $\chi\mapsto f_{\beta,\chi}$ ist injektiv (zweite Komponente). Daraus folgt $\sum\delta_\beta\le18-u$ und zusammen mit (12A)

$$\boxed{\sum_\beta\delta_\beta=18-u},\qquad (U')^\perp=\bigoplus_\beta\mathcal A_\beta.\tag{13A}$$

Insbesondere sind alle (11A) Gleichheiten und die Quotientensumme direkt, weil ihre Gesamtdimension 18−u erreicht. Rückwärts ergibt das auch Gleichheit in (10A) für den Schnitt mit $E_\beta$ und damit $M_\beta\mathcal K_\beta=V_\infty\cap\operatorname{im}M_\beta$. Das ist kein zusätzlicher Spezialfallfilter, sondern dieselbe Gleichheitsfassung wie in A10 (13).

### 1.5 (14): Brent liefert die zweite Ungleichung

**hergeleitet (Prosa)** — Für $\chi\in H_\beta$ setze die rechte Eingabematrix auf $Y_\chi=(\chi;\beta\chi)$ (zwei Zeilen). Der rechte Faktor des Summanden t ist $\chi(p_t+\beta q_t)$, also $f_{\beta,\chi}(q_t,p_t)$. Nach §1.4 verschwinden sämtliche Ω-Summanden und alle Y-Summanden mit Eigenwert ungleich β. Die echte Brent-Identität des Ausgangsalgorithmus bleibt im bewegten Rahmen gültig. Für beliebige linke Eingaben $X\in F^{3\times2}$ ist daher $X Y_\chi=(X(1,\beta)^T)\otimes\chi$ im Span der $m_\beta$ Ausgabevektoren der Klasse $Y_\beta$. Die Produkte spannen beim Variieren von X und χ den Raum $F^3\otimes H_\beta$ der Dimension $3\delta_\beta$ (der Vektor $(1,\beta)$ ist nichtnull). Somit

$$\boxed{m_\beta\ge3\delta_\beta}.\tag{14A}$$

Dieser Schritt ist charakteristikfrei, benutzt weder die Frobenius-Relation noch (9A) unmittelbar, wohl aber die Annihilationsaussagen aus §1.4 und die tatsächliche Brent-Identität. Ein rein lokales Blockmodell ohne Algorithmus genügt dafür nicht.

## 2. Folgerung und Abhängigkeiten

**hergeleitet (Prosa)** — Da die $Y_\beta$ Y partitionieren, ist $\sum m_\beta=34$. Also

$$34\ge3\sum\delta_\beta=3(18-u_\Omega),\qquad 3u_\Omega-20\ge0.$$

Wegen Ganzzahligkeit folgt **$u_\Omega\ge7$**. Für allgemeines u ist der nichtnegative Gesamtschlupf $\sum_\beta(m_\beta-3\delta_\beta)=3u-20$. Damit gilt K3 im verlangten Rahmen; der Gleichheitsbeweis (13A) ist für die exakte Schlupfformel wesentlich. Die beiden Ungleichungen allein würden nur die entsprechende Schranke liefern.

**übernommen (Quelle)** — DQ §2 liefert getrennt den Ausschluss von D=0 durch die Markierungsrechnung; die Brücke §3 führt diesen Eingang ausdrücklich konditional. Nimmt man ihn hinzu, folgt aus (9A) $u_\Omega\le7$. Damit ist der Übergang zum Spezialzweig begründet, ohne dass seine weiteren Spektralklassen hier berechnet werden.

**hergeleitet (Prosa)** — Zirkularitätskontrolle: (i) §1.1 verwendet ausschließlich das allgemeine A₉-Profil, die eine Diagonalrelation und die Dimension C; (ii) in §1.2 ist D ein beliebiger Kern; (iii) §1.3 benutzt $u+\dim D=8$, nicht einzeln vorgegebene Summanden; (iv) §§1.4–1.5 verwenden die Y-Eigenbasis und Brent, nicht den Markierungsausschluss. Die Frobenius-Relation ersetzt die A10-Mischrelationen ausschließlich beim Beleg von $S^{(1)}=J$; alle nachfolgenden Identitäten ändern nur die Vorzeichen (in Char 2 fallen Plus und Minus zusammen) und die Dimensionen. Weder $u_\Omega=7$ noch $\dim D=1$ noch $\dim D^+=3$ ist Voraussetzung der Budgetableitung. Insbesondere wurde die bereits spezialisierte Zahl 11 aus K3s Quellenabsatz nicht als Eingang verwendet.

**offen** — Die Ableitung steht unter den Rahmenaussagen der Brücke; keine erneute Prüfung ihrer Quellen oder der DQ-Markierungsrechnung und kein eigener Lean-Satz. Kein Schluss auf den Ausschluss des verbleibenden A₉-Spezialzweigs. Die Abbruchregel wird hier eingehalten: keine Berechnung im Zweig $u_\Omega=7$, keine weitere Fallunterscheidung, keine Statusvergabe.
