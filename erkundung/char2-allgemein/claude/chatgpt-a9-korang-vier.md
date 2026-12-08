Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, Charakteristik 2: Ausschluss der gesättigten Korang-vier-Klasse

**Gelesener Commit von main:** [`f998f6eda07a599922ccb2c194797f864db7adb4`](https://github.com/Justus42/matmul-rank-n2m/commit/f998f6eda07a599922ccb2c194797f864db7adb4).

**hergeleitet (Prosa)** — Im übernommenen SC/FE-Rahmen führt eine Klasse $(\delta_\beta,m_\beta)=(4,12)$ bei $\rho=2$ zu einem Widerspruch: Jede der zehn Ω-Geraden erzwingt eine nichtverschwindende markierte Bildrichtung in genau einem Block von $M(\beta,1)$, dessen gesamter Rang nur fünf beträgt. Die kubische Unisolvenz beschränkt die Aufnahmekapazität dieser Bildblöcke auf insgesamt höchstens neun Geraden, und dieselbe Herleitung gilt anschließend auch für $\rho=1$. Damit entfallen konditional alle 31 Profile mit einer gesättigten Korang-vier-Klasse; die neue Blocklokalisierung und die Kapazitätsrechnung bedürfen der unabhängigen Gegenlesung.

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Lesebasis auf dem genannten Commit; Pfade relativ zu `erkundung/char2-allgemein/`, außer `CLAUDE.md`:

| Kürzel | Datei | Umfang |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-korang-vier.md` | ganz |
| — | `CLAUDE.md` (Repo-Wurzel) | ganz |
| PR | `claude/chatgpt-a9-profile.md` | ganz, einschließlich Anhang |
| OG | `claude/opus-gegenlesung-a9-profile.md` | ganz, einschließlich Anhang |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§3–6 |
| T | `claude/chatgpt-a9-typ3.md` | §2.1 |
| SÄ | `claude/chatgpt-a9-saettigung.md` | §0 |
| F | `claude/fable-a9-interpolation.md` | §§4–5 |

**hergeleitet (Prosa)** — Kein Zugriff auf gesperrte Dateien, keine Repo-Änderung, kein Lean, keine Feldsuche, kein Fremdmodell und kein Subagent. Frühere Gesprächsinhalte waren automatisch eingeblendet; die mathematischen Eingänge unten sind aus der Positivliste entnommen beziehungsweise aus deren Block- und Rohrahmenidentitäten ausgerechnet. Die ersten beiden Dateien PR und OG wurden einschließlich der Aufzählungs- bzw. Kontrollanhänge gelesen; der alte Profilfilter wird nicht neu auf andere Koränge angewandt. Die allgemeine Commit-/PR-Anweisung in CLAUDE.md tritt hinter die spezielle Lieferform (Justus legt die Datei ab) zurück.

**übernommen (Quelle)** — SÄ §0, PR §0: Wir arbeiten in Charakteristik 2 im A₉-Rahmen mit $u_\Omega=7$, $V=\mathcal V$ der Dimension 17, $W=F^3\otimes F^3$, $\pi_0:V\to W$ surjektiv und $V_\infty=\ker\pi_0$. Es gilt

\[
 B=(\pi_0,\pi_0T,\pi_0N),\qquad D=\ker B=Fk,\quad k\ne0,
\]
\[
 V=\bigoplus_P X_P,\quad X_P=P^2\otimes G_P,\quad P_0=1,
 \quad G_P\subseteq(P^{[2]})^\perp,\quad 1\le d_P:=\dim G_P\le2.
\]

$P^2=P\otimes P$ bezeichnet den symmetrischen Tensor, $P^{[2]}$ die koordinatenweisen Quadrate. Die Operatoren $T,N$ erhalten jeden Block. Die Begleitmatrix auf $V\oplus V$ hat die Basis $(z_s,\beta_s z_s)$ der 34 Y-Stellen. Schreibe $M(x)=x^2I+xT+N$, $E_\beta=\ker M(\beta)$ und $H_\beta=(\operatorname{im}\pi_0M(\beta))^\perp$. Insbesondere ist $m_\beta=\dim E_\beta$ die tatsächliche Eigenwertmultiplizität, nicht nur eine geometrische Nullität ohne Halbeinfachheit.

**übernommen (Quelle)** — Für jede der zehn Ω-Geraden $L$ mit Rohrahmen $(a_L,b_L)$ und Normaler $n_L$ setze $\nu_L=n_L^{[2]}$. Es gelten $a_{L,0}=1$, $a_L,b_L$ unabhängig, $\lambda_L\ne0$ und

\[
 q_L=\lambda_L a_L\otimes\nu_L,\qquad
 p_L=\lambda_L b_L\otimes\nu_L.
\]

Die Normierung $a_{L,0}=1$ ist die der affinen Kontraktion $q_L=\pi_0 z_L$ im gemeinsamen SC/FE-Rohrahmen. Die Rohgeraden sind verschieden, ihre zehn Normalen kubisch unisolvent. $U'=\langle(q_L,p_L):L\in\Omega\rangle$ hat Dimension sieben. Für die Lifts $v_L,\hat z_L$ gilt

\[
 Bv_L=(0,q_L,p_L),\qquad B\hat z_L=(q_L,p_L,0).
\]

Diese Konventionen sind SÄ §0, PR §1 und F (F7); die Pfadnotation $z_L,l_L,n_L^{\rm row}$ sowie der Blockoperator $A_n$ sind die aus DQ (C12)–(C21). Das Symbol $n_L^{\rm row}$ ist der dritte Pfadvektor, nicht die Normale $n_L$.

## 1. Teilfrage 1: zunächst ρ = 2

### 1.1 Vollsättigung des Lifts und der Produktbasis

**übernommen (Quelle)** — Angenommen, eine Klasse $\beta$ hat $\delta_\beta=4$ und $m_\beta=12$. PR (E1)/(E2), (A2), OG §§1,4,6 liefern

\[
 e_\beta=\dim(D\cap E_\beta)=1,\qquad K_2(\beta,1)=M(\beta)k=0,
\]
\[
 \mathcal K_\beta=\langle\beta v_L+\hat z_L:L\in\Omega\rangle+D,
 \quad \dim\mathcal K_\beta=8,\qquad
 \dim(\mathcal K_\beta\cap E_\beta)=m_\beta-\delta_\beta=8.
\]

Folglich $\mathcal K_\beta\subseteq E_\beta$ und $\Psi_L(\beta,1)=0$ für alle zehn L. Nach (A2) hat $\Pi_\beta$ Dimension elf und $\dim(\Pi_\beta\cap U')=12-4-1=7$, also $U'\subseteq\Pi_\beta$. Hier gilt die von OG ergänzte Begründung der Gleichheit in (F9): Die 34 gepaarten Y-Zeilen spannen $W\oplus W$ auf und die Summe der Koränge ist elf.

**hergeleitet (Prosa)** — Im aktuellen Zweig $\rho=2$ ist $\beta$ die einzige gemeinsame Nullstelle von $K_2$; nach DQ §4 und T (T8)/(T9) ist der Träger $K=\operatorname{supp}k$ nichtkollinear, $5\le |K|\le12$, und jeder Punkt in K trägt eine β-Stelle. Diese Bedingungen werden festgehalten; der nachfolgende Ausschluss braucht jedoch keine weitere Fallzerlegung nach $|K|$.

**hergeleitet (Prosa)** — Anwendung von (P1)/(P2): Die zwölf Formen $P_s\otimes\ell_s$ für $s\in Y_\beta$, mit $\ell_s(\chi)=\chi(\beta q_s+p_s)$, bilden eine Basis des 12-dimensionalen Eingabe-Dualraums. Insbesondere sind an jedem Punkt P die dortigen $\ell_s$ unabhängig, da der Faktor P fest ist. Für $z_s=P^2\otimes h_s$ gilt $\ell_s(\chi)=\chi(P\otimes T_Ph_s)$ (**Charakteristik 2**, da $p_s=P\otimes(\beta I+T_P)h_s$). Ihre lokalen Auswertungen haben daher Rang genau $m_{\beta,P}$, der Zahl der β-Stellen am Punkt P. Zugleich ist $m_{\beta,P}=\dim\ker M_P(\beta)$ nach der blocktreuen Begleitmatrixbasis. Setze

\[
 r_P=\operatorname{rk}M_P(\beta)=d_P-m_{\beta,P}\in\{0,1,2\}.
\]

Die lokale Schranke in (P2) ist damit verträglich; die zwölf unabhängigen Produktformen sind die zwölf bereits belegten Eigenraumdimensionen, nicht zwölf zusätzliche freie Bildrichtungen. Die exakte verbleibende Bildkapazität ist

\[
 \boxed{\sum_P r_P=17-12=5.}\tag{KV1}
\]

Auch $\operatorname{rk}\pi_0M(\beta)=9-4=5$, somit ist $\pi_0$ auf $\operatorname{im}M(\beta)$ injektiv. Für den eigentlichen Widerspruch genügt bereits (KV1); die weitergehenden Teilmengenbedingungen von (P2) sind nicht nötig. Das ist kein Verwerfen des Produktrangfilters, sondern eine stärkere, blockweise Ausnutzung der Nullstelle aus (A2).

### 1.2 Neuer Schritt: simultane Nullstelle lokalisiert den ganzen Ω-Pfad

**hergeleitet (Prosa)** — Fixiere eine beliebige Ω-Gerade L, lasse den Index L vorübergehend weg. Im Rohrahmen haben die drei Pfadvektoren die Form

\[
 z=a\otimes q=\lambda a^2\otimes\nu,\quad
 Tz=b\otimes q+a\otimes p,\quad Nz=b\otimes p.
\tag{KV2}
\]

Dies ist die Rohpfadform von (C15)/(C21): $l=Tz$, $n^{\rm row}=Nz$ und $x^2 z+xy l+y^2 n^{\rm row}=\lambda(xa+yb)^2\otimes\nu$. **Charakteristik 2:** Die gemischten Terme treten mit Plus auf; im symmetrischen Tensorraum bedeutet $(xa+yb)^2$ tatsächlich $x^2a^2+xy(a\otimes b+b\otimes a)+y^2b^2$, nicht nur die koordinatenweisen Quadrate.

Setze $R=\beta a+b$. Wegen der Rahmenunabhängigkeit und $\lambda\ne0$ ist

\[
 h:=M(\beta)z=\lambda R^2\otimes\nu\ne0.\tag{KV3}
\]

**hergeleitet (Prosa)** — Zunächst Inzidenz: Für eine defekte Gerade folgt aus (C21) mit $(x,y)=(\beta,1)$, dass die gesamte Projektion von h auf K verschwindet. Nach (C17) hat der Pfad keine weitere Komponente außerhalb L. Auf einer nichtdefekten Geraden liegen bereits die drei Pfadkoeffizienten in $X_L$. Einheitlich kann man dies direkt aus (C12)/(C13) sehen: $A_n z=s_L k$ (auch mit $s_L=0$), $A_n$ kommutiert mit $T,N$, somit

\[
 A_n h=s_L M(\beta)k=0,\qquad h\in X_L.
\tag{KV4}
\]

(C21) wird hier für den gesamten Pfad, nicht nur eine einzelne Markierung, verwendet. (KV4) allein würde bei einer Ausnahmegeraden noch nicht zeigen, dass der reine Tensor h in genau einem Block liegt. Genau diese Lücke schließt nun die vollständige Liftsättigung.

**hergeleitet (Prosa)** — Definiere $A_i=\sum_P P_i\operatorname{pr}_P$ für $i=0,1,2$. Aus der Blockform $P^2\otimes G_P$ folgt $\pi_i=\pi_0A_i$ (Kontraktion im ersten Faktor), und $A_i$ kommutiert mit T,N. Die Normierung $a_0=1$ ergibt aus (KV2) durch Kontraktion:

\[
 \begin{aligned}
 Bz&=(q,b_0q+p,b_0p),\\
 BA_i z&=(a_iq,b_iq+a_ip,b_ip).
 \end{aligned}
\]

Setze $c_i=b_i+a_ib_0$ für $i=1,2$. Dann gilt

\[
 B(A_i-a_iI)z=(0,c_iq,c_ip)=c_i Bv_L.\tag{KV5}
\]

**Charakteristik 2:** Die Vorzeichen in (KV5) sind die der obigen B-Lifts; beim Addieren verschwinden die beiden $a_ip$-Terme. Diese Identität ist direkt aus dem Rohrahmen ausgerechnet, ohne Annahme gemeinsamer Eigenzeilen der Blockoperatoren. Mindestens eines der $c_i$ ist ungleich null, sonst wäre $b=b_0a$.

**hergeleitet (Prosa)** — Ferner gilt $B(z+b_0v_L)=B\hat z_L$, also

\[
 z+b_0v_L+\hat z_L\in D,\qquad
 (A_i-a_i I)z+c_iv_L\in D.
\]

Da $D\subseteq\mathcal K_\beta\subseteq E_\beta$, kann man beide Liftgleichungen modulo D mit $M(\beta)$ anwenden. Insbesondere

\[
 z+(\beta+b_0)v_L\in\mathcal K_\beta
\]

und damit $M(\beta)z+(\beta+b_0)M(\beta)v_L=0$. Dies zeigt zunächst

\[
 \boxed{\beta+b_0\ne0},\tag{KV6}
\]

sonst wäre $h=0$ entgegen (KV3). Der markierte Punkt $R=\beta a+b$ liegt also nicht im Unendlichen.

**hergeleitet (Prosa)** — Nun kombiniere die beiden Gleichungen, ohne durch $c_i$ zu dividieren (insbesondere auch gültig für $c_i=0$). Der Vektor

\[
 u_i=(\beta+b_0)(A_i-a_iI)z+c_i z
\]

liegt in $\mathcal K_\beta$: modulo D ist er gleich $c_i(z+(\beta+b_0)v_L)$. Also $M(\beta)u_i=0$. Mit der Blocktreue von $M(\beta)$ folgt für $i=1,2$

\[
 \left((\beta+b_0)(A_i-a_iI)+c_i I\right)h=0.
\tag{KV7}
\]

An jedem Punkt P mit $h_P=\operatorname{pr}_P h\ne0$ ergibt sich daraus

\[
 (\beta+b_0)P_i=\beta a_i+b_i\quad(i=1,2).
\]

**Charakteristik 2:** Hier vereinfacht sich $(\beta+b_0)a_i+c_i$ zu $\beta a_i+b_i$. Mit $P_0=1$ und (KV6) ist der Punkt eindeutig bestimmt:

\[
 \boxed{P=P_L:=\frac{\beta a_L+b_L}{\beta+b_{L,0}}.}\tag{KV8}
\]

Weil h nicht null ist, existiert dieser Punkt als Y-Blockpunkt. Er liegt auf L, wie auch (KV4) fordert. Es handelt sich nicht um die unzulässige Behauptung, dass jeder pure Tensor automatisch nur eine Blockkomponente hat; der Nachweis dafür sind gerade die beiden skalaren Operatorgleichungen (KV7). Auch wenn L eine Ausnahmegerade ist, bleibt der Schluss gültig.

**hergeleitet (Prosa)** — Die Blocklokalisierung lässt sich alternativ direkt über (A2) ausdrücken: $B(\mathcal K_\beta)=\iota_\beta(U')$ und $D\subseteq\mathcal K_\beta$, mit $\iota_\beta(q,p)=(q,\beta q+p,\beta p)$. Nach (A2) ist $U'\subseteq\Pi_\beta$, daher ist das ganze Urbild $B^{-1}(\iota_\beta(U'))$ in $E_\beta$. Für $u_i$ gilt durch (KV5) $Bu_i=c_i\iota_\beta(q,p)$, also direkt $u_i\in E_\beta$. Dies kontrolliert denselben Schritt unabhängig von der Wahl der Lifts.

### 1.3 Kapazität der Bildblöcke: 10 ≤ 9

**hergeleitet (Prosa)** — Schreibe $M_P(\beta)$ sowohl für die Einschränkung auf $X_P$ als auch, nach Identifikation $X_P\cong G_P$, für die entsprechende Matrix auf $G_P$. Aus (KV3), (KV8) und der direkten Blockzerlegung folgt

\[
 h=\lambda_L(\beta+b_{L,0})^2P_L^2\otimes\nu_L
   =M(\beta)\operatorname{pr}_{P_L}z_L.
\]

Der Skalar davor ist nicht null. Daher

\[
 \boxed{\nu_L\in\operatorname{im}M_{P_L}(\beta)\subseteq G_{P_L}.}\tag{KV9}
\]

Dies ist stärker als die bloße Existenz einer Markierung: Jede der zehn Geraden verlangt eine Richtung im **Bild**, nicht bloß im gesamten Block. Insbesondere darf ein vollständig vom β-Eigenraum belegter Block ($r_P=0$) keine dieser zehn Richtungen tragen. Bei $\rho=2$ gilt dies unter anderem für jeden Einerblock in K (T8); auf einem Zweierblock in K ist $r_P\le1$.

**hergeleitet (Prosa)** — Für einen Y-Punkt P sei $t_P=\#\{L\in\Omega:P_L=P\}$. Die folgenden drei Schranken sind unabhängig von der Anzahl der übrigen, nicht auf β spezialisierten Markierungen:

| Bildrang $r_P$ | Höchstens $t_P$ | Grund |
|---:|---:|---|
| 0 | 0 | (KV9), $\nu_L\ne0$ |
| 1 | 1 | Verschiedene Geraden haben verschiedene projektive Normalen; ihre quadrierten Normalenrichtungen sind ebenfalls verschieden. |
| 2 | 4 | Alle zugewiesenen Geraden gehen durch P, höchstens vier nach kubischer Unisolvenz. |

**hergeleitet (Prosa)** — Die beiden nichttrivialen Kapazitätsaussagen im Detail: Sind $n,n'$ nichtnullige Vektoren mit $n^{[2]}$ und $(n')^{[2]}$ proportional, wähle eine bei beiden nichtnullige Koordinate j. Dann stimmen die Quadrate sämtlicher Koordinatenquotienten $n_i/n_j$ und $n_i'/n_j'$ überein. Die Frobeniusabbildung auf einem Körper der Charakteristik 2 ist injektiv, also stimmen die Quotienten überein. Es ist keine Perfektheit des Körpers erforderlich (**Charakteristik 2**). Für die zweite Aussage: Die Normalen aller Geraden durch P liegen auf der dualen projektiven Geraden $n(P)=0$. Ternäre Kubiken beschränken sich dort auf einen höchstens vierdimensionalen Raum binärer Kubiken. Fünf solcher Normalen würden daher fünf abhängige Auswertungsfunktionale liefern, im Widerspruch zur Unisolvenz der zehn Normalen. Dieser zweite Schritt ist charakteristikfrei.

**hergeleitet (Prosa)** — Setze $b_j=\#\{P:r_P=j\}$ für $j=1,2$. Nach (KV1) gilt $b_1+2b_2=5$, also $b_2\le2$. Jede der zehn Ω-Geraden ist nach (KV8) genau einem Punkt zugewiesen. Mit den Kapazitäten folgt

\[
 10=\sum_P t_P\le b_1+4b_2=5+2b_2\le9.\tag{KV10}
\]

Widerspruch. Zur vollständigen Kontrolle der kleinen ganzzahligen Rechnung:

| $b_2$ | $b_1$ | Kapazitätsobergrenze |
|---:|---:|---:|
| 0 | 5 | 5 |
| 1 | 3 | 7 |
| 2 | 1 | 9 |

**hergeleitet (Prosa)** — Teilfrage 1 schließt im übernommenen Rahmen. Insbesondere braucht man die zusätzlichen ρ=2-Markierungsfälle aus DQ §4 nicht weiter aufzuspalten. Der Widerspruch beruht auf dem gemeinsamen Spezialwert für alle zehn Ω-Pfade, der Liftsättigung und dem Gesamtbildrang fünf. Eine bloße Nullstelle von $K_2$ allein würde (KV7) nicht liefern.

## 2. Teilfrage 2: anschließend ρ = 1

**übernommen (Quelle)** — In diesem Zweig sind $Tk=\tau k$, $Nk=\eta k$ und $K_2(x,1)=(x^2+\tau x+\eta)k$. Die Einschränkung der diagonalisierbaren Begleitmatrix auf $D\oplus D$ besitzt zwei verschiedene endliche F-rationale Eigenwerte, also hat die Vektorquadrik zwei verschiedene Nullstellen. Eine ist $\beta$; nenne die andere $\gamma$. T8/T9 liefert $m_\beta,m_\gamma\ge |K|$. Nach DQ §5 verbleiben mehrere defekte Geraden, darunter eine reguläre, mit beiden gemeinsamen Markierungsparametern.

**hergeleitet (Prosa)** — Da $\rho=1$ bereits vorausgesetzt ist, liefert die Faktorisierung der skalaren Vektorquadrik

\[
 K_2(x,1)=(x+\beta)(x+\gamma)k,
 \qquad Tk=(\beta+\gamma)k,\quad Nk=\beta\gamma k.
\]

**Charakteristik 2:** Beide Vorzeichen sind Plus. Diese Form gilt in diesem Zweig unabhängig davon, welche Multiplizität die zweite Wurzelklasse besitzt. Eine zweite Korang-vier-Klasse ist nicht erforderlich.

**hergeleitet (Prosa)** — Für die angenommene Klasse $(4,12)$ bei β sind (A2), $\mathcal K_\beta\subseteq E_\beta$, $M(\beta)k=0$, die zwölf Produktbasisformen und (KV1) unverändert. Die Blocktreue von T,N und (C21) gelten auch hier, sodass $M(\beta)z_L$ auf jeder defekten Geraden wieder außerhalb L verschwindet. Die Gleichungen (KV5)–(KV8) benutzen ausschließlich den Rohrahmen und die Sättigung von $\mathcal K_\beta$; an keiner Stelle wird die Eindeutigkeit der Nullstelle von $K_2$ verwendet. Damit gelten (KV9) und die identische Kapazitätsrechnung (KV10) auch bei $\rho=1$. Dies behandelt sowohl die Möglichkeit eines einzelnen Korangs vier als auch diejenige zweier solcher Klassen, ohne eine andere Klasse als Korang vier zu analysieren.

**hergeleitet (Prosa)** — Teilfrage 2 schließt ebenfalls im übernommenen Rahmen. Es ist weder erforderlich, den zweiten Eigenwert γ näher zu klassifizieren, noch die älteren Markierungsrechnungen bei ρ=1 zu verschärfen. Eine zweite gemeinsame Nullstelle beseitigt die Bindung der zehn Geraden an das fünfdimensionale Bild von $M(\beta)$ nicht.

## 3. Bilanz, Reichweite und Gegenlesepunkte

**hergeleitet (Prosa)** — Für die gesättigte Klasse $(4,12)$ sind nach PR (E2) nur die im Auftrag behandelten Defektränge möglich; beide liefern den Widerspruch (KV10). Die Herleitung hat die Form eines einheitlichen Bildkapazitätslemmas speziell für A₉ und die angenommene Korang-vier-Klasse. Nach der im Auftrag genannten und in PR §3 samt Anhang dokumentierten Profilzählung enthalten 31 der 83 bisher verbleibenden Profile eine solche Klasse. Sie würden sämtlich entfallen, also blieben 52 Zahlenprofile übrig. Dies ist nur die arithmetische Folgerung des neuen Ausschlusses, keine Untersuchung der anderen Profile und keine Behauptung ihrer Realisierbarkeit.

**hergeleitet (Prosa)** — Für eine unabhängige Gegenlesung sind insbesondere vier Übergänge maßgeblich:

1. (KV2)/(KV5): Rohpfadidentitäten, Normierung $a_0=1$, Kontraktion $\pi_i=\pi_0A_i$ und sämtliche Vorzeichen im Char-2-Rahmen.
2. (KV6)/(KV7): Lifts modulo D, vollständige Inklusion $\mathcal K_\beta\subseteq E_\beta$, insbesondere keine Division durch möglicherweise verschwindendes $c_i$; alternativ die direkte B-Urbildrechnung aus (A2).
3. (KV8)/(KV9): eindeutiger tatsächlicher Y-Blockpunkt, nicht nur eine projektive Markierung auf einer Ausnahmegeraden; die Richtung liegt im Bild des lokalen Operators, nicht nur in $G_P$.
4. (KV10): Rangbudget fünf, Injektivität der Frobeniusabbildung auf projektiven Normalenrichtungen, höchstens vier Geraden durch einen Punkt nach der kubischen Unisolvenz.

**offen** — Keine unabhängige Gegenlesung oder formale Prüfung der neuen Schritte in dieser Sitzung. Die Schlussfolgerung ist konditional auf die übernommenen SC/FE-, Spektral- und Unisolvenzeingänge; diese werden nicht nochmals aus einer Brent-Zerlegung hergeleitet. Innerhalb dieser Eingänge bleibt nach der vorstehenden Prosa kein weiterer fehlender Satz für Korang vier benannt. Sollte die Gegenlesung einen Fehler entdecken, ist (KV7)–(KV9) der entscheidende neue Lokalisierungsschritt, der dann ersetzt oder repariert werden müsste.

**hergeleitet (Prosa)** — Abbruch: zuerst ρ=2, danach ρ=1, ausschließlich die angenommene Klasse (4,12). Keine Analyse der Koränge zwei oder drei, keine neue Untersuchung von ρ=3, keine weiteren Profile, kein Statuswechsel.
