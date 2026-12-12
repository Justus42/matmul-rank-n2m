Außerhalb der Stufen, ungeprüft, kein Status.

# n2m: Muss der Y-Beitrag nahe der Untergrenze etwas kosten?

**Hergeleitet (Prosa, Charakteristik 2): Ja.** Im bewegten Rahmen des verkürzten Verfahrens setze
\[
 S=115r-558m,\qquad
 p_Y=\dim(\operatorname{im}u_B\cap V_Y),
\]
wobei $V_Y$ der auf $Y$ getragene Koordinatenraum ist. Es ergibt sich die Verschärfung
\[
\boxed{S\ge 5g+2v+44e+17h_*+2a_*+5T+q_Y+5p_Y.}\tag{H}
\]
Insbesondere gilt $q_Y\le S$ (also $C=1$). Zusammen mit der im Auftrag genannten, unten nachgerechneten Untergrenze folgt
\[
\boxed{129r\ge626m\qquad(\operatorname{char}K=2).}\tag{H'}
\]
Der neue Kandidat für die asymptotische Untergrenze ist $626/129\approx4{,}852713$, ein Gewinn von $8/14835$ gegenüber $558/115$. Der entscheidende Hebel ist nicht ein exakter Split des Fehlerraums, sondern der tatsächlich darin vorhandene reine $Y$-Unterraum. Der erste Fehler beim quadratischen Rückkehrtripel liegt bereits vor der Hasse-Rückkehr in diesem Unterraum. Dieselben Richtungen verschwinden im Liftquotienten. Dadurch lässt sich eine bisher doppelte Freigabe zurücknehmen.

Dies ist eine ungeprüfte Herleitung in Prosa auf den angegebenen Eingängen, kein neuer Lean- oder Projektstatus. Keine Optimierung der Konstanten, kein LP, keine Verfahrenssuche, keine andere Charakteristik.

## Lesestand

Repository [`Justus42/matmul-rank-n2m`](https://github.com/Justus42/matmul-rank-n2m), `main` beim Abruf:
[`8bf32f702d06aca76594a25e877731449b7f72fb`](https://github.com/Justus42/matmul-rank-n2m/commit/8bf32f702d06aca76594a25e877731449b7f72fb). Alle folgenden Abrufe wurden auf diesen Commit fixiert. Nur lesend, keine Repository-Änderung.

- [Astra, `astra-steigung-558-115.md`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/erkundung/steigung-150-31/astra-steigung-558-115.md), insbesondere §§2–4, 5.1, 6 und die Quellen in §7. Nummern (2)–(14) ohne Buchstaben beziehen sich nachfolgend auf diesen Bericht.
- [Fable, `claude/fable-umleitung.md`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/erkundung/steigung-fuenf/pappus/claude/fable-umleitung.md), §§1, 5–6; [Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-umleitung.md). Als Anregung dient die Abrechnung bereits vorhandener Richtungen nach Kompression. Die allgemeine Spannregel folgt dort nicht aus der globalen Verlustrechnung. Weder diese Regel noch die Atomstruktur oder die Geometrie des Neun-Geraden-Netzes wird hier vorausgesetzt.
- Beide vollständigen Tensorzertifikate aus dem Pappus-Ordner sind zugänglich (siehe Kontrollen). Der direkte Netzwerkzugriff aus der lokalen Rechenumgebung war nicht verfügbar; Abruf und exakte Rechnungen an den Original-JSONs erfolgten über den GitHub-Connector in einer JavaScript-Rechenumgebung. Die Markdown-Abgabe wurde lokal erzeugt.

### Verfolgte Lean-Eingänge

Alle Pfade in der Tabelle liegen unter `lean/YangBounds/` am oben fixierten Commit. Es wurden die Satztexte und die hier entscheidenden Beweisschritte gelesen, kein Lean-Bau ausgeführt. Die Übersetzung zwischen Prosa und Lean ist wie folgt.

| Gegenstand | Datei / Satz oder Definition | Verwendung |
|---|---|---|
| $q_Y$, $E$, $T$ | [`SlopeQuadratic.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeQuadratic.lean): `qY`, `HE`, `uOnHE`, `EE`, `bE` | `qY` ist der Rang des **vollen** `brentU`, nach Restriktion auf `Yset`; $T=\dim\mathrm{EE}$, nicht der Rang des geordneten Paars. |
| Richtungsfehler | [`SlopeBrentFixed.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeBrentFixed.lean): `brent_pair_mem`, `directionSyzygy`, `directional_factor`, `directional_d2` | Beide Fehler der Richtung sind die Negativen der Brent-Fehler der zugehörigen Syzygie; $G_i=c_i\psi$. |
| Erste Rückkehr | [`SlopeBrentMoving.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeBrentMoving.lean): `differentiated_sum`, `moving_brent_range` | Erste Ableitung der unskalierten Syzygie, $u_B(\mathcal J)\subseteq\mathscr S$. |
| Zweite Rückkehr | [`SlopeHasse.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeHasse.lean): `second_hasse_relation`, `moving_second_brent_range'` | Auf $\ker u_B$ liefert die zweite Hasse-Ableitung $w_B\in U_S$; keine Division durch zwei. |
| $W,W'$ und Lift | [`SlopeTwentyOne.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeTwentyOne.lean): `psi_liftH_eq`, `c_comb_Kprime` | `V0` ist $W$; `psi_liftH_eq` gilt auf ganz $W$, mit `onSet Om uOnH`. $W'$ ist Astras nachträgliche Einschränkung auf den Kern des $Y$-Anteils, nicht Voraussetzung der Liftidentität. |
| $D_a,D_c$ | Astra §4; [`SlopePairSpace.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopePairSpace.lean): `brentU_mix_eq`, `mixed_identity` | Astra definiert diese beiden Unterräume von $U_S$ in Prosa. Der gemischte Koszul-Vektor und die tatsächliche Richtungsidentität rechtfertigen die Urbildzählung; keine Annahme der Direktheit von $D_a,D_c$. |
| Budget | `SlopeBrentFixed.lean`: `finrank_S_inf_L0`; [`SlopeOmega.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeOmega.lean): `omega_projection_bound` | $b+q_Y\le y$. |
| Char. 2, quadratischer Kern | [`SlopeSixtyThreeCharTwo.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeSixtyThreeCharTwo.lean): `jDiag`, `DEprime`, `brentU_jDiag_eq_zero`, `triangle_witness'`, `quadratic_budget_two` | Quadratisches Budget mit $\delta=\dim\mathcal D'$. Die erste Fehlerkomponente des Diagonaltripels ist auf $\Omega$ bereits null, wenn die beiden Richtungsfehler auf den entsprechenden Diagonalkomponenten verschwinden. Hier wird dieser Befund direkt auf dem RET-Tripel aus dem Lift hergeleitet. |
| Geordnetes Paar / $a_*$ | [`SlopeSixtyThreeFinal.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeSixtyThreeFinal.lean): `finrank_E0V_add_aStar`, `ret20` | $N_0=N-a_*$ und $\delta+r_1+r_2\le k_0+3a_*$. |
| RET im Detail | [`SlopeQuadraticReturn.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeQuadraticReturn.lean): `Fret`, `Mret`, `jRet`, `retJ`, `retY`, `ret17`, `ret_mem_D0`, `w_ret`, `c_sq_mul_eq_zero`, `Mret0_cost`, `ret18`, `ret19`, `ret0`, `ret0_v` | Hier wird genau der Schritt `Mret0_cost` verschärft; die anderen Eingänge bleiben unverändert. |
| Quotientenrückkehr | [`SlopeQuotientKappa.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeQuotientKappa.lean): `wD0`, `Mw`, `H2_of_moves` | $M_w$ ist das zweite Fehlerbild des Diagonalkerns; $\dim(M_w\cap H)\le2\alpha_E$. Achtung: `T` in dieser Datei ist eine andere Abbildung als Astras Dimensionsparameter $T=\dim\mathrm{EE}$. |
| Längenidentitäten | [`SlopeDimensions.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/lean/YangBounds/SlopeDimensions.lean): `slope_dimension_identities`, `koszul_defects_nonneg`; `SlopeQuadratic.lean`: `quadratic_target_bound` | (12), Nichtnegativitäten und $L\le n+5v$. |

## Übernommen

Alle Räume und Defekte gehören zu **demselben** skalierten bewegten Rahmen über $F=k(z)$ nach Entfernung von Nullsummanden, wie bei Astra. $r$ bezeichnet diese verkürzte Länge. Die Vektorprodukte sind koordinatenweise. Zur Unterscheidung vom Zertifikatsrest $S$ heißt der Summenraum $\mathscr S$.

Es seien $V=F^r=V_\Omega\oplus V_Y$, $a_0=1$, $c_i=b_i-a_i b_0$, $c_i|_Y=0$ und $J=\operatorname{im}Q$ mit $\pi(Q\xi)=p\xi$. Ferner
\[
\begin{aligned}
\mathscr S&=J+a_1J+a_2J\subseteq K',& K''&=K'+a_1K'+a_2K',\\
H&=\{h\in J:a_1h,a_2h\in J\},& W&=\{h\in H:a_1h,a_2h\in H\},\\
U_S&=\mathscr S\cap V_\Omega,& b&=\dim U_S,\\
n&=\dim H,&s&=\dim W,& v&=n-s.
\end{aligned}
\]
Die Brent-Syzygien liegen in $\mathcal J=\{(j_0,j_1,j_2)\in J^3:\sum a_i j_i=0\}$. Für $j\in\mathcal J$:
\[
\Theta(j)=\sum b_i j_i,\qquad
u_B(j)=\sum a_i\pi(j_i)-\Theta(j),\qquad
w_B(j)=\sum b_i\pi(j_i),\qquad G(j)=b_0u_B(j)-w_B(j).
\]
Hier und im Folgenden ist $u_B$ der erste Fehler. Es gelten
\[
u_B(\mathcal J)\subseteq\mathscr S,\quad w_B(\mathcal J)\subseteq K',\quad
G(\mathcal J)\subseteq V_\Omega,\quad w_B(\ker u_B)\subseteq U_S.\tag{3}
\]
Die zugrundeliegenden **Identitäten** sind nicht lediglich Dimensionsschranken. Schreibt man $j_i=Q\xi_i$, so liefert die erste Ableitung der Syzygie
\[
 u_B(j)=\sum_i a_i Q\xi_i^{[1]}.
\]
Ist $u_B(j)=0$, so ist $j'_i=Q\xi_i^{[1]}$ erneut eine Syzygie, und die zweite Hasse-Ableitung gibt
\[
 w_B(j)=\sum_i a_iQ\xi_i^{[2]}-u_B(j').
\]
Damit liegt $w_B(j)$ in $\mathscr S$ und wegen $G(j)=-w_B(j)$ auch in $V_\Omega$. Die Faktorisierung des zweiten Fehlers ist nur über den **vollen** ersten Fehler zulässig.

Für $i=1,2$ und linear in der Richtung $\lambda=(1,t)$:
\[
\begin{aligned}
u_i(h)&=\pi(a_i h)-a_i\pi(h)+c_i h,\\
w_i(h)&=b_0\pi(a_i h)-b_i\pi(h),\\
\psi(h)&=(\pi(h)+b_0h)|_\Omega,\qquad b_0u_i(h)-w_i(h)=c_i\psi(h).
\end{aligned}\tag{4}
\]
Die $\Omega$-Restriktion wird durch Null auf $Y$ fortgesetzt. Wähle $t$ so, dass $c_\lambda$ auf $\Omega$ überall von null verschieden ist; $F$ ist unendlich. Der feste Index 1 des RET-Schritts unten wird dabei **nicht** durch $\lambda$ ersetzt; die beiden Richtungen dürfen verschieden sein.

Setze
\[
\begin{aligned}
\mathcal F&=\operatorname{im}u_B,& f&=\dim\mathcal F,& q_Y&=\dim\operatorname{pr}_Y\mathcal F,\\
B&=\dim\psi(H),&E&=\ker\psi,&N&=n-B,\\
E_0&=E\cap\ker u_1\cap\ker u_2,&a_*&=N-\dim E_0,&T&=\dim(u_1(E)+u_2(E)),\\
\mathcal M&=U_S+G(\mathcal J),&\mu&=\dim\mathcal M,&y&=g+2d.
\end{aligned}
\]
Dabei $g=\dim K'-\dim\mathscr S$, $Z=\Theta(\mathcal J)$ und $d=\dim K''-\dim K'-\dim Z$. Weiter $e=3\dim K'-3m+n-\dim K''$ und $h_*=\dim\mathcal J-3n+s$.

Aus der Projektion nach $V/K''$ und (3) folgt wie in Astra (5)
\[
 f\le b+q_Y\le y.\tag{5}
\]
Für (6): Auf $\mathcal F$ ist $\beta(u_B(j))=[w_B(j)]\in V/U_S$ nach (3) wohldefiniert. Also ist $\gamma(x)=[b_0x]-\beta(x)$ wohldefiniert, mit Bild $\mathcal M/U_S$. Nach (4) vernichtet $\gamma$ den Raum $u_1(E)+u_2(E)$. Andererseits liegt $c_\lambda\psi(H)$ in $\mathcal M$ und hat Dimension $B$. Folglich
\[
 B\le\mu\le b+f-T,\qquad B+T+q_Y\le2y.\tag{6,7}
\]
Der erste Fehler wird hier nicht modulo seiner $Y$-Komponente faktorisiert; eine solche Faktorisierung wäre unbegründet.

Definiere wie in Astra §4
\[
 D_a=\{u\in U_S:a_\lambda u\in U_S\},\qquad
 D_c=\{u\in U_S:c_2u\in c_\lambda U_S\},\qquad i_a=\dim D_a,\ i_c=\dim D_c.
\]
Zur Prüfung von (9): Die gemischte Syzygie $(0,a_2h,-a_1h)$ hat ersten Fehler
\[
 u_B(0,a_2h,-a_1h)=a_\lambda u_2(h)-a_2u_\lambda(h).\tag{8}
\]
Setze $P=\ker u_\lambda\cap\ker(\operatorname{pr}_Y u_2)$ in $H$. Auf $P$ liegt $u_2(h)\in D_a$, denn (8) ist ein erster Fehler in $\mathscr S$, der auf $Y$ verschwindet. Auf $P_0=P\cap\ker u_2$ liegen beide zweiten Richtungsfehler in $U_S$; nach (4) gilt $c_\lambda\psi(P_0)\subseteq D_c$. Der Kern dieser letzten Abbildung auf $P_0$ ist genau $E_0$. Die vier nacheinander gezählten Ränge liefern
\[
 n\le f+q_Y+i_a+i_c+(N-a_*),\qquad i_a+i_c\ge B+a_*-f-q_Y.\tag{9}
\]
Es wird nicht die Dimension einer Summe $D_a+D_c$ behauptet. Die beiden Abzüge betreffen verschiedene Rangsatzschritte, wie in Astra.

Die quadratischen Eingänge aus §5.1 sind
\[
 6N\le L+q_Y+3T+\delta,\qquad
 \delta+r_1+r_2\le k_0+3a_*,\qquad
 k_0\le N-a_*+4v+q_Y,\tag{Q}
\]
mit $L=\dim HP_2\le n+5v$, $\delta=\dim\mathcal D'$, $k_0=\dim\mathcal D_0$, $r_i=\dim u_i(E)$ und $r_1+r_2\ge a_*$. Die letzte Zeile ist `ret0_v`; **nur deren letzter Summand wird unten verbessert**. Der erste Summand $q_Y$ im quadratischen Budget bleibt zunächst voll erhalten.

Schließlich setze $x=5r-24m$. Die beiden Dimensionsidentitäten sind
\[
 x=v+y+2e+h_*,\qquad
 5s=3m-8x+10g+15d+15e+5h_*,\tag{12}
\]
mit $g,d,e,h_*,v\ge0$, und $S=23x-6m$.

## Hergeleitet

### 1. Die vorgegebene Randuntergrenze stimmt

Aus den bisherigen (11) und (13)
\[
 2s+B+a_*+2T\le6y,\qquad
 4s\le5B+5v+2q_Y+3T+a_*
\]
folgt nach Elimination von $B$
\[
 2q_Y\ge14s-30y-5v+4a_*+7T.
\]
Mit (12), zuerst $10g+15d=(15y+5g)/2$, dann $y=x-v-2e-h_*$, ergibt sich exakt
\[
 q_Y\ge\frac{21}{5}m-\frac{157}{10}x
 +\frac72g+2v+30e+\frac{23}{2}h_*+2a_*+\frac72T.
\]
Setzt man $x=(6m+S)/23$ ein, so folgt nach Weglassen der nichtnegativen Zusatzglieder
\[
\boxed{q_Y\ge\frac{12}{115}m-\frac{157}{230}S.}\tag{R}
\]
Am Zahlenrand $(m,r)=(115,558)$ erhält man $q_Y\ge12$, während $S=0$. Dies ist zunächst nur die schon vorhandene Randrechnung.

### 2. Neuer Parameter: reale reine Y-Fehler, nicht eine angenommene Zerlegung

Bezeichne
\[
 \mathcal F_0=\mathcal F\cap U_S=\mathcal F\cap V_\Omega,\qquad
 \mathcal P_Y=\mathcal F\cap V_Y,\qquad p_Y=\dim\mathcal P_Y.
\]
Da $\mathcal F\subseteq\mathscr S$, ist die erste Gleichheit richtig; $\mathcal F_0$ ist der Kern von $\operatorname{pr}_Y|_{\mathcal F}$. Ferner ist $\operatorname{pr}_Y$ auf $\mathcal P_Y$ die Identität. Deshalb
\[
 \dim\mathcal F_0=f-q_Y,\qquad
 \mathcal F_0\cap\mathcal P_Y=0,\qquad 0\le p_Y\le q_Y.
\]
Der entscheidende Quotient ist
\[
 \mathcal C=\mathcal F/(\mathcal F_0+\mathcal P_Y)
 \ \cong\ (\operatorname{pr}_Y\mathcal F)/\mathcal P_Y,
 \qquad \dim\mathcal C=q_Y-p_Y.\tag{17}
\]
Der Isomorphismus ist von der tatsächlichen Projektion induziert. Es wird **nicht** $\mathcal F=\mathcal F_0\oplus\mathcal P_Y$ angenommen. $\mathcal C$ misst gerade den nicht auf diese Weise zerlegbaren Rest.

### 3. Erster Rückkehrfehler auf dem RET-Tripel ist rein Y

Hier ist $a=a_1$, $c=c_1$, wie in `SlopeQuadraticReturn.lean`. Verwende die dort definierten Räume (als Unterräume von $V$ geschrieben)
\[
\begin{aligned}
 F_{\rm ret}&=\{h\in E_0\cap W:ah\in W\},\\
 M_{\rm ret}&=\{h\in F_{\rm ret}:a^2h\in E_0\}.
\end{aligned}
\]
Für $h\in M_{\rm ret}$ ist $j_{\rm ret}(h)=(a^2h,ah,0)$ eine Brent-Syzygie: Alle Komponenten liegen in $J$, und $a^2h+a\cdot ah=0$ in Charakteristik 2. Es ist exakt die Richtungssyzygie zur Richtung 1 auf $ah$ (das Minuszeichen ist in Char. 2 bedeutungslos).

**Erste Identität.** Auf ganz $W$ gilt nach `psi_liftH_eq` die Liftidentität
\[
 \psi(ah)=a\psi(h)+\operatorname{pr}_\Omega u_1(h)-ch.\tag{18}
\]
Für $h\in M_{\rm ret}$ sind $\psi(h)=0$ und $u_1(h)=0$, also $\psi(ah)=-ch$. Weil $ah\in W$, darf (18) ein zweites Mal angewandt werden. Mit $\psi(a^2h)=0$ ergibt sich
\[
 0=a(-ch)+\operatorname{pr}_\Omega u_1(ah)-cah
 =\operatorname{pr}_\Omega u_1(ah)-2ach.
\]
Damit, genau in Charakteristik 2,
\[
 \boxed{\operatorname{pr}_\Omega u_1(ah)=0.}\tag{19}
\]
Nach `directional_factor` ist $u_B(j_{\rm ret}(h))=-u_1(ah)$. Folglich
\[
 \boxed{A(h):=u_B(j_{\rm ret}(h))\in\mathcal P_Y\quad(h\in M_{\rm ret}).}\tag{20}
\]
Dies ist die neue Strukturbehauptung. Sie ist eine Identität für jeden einzelnen Vektor des Rückkehrraums, nicht aus einer Dimensionszeile erschlossen. Insbesondere wird an dieser Stelle noch **nicht** auf $\ker A$ eingeschränkt. Das volle $A$ ist auf $M_{\rm ret}$ bereits gleich seinem $Y$-Anteil.

**Zweite Identität und Zählung nur auf dem Kern der ersten.** Sei $M_{\rm ret}^0=\ker A$ in $M_{\rm ret}$; nach (20) ist dies genau `Mret0`, das in Lean über den $Y$-Anteil definiert ist. Setze $q_R=\dim A(M_{\rm ret})\le p_Y$. Auf $M_{\rm ret}^0$ gilt `ret_mem_D0`, d.h. $(a^2h,h,0)\in\mathcal D_0$. Die zweite Brent-/Hasse-Rückkehr liefert dort nach `w_ret` die tatsächliche Gleichung
\[
 w_B(j_{\rm ret}(h))=c^2h\in M_w\subseteq U_S.\tag{21}
\]
Zur Einordnung: Die Formel `w_ret` verwendet `w_omega` mit $\sum_i b_i^2 f_i$ auf $\Omega$ und `w_Y` mit null auf $Y$. Bei $f=(a^2h,h,0)$ ist $b_0^2a^2h+b_1^2h=c^2h$ in Char. 2. Die Aufnahme in $U_S$ folgt aus der Hasse-Identität für $\ker u_B$. `c_sq_mul_eq_zero` (bzw. (2) und punktweise $c^2h=0\Rightarrow ch=0$) zeigt, dass diese Abbildung auf $H$ injektiv ist.

Seien $r_w=\dim M_w$ und $r_H=\dim(M_w\cap H)$. Zähle zuerst das Bild der **ersten** Abbildung $A$; danach nur den Rang der **zweiten** auf ihrem Kern. Exakt gilt
\[
\begin{aligned}
 \dim M_{\rm ret}
 &=q_R+\dim M_{\rm ret}^0\\
 &=q_R+\dim w_B(j_{\rm ret}(M_{\rm ret}^0))\\
 &\le p_Y+r_w.\tag{22}
\end{aligned}
\]
Dies ist kein Abzug vermeintlich unabhängiger voller Fehlerbilder. Die zweite Abbildung wird außerhalb des Kerns gar nicht gezählt. Insbesondere sind keine Aussagen über $w_B$ auf einem Urbild einer nichtnull $Y$-Richtung nötig.

Nun lässt sich der Beweis von `ret0_v` genau an dieser Stelle verschärfen. Mit $N_0=\dim E_0=N-a_*$ und $\alpha_E=N_0-\dim(E_0\cap W)\le v$ liefert `ret17`
\[
 k_0-N_0-\alpha_E-v+r_w-r_H\le\dim M_{\rm ret}.
\]
Durch (22) und `H2_of_moves`, $r_H\le2\alpha_E$, folgt
\[
 \boxed{k_0\le N-a_*+4v+p_Y.}\tag{23}
\]
Genauer dürfte hier sogar $q_R$ statt $p_Y$ stehen. Es genügt die schwächere Zeile (23). Der frühere volle Verlust $q_Y$ in `Mret0_cost` ist nun durch die Dimension der **reinen** Fehler ersetzt; `ret17`, `ret18` und `H2_of_moves` werden nicht verändert.

### 4. Dieselben reinen Y-Richtungen im selben Liftquotienten abziehen

Astra §4.2 verwendet $W'=\ker(\operatorname{pr}_Yu_\lambda)$ in $W$. Statt $W'$ einzuschränken, verwende die Abbildung auf **ganz** $W\times W$:
\[
 \ell:W\times W\longrightarrow \mathcal Q=V/(c_\lambda U_S),\qquad
 (h,k)\longmapsto[c_\lambda(c_\lambda h+c_2k)].\tag{24}
\]
Sie ist wie in Astra injektiv: Bei Bild null liegt nach Division durch $c_\lambda$ auf $\Omega$ die Kombination $c_\lambda h+c_2k$ in $U_S\subseteq K'$. Auf $Y$ verschwinden beide Seiten. `c_comb_Kprime` für $(h,th+k)\in H^2$ liefert $h=k=0$. Diese Begründung setzt weder Fehlerfreiheit noch einen Split voraus.

Im selben Zielquotienten definiere den bereits bilanzierten Raum
\[
 \mathscr L=\operatorname{im}_{\mathcal Q}(\mathcal M+a_\lambda\mathcal M+c_2 U_S).
\]
Die drei Schritte sind wie in Astra: Bild von $\mathcal M$ kostet höchstens $\mu$; bei Hinzufügen von $a_\lambda\mathcal M$ in den Quotienten nach dem ersten Schritt werden die $i_a$ Dimensionen aus $D_a$ bereits vernichtet; beim Hinzufügen von $c_2U_S$ die $i_c$ Dimensionen aus $D_c$. Somit
\[
 \dim\mathscr L\le2\mu+b-i_a-i_c.\tag{25}
\]
Auf ganz $W$ gilt `psi_liftH_eq` mit der $\Omega$-Projektion:
\[
 c_\lambda h=a_\lambda\psi(h)-\psi(a_\lambda h)+\operatorname{pr}_\Omega u_\lambda(h).
\]
Multipliziere diese Gleichung für $h$ mit $c_\lambda$, für $k$ mit $c_2$. Alle $\psi$-Produkte ohne den äußeren Faktor $a_\lambda$ liegen nach (4) in $\mathcal M$. Die beiden äußeren Faktoren liefern $a_\lambda\mathcal M$. Im Quotienten $\mathcal Q/\mathscr L$ bleibt daher **genau**
\[
 \overline\ell(h,k)=
 [c_\lambda u_\lambda(h)]+[c_2 u_\lambda(k)]\pmod{\mathscr L}.\tag{26}
\]
Der jeweilige $\Omega$-Projektor kann nach der Multiplikation mit $c_i$ entfallen, weil $c_i|_Y=0$. Das ist die explizite neue Restabbildung.

Betrachte nun die beiden linearen Abbildungen
\[
 \mathcal F\longrightarrow\mathcal Q/\mathscr L,
 \qquad z\longmapsto[c_\lambda z],\quad z\longmapsto[c_2 z].
\]
Beide vernichten $\mathcal F_0$: die erste schon in $\mathcal Q$, die zweite modulo $\mathscr L$ durch den Summanden $c_2U_S$. Beide vernichten auch $\mathcal P_Y$, denn $c_\lambda$ und $c_2$ sind auf $Y$ null. Also faktorisieren beide durch den Quotienten $\mathcal C$ aus (17).

Äquivalent, direkt in Astras Sprache: Ist $\operatorname{pr}_Yu_\lambda(h)\in\mathcal P_Y$, so existiert in $\mathcal F$ tatsächlich ein reiner Fehler mit genau diesem $Y$-Anteil. Ziehe ihn ab. Die Differenz liegt in $\mathcal F_0\subseteq U_S$. Daher kosten solche $h$ im zusätzlichen Liftbild nichts. Die Existenz des abzuziehenden Vektors wird gerade durch die Definition von $\mathcal P_Y$ gesichert; es wird kein beliebiger $Y$-Anteil als erster Fehler angenommen. Insbesondere gilt dies für **alle** in (20) erzeugten reinen Richtungen.

Zur gemeinsamen Zählung: Schreibe $I_1,I_2\subseteq\mathcal Q/\mathscr L$ für die Bilder der beiden Restabbildungen auf $W$. Zuerst wird $I_1$ gezählt; vom zweiten Bild ist nur die Projektion nach $(\mathcal Q/\mathscr L)/I_1$ neu. Daher
\[
 \dim(I_1+I_2)=\dim I_1+\dim((I_1+I_2)/I_1)\le2(q_Y-p_Y).
\]
Es ist keine Unabhängigkeit der beiden Bilder behauptet. Zusätzlich kann man (24) selbst sequenziell zählen: zuerst das Bild von $\overline\ell$, danach den Rang von $\ell$ auf $\ker\overline\ell$; dort ist das Bild bereits in $\mathscr L$. Wegen der Injektivität von $\ell$ gilt exakt
\[
 2s=\operatorname{rk}\overline\ell+
             \operatorname{rk}(\ell|_{\ker\overline\ell}).
\]
Damit folgt statt (10)
\[
 \boxed{2s\le2\mu+b-i_a-i_c+2(q_Y-p_Y).}\tag{10'}
\]
Im alten (10) waren zwei Verluste bis zu $q_Y$ erlaubt, indem man zweimal auf $W'$ einschränkte. Der Gewinn $2p_Y$ entsteht, weil diese beiden Quotientenbilder auf demselben real vorhandenen reinen $Y$-Unterraum null sind. Das Ergebnis gilt ohne Split von $\mathcal F$ und ohne disjunkte Träger der Richtungsfehler.

Einsetzen von (9), (6), (5) in (10'):
\[
\begin{aligned}
 2s+B+a_*+2p_Y&\le2\mu+b+f+3q_Y,\\
 2s+B+a_*+2p_Y+2T&\le3(b+q_Y)+3f\le6y.
\end{aligned}
\]
Also
\[
 \boxed{2s+B+a_*+2T+2p_Y\le6y.}\tag{11'}
\]
Dies ist die einzige Änderung in Astras §4. Die ursprüngliche Zeile (7) bleibt unverändert. Weder die Faktorisierung über $\beta$ noch (9) werden durch eine ungesicherte Unabhängigkeit verschärft.

### 5. Gemeinsames Zertifikat: der Y-Beitrag muss bezahlt werden

Aus (23) und `ret20` folgt, weil $r_1+r_2\ge a_*$,
\[
 \delta\le N+a_*+4v+p_Y.
\]
Mit dem unveränderten `quadratic_budget_two` und $L\le n+5v$:
\[
\begin{aligned}
 5N&\le n+9v+q_Y+p_Y+3T+a_*,\\
 \boxed{4s\le5B+5v+q_Y+p_Y+3T+a_*.}\tag{13'}
\end{aligned}
\]
Die erste quadratische $q_Y$-Freigabe (`triangle_witness'`) ist ausdrücklich nicht entfernt worden. Die zweite (`Mret0_cost`) ist durch $p_Y$ ersetzt. Die Liftrechnung spart gleichzeitig $2p_Y$. Genau diese komplementäre Buchhaltung ist der Grund für den skalierenden Gewinn.

Nun drei Mal (11'), zwei Mal (7) und ein Mal (13') in der Orientierung mit $4s$ auf der linken Seite. $B$ fällt heraus; es bleibt
\[
 10s+2a_*+5T+q_Y+5p_Y\le22y+5v.\tag{27}
\]
Die Dimensionsidentitäten (12) ergeben
\[
\begin{aligned}
 22y-10s+5v
 &=22y-6m+16x-20g-30d-30e-10h_*+5v\\
 &=7y+16x-6m-5g-30e-10h_*+5v\\
 &=S-5g-2v-44e-17h_*.
\end{aligned}
\]
Damit ist (H) hergeleitet. Zur Kontrolle der Gewichtung kann man die drei nichtnegativen Reste definieren:
\[
\begin{aligned}
 \sigma_{11'}&=6y-2s-B-a_*-2T-2p_Y,\\
 \sigma_7&=2y-B-T-q_Y,\\
 \sigma_{13'}&=5B+5v+q_Y+p_Y+3T+a_*-4s.
\end{aligned}
\]
Dann lautet die exakte Identität
\[
 S=5g+2v+44e+17h_*+2a_*+5T+q_Y+5p_Y
       +3\sigma_{11'}+2\sigma_7+\sigma_{13'}.
\]
Also $q_Y\le S$. Insbesondere kann bei $S=o(m)$ nicht $q_Y\ge c\,m$ für eine feste positive Konstante $c$ gelten. Der Beweis schließt nicht bloß den ganzzahligen Randpunkt aus, sondern die gesamte entsprechende asymptotische Umgebung.

Zusammen mit der alten, in §1 nachgerechneten (R):
\[
 S\ge q_Y\ge \frac{12}{115}m-\frac{157}{230}S,
 \qquad S\ge\frac8{129}m.
\]
Da $S=115r-558m$, folgt $129r\ge626m$. Dies gilt nach dem üblichen Rahmenrückschluss auch für die ursprüngliche, eventuell längere Verfahrenslänge. Die Körpererweiterung und der Rahmenwechsel finden innerhalb der Charakteristik 2 statt; für $m=0$ ist die Längenaussage trivial.

**Abgrenzung:** Es wurde kein Versuch unternommen, aus (H) und (R) gemeinsam mit allen erhaltenen Zusatzgliedern die bestmögliche Konstante oder eine schärfere Steigung abzuleiten. Der Wert $626/129$ genügt dem Ziel.

## Kontrollen

**Gerechnet (exakte Arithmetik).** Geprüft wurden tatsächliche bewegte Fehler- und Rückkehrräume, nicht nur die Längen der Zertifikate. Die folgenden Originaldateien wurden vollständig als JSON eingelesen (alle Produkte; GF(4)-Elemente sind wie in der Quelle kodiert):

| Zertifikat | Git-Blob-SHA |
|---|---|
| [`3x2x16-r79-gf2.json`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json) | `3dbe585a80a448dc1689a49288b8f0ce3579bd9a` |
| [`3x2x99-r486-gf4-f108.json`](https://github.com/Justus42/matmul-rank-n2m/blob/8bf32f702d06aca76594a25e877731449b7f72fb/erkundung/steigung-fuenf/pappus/3x2x99-r486-gf4-f108.json) | `11b31649a10fa80b51c74f7908406fbbf3cac539` |

Die Tensoridentitäten dieser bereits vorliegenden Zertifikate wurden nicht nochmals vollständig Brent-geprüft; die folgende eigene Berechnung betrifft die bewegten Räume. Es gab in beiden Dateien keinen Nullfaktor, also ist die verwendete Länge bereits die verkürzte Länge. Der Ausgaberang beträgt 48 bzw. 297, der Rang von $Q$ beträgt 16 bzw. 99.

### Methode: über dem rationalen bewegten Rahmen, nicht bloß an einem z-Wert

Schreibe die beiden Spalten des linken Faktors als $A_i,B_i$ und die beiden rechten Zeilen als $p,q$. Vor Normierung ist die Syzygiematrix in Eingabekoordinaten
\[
 P(z)_{t,(i,j)}=(A_{i,t}+zB_{i,t})(q_{t,j}+zp_{t,j})
             =P_0+zP_1+z^2P_2.
\]
Die Pluszeichen sind die Minuszeichen der ursprünglichen Konstruktion in Charakteristik 2. Wähle nach Erweiterung der Konstanten eine nichtverschwindende erste Zeile $D_t=A'_{0,t}+zB'_{0,t}$ und normiere. Dann ist $\mathcal J$ in Eingabekoordinaten $\ker P(z)$, und die beiden Fehler auf diesem Kern sind $D^{-1}P_1$ bzw. $D^{-1}P_2$, mit $D$ als invertierbarer Diagonalmatrix. Die erste Aussage folgt aus dem unskalierten ersten Brent-Fehler $\sum_i ((A_i+zB_i)p+B_i(q+zp))\xi_i=P_1\xi$; die zweite aus $\sum_i B_ip\xi_i=P_2\xi$. Konstante invertierbare Zeilentransformationen der drei linken Komponenten verändern diese Rangdifferenzen nicht.

Für jede Matrix $R$ gilt $\operatorname{rk}(R|_{\ker P})=\operatorname{rk}\binom{P}{R}-\operatorname{rk}P$. Deshalb wurden tatsächlich berechnet:
\[
\begin{aligned}
 \dim\mathscr S&=\operatorname{rk}P,& b&=\operatorname{rk}P-\operatorname{rk}P|_Y,\\
 f&=\operatorname{rk}\binom{P}{P_1}-\operatorname{rk}P,&
 q_Y&=\operatorname{rk}\binom{P}{(P_1)|_Y}-\operatorname{rk}P,\\
 \dim w_B(\mathcal J)&=\operatorname{rk}\binom{P}{P_2}-\operatorname{rk}P.
\end{aligned}
\]
Hier bedeutet $P|_Y$ die Auswahl der Zeilen auf den Stellen $Y$, ermittelt durch die linken $2\times2$-Minoren; die Zeilenskalierung mit $D^{-1}$ beeinflusst weder Träger noch Rang. Die Ränge wurden über GF(2)$(z)$ bzw. GF(4)$(z)$ mit exakter Polynomzeilenreduktion berechnet. Algorithmus zur Reproduktion (auch für die weiteren Polynommatrizen unten):

```text
basis := leeres Wörterbuch, Schlüssel = führende Spaltenposition
für jede Polynomzeile v:
    solange v != 0:
        (d,j) := Maximum von (Grad(v[j]), j) über nichtnull Einträge
        falls j nicht in basis: speichere v unter j; beende diese Zeile
        sonst w := basis[j], d_w := Grad(w[j])
        falls d_w > d: tausche v mit basis[j], aktualisiere d und d_w
        c := lc(v[j]) / lc(w[j])
        v := v - c*z^(d-d_w)*w
Rang := Anzahl gespeicherter Zeilen
```

Jede Reduktion vermindert die führende Position in der Ordnung (Grad, Spalte), ohne den maximalen Grad zu erhöhen. Die gespeicherten Zeilen mit verschiedenen führenden Spalten sind über dem rationalen Körper unabhängig (nach Nennerbeseitigung über die führenden Terme); die Operationen erhalten den Zeilenspann. Es wurde also nicht bloß an vielen Punkten evaluiert. Für $P,P_1,P_2$ waren die Grade höchstens 2.

Zur unabhängigen Berechnung von $H,W$ und der Dimensionen von $K''$ wurde ein Konstantenfeld GF(256) mit Reduktionspolynom `0x11b` verwendet. Die GF(4)-Kodierung $(0,1,2,3)$ wurde durch $(0,1,188,189)$ eingebettet, und die erste linke Zeile durch die konstante Kombination $(1,2,4)$ ersetzt, bei unveränderten übrigen zwei Zeilen. Alle $D_t$ sind nichtnull Polynome. $H$ ist der Kern des Blocksystems für $(\xi,\eta_1,\eta_2)$
\[
 (A_i'+zB_i')Q\xi=DQ\eta_i\quad(i=1,2).
\]
$W$ wird durch dieselben Bedingungen und zusätzlich die drei quadratischen Bedingungen
\[
 (A_i'+zB_i')(A_j'+zB_j')Q\xi=D^2Q\eta_{ij}\quad(ij=11,12,22)
\]
extrahiert. Wegen der Injektivität von $Q$ sind sämtliche Hilfsvektoren eindeutig, so dass die Kerndimensionen genau $n,s$ sind. Dieses Verfahren verwendet höchstens kubische Polynome. Als weitere Kontrolle wurden die Räume auch bei den regulären Spezialisierungen $z=2$ (79er), $z=3$ (F108) in GF(256) durch gewöhnliche exakte Gaußelimination berechnet; die Werte stimmten mit den rationalen Rängen überein.

### Ergebnisse

| Größe im bewegten Rahmen | Binärer 79er | F108 über GF(4) |
|---|---:|---:|
| $m,r$ | 16, 79 | 99, 486 |
| $\#\Omega,\#Y$ | 17, 62 | 108, 378 |
| $\dim\mathscr S$ | 31 | 189 |
| $\operatorname{rk}(P_{Y})$ (Zeilen auf $Y$) | 31 | 189 |
| $\dim\mathcal J$ | 17 | 108 |
| $\dim K''$ (mit $g=0$, also $K'=\mathscr S$) | 48 | 297 |
| Rang H-Blocksystem / Anzahl Unbekannte | 43 / 48 | 270 / 297 |
| Rang W-Blocksystem / Anzahl Unbekannte | 96 / 96 | 594 / 594 |
| $n,s,v$ | 5, 0, 5 | 27, 0, 27 |
| $g,d,e,h_*$ | 0, 0, 2, 2 | 0, 0, 0, 27 |
| $f=\dim\mathcal F$ | 0 | 0 |
| $q_Y$ | 0 | 0 |
| $p_Y=\dim(\mathcal F\cap V_Y)$ | 0 | 0 |
| $\dim w_B(\mathcal J)$ | 0 | 0 |
| $b=\dim U_S$ | 0 | 0 |
| $\mu,B,T,a_*$ | 0, 0, 0, 0 | 0, 0, 0, 0 |
| $i_a,i_c$ | 0, 0 | 0, 0 |
| $\dim W'$ | 0 | 0 |
| $\dim M_{\rm ret},\ q_R,\ \dim w_B(j_{\rm ret}(\ker A))$ | 0, 0, 0 | 0, 0, 0 |
| $\dim I_1,\ \dim((I_1+I_2)/I_1)$ | 0, 0 | 0, 0 |
| $S=115r-558m$ | 157 | 648 |
| rechte Seite von (H), ohne die drei $\sigma$ | 132 | 513 |

Zur Reproduktion der Defekte: $\dim K'=r-3m=\dim\mathscr S$, daher $g=0$. $K''$ ist die Auswertung der sechs Monome bis Grad zwei auf $J$, nach Multiplikation mit $D^2$ eine Polynommatrix vom Grad höchstens 3. Ihre Ränge sind in der Tabelle angegeben. Die aus der vollständigen Brent-Separation übernommene Injektivität von $\Theta$ liefert $\dim Z=\dim\mathcal J$; dann ergeben sich $d,e,h_*$ direkt aus den Definitionen. Beide (12) stimmen mit den so bestimmten Werten überein. Aus $f=\dim w_B(\mathcal J)=0$ folgen $\mathcal M=0$ (da auch $b=0$), $B=T=a_*=0$ über (4), und $D_a=D_c=0$ direkt. Der Restquotient ist somit ebenfalls trivial auf den beiden Rückkehrdomänen.

**Aussagekraft und Grenze der Kontrollen:** Beide Verfahren haben im tatsächlich berechneten rationalen Rahmen $q_Y=0$, sogar $\mathcal F=0$, und außerdem $W=0$. Folglich ist (20) in beiden Fällen erfüllt, aber nur mit trivialer Rückkehrdomäne. Ebenso ist die Faktorisierung (26) und die neue Schranke (10') dort mit Bildrang null erfüllt. Das ist eine Kontrolle der relevanten Räume, jedoch **kein positiver Belastungstest** für $p_Y>0$ oder einen nichttrivialen RET-Kern. Die Daten liefern hierfür kein Beispiel. Die individuellen Dimensionen $\delta,k_0,L$ und ein nichttrivialer Diagonalkern wurden nicht zusätzlich extrahiert; sie sind für die Kontrolle von (19)–(22) und (26) bei $W=0$ nicht nötig. Es wird kein aus den Daten abgeleiteter allgemeiner Satz behauptet. Insbesondere ist das Bau-Modell-$x$ von F108 nicht mit Astras $x=5r-24m$ zu verwechseln.

## Erste offene Stelle

**Beweisurteil dieses Durchgangs:** Der gewählte Quotientenansatz scheitert nicht an einer fehlenden Unabhängigkeit. Die notwendige Inklusion (20) wird durch zweimalige Anwendung der tatsächlichen Liftidentität bewiesen. Die gemeinsame Abrechnung verwendet die exakten Kern- und Bildfolgen (22), (26) und (17). Es wird keine Faktorisierung über den bloßen $\Omega$-Anteil des vollen ersten Brent-Fehlers verlangt, und kein exakter Split vorausgesetzt. Damit liegt in Prosa ein skalierender Ausschluss der Randumgebung vor; (H') ist nicht bloß eine Ausschlussrechnung für $(115,558)$.

**Erste noch offene Prüfung:** unabhängige Gegenlesung der beiden neuen Stellen, insbesondere

1. (19)–(20) mit den exakten Lean-Domänen `Fret`, `Mret` und `directionSyzygy` (fester Index 1; `ah ∈ W` erlaubt die zweite Liftanwendung). Die in (21) benutzte Hasse-Rückkehr wird ausschließlich auf dem vollen Fehlerkern angewandt.
2. Die gleichzeitige Faktorisierung der beiden Restabbildungen (26) durch $\mathcal F/(\mathcal F_0+\mathcal P_Y)$ und der daraus folgende Abzug $2p_Y$. Hier muss der Quotient nach $\mathscr L$ stehen, nicht bloß der ursprüngliche Quotient nach $c_\lambda U_S$ für die zweite Abbildung.
3. Das anschließende Einsetzen in `ret17` statt eines ungeprüften Austauschs der gesamten $q_Y$-Kosten in `triangle_witness'`. Die Gewichtung ist oben als exakte Restidentität ausgeschrieben.

**Statusgrenze:** kein Lean-Beweis der neuen Zeilen, keine neue formale Zertifizierung, keine externe Gegenlesung. Ein nichttrivialer numerischer Test von (20) ist mit den zwei angeforderten Zertifikaten nicht möglich, weil beide $W=0$ und $q_Y=0$ besitzen. Die asymptotische Verbesserung gegenüber Astras $558/115$ ist daher als hergeleiteter, ungeprüfter Kandidat weiterzugeben; nicht als bereits formalisierter Satz und nicht als Behauptung über die aktuelle beste registrierte Untergrenze.

Abbruchregel eingehalten: ein symbolischer Durchgang für denselben Liftquotienten, verbunden mit der bereits vorhandenen quadratischen RET-Rückkehr; keine Optimierung, kein LP, keine Verfahrenssuche, kein Wechsel der Charakteristik, keine Lean- oder Repository-Änderung.
