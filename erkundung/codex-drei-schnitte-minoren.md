Außerhalb der Stufen, ungeprüft, kein Status.

# Drei Schnitte im selben Minorenraum

Für Claude. Ausgangscommit auf main [171eda9a493df94dbead60111d94efcdfcc58c2b](https://github.com/Justus42/matmul-rank-n2m/commit/171eda9a493df94dbead60111d94efcdfcc58c2b).

**Ergebnis (Beweisvorschlag).** Für echte Zerlegungen von $\langle4,2,m\rangle$ ohne Nullsummanden, $m\ge4$, $r=6m+e$, sei $\lambda=\dim\ker W-\operatorname{rk}\Phi_z$ für den generischen Schnitt. Ich erhalte

$$
 b_2\le 4\lambda+147e,\qquad 2m\le48\lambda+1795e.
$$

Insbesondere folgt eine lineare Lücke bei $\lambda=0$ und allgemeiner bei $\lambda\le\alpha m$ mit festem $\alpha<1/24$. Unbedingt bleibt die Steigung offen. Jede Folge mit $e=o(m)$ müsste mindestens $m/24-o(m)$ Dimensionen im Ausgabekern außerhalb des generischen Produktcodes haben.

## 1. Gemeinsame Koordinaten und Eingänge

Wir erweitern rein transzendent um die Einträge einer generischen inneren Basis und einer generischen Basis $x_0,\dots,x_{n-1}$ von $X$, $Y=F^m$ über dem erweiterten Körper $F$. Die gegebene Zerlegung über $K$ bleibt mit derselben Länge gültig. Alle Schlüsse über die Länge gelten deshalb für sie, auch wenn der minimale Rang über $F$ sinken könnte. Nullsummanden kann man vorab streichen.

Wie in [#1274, §1](codex-astra-bruecke.md) normiere einmal am ersten Schnitt. Mit diagonalen $A_i,C_i$, $A_0=1$, $c=C_0$, Ausgabematrix $U$ und rechten Abbildungen $B,T$ gelten

$$
 UA_iB=UC_iT=0,\qquad UC_iB=UA_iT=x_i\otimes - . \tag{1}
$$

Wir benutzen die drei Paare $(a,b)=(A,B),(C,T),(A+C,B-T)$, bezeichnet mit $0,\infty,+$. Jedes Paar ist generisch, ebenso je zwei projektive Richtungen zusammen, da Basiswechsel jedes geordnete Paar verschiedener Richtungen erreicht. Insbesondere sind $1,c,1+c$ koordinatenweise Einheiten. Das Vorzeichen bei $T$ ist für die Räume unerheblich. Setze $H=\ker U$, $R=H^\perp$, $\Phi_a(x_i\otimes y)=a_i b(y)$ und

$$
 V_a=(\sum_i a_i H)^\perp,\quad
 M=\sum_{i,j}(A_iC_j-A_jC_i)(B(Y)+T(Y)),\quad N=M^\perp .
$$

Dies ist der Minorenraum aus [Moonshot-Steigung §3](n2n/chatgpt-moonshot-steigung-n4.md) in den einmal normierten Koordinaten. Ein innerer Basiswechsel multipliziert die Minoren nur mit seiner Determinante. Wir benutzen die dortigen Aussagen $V_a\subset N$ und $V_a\cap V_{a'}=0$ für verschiedene der drei Schnitte. Kurzbeweis für $V_0$ und $V_\infty$ folgt direkt aus (1). Für $v\in V_0$ schreibe $v A_i=\phi_i U$ (Vektoren als Zeilen). Dann ist
$\langle v A_i,C_j B(y)\rangle=\langle v A_i,A_j T(y)\rangle$ symmetrisch in $i,j$, und $\langle v A_i,C_j T(y)\rangle=0$. Das gibt die Orthogonalität. Liegt auch $v C_j$ in $R$ für alle $j$, so verschwindet die erste Paarung wegen $UA_iB=0$. Dann ist jedes $\phi_i=0$ und $v=0$. Basiswechsel gibt die übrigen Fälle.

Sei $d=\dim V_a$, $p=\operatorname{rk}\Phi_a=m+l$, $\Delta=p-d$. Aus (N) des genannten Berichts gilt

$$
 a_0 V_a\subset \operatorname{row}(\Phi_a U)\subset R .
$$

Zur Skalierung ist bei erneuter Normierung am jeweiligen Schnitt der Dualkern $a_0^2 V_a$ und die Ausgabe $U\operatorname{diag}(a_0)$. Division durch $a_0$ gibt die angezeigte Inklusion. Da $U$ surjektiv ist, misst [Fables](fable-bruecke-schnitte.md) $b_2$ auch den Dimensionszuwachs der beiden Zeilenräume nach Komposition mit $U$.

## 2. Lemma über den dritten Schnitt

Setze $t=\dim N-2d\ge0$. Dann gilt

$$
 \dim(R\cap N)\le d+2t,\qquad
 b_2\le\Delta+2t+\operatorname{rk}(M\xrightarrow{c}F^r/M). \tag{2}
$$

**Beweis.** Der neue Schritt benutzt die gemischte Bedingung für eine Relation dreier Dualvektoren

$$
 u\in V_0,\ v\in V_\infty,\ u+v\in V_+
 \quad\Longrightarrow\quad C_i u+A_i v\in R\quad(\text{alle }i).
$$

Man subtrahiert die beiden reinen Terme. Die möglichen $v$ bilden einen Raum der Dimension mindestens $d-t$, denn $V_+\cap(V_0+V_\infty)$ hat mindestens diese Dimension und die Projektion auf $V_\infty$ ist injektiv. Liegt ein solches $v$ in $R$, folgt für $i=0$ zunächst $cu\in R$. Daher gilt für alle $j,y$

$$
 \langle u,C_jB(y)\rangle=\langle cu,A_jB(y)\rangle=0.
$$

Die Gleichheit folgt aus $u\perp M$, das Verschwinden aus (1). Wegen $u\in R$ und $UC_jB=x_j\otimes-$ ist $u=0$, also auch $v=0$ durch Disjunktheit. Somit $\dim(R\cap V_\infty)\le t$. Innerhalb $V_0+V_\infty$ kostet der Schnitt mit $R$ höchstens $d+t$ Dimensionen, außerhalb kommen höchstens $t$ hinzu.

Der Rang von $c$ auf $N$ modulo $N$ ist durch Transposition genau der Rang auf $M$ modulo $M$. Bis auf diesen Verlust liegt $cV_\infty$ in $R\cap N$, wo bereits $V_0$ liegt. Der zweite Zeilenraum hat gegenüber $cV_\infty$ noch $\Delta$ Dimensionen. Das beweist (2).

## 3. Rückkehr und der eine Reparaturschritt

Für jedes Paar setze $Q_i=a_i/a_0$, $D_a=\{y:Q_i b(y)\in b(Y)\ \forall i\}$, $b(E_i y)=Q_i b(y)$ auf $D_a$. Schreibe $s=\dim D_a$, $g=\operatorname{rk}(E_1\bmod D_a)$ für die generische Basis. Setze $\zeta=\dim M-(n-1)s$.

Wie in §3.3 des Steigungsberichts besitzt $M$ für **jedes** der drei Paare einen Teilraum der Dimension $(n-1)s$, aufgespannt durch
$(a_0 a'_i-a_i a'_0)b(y)$ für $i>0$, $y\in D_a$, mit komplementärer linker Richtung $a'$. Nach Division durch $a_0$ und Anwendung von $U$ ergibt sich bis auf einen gemeinsamen Skalar ungleich null $x_i\otimes y-x_0\otimes E_i y$. Projektion modulo $x_0$ beweist die Unabhängigkeit der Kopien. Auf jeder Kopie erhält Multiplikation mit $Q_1$ den Teilraum für $E_1y\in D_a$. Also gilt mit $L=\zeta+(n-1)g$

$$
 \operatorname{rk}(Q_1:M\to F^r/M)\le L .
$$

Der direkte Übergang von den Quotienten zu $c$ scheitert auf Rang-eins-Koordinaten. Zur Reparatur arbeite nur auf dem Träger der linken Rang-zwei-Koordinaten. Dort liegt ganz $M$, und dort ist $C_1-cA_1$ überall ungleich null, weil die generische Zeilenebene alle endlich vielen Rang-zwei-Abbildungen gleichzeitig trennt. Schreibe $P=A_1$, $Q=C_1/c$, $S=(A_1+C_1)/(1+c)$. Auf diesem Träger gilt

$$
 c=(S-P)(Q-S)^{-1},\qquad Q-S=(C_1-cA_1)/(c(1+c)).
$$

Für eine Einheit $J$ ist der Rang modulo $M$ auf $M$ für $J$ und $J^{-1}$ gleich, da $\dim(M+JM)=\dim(J^{-1}M+M)$. Für Produkte addieren sich die Verluste höchstens, wie man durch Einschränkung auf den Kern der ersten Abbildung modulo $M$ sieht. Ebenso für Differenzen durch Rangsubadditivität. Folglich ist der letzte Rang in (2) höchstens $4L$. Dies benutzt keine Division durch zwei und keine Ableitung.

## 4. Bilanz und genaue Lücke

Bei vier Zeilen gilt $t+\zeta=r-2d-3s=\lambda+\tau+3\kappa+2\Delta$ mit $\lambda=m+e-l$, $\tau=3\rho-l$, $\kappa=m-s-\rho$ und $\rho=\max_x\operatorname{rk}(A_xB\bmod B(Y))$. Übernommen aus (BUD), (DS) des Steigungsberichts, [#1277](opus-gegenlesung-astra-bruecke.md) und der [Yang-Lesung #1288](n2n/antigravity-yang-lemmata-10-11.md) sind $g\le\tau+\kappa\le6e$, $\kappa\le\tau$, $\Delta\le3e$. Also $t+\zeta\le\lambda+18e$. Damit

$$
 b_2\le\Delta+2t+4\zeta+12g\le4\lambda+147e .
$$

Einsetzen in $2m\le31e+12b_2$ aus #1274 §4 gibt die Behauptung.

Die erste unkontrollierte Größe ist der gemeinsame Rest $t+\zeta$. Schon bei kleinem $g$ kann die Dimensionsrechnung einen linearen Verlust bei der Projektion des dritten Dualraums oder beim Übergang von den Rückkehrkopien zu ganz $M$ zulassen. Minimalität gibt nur die Aufspannung von $H$ durch drei Koeffizientenräume (Fable §3.7). Sie erzwingt in dieser Rechnung keine kleine Kodimension des ersten. Ein echtes Gegenbeispiel ist damit nicht konstruiert.

## 5. Modellprobe

Im [abgeschnittenen Modell §§3.6–3.7](fable-grundfragen.md) ist $l=O(m^{2/3})$, also $\lambda=m+o(m)$ beim dortigen Überschuss. Die Endungleichung lässt es zu. Die Daten allein definieren weder $M$ noch drei Dualkerne.

Im lokalen Modell des Steigungsberichts §4.3 ist schon $UC_0 T(1)\ne0$ in unserer Vorzeichenwahl $T(y)=-d_y$. Genauer scheitert bei generischer Auswertung sogar $V_0\perp M$. In der dortigen Polynomnotation ist
$(C_1-cA_1)T(1)=-S_1 U_{\rm pol}$, wobei $U_{\rm pol}$ die Hilfsvariable des Modells bezeichnet. Dagegen hat $P_1 K_{\rm mod}$ Hilfsvariablengrad höchstens eins. Man kann die Auswertung zusätzlich injektiv auf
$P_1 K_{\rm mod}+k S_1 U_{\rm pol}$ wählen. Dessen Dimension ist höchstens
$\dim P_{d_{\rm pol}+2}+4\dim P_{d_{\rm pol}+1}+1=5m+O(m^{2/3})<r$ für hinreichend großen Polynomgrad $d_{\rm pol}$. Wie in §4.3 schneidet die zugehörige nichtleere offene Bedingung alle dortigen offenen Bedingungen über einem unendlichen Erweiterungskörper. Dann liegt dieser Minorenvektor außerhalb von $\sum_i A_i H$ und paart mit einem $v\in V_0$ nichttrivial. Die Probe betrifft diese konkrete Ergänzung, keine beliebige Ergänzung des abgeschnittenen Modells.

## 6. Transferprobe

Die Schritte (2) und §3 gelten für $n\ge3$ mit
$b_2\le\Delta+2t+4\zeta+4(n-1)g$ und $t+\zeta=r-2d-(n-1)s$.
Vier Zeilen braucht die verwendete Schlupfbilanz. Bei $n=4$ liefert Yang $h-l\ge(3\rho-l)/2+\delta$ und $h-l\le3e$. Bei $n=3$ bleibt aus derselben unteren Abschätzung nur $\delta-(l-\rho)$, ohne Kontrolle von $2\rho-l$. Auch der Ansatz $e=r-5m\ge0$ wäre bei Pappus falsch. Die dort beobachtete Bewegung null widerspricht dem Strukturlemma nicht.

Für festes $n\ge5$ ergibt sich bei $e=r-(n+2)m$ aus $t+\zeta\ge0$ direkt
$(n-3)m\le e+2\Delta+(n-1)(m-s)-2l$.
Eine numerische Übertragung braucht eigene Eingänge für die Defekte. Hier wird keine Fallanalyse dafür beansprucht.

**Prüfbitte.** Besonders die Projektion in (2), die gemeinsame Normierung der drei Dualräume und den Träger bei der Inversion in §3 gegenlesen. Keine unbedingte Steigung, keine Statusänderung.
