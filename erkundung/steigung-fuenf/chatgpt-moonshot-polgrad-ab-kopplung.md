Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot: Polgradbilanz der Brent-Syzygien und gemeinsame A-/B-Kopplung

**Außerhalb der Stufen, ungeprüft, kein Status.** 13.12.2026. Nur lesend, keine Änderung des Repos, keine Lean-Ausführung, kein LP-Sweep, keine Suche nach kürzeren Verfahren. Schwerpunkt: Charakteristik ≠ 2; die Polgradrechnung selbst ist charakteristikfrei.

## 0. Ergebnis und Reichweite

**Hergeleitet (Prosa, neu in diesem Durchgang, Neuheit im Gesamtbestand nicht beansprucht):** Die quadratische Polynommatrix der bewegten Brent-Syzygien hat eine gemeinsame Gradbilanz, in der die Rang-eins-Pole beider Eingabefaktoren *gleichzeitig* zählen. Sei $M_R$ die Summe ihrer rechten Minimalindizes, $p$ die Anzahl der positiven Indizes, $H_{\rm hi}=M_R-p$. Sei $\eta$ der zusätzliche Rang der B-Polvektoren modulo dem Spann der A-Polvektoren. Dann

$$\boxed{p+H_{\rm hi}+\eta\le\Delta_A,\qquad p+H_{\rm hi}\le\min(\Delta_A,\Delta_B).}$$

$p$ ist **genau** der Rang des vollen ersten/zweiten Brent-Paarbildes, nicht lediglich eine obere Abschätzung. Aus der vorhandenen Liftidentität folgt ferner $2s\le3p$. Damit erhält man für jede tatsächliche Zerlegung im gemeinsamen Rahmen

$$\boxed{r\ge\frac{39}{8}m-\frac3{16}\min(\Delta_A,\Delta_B).}$$

Insbesondere trägt $39/8$, wenn **einer** der beiden Split-Defekte null ist. Dies ist ein Satz über das entsprechende Stratum, nicht über alle Verfahren.

Im ungeraden Zweig sei $\mathcal S=335r-1626m$. Mit den vorhandenen Zertifikatszeilen erhält man außerdem die quantitative notwendige Struktur:

$$\boxed{\mathcal S\ge 2(\eta+H_{\rm hi}+p-B)+11g+7v+128e+49h_*+10a_*+14T.}$$

Insbesondere müssen nahe der alten unteren Steigung fast alle möglichen Fehlerpaare durch **lineare Polynomsyzygien** erzeugt werden. Der zusätzliche gemeinsame A-/B-Polrang und die gesamte Mehrgradmasse müssen sublinear sein. Das ist eine neue Eingrenzung des Moonshot-Randes, noch keine unbedingte Verbesserung von $1626/335$.

**Gerechnet:** vollständige Brent-Kontrolle des vorhandenen GF(3)-64ers (6084 Koeffizienten, null Fehler), Polrang und Minimalindexzählung; ein nichtminimales Kontrollverfahren mit zwei ausdrücklich aufhebenden zusätzlichen Produkten zeigt einen positiven Minimalindex und einen positiven zusätzlichen gemeinsamen Polrang. Keine Verfahrenssuche.

**Offen:** eine lineare Untergrenze für die Summe der neuen Verlustgrößen (oder eine andere daraus folgende zusätzliche Rangbedingung). Der reduzierte alte Zahlenrand kann alle neuen Verluste auf null setzen. Die Polgradbilanz allein beweist weder (9′) noch eine neue allgemeine Steigung.

## 1. Lesestand, Lage und drei Ansätze

