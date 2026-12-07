Außerhalb der Stufen, ungeprüft, kein Status.

# Globaler Preis der aktiven Stabilisatorblöcke

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`437bb697b97de1d4319ae55ab0c6cff71d7bdbbb`](https://github.com/Justus42/matmul-rank-n2m/commit/437bb697b97de1d4319ae55ab0c6cff71d7bdbbb). Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-globale-kopplung.md`, Blob `ef153e1dbecc79dd48466ed22f5eb230cf6e1fff`. Datum 07.12.2026. Die Auftragsdatei wurde zuerst ganz auf `main` und dann am fixierten Commit gelesen.

## 0. Urteil

**offen** — **Bei $2\ne0$:** Weder (i) $4t_\lambda\le d_\Omega$ noch (ii) $12t_\lambda\le3d_\Omega+15e+4h^*+2\nu$ ist im gesamten reinen d-Stratum hergeleitet. Kein vollständiges Gegenverfahren gefunden. Aus (i) oder (ii) würde dort $r/m\ge39/8$ folgen (nicht ohne weitere Arbeit außerhalb des reinen Stratums). Kein neuer allgemeiner Steigungssatz.

**offen** — **Bei $2=0$:** Dieselbe geometrische Restlücke; darüber hinaus ist die odd-Verwertung (7a) nicht verfügbar. Im explizit dokumentierten charakteristikfreien Kern-LP aus DIM1–3, Q19, R43, N0/N1, Paarraumbudget und dem Dual zu $591/122$ geben weder (i) noch (ii) allein eine höhere Steigung als $591/122$. In einer erweiterten quadratischen Relaxation mit den homogenen Kappen $\delta_T\le2N$, $e_\Omega\le EE$ und der charakteristikfreien Rangzerlegung der gerichteten Fehler erhält man bedingt im reinen Stratum $160/33$ bei (i), $33614/6933$ bei (ii). §6 trennt die exakten LP-Zertifikate von den mathematischen Eingaben; insbesondere kein Übertrag der ungeraden Steigung auf Charakteristik 2.

**hergeleitet (Prosa)** — Neuer globaler Hebel, nicht auf kleine d beschränkt: Bei $d_Y=0$ gibt es eine exakte Erhaltungsidentität für die Y-Überlappungsräume $O_y$:

$$\boxed{u+\sum_y\dim O_y=d_\Omega+\tau+g.}\tag{GK1}$$

Im reinen Stratum ist $u+\sum\dim O_y\le2d_\Omega$. Die $O_y$ sind die tatsächlichen Schnitte einer Y-Faser mit ihrem zweiten Rohmultiplikat, nicht die bloße Zahl der Y-Fasern. Die Identität gilt auch bei ausgabenverkoppelten Ergänzungen. Eine zweite, exakte Beschreibung dieser Räume als Bild eines Ausgaberaums steht in (GK2). Dazu kommt eine gemeinsame Liftformel für den Fehler (GK5), ohne Additivitätsannahme an die einzelnen Projektionsränge.

**hergeleitet (Prosa)** — Für **beliebig viele aktive einfache Ω-Dreierblöcke** (je drei Summanden auf verschiedenen Ω-Fasern, $\delta_B=1$) ergibt die vollständige T7-Ausgabekopplung im reinen Stratum einen gemeinsamen, auf die Summe ihrer festen linken Ebenen *als externe direkte Summe* surjektiven Liftoperator. Insbesondere, für k solcher Blöcke,

$$\boxed{\sum_y\dim O_y\ \ge\ \sum_y\operatorname{rk}\Phi_y\ \ge\ 2k.}\tag{GK8}$$

Die Rangungleichung ist extensiv. Die gemeinsame gerichtete Fehlerrangkomponente ist zusätzlich durch den Y-Rang des ersten Fehlers beschränkt. Doch (GK8) ergibt mit $\tau\le d_\Omega$ nur $2k\le2d_\Omega-u$, nicht den geforderten Viertelpreis. Eine mit allen Brent-Ausgaben verträgliche Verstärkung um die noch fehlenden Dimensionen ist offen.

**hergeleitet (Prosa)** — Kleinster Zweiblockrest: Bei $d_\Omega=2$, zwei aktiven einfachen Ω-Dreierblöcken und $t_\lambda=2$ müssen $\tau=2$, $u=0$, $\sum_y\dim O_y=4$ gelten; der gemeinsame gewichtete Liftoperator ist ein Isomorphismus. Die Blöcke müssen mindestens eine nicht einfach besetzte wirksame Y-Faser pro Block benutzen. Außerdem braucht ein solches Gegenverfahren mindestens zwei weitere Ω-Koordinaten außerhalb der beiden Dreierblöcke. Der Fall mit ausschließlich den sechs Ω-Koordinaten ist ausgeschlossen. Ein gemeinsames lokales Graphmodell mit fünf geteilten Y-Fasern und genau vier Überlappungsdimensionen erreicht die Liftgrenze und beide lokalen Sieben-Faser-Tests, scheitert aber an den vollständigen Brent-Ausgaben. Es ist kein Gegenverfahren.

**offen** — Die Restlücke umfasst bereits die atomare feste Ebene mit langer tatsächlicher Trägerkopplung, dann zwei solche Ebenen mit unabhängigen Fehlern (bei einfachen Dreierblöcken die in §5 genannte Isomorphismuskonfiguration). Bei nicht einfachen bzw. nichtkollinearen Blöcken ist zusätzlich der Ω-Kernanteil in (GK5) zu kontrollieren. Weder die beliebige Vervollständigung mit gemeinsamen Ausgaben noch die notwendige unabhängige Bezahlung durch $d_\Omega,e,h^*,\nu$ ist allgemein erreicht. Das Abbruchkriterium ist damit ausgelöst: Die folgenden Sätze sind neue globale Teilinformationen, nicht die geforderte universelle Rangverbesserung.

## 1. Rahmen, frühere Information und Bezeichnungen

**übernommen (Quelle)** — Abkürzungen: BL = `chatgpt-rangschranke-bloecke.md`, IT = `chatgpt-atomtest-iteration.md`, AT = `chatgpt-atomtest-rangschranke.md`, R8 = `chatgpt-8-rangschranke.md`, AG = `antigravity-rangschranke.md`, AG-L = `antigravity-ausnahmegerade.md` (alle im Unterordner `quadratisch/`). Es gilt die gemeinsame SC/FE-Normierung, kein nachträglicher Wechsel der Normierungszeile. Die Rohspalten seien $A_t,B_t\in F_0^3$, die drei Rohzeilen $A_i,B_i$, $E_i=A_i+zB_i$, $D=E_0$, $F=F_0(z)$, $q_z=q-zp$, $J=\operatorname{im}q_z$. Skaliert $a_i=D^{-1}E_i$, $b_i=D^{-1}B_i$, $c_i=b_i-a_ib_0$. Produkte von Koordinatenvektoren stehen für Diagonalmultiplikation. SC garantiert die Invertierbarkeit von D. FE garantiert reine Ω/Y-Fasern und die Faserkonstanz von $b_i$ auf Ω sowie $c_i=0$ auf Y. Auf Y sind die $a_i$ projektiv konstant über dem Konstantenkörper. Bei Bedarf benutzen wir die vorgesehene generische Konstantenkörpererweiterung.

**hergeleitet (Prosa)** — (Brent/SC) Schreibe $W_{\rm out}:F^r\to\mathcal V=F^{3m}$ für die Ausgabeabbildung, $C=\ker W_{\rm out}$ für den **rohen** konstanten Kern, $\mathcal Q=\sum_i E_i C$, $K'=D^{-1}C$, $K''=D^{-2}\mathcal Q$, $S=JP_1$. Der Buchstabe C in der Größenliste der Wegekarte steht dagegen für den skalierten Quadratikraum; hier gilt stets die eben festgelegte IT/BL-Konvention. Die vier Brent-Gleichungen sind

$$W_{\rm out}(A_i p\xi)=W_{\rm out}(B_iq\xi)=e_i\otimes\xi,\qquad W_{\rm out}(A_iq\xi)=W_{\rm out}(B_ip\xi)=0.$$

Daraus folgen $E_iJ\subset C$, $B_ip\subset C$, $(B_i q_z-E_ip)\subset C$ sowie $W_{\rm out}(B_iq_z\xi)=e_i\otimes\xi$. Insbesondere T7:

$$F^r=C\oplus\bigoplus_{i=0}^2 B_iJ,\qquad \dim C=r-3m.$$

Die Summen sind direkt wegen der vollen Ausgabeidentitäten. Für den rohen Syzygienoperator

$$\mathcal N:\mathcal V\longrightarrow C,\quad (\xi_0,\xi_1,\xi_2)\mapsto\sum_i E_iq_z\xi_i$$

ist $\operatorname{im}\mathcal N=DS$. Er ist bei $g=0$ surjektiv auf C. Schreibe $\rho=\dim\ker\mathcal N=6m-r+g$, also $g=r-6m+\rho$. Für $j=(j_i)_i$ in der skalierten Syzygie sei $\Theta(j)=\sum b_ij_i$; der Raum Z dieser Bilder ist auf Ω getragen und $Z\cap K'=0$. T7 und FE identifizieren $\ker\mathcal N$ mit $W_{\rm out}(DZ)$. Damit $\dim Z=\rho$. Für $U=K'\cap F^\Omega$, $M_\Omega=K''\cap F^\Omega$, $u=\dim U$, $\tau=\operatorname{codim}_{F^\Omega}M_\Omega$ gilt

$$\dim M_\Omega=u+\rho+d_\Omega,\quad d=d_\Omega+d_Y,\quad \dim\mathcal Q-\dim C=\rho+d.$$

**übernommen (Quelle)** — (BL1–BL9) Die FP3-Blöcke B sind die Stabilisatorblöcke von $M_\Omega$, mit $M_B=\chi_B M_\Omega$, $N_B=\{v\in M_B:a_iv\in M_B\ (i=1,2)\}$, $\delta_B=\dim M_B-\dim N_B$, $W_B=F^B/M_B$, $\tau_B=\dim W_B$. $\sum\delta_B\le d_\Omega$, $\sum\tau_B=\tau$. Schreibe $x=\ell=a_1+Ta_2$, $c=c_\lambda=c_1+Tc_2$ in den geometrischen Rechnungen (in §6 ist x dagegen wieder der skalare Rangdefekt $5r-24m$). Der gerichtete Raum ist $H_\lambda=\{h\in J:xh\in J\}$, der Fehler $F_{\lambda,B}(h)=[\chi_B b_0 c h]\in W_B$, und $t_\lambda=\operatorname{rk}(F_{\lambda,B})_B$. Im reinen Stratum $t_\lambda\le\sum f_B\le d_\Omega$. Aktive δ=1-Blöcke sind feste linke Ebenen; BL4 lokalisiert Formen auf B und die Y-Fasern ihrer Ebene, BL5 erzwingt vollen Rohspann 4; der nichtkollineare Fall hat Rohspann 6. BL6 verlangt den Rang 7 der AT-Zeilen auf dem *tatsächlichen Formträger*, nicht bloß auf der geometrischen Geraden. Für einfache Ω-Dreierblöcke gilt zusätzlich BL7/IT8–IT14. Alle diese Eingaben sind charakteristikfrei, abgesehen von ausdrücklich separaten Steigungs- und zweiten Fehlerbudgets.

**übernommen (Quelle)** — AG-L §§2,4,5,6: Die 4Om-Familien haben trotz AT-Rang 7 auf der geometrischen Ebene nur Rang 4 auf dem Formträger. Für die gekoppelten HK-Familien in Charakteristik 2 ist $G(H_\lambda)=0$, obwohl $\dim H_\lambda$ bis 3 wächst. Die IT10-Synthese mit drei einfachen Ω- und fünf einfachen Y-Fasern erreicht IT14=5, aber $\dim G(S)=4$; erst die dortige Sechs-Y-Synthese erreicht alle lokalen Tests. Diese Aussagen sind Daten für die konkreten Konstruktionen, keine universelle Sechs-Faser-Untergrenze. Das Scheitern des Übergangs von diesen Konstruktionen ins reine atomare Profil motiviert die folgenden globalen Rechnungen.

## 2. Erhaltung bei gemeinsamen Ausgaben (Kontrollpunkt 1: Überschuss)

### 2.1 Eine allgemeine Buchhaltung für beliebige Partitionen

**hergeleitet (Prosa)** — (Brent/T7/lineare Algebra) Partitioniere die r Summanden in disjunkte Indexmengen I (beliebige Wahl von Kernblöcken, Rest und ggf. Y-Gruppen). Definiere $r_I=|I|$, $s_I=\dim W_{\rm out}(F^I)$ und $C_I=C\cap F^I$, in F^r eingebettet. Dann $\dim C_I=r_I-s_I$. Die Ausgaberäume müssen keine direkte Summe bilden. Ihr Überlappungspreis ist

$$\omega_{\rm out}=\sum_I s_I-3m=\dim C-\sum_I\dim C_I\ge0.$$

Es gelten exakt

$$\boxed{r-6m=\sum_I(r_I-2s_I)+2\omega_{\rm out},\qquad \sum_I(2s_I-r_I)=\rho-g+2\omega_{\rm out}.}\tag{GK3}$$

Das ist die richtige Fassung des Schulbuch-Überschusses, auch wenn Ausgaben geteilt werden. Bei $g=0$ muss der Rest eines echten positiven Überschussblocks dessen Überschuss, die Syzygienzahl und zusätzlich den Ausgabeüberlappungspreis ausgleichen. Man darf bei überlappenden Blöcken weder die Summandenzahlen doppelt zählen noch $\sum s_I=3m$ setzen.

**hergeleitet (Prosa)** — (Brent/SC) Setze $\mathcal Q_I=\sum_i E_iC_I$ und $q_{\rm cross}=\dim\mathcal Q-\sum_I\dim\mathcal Q_I$. Wegen disjunkter Träger und der Inklusion der lokalen Räume in $\mathcal Q$ gilt $0\le q_{\rm cross}\le3\omega_{\rm out}$: Eine Ergänzung von $\bigoplus C_I$ in C besitzt $\omega_{\rm out}$ Dimensionen; ihre drei Bilder erzeugen den verbleibenden Quadratikraum modulo $\bigoplus\mathcal Q_I$. Folglich

$$\boxed{d+\rho=\sum_I(\dim\mathcal Q_I-\dim C_I)+q_{\rm cross}-\omega_{\rm out}.}\tag{GK4}$$

Jede lokale Differenz ist nichtnegativ (SC: $DC_I\subset\mathcal Q_I$). Dies ist eine exakte Erhaltungsrechnung, keine untere Kappe für $d$ durch eine Summandeneinsparung. Insbesondere kann $q_{\rm cross}-\omega_{\rm out}$ zunächst auch negativ sein. Aus den Definitionen folgt nicht $q_{\rm cross}\ge\omega_{\rm out}$, da $DC\cap(\bigoplus\mathcal Q_I)$ größer als $D(\bigoplus C_I)$ sein kann.

**übernommen (Quelle)** — (AG-L §5) Der spezielle Neun-Summanden-Kern mit drei Ausgaben hat $r_I-2s_I=3$. Die dort verwendete ausgabedisjunkte Strassen-Ergänzung kostet pro eingespartem Summanden zusätzliche Quadratikdimension. Beim konkreten `SPREAD_3Om6Y(nSt=4)` resultiert $d_\Omega=5$, $g=d_Y=0$, $t_{\rm all}=1$, aber $H_\lambda=0$ und $t_\lambda=0$. Das aktive vollständige Verfahren hat $g=42,d_\Omega=20,d_Y=0,t_\lambda=1$.

**offen** — Eine feste positive Untergrenze für $r_I-2s_I$ pro aktivem Stabilisatorblock folgt daraus nicht. Ein reiner Ω-Dreierblock selbst hat nach IT9 Ausgaberang drei, also Überschuss $3-2\cdot3=-3$. Der positive Überschuss betrifft eine bestimmte **Erweiterung** um Y-Fasern. Ihre Träger dürfen sich überschneiden, ihr interner Kern kann durch Kopplungen nach außen verkleinert werden. Und selbst bei gegebenem positivem Überschuss fehlt in (GK4) die untere Abschätzung des Kreuzpreises und der lokalen Quadratikzunahme pro Einsparung. Die folgenden Identitäten präzisieren diese Lücke ohne eine Disjunktheitsannahme.

### 2.2 Der eigentliche Y-Überlappungspreis (GK1, GK2)

**hergeleitet (Prosa)** — (SC/FE/$d_Y=0$) Auf Y gilt $K''|_Y=K'|_Y$. Daher stabilisieren die $a_i$ den Raum $K'|_Y$ und auch $C_Y=C|_Y$. Interpolation in den paarweise verschiedenen Wertepaaren $a(y)=(a_1(y),a_2(y))$ liefert die Y-Faserindikatoren. Da $C_Y$ und die Faserpunkte konstant sind, gibt es eine konstante direkte Zerlegung

$$C_Y=\bigoplus_y C_y,\qquad C_y=C|_y.$$

Die Projektionen von C auf Ω müssen dagegen nicht getrennt sein. Bezeichne $C_\Omega=C\cap F^\Omega=DU$, $c_y=\dim C_y$, $n_y=|y|$ und $b_y=b_0|_y$. Auch bei $g>0$ gilt $D_y J|_y\subset C_y$. Projektion von T7 auf y und FE ($B_i|_y=a_i(y)B_0|_y$) liefert

$$F^y=C_y+B_0|_y\,J|_y\subset C_y+b_y C_y\subset F^y.$$

Damit ist $C_y+b_y C_y=F^y$. Definiere

$$O_y=\{v\in C_y:b_yv\in C_y\},\qquad \eta_y=\dim O_y=2c_y-n_y\ge0.$$

Die Dimensionsformel verwendet die surjektive Abbildung $C_y\to F^y/C_y$, $v\mapsto b_yv+C_y$; b_y muss nicht invertierbar sein. Dies sind Räume über F; $C_y$ ist konstant, $O_y$ im Allgemeinen beweglich. In einer einfach besetzten Y-Faser ist $c_y=n_y=\eta_y=1$. In einer Faser mit $n_y=2,c_y=1$ ist dagegen $\eta_y=0$, obwohl die Liftkarte aus $C_y$ einen nichtnullten Rang haben kann.

**hergeleitet (Prosa)** — (Brent/T7) Aus $\dim C=u+\sum c_y=r-3m$ und $d_\Omega+\tau=|\Omega|-u-\rho$ folgt ohne Schätzung

$$\begin{aligned}
 d_\Omega+\tau&=2r-6m-|Y|-u-g\\
 &=u+2\sum_y c_y-\sum_y n_y-g.
\end{aligned}$$

Das ist (GK1): $u+\sum_y\eta_y=d_\Omega+\tau+g$. Es handelt sich nicht um ein neues Defektpostulat, sondern um eine genaue Auswertung der bekannten Dimensionen. Die natürliche Ressource ist $\eta_y$, nicht $c_y$ und nicht die Zahl der projektiven Y-Punkte. Mit der übernommenen Kappe $\tau\le g+d$ liefert dies im reinen Stratum

$$u+\eta=d_\Omega+\tau\le2d_\Omega,\qquad \eta=\sum_y\eta_y.\tag{GK1a}$$

**hergeleitet (Prosa)** — (Brent/T7/FE) Setze $\mathcal V_\Omega=W_{\rm out}(F^\Omega)\subset\mathcal V$ (konstanter Ausgaberaum) und $C^0=\{v\in C:v|_y\in O_y\ \forall y\}$. Für $o=(\xi_i)_i\in\mathcal V$ ist $v_o=\sum_i B_iq_z\xi_i$ ein Repräsentant der Ausgabe o und $v_o|_y=b_y\mathcal N(o)|_y$. Weil $\ker W_{\rm out}=C$, gilt $o\in\mathcal V_\Omega$ genau dann, wenn $v_o|_Y\in C_Y$ (subtrahiere einen Lift in C). Dies ist äquivalent zu $\mathcal N(o)\in C^0$. Also

$$\boxed{\mathcal N^{-1}(C^0)=\mathcal V_\Omega,\qquad \mathcal N(\mathcal V_\Omega)=DS\cap C^0.}\tag{GK2}$$

Bei $g=0$ ist das zweite Bild genau $C^0$. Es gilt dann die exakte Folge

$$0\longrightarrow\ker\mathcal N\longrightarrow\mathcal V_\Omega\xrightarrow{\mathcal N}C^0\longrightarrow0,$$

wobei $C^0$ wiederum auf $\bigoplus O_y$ surjiziert und Kern $C_\Omega$ hat. Somit $\dim C^0=u+\eta=d_\Omega+\tau$. Der Kern in dieser Folge hat Dimension $\rho$. Dies ist eine gemeinsame Aussage über alle Blöcke zugleich, einschließlich beliebiger geteilter Y- und Ausgabeanteile.

### 2.3 Überschussformel für echte einfache Dreierblöcke

**hergeleitet (Prosa)** — (IT9/BL7/Brent) Für eine Familie von k aktiven einfachen Ω-Dreierblöcken sei I die Vereinigung dieser 3k Ω-Koordinaten und einer Auswahl ganzer Y-Fasern $Y'$. Aus IT9/BL7 folgt $\chi_B C_\Omega=0$ für jeden solchen Block. Daher ist $C_I\to\bigoplus_{y\in Y'}C_y$ injektiv, aber im Allgemeinen nicht surjektiv. Definiere den Liftverlust $\xi_I=\sum_{y\in Y'}c_y-\dim C_I\ge0$. Aus $s_I=|I|-\dim C_I$ folgt exakt

$$\boxed{|I|-2s_I=\sum_{y\in Y'}\eta_y-3k-2\xi_I.}\tag{GK3a}$$

Der Term $-2\xi_I$ ist die Kostenkorrektur durch Kopplungen nach außen. Der AG-Überschuss 3 entspricht im isolierten Kern k=1, sechs einfachen vollständig intern liftbaren Y-Fasern, also $\eta=6,\xi_I=0$. Bei gemeinsam benutzten Y-Fasern ist der Ausdruck im Allgemeinen nicht positiv. Für die hypothetische Zweiblockkonfiguration $d_\Omega=2,t_\lambda=2$ gilt sogar $|I|-2s_I\le4-6=-2$, wie §5 zeigt. Das ist eine **bedingte** Aussage über einen hypothetischen Gegenfall, keine Existenzbehauptung. Sie erklärt, warum sich die AG-Rechnung nicht allein durch einen konstanten positiven Summandenüberschuss pro Block verallgemeinern lässt.

## 3. Gemeinsame Liftkarten und die vollständige T7-Kopplung

### 3.1 Allgemeine gemeinsame Fehlerformel

**hergeleitet (Prosa)** — (Brent/SC/IT1/BL1) Weiter $d_Y=0$; hier darf g beliebig sein. Wähle eine *einzige* konstante lineare Sektion $s_C:C_Y\to C$ der Y-Projektion. Schreibe $s_y$ für ihre Restriktion auf $C_y$ und $F_{y,B}=\chi_B s_y$. Diese Karten müssen nicht einzeln liftunabhängig sein; im allgemeinen Block hängt die Wahl von $C_\Omega$ ab. Bei den einfachen aktiven Ω-Dreierblöcken ist die B-Projektion hingegen liftunabhängig (IT9/BL7). Der rohe Blockquotient sei $\mathcal W_B=F^B/\mathcal Q_B$ mit $\mathcal Q_B=D_B^2 M_B$; das ist der zu $W_B$ isomorphe Quotient durch diagonales Skalieren. $\mathcal Q\cap F^\Omega=\bigoplus_B\mathcal Q_B$.

**hergeleitet (Prosa)** — (Brent/AT1/IT) Für $h\in H_\lambda$ und $\pi(q_z\xi)=p\xi$ definiere

$$u_\lambda(h)=\pi(xh)-x\pi(h)+ch.$$

Es liegt in $K'$: Aus $\kappa(j)=\pi(j)-b_0j\in K'$ und $c_i j-a_i\kappa(j)\in K'$ folgt $u_\lambda(h)=\kappa(xh)-x\kappa(h)+ch\in K'$. Ferner $b_0\pi(J)\subset K'$, daher $P(b_0u_\lambda(h))=P(b_0ch)$ für P modulo $K''$. Auf Y sind c=0 und x faserkonstant; beide $b_0\pi(xh)|_y$ und $xb_0\pi(h)|_y$ liegen in $K'|_y$. Für $w=D u_\lambda(h)\in C$ folgt $b_y w|_y\in C_y$ und daher $v_y=w|_y\in O_y$. Wähle den gemeinsamen Lift $w=w_0+\sum_y s_y(v_y)$, $w_0\in C_\Omega$.

**hergeleitet (Prosa)** — (SC/Brent/FE) Subtrahiere von $B_0w=D^2b_0u_\lambda(h)$ den Vektor $D\sum_y s_y(b_yv_y)\in\mathcal Q$. Die Differenz ist auf Ω getragen. Nach Projektion auf jeden Block folgt somit **dieselbe** Gleichung für alle B:

$$\boxed{D_B^2 F_{\lambda,B}(h)=[B_{0,B}(w_0|_B)]+\sum_y\Phi_{y,B}(v_y),\quad
\Phi_{y,B}(v)=[B_{0,B}F_{y,B}(v)-D_B F_{y,B}(b_yv)]_{\mathcal W_B}.}\tag{GK5}$$

Hier bedeutet $D_B^2 F_{\lambda,B}$ das Bild unter dem Quotientenisomorphismus. Die Formel nutzt die vollen Brent-Inklusionen und die Y-Faserzerlegung. Sie ersetzt nicht den Ω-Kern durch die Summe seiner Projektionen. Bei anderer Sektion ändert sich $w_0$ so, dass die Gesamtsumme invariant bleibt. Die Beschränkung auf $O_y$ ist wesentlich: Die zweite Auswertung der Liftkarte ist für ein beliebiges $v\in C_y$ nicht definiert.

**hergeleitet (Prosa)** — (GK5) Mit $r_U=\operatorname{rk}(U\to F^r/K'',u'\mapsto P(b_0u'))$ und $\nu_\lambda^Y=\operatorname{rk}(h\mapsto u_\lambda(h)|_Y,H_\lambda)$ folgt

$$t_\lambda\le r_U+\min\{\nu_\lambda^Y,\operatorname{rk}\Phi,\eta\},\qquad
\Phi=\left((v_y)_y\mapsto\left(\sum_y\Phi_{y,B}(v_y)\right)_B\right).\tag{GK6}$$

Dabei ist $r_U$ ein Rang im selben Quotienten, nicht $\dim U$. Die Bezeichnung $\nu_\lambda^Y$ macht die Domäne ausdrücklich sichtbar; in der gerichteten Abrechnung, in der $\nu$ die Y-Projektion von $u_\lambda(H_\lambda)$ misst (Bestandsaufnahme §3, $\epsilon-\nu$ als Ω-Schnitt), ist dies $\nu$. Falls eine andere gerichtete Abrechnung eine kleinere Domäne benutzt, darf man sie nicht ungeprüft einsetzen. Für jede ausgewählte Familie von Blöcken gilt GK6 mit der entsprechenden Projektion. Bei jedem Block mit konstanter $\mathcal Q_B$ verschwindet der erste Term: $D_B\chi_B C_\Omega\subset\mathcal Q_B$, und Koeffizientenvergleich liefert $B_{0,B}\chi_B C_\Omega\subset\mathcal Q_B$. Dies gilt insbesondere für die einfachen aktiven Dreierblöcke (IT8, IT9). Für die gemeinsame Fehlerkomponente dieser Blöcke gilt also $t_{\rm simp}\le\nu_\lambda^Y$ und $t_{\rm simp}\le\operatorname{rk}\Phi\le\eta$. Das ist eine neue gemeinsame Kopplung, auch für extensive Blockzahlen. Sie alleine gibt nicht (ii); schon wenn alle Fehler dieser Art sind und $t_\lambda=\nu$, müsste noch $10t_\lambda\le3d_\Omega+15e+4h^*$ hergeleitet werden.

### 3.2 Voller gemeinsamer gewichteter Liftrang bei einfachen Dreierblöcken

**übernommen (Quelle)** — (BL7/IT8–IT12) Ab jetzt $g=d_Y=0$. Betrachte eine beliebige Familie $\mathcal B_*$ von k aktiven Blöcken mit $\delta_B=1$, die aus drei Summanden auf drei verschiedenen Ω-Fasern bestehen. Ihre feste linke Ebene sei $V_B\subset F_0^3$. IT8/BL7 gibt $\mathcal Q_B$ konstant, $\dim\mathcal Q_B=2$, $\chi_B C_\Omega=0$. Wähle je eine konstante nichtnullte Zeile $l_B$ mit Kern $\mathcal Q_B$; alle drei Koeffizienten sind ungleich null (annulliert $Z_B$ und $xZ_B$ nach Skalierung, aktiver Vektor auf allen drei Fasern). Die drei Rohmatrizen sind linear unabhängig; sonst wäre b0 affin in x. IT10 lautet auf $C_y$

$$l_B A_i F_{y,B}=a_i(y)l_B A_0 F_{y,B},\qquad l_B B_i F_{y,B}=a_i(y)l_B B_0 F_{y,B}.$$

Hier und nachfolgend steht $a(y)=(1,a_1(y),a_2(y))$ für den konstanten dreikomponentigen Vertreter. IT11 ergibt $F_{y,B}=0$ für $a(y)\notin V_B$. Wir identifizieren $\mathcal W_B$ mit F durch $l_B$ und verwenden $\Phi_{y,B}$ aus GK5 als Skalarform.

**hergeleitet (Prosa)** — (IT10/Brent) Erweitere $F_{y,B}$ für jedes y beliebig konstant linear von $C_y$ auf $F^y$. Diese Erweiterung wird nur für die nächsten Zeilen gebraucht; alle endgültigen Liftformeln werten sie auf $C_y$ aus. Definiere konstante Zeilen $R_{i,B}^A,R_{i,B}^B$ auf $F_0^r$ wie folgt. Auf B haben sie die Werte $l_B A_{i,B}$ bzw. $l_B B_{i,B}$; auf allen anderen Ω-Koordinaten null; auf y die Werte $-a_i(y)l_B A_{0,B}F_{y,B}$ bzw. $-a_i(y)l_B B_{0,B}F_{y,B}$. Durch IT10 und die liftunabhängige Projektion auf B annullieren beide Zeilen ganz C. Da C der volle Ausgabekern ist, gibt es konstante Ausgabeformen $f^A_{i,B},f^B_{i,B}$ mit $R^A_{i,B}=f^A_{i,B}W_{\rm out}$, $R^B_{i,B}=f^B_{i,B}W_{\rm out}$. Dies benutzt T7 bzw. die Surjektivität der vollständigen Brent-Ausgabe.

**hergeleitet (Prosa)** — (Brent/FE) Setze die konstante Zeile auf y

$$w_{y,B}=-l_B A_{0,B}F_{y,B}B_{0,y}+l_B B_{0,B}F_{y,B}A_{0,y}.$$

Die Differenz $R^A_{i,B}B_j-R^B_{j,B}A_i$ ist auf Ω null (kommutierende Diagonalmultiplikation), auf y gleich $a_i(y)a_j(y)w_{y,B}$ (FE). Auswertung auf $q\xi$ ergibt dank Brent

$$f^A_{i,B}(e_j\otimes\xi)=\sum_y a_i(y)a_j(y)w_{y,B}q|_y\xi.$$

Auswertung auf $p\xi$ ergibt mit vertauschten i,j

$$f^B_{i,B}(e_j\otimes\xi)=-\sum_y a_i(y)a_j(y)w_{y,B}p|_y\xi.$$

Beide Identitäten benutzen die vier Ausgabeidentitäten, nicht lediglich die Nullrelationen. Addiere die zweite mit Koeffizient z. Für beliebiges $v\in F^\Omega$, $o=W_{\rm out}(v)$, folgt auf der linken Seite $(R^A_{i,B}+zR^B_{i,B})v=l_BE_{i,B}(v|_B)$, rechts

$$\sum_y a_i(y)w_{y,B}D_y^{-1}\mathcal N(o)|_y.$$

Nach GK2 liegt $v_y:=\mathcal N(o)|_y$ in $O_y$. Wegen $A_{0,y}D_y^{-1}=1-zb_y$ und $B_{0,y}D_y^{-1}=b_y$ gilt

$$w_{y,B}D_y^{-1}v_y=l_B\big(B_{0,B}F_{y,B}(v_y)-D_B F_{y,B}(b_yv_y)\big)=\Phi_{y,B}(v_y).$$

Die Wahl der Erweiterung ist damit verschwunden. Es ergibt sich für alle B und i gemeinsam

$$\boxed{\big(l_BE_{i,B}(v|_B)\big)_{B,i}
 =\left(\sum_y a_i(y)\Phi_{y,B}\big(\mathcal N(W_{\rm out}v)|_y\big)\right)_{B,i}\qquad(v\in F^\Omega).}\tag{GK7}$$

**hergeleitet (Prosa)** — (GK2/GK7/SC/IT10) Definiere den **gewichteten gemeinsamen Liftoperator**

$$\mathscr M:\bigoplus_y O_y\longrightarrow\bigoplus_{B\in\mathcal B_*}(V_B\otimes_{F_0} F),\qquad (v_y)_y\longmapsto\big(\sum_y a(y)\Phi_{y,B}(v_y)\big)_B.$$

Der Zielraum ist die externe direkte Summe, auch wenn $V_B=V_{B'}$. Die Zielzugehörigkeit folgt aus IT11. Die linke Seite von GK7 surjiziert auf diesen Raum: Jeder B besitzt rohen E-Rang zwei (feste Ebene), $l_B$ hat keine Nullstelle, und die Koordinaten $v|_B$ dürfen unabhängig gewählt werden, da v ein beliebiger Vektor aus $F^\Omega$ ist, nicht aus J oder C. Somit ist $\mathscr M$ surjektiv, Rang $2k$. Für eine einzelne Faser ist die Abbildung $(\Phi_{y,B})_B\mapsto(a(y)\Phi_{y,B})_B$ injektiv, denn $a_0(y)=1$. Setze $\Phi_y=(\Phi_{y,B})_{B\in\mathcal B_*}$. Aus Rangsubadditivität der gemeinsamen Karten folgt

$$2k=\operatorname{rk}\mathscr M\le\sum_y\operatorname{rk}\Phi_y\le\sum_y\eta_y.$$

Das ist GK8. Weder die Projektionen auf zwei Blöcke noch die Bilder zweier Y-Fasern werden als unabhängig angenommen; die unabhängigen **Zielrichtungen** stammen ausschließlich aus der freien Wahl des rohen v in GK7. Für diese Surjektivität wurde tatsächlich die gesamte Ausgabebedingung benötigt. Sie gilt charakteristikfrei, und der Umfang k kann unbeschränkt wachsen.

**hergeleitet (Prosa)** — (GK1a/GK8) Die Folge für k aktive einfache Dreierblöcke ist $2k+u\le d_\Omega+\tau\le2d_\Omega$. Selbst bei $t_{\rm simp}=k$ (unabhängige Fehler) gibt dies nur $k\le d_\Omega-u/2$. Für die verlangte Viertelkappe müsste man z.B. zeigen $u+\eta\ge4t_\lambda+\tau$ (wegen GK1 bei $g=0$ genau äquivalent zu (i)). Die Surjektivität liefert davon nur $\eta\ge2k$. Der ungewichtete Rang von $\Phi$ und der gewichtete Rang von $\mathscr M$ sind verschieden; selbst Surjektivität der letzteren auf $2k$ Dimensionen liefert keine Untergrenze für die Nullität des tatsächlichen gerichteten Fehlers auf $H_\lambda$.

**offen** — Die Herleitung von GK7 benötigt konstante $l_B$, eine liftunabhängige B-Projektion (oder eine zusätzliche Kontrolle des Ω-Kerns) und die Koeffizientenidentitäten IT10. Für allgemeine BL5-Blöcke mit mehrfachen Fasern oder $\delta_B\ge2$ ist dieser Schritt nicht verfügbar. BL12 lokalisiert duale Formen auf Determinantenkurven, gibt aber weder konstante Zeilen noch ein konstantes, eindeutiges $F_{y,B}$. GK1–GK6 gelten allgemeiner; eine GK8-Analogie mit einer durch $d_\Omega$ bezahlten Zahl von Richtungen bleibt offen. Der frühere Versuch V-R9, Stabilisatorindikatoren auf den konstanten Minorenraum anzuwenden, wird hier nicht wiederholt.

## 4. Ressourcen teilen oder getrennt bezahlen?

**hergeleitet (Prosa)** — (BL6/BL7/IT11–14) Für jeden aktiven einfachen Dreierblock gilt weiterhin $\dim G_L(S)\ge5$, also $\sum_y\operatorname{rk}F_{y,B}\ge5$. Bei Rang-zwei-Rohrelation des Dreierblocks ist jede dieser Karten höchstens vom Rang eins, bei Rang-eins-Rohrelation nur an einem linken Projektivpunkt potentiell vom Rang zwei. Die Faseranzahl auf der ganzen Ebene ist nur ein grober Filter. Für mehrere Blöcke sind die gemeinsamen Karten $F_y=(F_{y,B})_{B\in\mathcal B_*}:C_y\to\bigoplus F^B$ zu betrachten. Man hat stets

$$\max_B\operatorname{rk}F_{y,B}\le\operatorname{rk}F_y\le\min\{c_y,\sum_B\operatorname{rk}F_{y,B}\}.$$

Keine allgemeine Gleichheit rechts folgt aus disjunkten Ω-Trägern. Die nächste Stufe ist noch strenger: Nur $O_y\subset C_y$ ist die Domäne des tatsächlichen Beitrags $\Phi_y$ aus GK5. Eine Y-Faser mit $\eta_y=0$ kann in IT14/IT13 mitzählen, in GK5 dagegen gar nicht. Umgekehrt müssen die gemeinsamen gewichteten Beiträge der übrigen Fasern nach GK8 mindestens $2k$ Richtungen erzeugen.

**hergeleitet (Prosa)** — (FE/IT11) Zwei verschiedene feste linke Ebenen in $F_0^3$ treffen sich in einer projektiven linken Richtung. Nur Y-Fasern dieser einen Richtung können beiden gemeinsame Rohlift-Ressourcen liefern; gleiche feste Ebenen können dagegen alle Y-Richtungen teilen. Bei Nichtkollinearität (BL5) entfällt diese einfache Geradeninzidenz; der Rohspann 6 allein schränkt die Rangüberlappungen der Y-Liftkarten nicht entsprechend ein. Insbesondere ist für zwei Dreierblöcke mit Rang-zwei-Rohrelation und ausschließlich **einfachen** Y-Fasern, die eine Liftkarte nichtnull auswertet, bei verschiedenen Ebenen mindestens $5+5-1=9$ Überlappungsdimensionen nötig. GK1a gibt $d_\Omega\ge5$. Bei gleicher Ebene sind es mindestens fünf, also $d_\Omega\ge3$. Diese spezielle Ressourcenrechnung ist unabhängig von der Anzahl anderer Ω-Fasern. Ohne die Einfachheit der wirksamen Y-Fasern ist sie nicht zulässig.

**hergeleitet (Prosa)** — (GK1a/IT14) Allgemeiner: Sei in einer Familie von k einfachen aktiven Dreierblöcken jede wirksame Y-Faser einfach, und treffe jede höchstens M der Blöcke. Dann $5k\le\sum_{y,B}\operatorname{rk}F_{y,B}\le M\eta$, also $5k\le M(d_\Omega+\tau-u)\le2M d_\Omega$. Das ist eine echte extensive bedingte Kostenzeile, allerdings schon bei M=1 nur $d_\Omega\ge5k/2$; für (i) bei $t_\lambda=k$ wäre $4k$ nötig. Unter der zusätzlichen Schranke $\tau\le k$ (z.B. wenn genau diese k Blöcke je $\tau_B=1$ haben und alle anderen $\tau_B=0$) und M=1 ergibt sich dagegen $5k\le d_\Omega+k-u$, also $d_\Omega\ge4k+u$ und (i), sofern alle Fehler aus diesen Blöcken stammen. Dieser Spezialfall trägt auch bei k→∞. Die Voraussetzungen werden nicht aus SC/FE erzwungen; insbesondere lässt AG-L mehrfach besetzte und mit HK-Blöcken gekoppelte Fasern zu.

**offen** — Eine Bezahlung geteilter Liftressourcen durch $e,h^*,\nu$ im geforderten Umfang folgt nicht. GK6 gibt die direkte Kopplung an den Y-Fehler, aber keine Schranke des Ω-Kernrangs $r_U$ und keine Kappe des gewöhnlichen Liftpreises durch $15e+4h^*$. Man müsste die durch $\mathscr M$ erzwungenen Richtungen so an die tatsächlichen $u_\lambda(h)$ und die Eingabespalten koppeln, dass entweder der Fehlerträger kleiner wird oder zusätzliche unabhängige Defektkosten entstehen. Die einfachen dimensionsweisen Identitäten liefern noch keine solche Untergrenze. Die früheren Fehlschläge V-K1 (Kettenverluste nur nach oben beschränkt) und V-Q1 (Diagonalkern in Charakteristik 2) werden hier nicht als zusätzliche Kostenzeilen verwendet.

## 5. Kleinster Prüffall $d_\Omega=2$: gemeinsame Konfiguration und Modellgrenze

### 5.1 Notwendige Bedingungen bei zwei aktiven einfachen Ω-Dreierblöcken

**hergeleitet (Prosa)** — (BL1/BL3/BL9) Bei zwei δ=1-Blöcken mit $t_\lambda=2$ sind beide aktiv, beide lokalen Fehler eindimensional und auf demselben $H_\lambda$ unabhängig. Wenn einer der beiden die BL6/BL7-Trägertests nicht passiert, ist $t_\lambda\le1$; wenn beide ausgeschieden sind, ist $t_\lambda=0$. Dies ist der bisherige BL-Ausschluss. Falls beide Blöcke einfach sind (je drei Ω-Koordinaten), hat jeder $\tau_B=1$. Da $\tau\le d_\Omega=2$, folgt $\tau=2$ und $\tau_{B'}=0$ für alle übrigen Blöcke. GK1/GK8 erzwingen

$$u=0,\qquad\eta=4,\qquad\operatorname{rk}\mathscr M=4,\qquad\operatorname{rk}\Phi=2,\qquad\nu_\lambda^Y\ge2.\tag{GK9}$$

Die Aussage über $\Phi$ folgt aus GK5, weil der tatsächliche Fehler Rang zwei besitzt und das Ziel nur zwei Dimensionen hat. Der gewichtete Operator ist ein Isomorphismus von $\bigoplus O_y$ auf die externe Summe der beiden festen Ebenen. Insbesondere ist er auf jeder Faser injektiv; $\eta_y\le2$, denn die einzelnen Faserbilder haben höchstens zwei Skalarkoordinaten. Alle Überlappungsdimensionen werden gemeinsam verwendet. In jeder der beiden Ebenen muss wegen IT14 mindestens eine nicht einfach besetzte Y-Faser mit nichtnullter Liftkarte liegen: Andernfalls wäre die Summe der Einzelränge für diesen Block höchstens $\eta=4$. Bei Rang-zwei-Rohrelation braucht jeder Block mindestens fünf verschiedene wirksame Y-Richtungen; bei zwei verschiedenen Ebenen sind es insgesamt mindestens neun, bei gleicher Ebene können fünf genügen. Der Rang-eins-Rohrelationsfall besitzt zusätzlich den Ausnahmepunkt aus IT12, und eine vierte Richtung mit zweidimensionaler Kopplung ist damit nicht ausgeschlossen. Alle Zählungen beziehen sich auf wirkliche Liftkarten, nicht auf die geometrische Ebene.

**hergeleitet (Prosa)** — (Brent/T7/generische Richtungswahl) Für zwei linear unabhängige generische Richtungen $\lambda,\mu$ in derselben Scherung ist die jeweilige gerichtete Syzygie in $\ker\mathcal N$ durch das Tripel $(-a_\lambda h,\lambda_1h,\lambda_2h)$ in J-Koordinaten gegeben. Die beiden Teilräume haben trivialen Schnitt, weil die letzten beiden Komponenten einen proportionalen Vektor zur jeweiligen Richtung enthalten und die Richtungen unabhängig sind. Nach eventueller Konstantenkörpererweiterung besitzen beide die generische Dimension $\dim H_\lambda$. Somit $\rho\ge2\dim H_\lambda\ge2t_\lambda$ (vgl. AG-L §3, Längenvorprüfung). Das gilt in beiden Charakteristiken. GK1 und die Formel für $\dim M_\Omega$ geben $|\Omega|=2u+\eta+\rho-g$. Für (GK9) und $t_\lambda=2$ folgt

$$\boxed{|\Omega|=4+\rho\ge8,\qquad r\le6m-4.}\tag{GK10}$$

Mindestens zwei Ω-Koordinaten müssen außerhalb der sechs einfachen aktiven Koordinaten liegen; dort ist $\tau_{B'}=0$. Allgemeiner erfordert k unabhängige Fehler aus k einfachen aktiven Dreierblöcken $|\Omega|\ge4k+2u$ und somit mindestens k weitere Ω-Koordinaten. Die bloße Gesamtzahl weiterer Ω-Koordinaten ergibt jedoch keinen zusätzlichen Defektpreis, da volle invariante Blöcke viele Syzygien tragen können. In der Zweidefektschicht ist damit der Fall „nur die beiden einfachen Dreierblöcke“ ausgeschlossen, nicht der gesamte Zweiblockfall.

### 5.2 Ein exakt gerechnetes gemeinsames Liftmodell (kein Verfahren)

**hergeleitet (Prosa)** — (SC/FE/IT10 als Modellbedingungen) Um die Reichweite der gemeinsamen Liftrechnung zu prüfen, konstruiere ich zwei einfache Ω-Dreierblöcke in derselben festen linken Ebene über $\mathbb Q(z)$. Für die sechs Ω-Stellen $t=0,\ldots,5$ setze

$$A_t=(1,t)^{\mathsf t},\qquad B_t=(t^2,t^3+1)^{\mathsf t}$$

und bette die Ebene in drei linke Zeilen ein. Alle sechs Rohmatrizen sind invertierbar in der Ebene (Minor 1), die a-Fasern sind generisch verschieden (schon bei z=0). Die Ω-Blöcke sind die Tripel 0,1,2 und 3,4,5. Als duale Rohzeile je $l_B=(1,1,1)$. Die beiden Dreierspannen sind jeweils dreidimensional, ihre Rohrelationen in Koordinaten $(A_0,A_1,B_0,B_1)$ sind $(-1,2,-3,1)$ und $(-61,47,-12,1)$; beide haben Rang zwei (Determinanten 5 und 503 in der Anordnung der beiden Spalten). Für sechs Y-Richtungen $a(y)=(1,y)$, $y=6,\ldots,11$, nehme ich vier einfache Fasern ($y=6,7,8,9$ mit $A_{0,y}=1,B_{0,y}=0$) und zwei doppelte Fasern ($y=10,11$ mit $A_0=(1,1),B_0=(0,1)$). $C_y$ ist in jeder Faser die konstante Einslinie. Damit ist $\eta_y=1$ auf den ersten vier, null auf den beiden letzten.

**hergeleitet (Prosa)** — Für jedes y und B bestimme $f_{y,B}$ als nichtnullten Vektor des Kerns der zwei Zeilen $(A_{1,B}-yA_{0,B})$ und $(B_{1,B}-yB_{0,B})$. Für den zweiten Block skaliere ich mit $y^2$. Auf y=11 setze ich beide Liftvektoren null; diese Faser dient nur der ganzzahligen Ausgabequotientdimension. Das liefert fünf gemeinsam benutzte wirksame Y-Fasern, davon eine doppelte. Setze C als Graph der gemeinsamen Liftkarten über $\bigoplus C_y$ (also $C_\Omega=0$). Die konstanten IT10-Gleichungen gelten unmittelbar. Die Berechnung in Anhang A zeigt exakt:

| Modellgröße | Wert |
|---|---:|
| Summanden in der Ebene | 14 |
| $\dim C,\dim\mathcal Q,\dim(F^{14}/C)$ | 6, 10, 8 |
| $\dim C_Y,\dim\mathcal Q|_Y$ | 6, 6 |
| $\dim(\mathcal Q\cap F^\Omega)$ | 4 |
| Projektionen auf die Ω-Dreierblöcke | je 2 |
| einzelne Lift-Rangsummen | je 5 |
| Summe gemeinsamer Liftränge | 5 (nicht 10) |
| Summe der Überlappungsdimensionen | 4 |
| ungewichteter $\Phi$-Rang, gewichteter $\mathscr M$-Rang | 2, 4 |
| tatsächlicher lokaler Formträger bei z=0 | je 8 Fasern |
| AT-Matrix-Rang auf diesem Träger | je 7 |
| $\dim G_L(D^{-1}C)$ bei z=0 | je 5 |

**hergeleitet (Prosa)** — Die rohen projizierten Quadratikräume sind konstant die beiden zweidimensionalen Kerne von $l_B$. Das folgt auch aus IT10 und den ausgegebenen Dimensionen: Der Y-freie Raum liegt in der direkten Summe beider Kerne und hat deren volle Dimension vier. Skaliert hat jeder Block $\delta_B=\tau_B=1$. Die fünf geteilten Y-Fasern sind hier die kleinste Zahl bei Rang-zwei-Rohrelation und Einzelrang eins, die das lokale IT14-Budget erfüllen kann; dass IT13 im Modell gleich fünf erreicht, hängt an den tatsächlichen Formträgern. Die Modelleingaben erzeugen bewusst kein J mit $JP_1=K'$. Die angegebene Dimension $G_L(D^{-1}C)$ darf daher nicht als tatsächliche $G_L(S)$ eines Brent-Verfahrens interpretiert werden. Die generischen Quadratikränge sind exakt, die Momentränge werden bei z=0 geprüft; wegen der dort nichtverschwindenden Nenner und der Existenz der rationalen Formfortsetzungen bedeutet das einen generischen Rang von mindestens sieben für diese Momentenmatrix. Die Rechnung ist keine Suche nach echten gerichteten Syzygien.

**hergeleitet (Prosa)** — (vollständige Brent-Ausgaben, Ausschlusstest für *dieses* Modell) Wähle W als jede volle Matrix mit $\ker W=C$ für den acht-dimensionalen Ebenen-Ausgabequotienten. Bei gegebenen Rohmatrizen und diesem C sind mögliche rechte Koeffizienten durch

$$P_0=\ker(W B_0)\cap\ker(W B_1),\qquad Q_0=\ker(W A_0)\cap\ker(W A_1)$$

beschränkt. Für eine rechte Eingabespalte müssen die beiden Paare $(W A_0p,W A_1p)$ und $(W B_0q,W B_1q)$ übereinstimmen. Definiere

$$\mathcal L=\{(WA_0p,WA_1p):p\in P_0\}\cap\{(WB_0q,WB_1q):q\in Q_0\}.$$

Die vollständige Zweizeilen-Matrixmultiplikation auf vier rechten Spalten würde vier unabhängige solche Paare erfordern, deren acht Komponenten den ganzen Ausgabequotienten spannen. Das ist notwendig unabhängig von der Wahl der Ausgabeidentifikation. Die exakte Rechnung ergibt $\dim P_0=6,\dim Q_0=2$, Bildrang 6 bzw. 2, $\dim\mathcal L=1$, Komponentenrang 1. Also gibt es keine solche vollständige Ausgabeidentifikation. Bei einer Vervollständigung lediglich durch vier ausgabedisjunkte Schulbuchpaare in der dritten Zeile bleibt dieses Hindernis bestehen. Eine solche Vervollständigung hätte formal r=22,m=4 und eine reine Defektrechnung mit $\rho=2$ statt der in GK10 erforderlichen mindestens vier; schon deswegen kann sie die gesuchte Zweifehleraktivität nicht besitzen. Für eine vollständig verkoppelte Ergänzung mit neuen Ω-Koordinaten ist das Modell kein Ausschluss. Eine zweite Variante mit sechs gemeinsam wirksamen Y-Fasern liefert $\dim\mathcal L=0$ (Anhang A). Sie ist ebenso kein Verfahren.

**offen** — **Präzise kleinste Restkonfiguration:** zwei aktive feste Ebenen mit $\delta_B=1$ und unabhängigen Fehlerformen, in der einfachen Dreierfamilie mit GK9/GK10, mindestens vier unabhängigen gemeinsamen Y-Überlappungsdimensionen und zusätzlichen Ω-Koordinaten. Gleichheit der Ebenen erlaubt am ehesten weitgehende Ressourcenteilung; bei verschiedenen Ebenen ist die mögliche gemeinsame Y-Richtung beschränkt. Das exakte Liftmodell zeigt, dass sogar Rang 4 des gewichteten Operators und beide lokalen Trägerkappen mit gemeinsamen Liften algebraisch vereinbar sind; es erfüllt ausdrücklich nicht die vollständigen Ausgabeidentitäten. Der Fall mehrfach besetzter bzw. längerer Ω-Träger hat nicht einmal zwingend die Konstanz aus BL7; dort bleiben die in BL §5.1 beschriebenen gemeinsamen Rangfragen offen. Ein Ausschluss von $t_\lambda=2$ für alle Zweiblockverfahren oder eine volle Realisierung ist nicht erreicht. Das ist das verbleibende kleinste Mehrblockproblem, nicht bereits eine universelle Rangzeile.

## 6. Charakteristik 2 und die Verwertung in der Steigungsrechnung

### 6.1 Welche Schritte sind charakteristikfrei?

**hergeleitet (Prosa)** — GK1–GK10 beruhen auf Diagonalmultiplikation, Koeffizientenvergleich in z, FE, der linearen Ausgabezerlegung T7 und IT10/BL7. Kein Schritt teilt durch 2 oder benötigt eine gewöhnliche zweite Ableitung. Die benötigte IT3/BL5-Rechteckregel hat bereits die gesonderte zweite IT3-Anwendung bei $2=0$; sie wird hier übernommen. Auch der Vergleich zweier generischer Richtungen in GK10 braucht keine Polarisation. Daher gelten sämtliche neuen Strukturzeilen in Charakteristik 2. Die exakten Liftmodelle im Anhang sind dagegen konkrete rationale Modelle, keine zusätzliche Messung in Charakteristik 2.

**übernommen (Quelle)** — (Wegekarte §§1.2,1.3,5,6.1; R8 C.1–3; Bestandsaufnahme §§1–3) Die Verwertung über (7a) setzt bei $2\ne0$ sowohl die gerichtete Fehlerkopplung als auch die quadratische Injektivität voraus. Bei $2=0$ fällt der Faktor 2 vor dem zweiten Fehler in L4 weg; der Diagonalkernverlust $\delta_T$ ist nicht einfach null. Hasse-Leibniz gibt korrekte zweite Taylor-Koeffizienten, aber nicht die gewünschte Inklusion des zweiten Fehlerraums. V-Q1 warnt zusätzlich, dass die Kappe für einen rang-eins-freien *Teilkern* nicht automatisch auf den gesamten Dreieckszeugen übertragen werden darf. Ich setze weder $\delta_T=0$ noch $\sigma\le\epsilon-\nu$ bei $2=0$.

**hergeleitet (Prosa)** — Hier bezeichne $x=5r-24m$ wieder den skalaren Rangdefekt, $T=t_\lambda$ (nicht die Richtungskonstante der geometrischen Abschnitte), $t=\dim(W\cap E)$ in der R43-Zeile, $q=\tau$ in der Größenliste und $h=h^*$. Im reinen Stratum $d=d_\Omega$ und $u_S=u$. Für $2\ne0$ ist

$$3m+3d+15e+4h+2\nu\le8x+12T$$

nach (7a). Sowohl (i) als auch (ii) liefern unmittelbar $3m\le8x$, also $r\ge39m/8$. Dies ist nur die Verwertung einer hypothetisch überall im reinen Stratum geltenden neuen Rangzeile, nicht der Nachweis dieser Zeile.

### 6.2 Ein charakteristikfreier Ersatz auf Ebene der Paar-Ränge

**übernommen (Quelle)** — Die Größenliste der Wegekarte §1.2, §5.1 enthält $\epsilon\le d_\Omega+T$, $\nu+\sigma\le g+2d$, Q19, R43, N0/N1, die Paarraumkappen und das neue Dual zu $591/122$. Die Bestandsaufnahme §3 nennt die Rangidentifikation `rank_directional_H_eq` für die gemeinsame gerichtete Fehlerabbildung auf H: $B+R$ ist deren Bildrang. Sie trennt diese Identifikation von der bei $2\ne0$ durch T-18 hergeleiteten *zweiten* Fehlerinklusion. Für das Folgende wird die Rangidentifikation im gemeinsamen generischen Rahmen benutzt, nicht T-18. Die entsprechende Lean-Datei ist nicht in der Leseliste und wurde nicht geöffnet. Die algebraische Rangrechnung selbst benötigt 2 nicht.

**hergeleitet (Prosa)** — Für die Paarabbildung auf der gerichteten Domäne ist der Rang nach Rang-Nullität gleich erstem Fehlerrang plus Rang des zweiten Fehlers auf dem Kern des ersten, also $\epsilon+\sigma$; die Einschränkung auf H kann nur kleineren Rang haben. Mit der eben genannten Rangidentifikation folgt die für (7a) relevante schwächere, charakteristikfreie Paarzeile

$$B+R+\nu\le\epsilon+\sigma+\nu\le d_\Omega+T+g+2d=3d+T\quad(g=d_Y=0).\tag{GK11}$$

Der letzte Ausdruck ist nur für das reine Stratum; außerhalb gilt die davor stehende Summe. GK11 ist stärker als Q19, wenn im reinen Stratum $T<d$. Die Rechnung setzt voraus, dass die in den Quellen verwendeten $\epsilon,\sigma,\nu$ dieselbe gerichtete Domäne und Rangidentifikation besitzen; eine nachträgliche Verwechslung mit einem anderen H-Rang wäre unzulässig. Im Anhang wird der LP-Vergleich auch ohne GK11 angegeben. Es wird nicht angenommen, dass der zweite Fehler in den ersten abbildet.

**hergeleitet (Prosa)** — (R43/EE/Q19/GK11) Ohne irgendeine quadratische Kappe folgt

$$\begin{aligned}
s&\le t+3\kappa+4\nu\le3B+6R-5t+4\nu\\
 &\le9d+3T+3R+\nu-5t.
\end{aligned}\tag{GK12}$$

Das ist eine charakteristikfreie Ersatzzeile für einen Teil der Budgetrechnung, aber nicht (7a). Bei Verwendung von $R\le d$ ist sie im Allgemeinen zu schwach. Gerade der Diagonalkern kann weiterhin die fehlenden Richtungen verbrauchen.

**hergeleitet (Prosa)** — Für das erweiterte Modell mit der quadratischen Zeile $6(n-B)\le L+q_Y+3e_\Omega+\delta_T$ aus der Wegekarte, $L\le n+5v$, $e_\Omega\le EE\le2R$, $q_Y\le4\nu+h$ (Bestandsaufnahme §3) erhält man ferner

$$5s\le6(B+R)+4\nu+h+\delta_T\le18d+6T+h-2\nu+\delta_T.$$ 

DIM2 liefert somit

$$3m+15e+4h+2\nu\le8x+3d+6T+\delta_T.\tag{GK13}$$

Auch unter (i)/(ii) verschwindet der zusätzliche Diagonalterm nicht. Die homogene Gesamtkappe $\delta_T\le2N$ entspricht der in Wegekarte §2.1 benutzten Relaxation; ich übernehme sie für den **erweiterten LP-Test** ausdrücklich als dortige Budgetzeile, nicht als neue Folgerung von V-Q1. Die Kappe $e_\Omega\le EE$ entspricht der Lesart als Ω-Anteil des gemeinsamen Fehlers; da die Detaildefinitionen/Beweisabhängigkeiten der neueren Quadratikzeilen nicht zur aktuellen Positivliste gehören, ist die LP-Aussage mit diesen Zusatzkappen separat als bedingt ausgewiesen. Kein Rückgriff auf gesperrte Prüfvermerke.

### 6.3 Exakter LP-Vergleich und bedingtes analytisches Zertifikat

**hergeleitet (Prosa)** — Für die sichere Größenordnung benutze ich zunächst genau die homogenisierten Grundzeilen DIM1–3, Q19, R43, EE, N0/N1, Paarraumkappen, $R\le a''_S\le d$, $q\le d$, $u\le d+q$ (GK1), $t\le s,n-B$, $L\le\min(n+5v,\dim S)$, $B\le n$, $T\le\min(d,q)$, $\epsilon\le d+T$, $\nu+\sigma\le2d$ sowie das bereits vorhandene Dual $122x\ge27m+50v+235e+95h+25R+20\nu$. Normierung m=1, alle Variablen nichtnegativ. Die Rangzeile GK11 kann hinzugenommen werden. In diesem **Kern-LP** (ohne quadratische Zusatzzeilen) ist der exakte Minimalwert in allen drei Varianten Basis/(i)/(ii) $x=27/122$, also $r/m=591/122$. Ein zulässiger Punkt hat sogar T=0; eine neue T-Kappe allein genügt im Kernmodell nicht. Das Resultat wird im Anhang mit rationalem primalem und dualem Zertifikat kontrolliert, nicht bloß per Gleitkommaoptimum.

**hergeleitet (Prosa)** — Im **erweiterten reinen LP** nehme ich außerdem LPQ, die homogenen Kappen $\delta_T\le2(n-B)$ und $e_\Omega\le EE$, $q_Y\le4\nu+h$, sowie die quadratische Dualzeile $25x+2\delta_T\ge6+9v+48e+17h+4\nu$ hinzu, entsprechend der Wegekarte und der oben erläuterten Lesart. Dies sind keine im aktuellen Auftrag neu hergeleiteten Zeilen. Die expliziten Gleichungen und alle Ungleichungen stehen im ausführbaren Skript. Es handelt sich nicht um eine Rekonstruktion des gesamten GA-LP (dessen Datei nicht auf der Leseliste steht), sondern um die unten definierte Relaxation. Ergebnisse:

| LP | Zusatz | exakter minimaler x-Wert | $(24+x)/5$ |
|---|---|---:|---:|
| Kern, GK11 | keine / (i) / (ii) | 27/122 | 591/122 |
| erweitert, ohne GK11 | keine / (i) / (ii) | 76/341 | 1652/341 |
| erweitert, GK11 | keine | 76/341 | 1652/341 |
| erweitert, GK11 | (i) | 8/33 | 160/33 |
| erweitert, GK11 | (ii) | 1678/6933 | 33614/6933 |

Die Zeilen ohne GK11 illustrieren, dass die neue T-Kappe ohne die Paar-Rang-Verknüpfung in diesem LP keinerlei Wirkung hat. Entfernt man allein die Lesart $e_\Omega\le EE$ aus dem erweiterten Modell, sinkt der Wert ebenfalls auf $591/122$, mit oder ohne (i)/(ii). Die letzte beiden Zahlen sind daher als bedingte Steigungsverwertung im reinen Stratum unter sämtlichen angegebenen Modellzeilen zu lesen. Für jedes Optimum verifiziert das Skript einen exakten rationalen primalen Punkt und die passende rationale Dualkombination. Die Wegekarte §2.1 berichtet für das vollständige **globale** all-LP bei zusätzlich angenommener globaler (9) den Wert $165/34$; diese Zahl darf nicht aus dem hier lediglich reinen Stratum abgeleitet werden.

**hergeleitet (Prosa)** — Ein kurzes algebraisches Zertifikat erklärt insbesondere $160/33$ unter den erweiterten Eingaben. Aus LPQ, $\delta_T\le2(n-B)$, $L\le n+5v$, $e_\Omega\le EE\le2R$ und $q_Y\le d+q-u$ (Paarraum) folgt

$$3s-2v\le4B+6R+d+q-u.$$

Schreibe $4B+6R=3(B+R)+(B+3R)$ und benutze N1 in der reinen Fassung $2s+B+3R\le4u+3d+3q+3\nu$ und GK11. Es folgt

$$\begin{aligned}
5s-2v&\le3(B+R)+4d+4q+3u+3\nu\\
&\le13d+3T+4q+3u\le23d+3T.
\end{aligned}\tag{GK14}$$

Die letzte Kappe benutzt $q\le d,u\le d+q$. Nach DIM2 ist $3m+15e+5h\le8x+8d+3T+2v$. Unter (i) ist $3T\le3d/4$, und nach DIM1 (Eliminieren von $2d=x-v-2e-h$) folgt $24m+19v+190e+75h\le99x$. Insbesondere $x\ge8m/33$, also $r/m\ge160/33$. Unter (ii) liefert dieselbe Rechnung $24m+19v+160e+67h\le99x+4\nu$; mit dem Dual $122x\ge27m+50v+235e+95h+25R+20\nu$ folgt $147m+145v+1035e+430h+25R\le617x$ (ein etwas schwächeres einfaches Zertifikat als das exakte LP-Optimum). Alle Rechnungen nach GK11 sind rein linear; die mathematischen Voraussetzungen bleiben getrennt ausgewiesen.

**offen** — Das universelle Erreichen von (i)/(ii) ist nicht erzielt. Selbst falls es im reinen Stratum erreicht würde, bliebe für einen neuen **allgemeinen** Steigungssatz die nichtreine Schicht (und für das volle all-LP die korrekte globale Zeile). Eine Verwertung auf Charakteristik 2 mit derselben Konstante 39/8 ohne Kontrolle des Diagonalkerns wäre nicht gerechtfertigt. GK12 ist ein unabhängiger charakteristikfreier Ersatz auf Ebene der R43-Budgets; GK13/GK14 geben die genau bezifferte zusätzliche Verwertung mit quadratischen Eingaben, nicht die fehlende zweite Inklusion.

## 7. Prüfsteine und Schlussbilanz

**übernommen (Quelle)** — AT §4, IT §7, BL §7 geben vier gekoppelte Charakteristik-2-Profile in der reinen Einzeldefektschicht an:

| Profil | Häufigkeit | m | r | n | $\dim H_\lambda$ | T |
|---|---:|---:|---:|---:|---:|---:|
| #3 | 15 | 5 | 26 | 1 | 1 | 0 |
| #6 | 1 | 6 | 31 | 0 | 1 | 0 |
| #8 | 1 | 6 | 32 | 1 | 1 | 0 |
| #16 | 15 | 8 | 41 | 2 | 2 | 0 |

**hergeleitet (Prosa)** — Alle vier bleiben zulässig: GK1/GK2/GK5 sind Identitäten aus SC/FE/Brent; GK7–GK10 setzen tatsächlich aktive einfache Dreierblöcke bzw. unabhängige Fehler voraus, nicht $H_\lambda\ne0$. Hier ist kein solcher aktiver gerichteter Block vorhanden. Die Werte der sonstigen LP-Größen wurden nicht erneut bestimmt. Auch #6 mit n=0 und $H_\lambda$-Dimension eins bleibt erlaubt. Insbesondere bedeutet kein Schritt $H_\lambda=0$ in Charakteristik 2.

**übernommen (Quelle)** — AG-L §§2,4,6: `4Om+k*HK(coup)` in Charakteristik 2 erreicht $(m,r)=(4,21),(7,36),(10,51)$, $g=d_Y=0,d_\Omega=1$, $\dim H_\lambda=k=1,2,3$, T=0; die Ω-Faser ist teils mehrfach besetzt. AT-Rang auf der ganzen Ebene 7, auf dem tatsächlichen Formträger 4, $G(H_\lambda)=0$. Diese Fälle passieren unsere Tests: kein aktiver Fehler, insbesondere keine Forderung $\eta\ge2k$ mit k als HK-Kopienzahl (k in GK8 zählt **aktive einfache Dreierblöcke**, nicht HK-Kopien). Die Verfahrensfaktoren wurden nicht erneut gelesen oder ausgeführt.

**hergeleitet (Prosa)** — (AG §3/BL §6.1) Die AG-Kopienfamilie $(m,r,g,d_\Omega,d_Y,t_\lambda,\tau)=(15k,151k,64k,23k,9k,k,k)$ ist außerhalb von $d_Y=0$; GK1/GK2/GK5–GK10 mit dieser Voraussetzung werden nicht angewandt. GK3/GK4 gelten allgemein. (9) ergibt $4k\le260k$. Die Familie bleibt ein Gegenbeleg gegen einen unbedingten Preis $t_B\le\delta_B/4$ für isolierte lokale Blöcke außerhalb des reinen Stratums und gegen $t_\lambda\le c\tau$ für $c<1$. Keine solche Kappe wird hier behauptet.

**übernommen (Quelle)** — AG-L §5, §6.2, Anhang A.2: `Active_3Om6Y_Comp` hat $m=8,r=87,g=42,d_\Omega=20,d_Y=0,T=1,\tau=1,u=29,e=80,h^*=0$ (gemeldete Profildaten). Die aktive einfache Ω/Y-Konfiguration ist im Kern angegeben; ich setze nicht ohne Prüfung voraus, dass sie alle BL7-Voraussetzungen im Gesamtverfahren erfüllt.

**hergeleitet (Prosa)** — (GK1/GK2/GK5) Für dieses Verfahren gibt GK1 die kompatible Gesamtüberlappung $\eta=20+1+42-29=34$; das ist aus den übernommenen Dimensionen errechnet, nicht separat gemessen. GK1a und GK8 brauchen g=0 und gelten hier nicht als Kappen. GK5 verlangt nur, dass der Fehler aus dem Ω-Kern und den wirklichen Y-Überlappungen entsteht. Die angegebene $t_\lambda=1$ ist mit der 34-dimensionalen Gesamtkapazität verträglich. Aus den Rohdaten ohne explizite $\nu$-Angabe behaupte ich keine zusätzliche Messung des Y-Fehlers oder von $r_U$. (9) ergibt $4\le20+3\cdot42=146$, und (9′) sogar $12\le3\cdot20+10\cdot42+15\cdot80+2\nu=1680+2\nu$. Die neuen Zeilen schließen den Fall nicht aus. `SPREAD_3Om6Y(nSt=4)` liegt mit d=5 im reinen Stratum, aber $t_\lambda=0$ (trotz $t_{\rm all}=1$) und ist ebenfalls verträglich. Kein t_all-Test wurde als t_λ-Test ausgegeben.

| Kontrollpunkt | Bilanz |
|---|---|
| 1 Überschuss | **hergeleitet (Prosa)** — GK3/GK4 mit Ausgabeüberlappung, GK3a mit gemeinsamem Liftverlust. **offen** — Defektpreis für beliebige ausgabenverkoppelte Vervollständigungen. |
| 1 Ressourcen/Lift | **hergeleitet (Prosa)** — GK1/GK2/GK5 allgemein bei dY=0; GK7/GK8 mit vollen Ausgaben für beliebig viele einfache aktive Dreierblöcke im reinen Stratum. Bedingte extensive Kappe bei disjunkten einfachen Y-Ressourcen und τ≤k. **offen** — universeller Viertelpreis. |
| 2 Charakteristik 2 | **hergeleitet (Prosa)** — sämtliche neuen Strukturzeilen ohne Faktor 2; GK11–14 und exakte separate LP-Rechnung mit dokumentierten Eingaben. **offen** — (i)/(ii) allgemein; kein unbedingter 39/8-Schluss für 2=0. |
| 3 Zweiblockfall | **hergeleitet (Prosa)** — GK9/GK10; kleinstes geteiltes Liftmodell für Rang-zwei-Rohrelation scheitert an vollen Ausgaben. **offen** — unabhängige Fehler bei ausgabenverkoppelter Ergänzung, allgemeine längere oder mehrfach besetzte Träger. |
| 4 Prüfsteine | **hergeleitet (Prosa)** — logisch verträglich; keine neue numerische Brent-Reproduktion der Ausgangsverfahren. |
| 5 Abbruch | **offen** — weder universelle (i)/(ii) noch Gegenverfahren. Präzise gemeinsame Restlücke in §§3–5. |

**offen** — Der nächste Schritt ist nicht eine weitere reine Blockklassifikation. Für den kleinsten einfachen Zweiblockrest müsste man zeigen, dass der Isomorphismus $\mathscr M$ in GK9 zusammen mit der vollständigen Brent-Ausgabegleichheit, zwei unabhängigen gerichteten Syzygien und den zusätzlichen Ω-Koordinaten entweder keine gemeinsame Realisierung zulässt oder die beiden tatsächlichen Fehlerformen abhängig macht. Für allgemeines k muss derselbe Mechanismus extensiv sein: Die aus GK7 kommenden gewichteten Liftformen müssen die *tatsächlichen* gerichteten Bildvektoren, die verbleibenden $U$-Anteile und die nichtlokalen Kernrichtungen gemeinsam bezahlen. Es genügt nicht, einzelne Projektionen zu zählen. Genau die noch fehlende Schranke wäre $u+\eta\ge4t_\lambda+\tau$ oder die schwächere Form $12t_\lambda\le3(u+\eta-\tau)+15e+4h^*+2\nu$ bei g=0. Das vorliegende Modell demonstriert die Notwendigkeit einer weiteren Ausgabe-/Syzygienkopplung; es trifft keine Aussage über die Existenz eines echten Gegenverfahrens.

## Anhang A. Ausgeführtes gemeinsames Graphmodell

**hergeleitet (Prosa)** — Das folgende vollständige Skript benutzt SymPy und exakte rationale Arithmetik. Die Matrizen mit z werden über den rationalen Funktionenkörper gerankt. Der optionale Schalter erzeugt die Fünf- und Sechs-Y-Variante. Beide sind ausschließlich Lift-/Quadratikmodelle, kein vollständiges Brent-Verfahren.

```python
import sys
import sympy as s
from sympy import Matrix as M
z=s.symbols('z')
def basis(A):
    cs=A.columnspace();return M.hstack(*cs) if cs else s.zeros(A.rows,0)
def ker(A):
    cs=A.nullspace();return M.hstack(*cs) if cs else s.zeros(A.cols,0)
def rk(A):return A.to_DM().to_field().rank()
# two triples of invertible raw matrices on same fixed plane
xs=list(range(6)); a0=[1]*6;a1=xs[:];b0=[x*x for x in xs];b1=[x**3+1 for x in xs]
ys=list(range(6,12)); cols=[]; sizes=[]
for y in ys:
    fs=[]
    for k in (0,3):
        H=M([[a1[i]-y*a0[i] for i in range(k,k+3)], [b1[i]-y*b0[i] for i in range(k,k+3)]])
        f=ker(H)[:,0]; fs.extend(list(f*(1 if k==0 else y*y)))
    cols.append(M(fs) if y<11 or "--six" in sys.argv else s.zeros(6,1)); n=1 if y<10 else 2;sizes.append(n)
    a0.extend([1]*n);a1.extend([y]*n);b0.extend([0] if n==1 else [0,1]);b1.extend([0] if n==1 else [0,y])
r=len(a0);C=s.zeros(r,6);C[:6,:]=M.hstack(*cols);pos=6
for i,n in enumerate(sizes):
    for j in range(n):C[pos+j,i]=1
    pos+=n
A0,A1,B0,B1=map(lambda a:s.diag(*a),(a0,a1,b0,b1));D=A0+z*B0;E=A1+z*B1
Q=(D*C).row_join(E*C); W=ker(C.T).T
print('r, dim C, dim Q, dim quotient C:',r,rk(C),rk(Q),W.rows)
print('dim C_Y, dim Q_Y, dim M_Omega:',rk(C[6:,:]),rk(Q[6:,:]),rk(Q)-rk(Q[6:,:]))
print('ranks joint lift, block lifts:',rk(C[:6,:]),rk(C[:3,:]),rk(C[3:6,:]))
for k in (0,3):
    print('block',k,'raw rank',rk(M([a0[k:k+3],a1[k:k+3],b0[k:k+3],b1[k:k+3]])))
    print('block individual lift ranks:',[rk(f[k:k+3,:]) for f in cols])
print('joint ranks by y:',[rk(f) for f in cols], 'eta:',[2-n for n in sizes])
Phi=M([[sum(b0[k+i]*cols[j][k+i] for i in range(3)) for j in range(4)] for k in (0,3)])
YY=s.diag(*ys[:4]); MM=Phi.col_join(Phi*YY)
print('Phi=',Phi.tolist(),'rank',rk(Phi),'weighted joint rank',rk(MM))
print('weighted joint det',MM.det())
# Test simultaneous full output identity on plane, not merely null relations.
P=ker((W*B0).col_join(W*B1));R=ker((W*A0).col_join(W*A1))
U=basis((W*A0*P).col_join(W*A1*P)); V=basis((W*B0*R).col_join(W*B1*R))
I=ker(U.row_join(-V)); L=basis(U*I[:U.cols,:])
print('plane output dimension',W.rows,'required input dimension',W.rows//2)
print('null p,q dims',P.cols,R.cols,'image pair dims',U.cols,V.cols,'intersection',L.cols)
print('intersection component span rank',rk(L[:W.rows,:].row_join(L[W.rows:,:])))
# raw local Q_B split: all three rows l_B=1 annihilate pure Q_Omega
QOm=Q*ker(Q[6:,:]);print('Q_Omega basis rank',rk(QOm),'projected ranks',rk(QOm[:3,:]),rk(QOm[3:6,:]))
for k in (0,3):
    assert (s.ones(1,3)*QOm[k:k+3,:]).applyfunc(s.simplify)==s.zeros(1,QOm.cols)
    # z=0 local dual form on each fiber, ann Q; choose first coordinate only
    L0=s.zeros(1,r);L0[0,k:k+3]=s.ones(1,3);pos=6;agg=[]
    for j,n in enumerate(sizes):
        L0[0,pos]=-sum(cols[j][k:k+3,0]);pos+=n
    assert L0*Q.subs(z,0)==s.zeros(1,Q.cols)
    supp=[i for i in range(r) if L0[i]!=0]; xx=[a1[i] for i in supp]; cc=[b1[i]-a1[i]*b0[i] for i in supp]; bb=[b0[i] for i in supp]
    mom=M([[1]*len(supp),xx,[x*x for x in xx],[x**3 for x in xx],cc,[x*c for x,c in zip(xx,cc)],[b*c for b,c in zip(bb,cc)]])
    print('block',k,'support fibers',len(set(xx)),'AT rank',rk(mom),'G(S artificial) rank',rk(s.diag(*list(L0))*C))

```

**hergeleitet (Prosa)** — Rohausgabe (Standard, fünf gemeinsam wirksame Y-Fasern):

```text
r, dim C, dim Q, dim quotient C: 14 6 10 8
dim C_Y, dim Q_Y, dim M_Omega: 6 6 4
ranks joint lift, block lifts: 5 3 3
block 0 raw rank 3
block individual lift ranks: [1, 1, 1, 1, 1, 0]
block 3 raw rank 3
block individual lift ranks: [1, 1, 1, 1, 1, 0]
joint ranks by y: [1, 1, 1, 1, 1, 0] eta: [1, 1, 1, 1, 0, 0]
Phi= [[22/29, 26/41, 6/11, 34/71], [15912/41, 26264/83, 40320/139, 58644/209]] rank 2 weighted joint rank 4
weighted joint det -51737358933191808/91802799260777
plane output dimension 8 required input dimension 4
null p,q dims 6 2 image pair dims 6 2 intersection 1
intersection component span rank 1
Q_Omega basis rank 4 projected ranks 2 2
block 0 support fibers 8 AT rank 7 G(S artificial) rank 5
block 3 support fibers 8 AT rank 7 G(S artificial) rank 5
```

**hergeleitet (Prosa)** — Rohausgabe mit `--six` (sechs gemeinsam wirksame Y-Fasern):

```text
r, dim C, dim Q, dim quotient C: 14 6 10 8
dim C_Y, dim Q_Y, dim M_Omega: 6 6 4
ranks joint lift, block lifts: 6 3 3
block 0 raw rank 3
block individual lift ranks: [1, 1, 1, 1, 1, 1]
block 3 raw rank 3
block individual lift ranks: [1, 1, 1, 1, 1, 1]
joint ranks by y: [1, 1, 1, 1, 1, 1] eta: [1, 1, 1, 1, 0, 0]
Phi= [[22/29, 26/41, 6/11, 34/71], [15912/41, 26264/83, 40320/139, 58644/209]] rank 2 weighted joint rank 4
weighted joint det -51737358933191808/91802799260777
plane output dimension 8 required input dimension 4
null p,q dims 6 2 image pair dims 6 2 intersection 0
intersection component span rank 0
Q_Omega basis rank 4 projected ranks 2 2
block 0 support fibers 9 AT rank 7 G(S artificial) rank 6
block 3 support fibers 9 AT rank 7 G(S artificial) rank 6
```

## Anhang B. Vollständiges LP-Skript und exakte Zertifikate

**hergeleitet (Prosa)** — SciPy/HiGHS dient nur zur Kandidatensuche. Primaler Vektor und Dualmultiplikatoren werden anschließend rational rekonstruiert und sämtliche Ungleichungen, Gleichungen, Vorzeichen und die Gleichheit der Zielwerte mit `Fraction` exakt kontrolliert. Nicht genannte Variablen bzw. Multiplikatoren in der Ausgabe sind null. Keine Lean-Ausführung. Die Zusatzzeilen und ihre Reichweite sind in §6 angegeben.

```python
from fractions import Fraction as F
from scipy.optimize import linprog
# m=1, g=dY=0; all variables nonnegative
names='x v d e h n s B R nu EE t kappa u q DS a L qY eO DT eps sig T'.split(); ix={a:i for i,a in enumerate(names)}
rows=[];eq=[]
def row(terms):return [terms.get(a,0) for a in names]
def le(label,b,**terms):rows.append((label,row(terms),b))
def eql(label,b,**terms):eq.append((label,row(terms),b))
eql('DIM1',0,x=1,v=-1,d=-2,e=-2,h=-1)
eql('DIM2',3,s=5,x=8,d=-15,e=-15,h=-5)
eql('DIM3',3,n=5,x=3,d=-5,e=-5)
eql('v=n-s',0,n=1,s=-1,v=-1)
le('Q19',0,B=1,R=1,nu=1,d=-4)
le('R43',0,s=1,t=-1,kappa=-3,nu=-4)
le('kappa+2t',0,kappa=1,t=2,B=-1,EE=-1)
le('EE',0,EE=1,R=-2)
le('t<=s',0,t=1,s=-1);le('t<=N',0,t=1,B=1,n=-1)
le('B<=n',0,B=1,n=-1)
le('N0',0,s=2,B=1,R=1,a=2,DS=-3,u=-1,nu=-3)
le('N1',0,s=2,B=1,R=3,u=-4,d=-3,q=-3,nu=-3)
le('pair lower',0,u=2,qY=1,DS=-1)
le('pair upper',0,DS=1,u=-1,d=-1,q=-1)
le('a>=R',0,R=1,a=-1);le('a<=d',0,a=1,d=-1)
le('q<=d',0,q=1,d=-1);le('u<=d+q',0,u=1,d=-1,q=-1)
le('L>=n',0,n=1,L=-1);le('L<=n+5v',0,L=1,n=-1,v=-5)
# dim S = r-3m=(9+x)/5
le('L<=S',9,L=5,x=-1)
le('dual 591/122',-27,x=-122,v=50,e=235,h=95,R=25,nu=20)
le('LPQ',0,n=6,B=-6,L=-1,qY=-1,eO=-3,DT=-1)
le('delta<=2N',0,DT=1,B=2,n=-2)
le('quadratic dual',-6,x=-25,DT=-2,v=9,e=48,h=17,nu=4)
le('Y error',0,qY=1,nu=-4,h=-1)
le('eOmega<=EE',0,eO=1,EE=-1)
le('epsilon',0,eps=1,d=-1,T=-1)
le('sigma+nu',0,sig=1,nu=1,d=-2)
le('nu<=epsilon',0,nu=1,eps=-1)
le('T<=d',0,T=1,d=-1);le('T<=q',0,T=1,q=-1)
base=rows[:]
cost=row({'x':1})
def run(case,new):
    global rows
    rows=base[:]
    if new:le('pair rank (GK)',0,B=1,R=1,eps=-1,sig=-1)
    if case=='i':le('(i)',0,T=4,d=-1)
    if case=='ii':le('(ii)',0,T=12,d=-3,e=-15,h=-4,nu=-2)
    out=linprog(cost,A_ub=[r for _,r,b in rows],b_ub=[b for _,r,b in rows],A_eq=[r for _,r,b in eq],b_eq=[b for _,r,b in eq],bounds=(0,None),method='highs')
    assert out.success,out.message
    frac=lambda a:F(float(a)).limit_denominator(100000)
    p=list(map(frac,out.x));l=list(map(frac,out.ineqlin.marginals));mu=list(map(frac,out.eqlin.marginals))
    assert all(v>=0 for v in p) and all(v<=0 for v in l)
    assert all(sum(a*v for a,v in zip(r,p))<=b for _,r,b in rows)
    assert all(sum(a*v for a,v in zip(r,p))==b for _,r,b in eq)
    assert all(sum(l[i]*rows[i][1][j] for i in range(len(rows)))+sum(mu[i]*eq[i][1][j] for i in range(len(eq)))<=cost[j] for j in range(len(names)))
    value=sum(l[i]*rows[i][2] for i in range(len(rows)))+sum(mu[i]*eq[i][2] for i in range(len(eq)))
    assert value==p[0]
    print('case',case,'pair rank',new,'x',value,'r/m',(24+value)/5)
    print('primal:', ' '.join(f'{a}={v}' for a,v in zip(names,p) if v))
    print('dual <=:', ' '.join(f'{nm}:{v}' for (nm,_,_),v in zip(rows,l) if v))
    print('dual =:', ' '.join(f'{nm}:{v}' for (nm,_,_),v in zip(eq,mu) if v))
for new in (False,True):
    for case in ('base','i','ii'):run(case,new)

full=base[:]
for label,drop in [('no quadratic rows', {'LPQ','delta<=2N','quadratic dual','Y error','eOmega<=EE'}),('no eOmega cap',{'eOmega<=EE'})]:
    print(label);base=[r for r in full if r[0] not in drop]
    for case in ('base','i','ii'):run(case,True)
```

**hergeleitet (Prosa)** — Rohausgabe des Skripts (exakte Zertifikate bestanden; `pair rank True` fügt GK11 hinzu):

```text
case base pair rank False x 76/341 r/m 1652/341
primal: x=76/341 d=38/341 n=197/341 s=197/341 B=591/1364 nu=13/1364 kappa=184/1023 u=76/341 q=38/341 DS=152/341 L=197/341 DT=197/682 eps=76/341 T=38/341
dual <=: EE:-95/1023 N0:-40/1023 pair lower:-160/1023 pair upper:-280/1023 q<=d:-280/1023 L<=n+5v:-10/1023 dual 591/122:-2/341 LPQ:-10/1023 delta<=2N:-10/1023 eOmega<=EE:-95/1023
dual =: DIM1:75/341 DIM3:2/93 v=n-s:-80/1023
case i pair rank False x 76/341 r/m 1652/341
primal: x=76/341 d=38/341 n=197/341 s=197/341 B=591/1364 nu=13/1364 kappa=184/1023 u=76/341 q=38/341 DS=152/341 L=197/341 DT=197/682 eps=38/341
dual <=: EE:-95/1023 N0:-40/1023 pair lower:-160/1023 pair upper:-280/1023 q<=d:-280/1023 L<=n+5v:-10/1023 dual 591/122:-2/341 LPQ:-10/1023 delta<=2N:-10/1023 eOmega<=EE:-95/1023
dual =: DIM1:75/341 DIM3:2/93 v=n-s:-80/1023
case ii pair rank False x 76/341 r/m 1652/341
primal: x=76/341 d=38/341 n=197/341 s=197/341 B=591/1364 nu=13/1364 kappa=184/1023 u=76/341 q=38/341 DS=152/341 L=197/341 DT=197/682 eps=38/341
dual <=: EE:-45/341 N1:-40/1023 pair lower:-160/1023 pair upper:-160/1023 q<=d:-280/1023 L<=n+5v:-10/1023 dual 591/122:-2/341 LPQ:-10/1023 delta<=2N:-10/1023 eOmega<=EE:-45/341
dual =: DIM1:75/341 DIM3:2/93 v=n-s:-80/1023
case base pair rank True x 76/341 r/m 1652/341
primal: x=76/341 d=38/341 n=197/341 s=197/341 B=591/1364 nu=13/1364 kappa=184/1023 u=76/341 q=38/341 DS=152/341 L=197/341 DT=197/682 eps=75/341 sig=291/1364 T=37/341
dual <=: EE:-45/341 N1:-40/1023 pair lower:-10/1023 pair upper:-10/1023 q<=d:-280/1023 u<=d+q:-50/341 L<=n+5v:-10/1023 dual 591/122:-2/341 LPQ:-10/1023 delta<=2N:-10/1023 eOmega<=EE:-45/341
dual =: DIM1:75/341 DIM3:2/93 v=n-s:-80/1023
case i pair rank True x 8/33 r/m 160/33
primal: x=8/33 d=4/33 n=19/33 s=19/33 B=7/22 R=5/66 EE=5/33 kappa=19/99 u=8/33 q=4/33 DS=16/33 a=5/66 L=19/33 eO=5/33 DT=17/33 eps=5/33 sig=8/33 T=1/33
dual <=: EE:-8/33 N0:-8/99 pair lower:-8/99 pair upper:-32/99 a>=R:-16/99 q<=d:-56/99 u<=d+q:-8/33 L<=n+5v:-8/99 LPQ:-8/99 delta<=2N:-8/99 eOmega<=EE:-8/33 epsilon:-8/33 sigma+nu:-8/33 pair rank (GK):-8/33 (i):-2/33
dual =: DIM1:25/33 DIM3:8/99 v=n-s:-16/99
case ii pair rank True x 1678/6933 r/m 33614/6933
primal: x=1678/6933 d=839/6933 n=3992/6933 s=3992/6933 B=1349/4622 R=647/6933 nu=45/4622 EE=1294/6933 kappa=3722/20799 u=1678/6933 q=839/6933 DS=3356/6933 a=647/6933 L=3992/6933 eO=1294/6933 DT=3937/6933 eps=1060/6933 sig=3221/13866 T=221/6933
dual <=: EE:-1630/6933 N1:-1480/20799 pair lower:-1630/20799 pair upper:-1630/20799 q<=d:-10360/20799 u<=d+q:-1430/6933 L<=n+5v:-1630/20799 dual 591/122:-4/6933 LPQ:-1630/20799 delta<=2N:-1630/20799 eOmega<=EE:-1630/6933 epsilon:-560/2311 sigma+nu:-560/2311 pair rank (GK):-560/2311 (ii):-140/6933
dual =: DIM1:1625/2311 DIM3:1570/20799 v=n-s:-2960/20799
no quadratic rows
case base pair rank True x 27/122 r/m 591/122
primal: x=27/122 d=27/244 n=141/244 s=141/244 B=47/244 kappa=47/244 u=167/976 q=27/244 DS=383/976 L=141/244 eps=27/244 sig=27/122
dual <=: EE:-25/244 dual 591/122:-1/122
dual =: 
case i pair rank True x 27/122 r/m 591/122
primal: x=27/122 d=27/244 n=141/244 s=141/244 B=47/244 kappa=47/244 u=167/976 q=27/244 DS=383/976 L=141/244 eps=27/244 sig=27/122
dual <=: EE:-25/244 dual 591/122:-1/122
dual =: 
case ii pair rank True x 27/122 r/m 591/122
primal: x=27/122 d=27/244 n=141/244 s=141/244 B=47/244 kappa=47/244 u=167/976 q=27/244 DS=383/976 L=141/244 eps=27/244 sig=27/122
dual <=: EE:-25/244 dual 591/122:-1/122
dual =: 
no eOmega cap
case base pair rank True x 27/122 r/m 591/122
primal: x=27/122 d=27/244 n=141/244 s=141/244 B=47/244 kappa=47/244 u=167/976 q=27/244 DS=383/976 L=141/244 eO=235/732 DT=47/61 eps=27/244 sig=27/122
dual <=: EE:-25/244 dual 591/122:-1/122
dual =: 
case i pair rank True x 27/122 r/m 591/122
primal: x=27/122 d=27/244 n=141/244 s=141/244 B=47/244 kappa=47/244 u=167/976 q=27/244 DS=383/976 L=141/244 eO=235/732 DT=47/61 eps=27/244 sig=27/122
dual <=: EE:-25/244 dual 591/122:-1/122
dual =: 
case ii pair rank True x 27/122 r/m 591/122
primal: x=27/122 d=27/244 n=141/244 s=141/244 B=47/244 kappa=47/244 u=167/976 q=27/244 DS=383/976 L=141/244 eO=235/732 DT=47/61 eps=27/244 sig=27/122
dual <=: EE:-25/244 dual 591/122:-1/122
dual =: 
```

## Anhang C. Leseprotokoll und Offenlegung

**übernommen (Quelle)** — Die Lektüre wurde auf den fixierten main-Commit vom Anfang und die Positivliste des Auftrags beschränkt. Die Pfade in der Tabelle mit Präfix Q sind relativ zu `erkundung/steigung-150-31/quadratisch/`.

| Datei | Umfang | Blob |
|---|---|---|
| `erkundung/steigung-150-31/auftrag-chatgpt-globale-kopplung.md` | ganz, zuerst | `ef153e1dbecc79dd48466ed22f5eb230cf6e1fff` |
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `versuche/README.md` | ganz | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| `versuche/V-R9-relativer-rangverlust.md` | ganz | `c506359b000c2460f74ac511fc8ff7ddec0f305e` |
| `versuche/V-Q1-diagonalkern-rang-drei.md` | ganz | `0d1bbcd4139da6c8e54d14bd6955f206bdce358c` |
| `versuche/V-K1-koszul-kette-untere-schranke.md` | ganz | `1c2f5cdad0216d3f69a874498fb33dec4580fed4` |
| `erkundung/chatgpt-wegekarte-steigung-fuenf.md` | §1.3, §5, §6.1, §7; Größenliste §1.2 und zugehörige LP-Referenzpunkte §2.1 | `c6ed2ac1760a5780b7f6ad9753c0070d508f9421` |
| Q/`chatgpt-rangschranke-bloecke.md` | ganz | `b8a7419e2419fd831aefcf6e5c82e4ea7e5ca4c4` |
| Q/`antigravity-ausnahmegerade.md` | ganz, einschließlich Rohausgabe | `e1508e4bd98dacce8474a7bedc9f055b1c560d49` |
| Q/`chatgpt-atomtest-iteration.md` | ganz | `1ded4481d1d4fc883afa46565e00203b73a975ab` |
| Q/`chatgpt-atomtest-rangschranke.md` | §4–6 | `494cbc60ad9c33c1be05a22dabb7fe2465717e71` |
| Q/`chatgpt-8-rangschranke.md` | B.3–B.5, C.1–C.3 | `64f617eb9b4c6c0747fce8ac881ebd4b44239537` |
| Q/`antigravity-rangschranke.md` | §2–3 | `e87a41eef078ec70724bd3b09b70373d48f54fb4` |
| `erkundung/char2-allgemein/bestandsaufnahme.md` | ganz, optional zur Charakteristiktrennung | `de61a64d4c68d8af91e46582150b7a106cc64318` |

**hergeleitet (Prosa)** — Bei der Bestimmung der Abschnittsgrenzen wurden erlaubte Dateien technisch auch als ganze Texte geladen; für abschnittsweise freigegebene Quellen wurden nur die freigegebenen Abschnitte bzw. die ausdrücklich benötigte Größenliste und LP-Referenz ausgegeben und ausgewertet. Abgeschnittene Ausgaben wurden durch kleinere Ausschnitte ergänzt. Keine Datei der Sperrliste wurde geöffnet. `PROTOKOLL.md` und die getrennten Verfahrensskripte von AG-L wurden nicht nachgeladen. Kein Schreibzugriff auf GitHub, keine Statusänderung, kein Fremdmodellaufruf. Die Verfahrensprüfsteine sind ein logischer Abgleich der gelieferten Profildaten, keine erneute numerische Prüfung ihrer Faktoren. Ausgeführt wurden nur die beiden eigenen vollständig im Bericht enthaltenen Rechenblöcke (Graphmodell und LP, jeweils mit Varianten). Die exakten LP-Zertifikate prüfen die dokumentierte Relaxation, nicht die Vollständigkeit des gesamten GA-LP. Die neuen algebraischen Herleitungen warten auf unabhängige Gegenlesung.