Fixierter Lesestand: [`8c6f1d4a2d9db31880f600da7bd4161d2148c9f5`](https://github.com/Justus42/matmul-rank-n2m/tree/8c6f1d4a2d9db31880f600da7bd4161d2148c9f5), main. Projektstatus und Quellenbezeichnungen werden übernommen; die früheren Beweise sind nicht noch einmal vollständig formal verifiziert. Ausgewählte Lesebasis (die Pfade beziehen sich auf diesen Commit):

- `STATUS.md`; `erkundung/steigung-150-31/lean/paket-165-34/bericht-165-34.md`: Stand 165/34 im körperunabhängigen Zweig, 1626/335 im ungeraden Zweig, laufende Stufe 16; Bericht über Lean-Annahme ist nicht gleich förmlicher Projektabnahme.
- `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` §§0–3; `.../chatgpt-starrheit-transfer.md`: konstruktive Netz- und Inzidenzstruktur. Der 486er für m=99 liefert asymptotisch die Obergrenze 54/11 über Körpern mit mindestens drei Elementen. Das alte Ziel 5m ist hier nicht mehr haltbar. Die exakten Pappus-Bausteine widerlegen auch ein allgemeines Ziel ℓ≤m im Split-Fall.
- `versuche/V-R9-relativer-rangverlust.md`, `V-K1-koszul-kette-untere-schranke.md`, `V-M3-moduldefekt.md`, `V-N1-netzkorang.md`, `V-C1-kompression-zusammenlegen.md`, `V-Z2-kappe-zwei-v.md` (jeweils im Ordner `versuche/`): Grenzen früherer Projektions-, Ketten-, Modul- und Kompressionsansätze. Einzelne Gleichheiten sind keine globalen Rangabschätzungen; insbesondere v=0 am homogenen Rand kann nicht durch einen bloß affinen Zusatz ausgeschlossen werden.
- `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md`, `claude/fable-moonshot-lift-kernlemma.md`, `chatgpt-rahmen-lokalisierung.md`, `forschungsstrategie-steigung-5.md` (im selben Forschungsordner): alte Operator- und Split-Ziele, Grenzen der blockweisen Zerlegung.
- `erkundung/steigung-150-31/quadratisch/fable-koszul-kette.md` §§3.5–3.6; `chatgpt-ecke-deltaA-vier.md` §§1,4,5; `antigravity-empirie-rangschranke.md`: gemeinsamer Paarraum, quadratische/kubische Fehlerzeugen, aktive Kontrollverfahren.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §3: exaktes Ω-/Y-Budget, insbesondere (14)–(17); `erkundung/steigung-150-31/lean/paket-21/bericht-21.md` und `SlopeConstantInputs.lean`: konstanter Lift im fehlerfreien Eingaberaum; `lean/YangBounds/SlopeQuadratic.lean` zur quadratischen Kopplung.
- Vorherige eigene Datei `chatgpt-39-8-gerichteter-fehler.md` (lokale Abgabe, damaliger Repo-Commit `9ae8cb78201c9baf9c49b883513bd34de5f35f10`), insbesondere §§1.4–3: aktuelle gemeinsame Zeilen, Rand m=335, fehlender relativer Projektionsabzug. Die vorherige Datei ist hier nur Eingang, nicht als neues Resultat ausgegeben.

Die Liste ist eine gezielte Übersicht, kein vollständiger Neuheitsabgleich sämtlicher Repo-Dateien oder externer Literatur. Der neue Polrangbeweis ist eigenständig ausgeschrieben.

### Rangfolge

1. **Polynomsyzygien und gemeinsame Polgradbilanz**: Die volle Brent-Identität liefert eine quadratische Polynommatrix, nicht bloß ein abstraktes Faserbüschel. Sie hat einen konstanten Ausgabekern und bekannte Zeilennullstellen. Grad, Polverteilung, beide Eingabefaktoren und beide Fehler lassen sich dadurch gemeinsam abrechnen. Diesen Ansatz setze ich unten um. Entscheidender Vorteil: ein überprüfbares neues Lemma auch ohne Annahme der Pappus-Bauform.
2. **Defektstabile A-/B-Kopplung / Pappus-Struktur**: Aus den gewichteten Pappus-Kernen und der simultanen Split-Abflachung eine Struktur für alle nahezu optimalen Verfahren gewinnen. Potenziell der Weg zur tatsächlichen asymptotischen Schranke. Schwierigkeit: Die Bedingungen des Kernsatzes sind hinreichend für Konstruktionen, keine Klassifikation aller Verfahren; lokale Inzidenzbedingungen oder Blockprojektion alleine rechtfertigen keine globale Schranke. Die Polgradbilanz bildet hier eine erste Brücke.
3. **(9′) und quadratischer Zeuge gemeinsam**: $12(t_\lambda-d_Y)\le3d+10g+15e+4h_*+2\nu$ würde 39/8 liefern. Der letzte Durchgang zeigte, dass die gewünschten 357 fehlenden Einheiten im Rand m=335 nicht bloß durch die neuen Liftverluste zu gewinnen sind; die Projektionskerne sind verschieden. Höhere Koszul-Stufen ohne neue Kopplung führen wieder auf kleine Kettenverluste oder unbekannte Fehler. Priorität hinter 1 und 2; keine Wiederholung desselben LP-Sweeps.

## 2. Hergeleitet: Polynommatrix und ihre echten Pole

### 2.1 Konstanter Ausgabekern und Minimalindizes

K sei der Konstantenkörper nach zulässiger Körpererweiterung und Basiswahl, F=K(z). Alle Summanden seien nichtnull. Für den t-ten Summanden seien $A_t,B_t\in K^3$ die beiden Spalten der linken Linearform, $p_t,q_t\in K^m$ die beiden Zeilen der rechten Linearform (als Spalten gelesen). Die Ausgabeabbildung $\Gamma_0:K^r\to K^{3m}$ hat die Ausgabefaktoren als Spalten. Setze $C_0=\ker\Gamma_0$, $k=r-3m$; der Ausgaberang 3m folgt aus der Brent-Identität.

Für die rechte Koeffizientenspalte $\xi\in F^{3m}$ sei

$$P(z)_{t,(i,j)}=(A_{i,t}+zB_{i,t})(q_{t,j}-zp_{t,j}),\qquad P(z)=P_0+zP_1+z^2P_2.$$

Es gelten $P_0=A_iq_j$, $P_1=B_iq_j-A_ip_j$, $P_2=-B_ip_j$ (zeilenweise Produkte). Insbesondere liegt das Bild **aller drei Koeffizientenmatrizen** in $C_0$, denn die Brent-Identität gibt für jeden i,j

$$\Gamma_0(A_iq_j)=\Gamma_0(B_ip_j)=0,\qquad\Gamma_0(A_ip_j)=\Gamma_0(B_iq_j)=e_{i,j}.$$

Wir stellen P in einer festen K-Basis von $C_0$ als k×3m-Polynommatrix dar. Ihre Einträge haben Grad ≤2. Über F ist der Rang $t_0=k-g$, denn das Bild ist $D S$, wobei $D=A_0+zB_0$ die invertierbare Diagonalskalierung bezeichnet (hier und unten ist D kein Polgrad). Das rechte Kernmodul ist gesättigt in $K[z]^{3m}$. Seine rank-minimale polynomiale Basis (minimale Summe der Spaltengrade unter den Modulbasen) habe Grade $\epsilon_1,\ldots,\epsilon_{\rho}$, $\rho=3m-t_0$; entsprechend habe der linke Kern Gradfolge $\lambda_1,\ldots,\lambda_g$. Setze

$$M_R=\sum_i\epsilon_i,\quad M_L=\sum_i\lambda_i,\quad p=\#\{i:\epsilon_i>0\},\quad H_{\rm hi}=\sum_i(\epsilon_i-1)_+=M_R-p.$$

Die polynomialen Modulbasen existieren über dem Hauptidealring K[z]. Zwei Eigenschaften, hier für den folgenden Gradbeweis explizit: Die Leitkoeffizienten einer Basis minimaler Gradsumme sind unabhängig. Andernfalls kann eine Spalte maximalen Grades in einer Leitkoeffizientenrelation durch Addition polynomialer Vielfacher anderer Spalten gradreduziert werden, eine unimodulare Basisoperation. Die Auswertungsvektoren der Basis sind an jedem endlichen Punkt unabhängig (nach algebraischem Abschluss): andernfalls ist eine nichttriviale konstante Linearkombination durch z−ρ teilbar, und ihr Quotient gehört wegen der Sättigung zum Modul, im Widerspruch dazu, dass die angegebenen Spalten eine Modulbasis sind. Skalenerweiterung ändert diese Aussagen und die Minimalgrade nicht. Somit ist der maximale Grad des primitiven Plücker-Vektors einer solchen Basis exakt die Summe ihrer Spaltengrade. Primitivität folgt aus der unabhängigen Auswertung an allen endlichen Punkten; die Gradgleichheit folgt aus unabhängigen Leitkoeffizienten.

### 2.2 Polvektoren in der richtigen konstanten Quelle

$Y_A$ seien die Rang-eins-Stellen der linken Linearform, $\Omega_A$ die Rang-zwei-Stellen; $Y_B,\Omega_B$ entsprechend für rechts. Die Defekte der beiden Split-Abflachungen sind

$$\Delta_A=r+|\Omega_A|-6m=2k-|Y_A|,\qquad\Delta_B=r+|\Omega_B|-6m=2k-|Y_B|.$$

Sie sind nichtnegativ: Die jeweilige Split-Abflachung des Matrixmultiplikationstensors ist die Permutationsmatrix vom Rang 6m; jeder Summand trägt höchstens den Rang seiner gesplitteten Linearform bei.

Nach gemeinsamer zulässiger Änderung der inneren 2-Koordinaten und Erweiterung des Konstantenkörpers seien alle folgenden Nullstellen endlich. Dies lässt sich für endlich viele nichtnullige Faktoren erreichen. Die A-Polstelle einer Rang-eins-Stelle t ist die eindeutige Stelle $\rho_A(t)$ mit $A_t+\rho_A(t)B_t=0$, die B-Polstelle entsprechend die Stelle $\rho_B(t)$ mit $q_t-\rho_B(t)p_t=0$. An jeder solchen Stelle verschwindet die t-te Zeile von P. Beide Faktoren können an derselben Stelle verschwinden; ich zähle dann das Ereignis nur einmal, also bewusst ohne doppelten Nullstellen- oder Jetgewinn.

Sei $\ell_t=e_t^*|_{C_0}\in C_0^*$. Der Polvektor zum Ereignis $(t,\rho)$ sei

$$v_{t,\rho}=(\ell_t,\rho\ell_t)\in C_0^*\oplus C_0^*.$$

$\mathcal V_A$ bzw. $\mathcal V_B$ seien die Spanns der A- bzw. B-Polvektoren. Definiere $R_{\rm pol}=\dim(\mathcal V_A+\mathcal V_B)$ und $\eta=R_{\rm pol}-|Y_A|$.

**Lemma A:** Jede der beiden Familien ist für sich unabhängig.

Beweis A: Eine Relation gibt zwei Vektoren $f,g'\in C_0^\perp=\operatorname{im}\Gamma_0^*$, mit Träger in $Y_A$, dort $g'_t=\rho_A(t)f_t$. Schreibe $f=\Gamma_0^*X$, $g'=\Gamma_0^*X'$. Weil $A_t+\rho_A(t)B_t=0$, gilt termweise $f_t A_t+g'_t B_t=0$. Tensorieren mit $p_t$ und Summieren liefert $X+0=0$ aus der Brent-Identität. Somit $f=0$, alle Relationskoeffizienten null. Beweis B: analog gilt auf $Y_B$ die Identität $g'_tp_t=f_tq_t$. Tensorieren mit $B_t$ und Summieren liefert $0=X$; wieder alle Koeffizienten null. ∎

Insbesondere $R_{\rm pol}\ge\max(|Y_A|,|Y_B|)$ und $\eta\ge0$. Es ist nicht erforderlich, dass die *gemeinsame* Familie unabhängig ist. Genau diese Überlappung ist der neue Parameter.

## 3. Hergeleitet: gemeinsame Gradbilanz

**Lemma B (Polgrad):**

$$\boxed{M_R+R_{\rm pol}\le2k.}\tag{P}$$

Beweis in drei Schritten.

1. Die t₀×t₀-Minoren bilden über F eine Rang-eins-Matrix (die t₀-te äußere Potenz von P). Ihre beiden primitiven polynomialen Richtungsvektoren sind bis auf Vorzeichen/Komplementindex die Plücker-Vektoren von linkem und rechtem Kern; ihre Maximalgrade sind $M_L$ und $M_R$. Daher faktorisiert die Minorenmatrix in deren äußeres Produkt mal ein Polynom $a(z)$, den ggT der maximalen Minoren bis auf eine Einheit. Begründung der Polynomialität: Das äußere Produkt der beiden primitiven Vektoren hat KoordinatenggT 1, und sämtliche Minoren liegen in K[z]. Der Maximalgrad des äußeren Produkts ist die Summe beider Maximalgrade. Jeder maximale Minor hat Grad ≤2t₀. Also

   $$M_R+M_L+\deg a\le2t_0.\tag{P1}$$

   Der Rang-null-Fall P=0 erfüllt (P) trivial; im Folgenden t₀>0.

2. Wähle eine unabhängige Teilfamilie aller Polvektoren der Größe $R_{\rm pol}$, welche die ganze A-Familie enthält. Für jede Polstelle ρ sei $L_\rho$ der Spann der ausgewählten $\ell_t$ mit diesem Pol, $m_\rho=\dim L_\rho$ (genau die Anzahl dieser ausgewählten Ereignisse). Sei $N_L(\rho)$ der Auswertungsspann der g linken polynomialen Kernbasisvektoren; er hat Dimension g. Das P-Bild bei ρ liegt in $I_\rho=N_L(\rho)^\perp\subset C_0$, Dimension t₀. Die ausgewählten Polzeilen verschwinden, also ist

   $$\operatorname{rk}P(\rho)\le t_0-m_\rho+j_\rho,\qquad j_\rho=\dim(L_\rho\cap N_L(\rho)).$$

   Jeder maximale Minor ist durch $(z-\rho)^{t_0-\operatorname{rk}P(\rho)}$ teilbar: konstante Zeilen-/Spaltenoperationen isolieren die unabhängigen Auswertungszeilen, und in der verbleibenden Anzahl Zeilen des Minors ist ein Faktor z−ρ abzuziehen. Damit

   $$\deg a\ge\sum_\rho(m_\rho-j_\rho)=R_{\rm pol}-\sum_\rho j_\rho.\tag{P2}$$

3. Die Vektoren $(x,\rho x)$ für $x\in L_\rho\cap N_L(\rho)$ sind über verschiedene Polstellen hinweg in direkter Summe, denn sie liegen in den Spanns der **ausgewählten gemeinsamen unabhängigen** Polfamilie. Andererseits liegen alle in dem Konstantenspann der Koeffizientenvektoren der g Polynome $(l_i(z),zl_i(z))$, wobei $l_i$ die linken Kernbasisvektoren sind. Jedes dieser Polynome hat Grad $\lambda_i+1$, also höchstens $\lambda_i+2$ Koeffizientenvektoren. Daher

   $$\sum_\rho j_\rho\le\sum_i(\lambda_i+2)=M_L+2g.\tag{P3}$$

Einsetzen von (P2),(P3) in (P1) ergibt $M_R+R_{\rm pol}\le2(t_0+g)=2k$. ∎

Aus Lemma A und B folgen sofort

$$\boxed{p+H_{\rm hi}+\eta\le\Delta_A,\qquad p+H_{\rm hi}\le\min(\Delta_A,\Delta_B).}\tag{P4}$$

Das ist mehr als ein isolierter Paarraum-Dimensionsvergleich: zusätzliche unabhängige B-Pole und jeder Grad jenseits von 1 verbrauchen dasselbe Budget. Der Term 2g in (P3) ist wesentlich; ein Abzug von g für jede Polstelle wäre viel zu schwach. Ebenso darf man nicht die Dimensionen beider Polfamilien addieren, solange ihre gegenseitige Unabhängigkeit nicht bewiesen ist.

## 4. Hergeleitet: tatsächliches Fehlerpaar und bedingte Annäherung an 39/8

Die bisherige bewegte Notation wird beibehalten: $a_i=(A_i+zB_i)/D$, $b_i=B_i/D$, $c_i=b_i-a_ib_0$, $J=\operatorname{im}(q-zp)$; $S=J+a_1J+a_2J\subset K'$, $K'=D^{-1}C_0$. $H=\{h\in J:a_1h,a_2h\in J\}$, $W=\{h\in H:a_1h,a_2h\in H\}$, $n=\dim H$, $s=\dim W$, $v=n-s$. Die volle Syzygie $j\in\mathcal J$ wird durch $\xi\in\ker P(z)$ parametrisiert, weil die rechte Eingabeabbildung injektiv ist. Die rohen Fehler sind

$$D u_B(j)=-P'(z)\xi,\qquad D w_B(j)=-P_2\xi.$$

Folglich ist der gemeinsame Fehlerkern exakt

$$\ker P\cap\ker P'\cap\ker P_2=(\ker P_0\cap\ker P_1\cap\ker P_2)\otimes_K F.$$

Dies gilt auch in Charakteristik 2: Aus P₂ξ=0 und P′ξ=0 folgt P₁ξ=0. Der rechte konstante Kern hat Dimension gleich der Zahl der Minimalindizes 0 (unabhängige Leitkoeffizienten einer minimalen Basis, oder Gradfiltration). Damit

$$\boxed{\dim_F\operatorname{im}(u_B,w_B)=p.}\tag{P5}$$

### Der Lift benötigt höchstens drei Kopien des Paarbildes

Schreibe $\mathscr P=\operatorname{im}(u_B,w_B)\subset S\times K'$, $\delta(f,w)=b_0 f-w$. Die δ-Bilder liegen auf Ω. Auf H gilt mit den gerichteten Paaren $F_\lambda(h)=(u_\lambda(h),w_\lambda(h))$ (bis auf gemeinsames Minuszeichen Elemente von $\mathscr P$)

$$\delta F_\lambda(h)=c_\lambda\psi(h),\qquad
\psi(a_\lambda h)=a_\lambda\psi(h)-c_\lambda h+u_\lambda(h)|_\Omega\quad(h\in W).$$

Wähle gute λ mit cλ überall nichtnull auf Ω und eine unabhängige μ. Für ν=λ,μ und h∈W folgt

$$c_\nu c_\lambda h=a_\lambda(c_\nu/c_\lambda)\delta F_\lambda(h)+c_\nu u_\lambda(h)-\delta F_\nu(a_\lambda h).$$

Quotient cν/cλ nur auf Ω, außerhalb durch null ergänzen. Die ersten beiden Terme sind **zusammen** ein lineares Bild *eines* Paarvektors in $\mathscr P$, Rang ≤p. Der letzte Term liegt in $\delta(\mathscr P)$, Rang ≤p, gemeinsam für beide Richtungen. Somit ist das Bild der Abbildung $(h_1,h_2)\mapsto c_\lambda^2h_1+c_\lambda c_\mu h_2$ in einer Summe von drei Räumen der Dimension ≤p enthalten. Die Abbildung ist injektiv auf W²: Kürze cλ auf Ω, beide Seiten verschwinden auf Y; die kombinierte c-Injektivität auf H² folgt aus der Injektivität von Θ auf den beiden gerichteten Syzygien. Deshalb

$$\boxed{2s\le3p.}\tag{P6}$$

Aus DIM2, $5s=3m-8x+10g+15d+15e+5h_*$, mit $x=5r-24m$, folgt $8x\ge3m-15p/2$. Mithin

$$\boxed{r\ge\frac{39}{8}m-\frac3{16}p\ge\frac{39}{8}m-\frac3{16}\min(\Delta_A,\Delta_B).}\tag{P7}$$

Beispiel: Bei $\Delta_B\le m/10$ gilt bereits $r/m\ge4.85625$, über dem aktuellen ungeraden allgemeinen Wert. Bei $\Delta_B=0$ gilt $r/m\ge4.875$, auch falls $\Delta_A>0$. Es ist **nicht** bewiesen, dass eine rangminimale Zerlegung einen kleinen B-Defekt besitzt. Damit ist (P7) ein stratumabhängiger Gewinn; kein Anspruch auf eine neue allgemeine Tensorrangschranke.

## 5. Hergeleitet: quantitative Stabilität am heutigen ungeraden Rand

Für diesen Abschnitt 2≠0. Um Notationskollisionen zu vermeiden, $B=\dim\psi(H)$, $T=\dim(u_1(E)+u_2(E))$, $E=\ker\psi|_H$; dies ist nicht der rohe rechte Eingabefaktor B. $q_Y$ ist der erste globale Y-Fehlerrang, $u=\dim U$, $U=K'\cap F^{\Omega_A}$, $b=\dim U_S$, $U_S=S\cap U$. $q$ im folgenden Budget ist der Quotientrang aus RP §3, **nicht** die rechte Eingabezeile. Setze $y=g+2d$. Übernommen sind die vorhandenen, in der vorherigen Datei abgeglichenen Zeilen:

$$ B+T+q_Y\le2y,\qquad 2s+B+a_*+2T\le6y,\qquad5s\le6B+6v+q_Y+3T.$$

Schreibe ihre nichtnegativen Schlupfgrößen in dieser Reihenfolge $L_7,L_{11},L_{15}$. Die DIM-Identitäten ergeben durch die gewichtete Summe 2,10,2 exakt

$$\mathcal S=335r-1626m=15g+7v+128e+49h_*+10a_*+16T+2L_7+10L_{11}+2L_{15}.\tag{C}$$

Die in der vorigen Datei zusätzlich hergeleitete reine-Y-Liftverstärkung ist hier **nicht** nötig; damit hängt die neue Rechnung nicht von deren Annahme ab.

RP §3 liefert die Identitäten und Schranken

$$\Delta_A=g+u+d_\Omega+q,\quad \ell_0=g+d_\Omega+q-u,\quad q_Y\le\ell_0,\quad d_\Omega\le d,\quad q\le g+d.$$

Aus der gerichteten δ-Identität bei gutem λ folgt $B\le\dim\mathscr P=p$. Also

$$\eta+H_{\rm hi}+p-B\le\Delta_A-B=2(g+d_\Omega+q)-\ell_0-B\le2g+T+L_7.$$

Setze dies in (C) ein (verbrauche nur 4g+2T+2L₇):

$$\boxed{335r-1626m\ge 2(\eta+H_{\rm hi}+p-B)+11g+7v+128e+49h_*+10a_*+14T.}\tag{P8}$$

Insbesondere $\Delta_A-B\le\mathcal S/2$, $\eta+H_{\rm hi}+p-B\le\mathcal S/2$.

### Konsequenz für die gemeinsame A-/B-Stützung

Sei $C_{\Omega,0}=C_0\cap K^{\Omega_A}$. Alle A-Polvektoren verschwinden bei Einschränkung beider Komponenten auf diesen Raum. Der zusätzliche gemeinsame Polrang ist mindestens der Rang der Einschränkungsprojektion von $C_{\Omega,0}$ auf $\Omega_A\cap Y_B$: Die erste Komponente der B-Polvektoren dort ist genau der jeweilige Koordinatenfunktionalrestriktionsvektor (in der endlichen Polkarte). Daher

$$\operatorname{rk}(C_{\Omega,0}\to K^{\Omega_A\cap Y_B})\le\eta\le\mathcal S/2.$$

Nahe der alten unteren Schranke kann der auf Ω getragene Ausgabekern also nur einen sublinearen Rang auf den *links Rang-zwei, rechts Rang-eins* Stellen besitzen. Das ist eine konkrete notwendige gemeinsame A-/B-Bedingung, nicht eine vermutete Invarianz unter den a_i.

### Konsequenz für alle Paare: linearer Normalformraum

Für eine lineare polynomialen Syzygie $\xi=a+zb$ liefern die vier Koeffizientengleichungen insbesondere

$$P(z)b=F_0+zF_1,\quad P(z)a=-z(F_0+zF_1),\quad F_0=P_0b,\ F_1=P_1b=-P_2a.$$

Ihre rohen Fehler sind $(Du_B,Dw_B)=(F_0+zF_1,F_1)$. Sei $\mathscr T_1$ der **konstante** Raum aller so erzeugten Paare $(F_0,F_1)$. Er ist exakt durch das lineare Koeffizientensystem definiert. Er ist in dem konstanten Raum

$$\mathscr D_0=\{(F_0,F_1)\in C_0^2:B_0F_0=A_0F_1\text{ auf }Y_A\}$$

enthalten, denn der Delta-Fehler verschwindet auf Y und der Scherterm kürzt sich heraus. Die invertierbare F-lineare Transformation $(F_0,F_1)\mapsto(D^{-1}(F_0+zF_1),D^{-1}F_1)$ identifiziert $\mathscr D_0\otimes F$ mit dem früheren vollen zulässigen Paarraum der Dimension Δ_A (RP §3). Wichtig: Das ist nicht die Behauptung, dass alle *tatsächlichen* Paare konstant erzeugt sind.

Nach (P5) werden die Minimalbasisrichtungen mit positivem Grad auf unabhängige Paarbilder geschickt; die Grad-0-Richtungen liegen genau im Kern. Die Gradfiltration mit unabhängigen Leitkoeffizienten besagt, dass die linearen polynomialen Syzygien genau die Basisrichtungen der Grade 0 und 1 mit Koeffizienten des jeweils zulässigen Grades erzeugen. Folglich $\dim\mathscr T_1=\#\{i:\epsilon_i=1\}$. Da die Zahl der höheren Indizes höchstens $H_{\rm hi}$ ist,

$$\boxed{\Delta_A-\dim\mathscr T_1\le(\Delta_A-p)+H_{\rm hi}\le2(\Delta_A-B)\le\mathcal S.}\tag{P9}$$

Eine weitere explizite Testbedingung: Sei $L\subset C_{\Omega,0}$ der Schnitt der beiden Urbilder von $\mathscr T_1$ unter $w\mapsto(w,0)$ und $w\mapsto(0,w)$. Beide Einbettungen landen in $\mathscr D_0$, daher $\operatorname{codim}_{C_{\Omega,0}}L\le2\mathcal S$. Für jedes $w\in L$ liefert die lineare Syzygie zu (w,0) die Polynome w und zw als Bilder konstanter Eingabekoeffizienten unter P(z); diejenige zu (0,w) liefert zw und z²w. Somit enthält der **konstante** Koeffizientenbildraum

$$\{P(z)\xi:\xi\in K^{3m}\}\supseteq L\otimes_K K[z]_{\le2}.\tag{P10}$$

Insbesondere ist am formalen Gleichheitsrand nahezu der gesamte auf Ω getragene Ausgabekern in allen drei getrennten Polynomkoeffizienten verfügbar. Dies ist eine neue notwendige strukturelle Bedingung, die sich mit gewöhnlicher konstanter linearer Algebra testen lässt.

## 6. Gerechnet: Rand und zwei konkrete Kontrollen

### 6.1 Alter ungerader Zahlenrand (keine neue LP-Rechnung)

Setze m=335, r=1626, x=90, g=v=e=h*=T=a*=0, d=45, n=s=192, B=156, qY=24. Im vorigen Bericht folgte die notwendige Ergänzung u=b=66, dΩ=q=45, Δ_A=156, k=621, |Y_A|=1086. Die drei Zertifikatszeilen sind scharf. Der neue Gradbeweis erzwingt im hypothetischen Randmodell:

- $p=M_R=156$, $H_{\rm hi}=\eta=0$; alle positiven rechten Minimalindizes müssen 1 sein.
- $\rho=3m-k=384$, davon 228 Indizes 0 und 156 Indizes 1.
- $R_{\rm pol}=1086$, $\mathcal V_B\subseteq\mathcal V_A$; insbesondere $|Y_B|\le1086$ und $\Delta_B\ge156$.
- $\mathscr T_1=\mathscr D_0$, also $C_{\Omega,0}\otimes K[z]_{\le2}$ (Dimension 198) im konstanten Koeffizientenbild.
- Auf $\Omega_A\cap Y_B$ verschwindet $C_{\Omega,0}$ vollständig.
- Da g=0, sind keine linken Minimalindizes vorhanden; der ggT der maximalen Minoren hat Grad genau 1086, die gesamte Maximalminorgradbilanz $156+1086=1242=2k$ ist scharf. Es dürfen keine zusätzlichen unabhängigen Rangabfälle oder nichtverbrauchte Grade auftreten.

Diese Angaben sind erzwungene Bedingungen an eine Realisierung des reduzierten Zahlenrandes, keine konstruierte Realisierung. Sie schließen diesen Rand noch nicht als homogene Relaxation aus: die neuen Verluste dürfen null sein. Ein Ausschluss von v=0 bei s>0 ist aus früheren Rechnungen ohnehin bekannt und reicht nicht für eine asymptotische Steigung.

### 6.2 Tatsächlicher GF(3)-64er und nichtminimale aktive Kontrolle

Quelle: [`3x2x13-r64-gf3-new.json`](https://github.com/Justus42/matmul-rank-n2m/blob/8c6f1d4a2d9db31880f600da7bd4161d2148c9f5/erkundung/steigung-fuenf/pappus/3x2x13-r64-gf3-new.json), Blob `fda3a7b56f4956cb33a35d65bc7ac203eedb946e`. Alle 6084 Brent-Koeffizienten über GF(3) neu exakt kontrolliert, 0 Abweichungen.

Aktive Kontrolle: Hänge dieselben beiden Eingabefaktoren zweimal an, mit entgegengesetzten Ausgaben:

- linker Faktor hat Spalten e₀ und e₁ in GF(3)³;
- rechter Faktor hat Zeilen e₀^T und e₁^T in GF(3)¹³;
- Ausgaben sind E₀₀ und −E₀₀.

Das sind zwei Nichtnullsummanden und ihre Beiträge heben sich identisch auf. Es entsteht ein gültiges, ausdrücklich nichtminimales Verfahren der Länge 66; keine Suche nach einer besseren Zerlegung. Beide neuen Eingabefaktoren haben Rang 2.

| Größe | vorhandenes Verfahren | mit aufhebendem Paar |
|---|---:|---:|
| m | 13 | 13 |
| r | 64 | 66 |
| Ausgaberang | 39 | 39 |
| $|Y_A|$ | 50 | 50 |
| $|Y_B|$ | 50 | 50 |
| $\Delta_A$ | 0 | 4 |
| gemeinsamer Polrang $R_{\rm pol}$ | 50 | 52 |
| Zusatzrang η | 0 | 2 |
| $\dim$ Polynomkern Grad ≤0,1,2,3 | 14,28,42,56 | 12,25,38,51 |
| rechte Minimalindizes | 14×0 | 12×0, 1×1 |
| $p=M_R$ | 0 | 1 |
| $2k-R_{\rm pol}$ | 0 | 2 |

Reproduktion: Berechnung mit exakter Gauß-Elimination modulo 3. Für die Grad-k-Filtration des rechten Kerns wird die blockweise Faltung der drei Koeffizientenmatrizen P₀,P₁,P₂ gegen k+1 Eingabekoeffizienten aufgestellt. Die Nullität ist $h_k=\sum_i\max(0,k+1-\epsilon_i)$, damit sind $h_0$, $h_1-2h_0$ und $h_j-2h_{j-1}+h_{j-2}$ die Anzahlen der jeweiligen Minimalindizes. Der generische Kernrang 14 des Originals ist aus der vorausgegangenen exakten Polynomrangrechnung bekannt. Das hinzugefügte Paar stellt dieselbe zusätzliche Polynommatrixzeile zweimal bereit und beschränkt den alten konstanten Syzygienraum nichttrivial; sein generischer Kernrang ist daher genau 13. Bereits die Differenzen der Gradfiltration erreichen diesen Rang; es gibt keine übersehenen höheren Indizes.

Der gemeinsame Polrang wurde ohne Normalisierung und auch für Pole bei ∞ homogen bestimmt: A-Polvektor $(B_{i,t}\ell_t,-A_{i,t}\ell_t)$ mit einer nichtnullen Zeile i, B-Polvektor $(p_{t,j}\ell_t,q_{t,j}\ell_t)$ mit nichtnullem Koordinatenpaar j. Der Rang wird in $(K^r)^*\oplus(K^r)^*$ **modulo** $\operatorname{im}\Gamma_0^*\oplus\operatorname{im}\Gamma_0^*$ gemessen, d.h. Rang der gestapelten Zeilen einschließlich der beiden Ausgabereihenblöcke minus deren Rang 78. Eine invertierbare projektive Scherparametertransformation verändert weder diesen Rang noch die Gradfiltrationsnullitäten (homogenisiere Eingabepolynome auf den jeweiligen Grad und substituiere die zwei homogenen Parameter invertierbar).

Beide Kontrollen erfüllen (P4); das zweite Verfahren hat tatsächlich positiven Paarfehlerrang, also keine bloße Nullfehlerkontrolle. Bemerkenswert: η steigt hier trotz gleichbleibender A- und B-Rang-eins-Anzahlen; der Parameter ist keine bloße Anzahldifferenz. Diese zwei Beispiele prüfen weder die gesamte Randstruktur noch die offene globale Verlustuntergrenze.

## 7. Offen: der nächste echte Angriff und Abbruch

**Was eine vollständige Lösung jetzt benötigen würde:** Eine allgemeine Strukturabschätzung, die bei kleinen v,g,e,h*,T entweder η, $H_{\rm hi}$, $p-B$ oder den fehlenden linearen Paarraum proportional zu m von null trennt. Beispielsweise wäre eine gleichmäßige untere Schranke $\eta+H_{\rm hi}+p-B\ge c m$ für ein c>0 in der kritischen Randumgebung ein tatsächlicher homogener Gewinn. Alternativ kann man (P10) in die quadratische Kopplung auf dem gemeinsamen fehlerfreien Eingaberaum E₀ einsetzen: Dessen konstante Lifts sind durch Paket 21 vorhanden, während die alte Kopplung in ungerader Charakteristik den quadratischen Kern über Y-Fehler detektiert. Zu zeigen wäre, dass diese konstante Liftstruktur mit nahezu vollständiger Grad-1-Sättigung und dem dreifachen Koeffizientenbild nicht gleichzeitig bestehen kann.

**Erste konkrete Beweislücke:** Aus der enthaltenen dreifachen konstanten Koeffizientenabbildung (P10) und dem gemeinsamen Polspan $\mathcal V_B\subset\mathcal V_A$ am Rand folgt bisher keine Unverträglichkeit mit dem symmetrischen quadratischen Zeugen. Es fehlt eine skalierende Dimensionsabschätzung für den Verlust beim Einschränken dieser drei Koeffizientenbilder auf die konstanten Liftquellen von E₀. Dass der quadratische Zeuge in den Y-Fehlerraum injiziert, erzwingt nicht von selbst einen *reinen* Y-Fehler. Die gemeinsame Inzidenz mit dem alten Projektionskern K'' ist ebenfalls weiterhin offen. Es wird keine dieser Inklusionen als bewiesen vorausgesetzt.

**Quantitative Nüchternheit:** (P8) verbessert die untere Steigung bei nachgewiesenem positivem proportionalem neuen Verlust, aber die konkrete Schwelle 39/8 liegt noch deutlich weiter: $335\cdot39/8-1626=57/8$. Eine bloße Abrechnung mit einem weiteren kleinen Verlustterm wird dafür nicht ausreichen. Für den vollen Moonshot muss die konstante Normalform selbst genutzt werden, nicht nur ihr Gradbudget in dasselbe LP eingesetzt werden.

**Abbruch dieses Durchgangs:** Ein globaler symbolischer Polgradbeweis, ein Lift-Korollar, eine Stabilitätsrechnung am bereits bekannten Rand und zwei gezielte exakte Kontrollen. Keine Repo-Änderung, kein Push/PR, kein Lean, kein LP-Sweep. Kein vollständiger Beweis von 39/8 oder 4,9 für alle Verfahren; keine Neuheits- oder Statusbehauptung. Unabhängige Gegenlesung von (P1)–(P3), den Vorzeichen in (P5)/(P6) und der gemeinsamen Rahmenwahl vor jeder Übernahme empfohlen.
