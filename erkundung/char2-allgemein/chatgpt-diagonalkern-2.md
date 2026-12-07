Außerhalb der Stufen, ungeprüft, kein Status.

# Diagonalkern II — Hasse-stabiler Fehlerraum und quadratische Rückkehr

**übernommen (Quelle)** — Gelesener Commit von `main` in `Justus42/matmul-rank-n2m`: [`46ce862ba5d3495bb8796e62d48d7edf20649687`](https://github.com/Justus42/matmul-rank-n2m/tree/46ce862ba5d3495bb8796e62d48d7edf20649687). Auftrag: `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern-2.md` (Blob `5721dfd4d6cc28356caa26c62d0596c2f9bf3f35`). Auftrag zuerst gelesen, dann den Commit fixiert und alle weiteren Repository-Zugriffe auf diesen Stand bezogen. Keine Änderung des Repositorys.

## 0. Urteil

**hergeleitet (Prosa)** — Die Korrektur von Opus zu DK §1 ist zutreffend. K35a gilt über dem bewegten Rahmenkörper F auch in Charakteristik 2 und lässt sich mit dem Trägerargument auf beliebige Erweiterungskörper übertragen. Damit tragen DK §2.1 und §3.1 nach der Korrektur. Das alte π-Argument wird nicht weiter verwendet.

**hergeleitet (Prosa)** — Es ergibt sich eine neue extensive Kappe, die den Auftrag in seinem Steigungsziel 63/13 erreicht. In Charakteristik 2 gilt in der Notation von DK und GA:

\[
\boxed{\delta_T\le 4N-3t+v+q_Y+4R-2EE+2\nu.}\tag{RET-c}
\]

Insbesondere, weil \(N-t\le v\),

\[
\boxed{\delta_T\le N+4v+q_Y+4R-2EE+2\nu.}\tag{RET-v}
\]

Dabei ist \(EE\) eine **Dimension**, nicht der Fehlerraum selbst. Alle Terme sind bereits Größen des GA-LP; es wird kein neuer ungebundener Parameter benötigt.

**hergeleitet (Prosa)** — RET-v allein, ohne die früheren DK-a bis DK-d und ohne die späteren Zwischenzeilen dieses Berichts, gibt zusammen mit den übernommenen GA-Zeilen das rationale Zertifikat

\[
78x\ge18m+5v+150e+60h^*+5a''_S+5\ell,
\qquad \boxed{13r\ge63m}.
\]

Für \(2\ne0\) steht bereits die stärkere Zeile \(125r\ge606m\) zur Verfügung. Damit folgt auf der Ebene der hier benutzten Prosakette die Steigung **\(63/13=4{,}846153846\ldots\) über jedem Körper**, gegenüber DK \(1347/278=4{,}845323741\ldots\). Der Zuwachs beträgt exakt \(3/3614\). Das vollständige GA-LP, ergänzt allein um RET-c beziehungsweise RET-v, hat jeweils exakt diesen Optimalwert. Die rationale Primallösung und das Dualzertifikat stehen im Anhang.

**hergeleitet (Prosa)** — Der strukturelle Gewinn ist zweifach: Der rohe zweite Fehlerraum \(D\,w(\mathscr D_0)\) ist unter der ersten Ableitung stabil. Ein zweiter Fehler, der in H zurückkehrt, erzeugt dadurch eine unabhängige Richtung modulo J. Ferner konkurrieren die quadratisch multiplizierten fehlerfreien Eingaben mit dem zweiten Fehlerraum im **selben** quadratischen Auswertungsraum. Aus der Rückkehr eines Quadrats in \(E_0\) entsteht eine Diagonalrelation mit injektivem zweiten Fehler. Eine gemeinsame Rangrechnung lässt die Dimension des zweiten Fehlerraums auf beiden Seiten wegfallen.

**offen** — Die stärkeren unbedingten Kappen \(\delta_T\le N\), \(\delta_T\le d\), \(\delta_T\le2v\) beziehungsweise \(\delta_T\le h^*+v\) werden nicht behauptet. RET-v reduziert sich an der alten DK-Ecke auf \(\delta_T\le N\), nicht überall. Der neue LP-Grenzpunkt hat bereits keinen zweiten Fehlerbedarf mehr; für eine weitere Steigungsverbesserung muss dort der normalentragende Kern selbst extensiv beschränkt werden. Keine unabhängige Gegenlesung und kein Lean-Lauf in diesem Auftrag.

## 1. Rahmen und Korrektur von DK §1

### 1.1 Bezeichnungen und verwendete Eingänge

**übernommen (Quelle)** — DK bezeichnet `chatgpt-diagonalkern.md`, KU `chatgpt-kernungleichung.md`, GA `chatgpt-grenzanalyse-steigung.md`. Mit F = F₀(z) sei der gemeinsame bewegte Rahmen aus DK §1 gegeben. Die konstanten Rohzeilen heißen \(A_i,B_i\), \(A_i(z)=A_i+zB_i\), \(D=A_0(z)\), \(a_i=A_i(z)/D\), \(b_i=B_i/D\), \(c_i=b_i-a_i b_0\). Insbesondere \(a_0=1,c_0=0\). SC garantiert, dass D an jeder Summandenstelle eine von null verschiedene rationale Funktion ist. Produkte dieser Vektoren sind koordinatenweise. FE liefert auf Y die konstanten Werte \(a_i|_Y\) und \(c_i|_Y=0\); auf Ω haben a und b punktweise Rang zwei. Die neuen Ableitungsrechnungen unten benötigen **\(2=0\)**.

**übernommen (Quelle)** — Die konstanten rechten Eingabematrizen sind p und \(q_{\rm raw}\); \(q_z=q_{\rm raw}-zp\), \(J=\operatorname{im}q_z\), \(\pi(q_z\xi)=p\xi\). Die Ausgabe sei \(\Gamma\), \(K'=\ker\Gamma\). Die vier Brent-Ausgabeidentitäten (Br) aus DK §1 lauten

\[
\Gamma(a_iq_z\xi)=\Gamma(b_ip\xi)=0,
\qquad
\Gamma(a_ip\xi)=\Gamma(b_iq_z\xi)=e_i\otimes\xi.
\]

Hier bezeichnet \(e_i\) den i-ten Einheitsvektor des linken Ausgabefaktors. Insbesondere ist \(q_z\) injektiv, \(S=JP_1\subset K'\), und T7 ist die direkte Zerlegung \(F^r=K'\oplus\bigoplus_i b_iJ\). Für \(J^3_0=\{(j_i)\in J^3:\sum a_i j_i=0\}\) ist \(\Theta(j)=\sum b_i j_i\) injektiv, \(Z=\Theta(J^3_0)\subset F^\Omega\) und \(Z\cap K'=0\). Wir verwenden die in DK und Opus übernommenen Hasse-/Brent-Eingänge einschließlich T-17′. Insbesondere ist aus \(u_B(j)=0\) die Inklusion \(w_B(j)\in S\cap U\) verfügbar, mit \(U=K'\cap F^\Omega\).

**übernommen (Quelle)** — \(H=\{h\in J:a_1h,a_2h\in J\}\), \(W=\{h\in H:a_1h,a_2h\in H\}\), \(n=\dim H,s=\dim W,v=n-s\), \(P_j\) ausgewertete Polynome vom Gesamtgrad höchstens j, \(L=\dim HP_2\). \(\kappa(j)=\pi(j)-b_0j\in K'\), \(\psi(j)=(\pi(j)+b_0j)|_\Omega\); in Charakteristik zwei ist ψ die Ω-Restriktion von κ. \(E=\ker(\psi|_H)\), \(N=\dim E=n-B\), \(T=W\cap E,t=\dim T\). Insbesondere \(N-t\le v\). Die ersten Fehler auf H sind

\[
u_i(h)=\pi(a_i h)-a_i\pi(h)+c_i h\in K',\qquad
\psi(a_i h)=a_i\psi(h)+u_i(h)|_\Omega-c_i h\quad(h\in W).
\tag{1}
\]

Die letztere Identität gilt auch dann auf der natürlichen Domäne, wenn ψ auf J benutzt wird. Die globale Fehlerabbildung auf \(J^3_0\) ist \(u_B(j)=\sum a_i\pi(j_i)-\Theta(j)\), \(w_B(j)=\sum b_i\pi(j_i)\). \(q_Y\) ist der Rang von \(u_B|_Y\) auf \(J^3_0\). \(R\) ist der maximale Richtungsrang auf E im guten generischen Rahmen, \(EE=\dim(u_1(E)+u_2(E))\), und \(\nu\) beschränkt die Y-Ränge der ersten Fehler auf H. Dabei bedeutet \(u_i(E)\) das volle Bild, nicht nur dessen Ω-Teil. Wir benutzen dieselbe gute Richtung und dieselben Größen wie GA/DK. Die obere Schranke \(L\le n+5v\) ist Q12.

**hergeleitet (Prosa)** — Aus T7/Brent folgt die c-Paar-Injektivität sogar modulo K′: Für \(h_1,h_2\in H\) ist \((-a_1h_1-a_2h_2,h_1,h_2)\in J^3_0\), und sein Θ-Bild ist \(c_1h_1+c_2h_2\). Liegt dieses in K′, so ist es null (\(Z\cap K'=0\)), also \(h_1=h_2=0\). Insbesondere ist jede der Multiplikationen mit \(c_i\) (i=1,2) auf H injektiv. Auch Multiplikation mit \(c_i^2\) ist dort injektiv, weil punktweise \(c_i^2 h=0\) bereits \(c_i h=0\) impliziert. Die letztere Beobachtung wird im Rückkehrargument benötigt.

### 1.2 Reparatur von K35a über F und über Erweiterungen

**hergeleitet (Prosa)** — Opus §2 hat recht: Die alte Zeile DK §1 mit \(\pi(\ell h)=0\), \(\ell=\lambda_0+\lambda_1a_1+\lambda_2a_2\), liefert in Wirklichkeit

\[
0=\ell\pi(h)+\lambda_1u_1(h)+\lambda_2u_2(h)-(\lambda_1c_1+\lambda_2c_2)h.
\]

Man darf \(\ell\pi(h)\) nicht mit der Begründung \(\ell h=0\) streichen. Es ist nicht erforderlich, eine zusätzliche Eigenschaft von π zu postulieren.

**hergeleitet (Prosa)** — Direkter Ersatz über F: Sei \(0\ne h\in H\), \(\ell h=0\) mit \(\lambda_i\in F\). An jeder Stelle des Trägers von h ist \(\ell\) die identisch verschwindende rationale Funktion. Gewöhnliches einmaliges Ableiten nach z an diesen Stellen gibt mit \(a_i'=c_i\), nach Multiplikation mit h und Nullfortsetzung,

\[
\lambda_0'h+\lambda_1'a_1h+\lambda_2'a_2h+
\lambda_1c_1h+\lambda_2c_2h=0.
\]

Die ersten drei Summanden liegen in \(J\subset K'\); die letzten beiden liegen zusammen in Z. Also ist das c-Paar null, woraus \(\lambda_1h=\lambda_2h=0\) und dann \(\lambda_0h=0\) folgen. Somit sind \(h,a_1h,a_2h\) linear unabhängig. Das ist K35a, ohne den Faktor 2 und ohne Ableiten von h oder Anwendung von π auf ein Produkt. Diese Herleitung funktioniert in jeder Charakteristik.

**übernommen (Quelle)** — `erkundung/steigung-150-31/lean/bauplan-k52-m9.md` nennt im Bestand von PR 402 `degree_one_independent` (K35a, `SlopeGrowth.lean`). Der dortige T-60-Entwurf mit Voraussetzung `hTwo` ist die andere Aussage K35b, Unabhängigkeit der sechs quadratischen Monome. Für die beiden hier reparierten Stellen ist nur K35a nötig. Die Lean-Quelldatei selbst wurde nicht geöffnet, und ein formaler Build ist nicht Teil dieser Arbeit. Das obige Argument begründet den benötigten Eingang im F-Rahmen unabhängig von der Namenszuordnung im Bauplan.

**hergeleitet (Prosa)** — Opus' Trägerargument erweitert K35a auf jeden Erweiterungskörper \(F'/F\), einschließlich rein inseparabler Erweiterungen: Angenommen, \(0\ne h\in H\otimes_F F'\) hätte eine lineare Relation der drei Produkte. Sei I der Träger dieses h. Die Matrix mit Zeilen \((1,a_1(\omega),a_2(\omega))\), \(\omega\in I\), hat Rang höchstens zwei über F′ und daher schon über F. Wähle eine nichttriviale Relation dieser Zeilen mit Koeffizienten in F, also eine Linearform \(\ell_F\) der a-Koordinaten, die auf I verschwindet. Die über F definierte Abbildung \(H\to F^r, f\mapsto\ell_F f\), hat nach Erweiterung einen nichttrivialen Kern (h liegt darin). Ranginvarianz liefert einen nichttrivialen Kern schon über F, im Widerspruch zu K35a. Wir benötigen keine Erweiterung der Ableitung auf F′. Dieses Argument bleibt insbesondere bei späterem Adjungieren von Quadratwurzeln gültig.

### 1.3 DK §2.1 und §3.1 nach Korrektur

**hergeleitet (Prosa)** — Für DK §2.1: Sei x im Nullraum des vollständigen oberen Dreieckszeugen und \(T_x\) seine obere Dreiecksmatrix. Wegen der Kopplungsidentität DK/KU gilt \(u_B(T_xa)=-\Theta((T_x+T_x^T)a)\) auf Ω; beide Seiten verschwinden auf Y. Die Disjunktheit Z∩K′ liefert \((T_x+T_x^T)a=0\) und \(u_B(T_xa)=0\). In Charakteristik zwei folgt für den gemischten Koeffizienten \(y=x_{12}\) die Form \(x_{01}=a_2y,x_{02}=a_1y\) mit \(y,a_1y,a_2y\in E\). Der erste Zeugenwert (nicht bloß die erste Gleichung von \((T_x+T_x^T)a=0\)) gibt auf Ω

\[
u_1(a_2y)+u_2(a_1y)=(c_1a_2+c_2a_1)y=0.
\]

Die zwei gleichen π-Terme entfallen bei \(2=0\); auf Y verschwindet die c-Seite ohnehin. c-Paar-Injektivität erzwingt \(a_1y=a_2y=0\); K35a erzwingt \(y=0\). Daher bleibt exakt der reine Diagonalkern

\[
\mathscr D=\{f=(f_0,f_1,f_2)\in E^3:
\sum a_i^2 f_i=0,\ u_1(f_1)|_\Omega=u_2(f_2)|_\Omega=0,\
 u_B(f_0,a_1f_1,a_2f_2)=0\},
\quad \delta_T=\dim\mathscr D.
\tag{2}
\]

Somit ist die von DK und Opus vorgenommene Beseitigung des vermeintlich gemischten Restanteils vollständig. Hier und nachfolgend bezeichnet \(\delta_T\) den Verlust des Dreieckszeugen bei \(2=0\), nicht einen willkürlich neu definierten kleineren Kern.

**hergeleitet (Prosa)** — Für DK §3.1: Auf \(\mathscr D\) definiere \(j(f)=(f_0,a_1f_1,a_2f_2)\in J^3_0\) und \(w(f)=w_B(j(f))\). Aus ψ-Nullheit, den ersten Fehlerbedingungen in (2) und T-17′ folgt genau

\[
w(f)|_\Omega=\sum b_i^2f_i|_\Omega,\qquad w(f)|_Y=0.
\tag{3}
\]

Sei \(\boldsymbol n=a\times b\) der Normalenvektor (nicht die Zahl n). Für \(f\in\ker w\) gilt auf Ω punktweise \(f(\omega)=\gamma_\omega\boldsymbol n(\omega)^{[2]}\), wobei [2] hier komponentenweises Quadrieren bedeutet. Dies folgt aus dem Rang zwei von \(a^{[2]},b^{[2]}\) (Frobenius der nichtverschwindenden Minoren). Auf Y ist die Normale null.

**hergeleitet (Prosa)** — Der lineare Kern der Normalenabbildung auf \(H^3\), \((h_i)\mapsto\sum\boldsymbol n_i h_i\), ist genau der Graph \(\{(h,a_1h,a_2h):h\in W\}\). Denn die Koszul-Abbildung \(\Delta(x,y,k)=(a_1x+a_2y,-x+a_2k,-y-a_1k)\) hat nach Einsetzen \((x,y,k)=(h_2,-h_1,h_0)\) bis auf das Gesamtsignal des Normalenprodukts das gleiche Θ-Bild (in Charakteristik zwei sind alle Vorzeichen gleich); Θ ist injektiv und \(\Delta=0\) liefert die behaupteten Graphgleichungen. Die Graphform gilt auch nach Körpererweiterung.

**hergeleitet (Prosa)** — Falls die Komponenten eines nichtnulligen \(f\in\ker w\) abhängig wären, auch erst über einer Erweiterung, wähle für eine Relation \(\sum \lambda_i f_i=0\) Quadratwurzeln \(\mu_i^2=\lambda_i\) in einer weiteren Erweiterung. Wähle eine nichtnullige Komponente \(f_j\). Auf deren Ω-Träger folgt \(\sum\mu_i\boldsymbol n_i=0\); außerhalb dieses Trägers ist das Produkt mit \(f_j\) null, und auf Y ist die Normale null. Somit liegt \((\mu_0 f_j,\mu_1 f_j,\mu_2 f_j)\) im Normalengraph. Ist \(\mu_0=0\), müssen alle \(\mu_i=0\) sein. Andernfalls gilt \(a_i f_j=(\mu_i/\mu_0)f_j\), im Widerspruch zu K35a über dem erweiterten Körper. Das ist der korrigierte Schluss in DK §3.1. Insbesondere hat jedes nichtnullige Element von \(\ker w\) drei unabhängige Komponenten; jede einzelne Komponentenprojektion auf einem solchen Kern ist injektiv. Der elementare homogene Schluss \(\dim\ker(w|_{\mathscr A})\le\dim E'\) für \(\mathscr A\subset\mathscr D\cap(E')^3\) ist damit vollständig. Die affine Verschärfung mit −2 über dem algebraischen Abschluss ist möglich (DK §3.1, determinantalvarietätischer Kodimensionssatz), wird für unsere neue Kappe aber nicht benötigt.

## 2. Der Hasse-stabile zweite Fehlerraum

### 2.1 Konstante Eingaben und eine neue Ableitungsstabilität

**übernommen (Quelle)** — Sei

\[
E_0=E\cap\ker u_1\cap\ker u_2,
\quad a_*=N-\dim E_0,\quad N_0=N-a_*,\quad
\mathscr D_0=\mathscr D\cap E_0^3,\quad k=\dim\mathscr D_0.
\]

Die beiden Kerne in \(E_0\) betreffen die vollen ersten Fehler. DK §3.2 und Opus §5 liefern den konstanten Eingaberaum \(G_0\): \(q_z\xi\in E_0\) genau für \(\xi\in G_0\otimes_{F_0}F\). Der Grund ist, in Charakteristik zwei, die konstante lineare Bedingung \(A_0p\xi+B_0q_{\rm raw}\xi=0\) auf Ω. Auf diesem Kern existiert eine konstante lineare Abbildung \(F_\Omega\) mit \(p\xi=B_0F_\Omega(\xi),q_{\rm raw}\xi=A_0F_\Omega(\xi),q_z\xi=DF_\Omega(\xi)\) auf Ω. SC erlaubt je Koordinate die Wahl eines der beiden nichtnulligen konstanten Nenner. Für die Lifts \(a_i q_z\xi=q_z\eta_i\) ergeben sich genau die konstanten Gleichungen \(p\eta_i=B_iF_\Omega(\xi),q_{\rm raw}\eta_i=A_iF_\Omega(\xi)\) auf Ω, und auf Y die Gleichungen \(p\eta_i=a_i p\xi,q_{\rm raw}\eta_i=a_i q_{\rm raw}\xi\). Die Lift-Eingaben sind wegen der Injektivität von \(q_z\) eindeutig. Daher ist das ganze System konstant, ebenso seine Projektion auf die erste Eingabe. Alle Hasse-Ableitungen von Eingaben aus \(G_0\otimes F\) bleiben darin.

**hergeleitet (Prosa)** — Schreibe \(f_i=q_z\xi_i\in E_0\), \(\phi_i=F_\Omega(\xi_i)\). In diesen Eingaben lauten die Bedingungen für \(f\in\mathscr D_0\) auf Ω

\[
\sum A_i(z)^2\phi_i=0.
\tag{4}
\]

Auf Y lauten sie (FE, \(u_B|_Y=0\), Diagonalrelation)

\[
\sum a_i^2p\xi_i=0,\qquad \sum a_i^2q_{\rm raw}\xi_i=0.
\tag{5}
\]

Diese Gleichungen sind nicht nur notwendig, sondern zusammen mit \(\xi_i\in G_0\otimes F\) hinreichend: (4) und (5) geben die quadratische Nullrelation, und auf Ω ist \(u_B(j(f))=0\) wegen \(\pi(f_0)=b_0 f_0,\pi(a_i f_i)=b_i f_i\); auf Y liefert (5) den Nullfehler. Damit ist die Ableitung eines Tripels anhand einer vollständigen Beschreibung von \(\mathscr D_0\) kontrollierbar, nicht lediglich anhand eines notwendigen Minors.

**hergeleitet (Prosa)** — In Charakteristik zwei hat \(A_i(z)^2\) keine Hasse-Ableitung erster Ordnung und als zweite Hasse-Ableitung \(B_i^2\). Mit \([j]\) als Hasse-Ableitung der Ordnung j (im Folgenden ausschließlich Ableitungen, sofern an Eingaben oder Funktionen notiert) liefert (4)

\[
\sum A_i(z)^2\phi_i^{[1]}=0,\qquad
\sum A_i(z)^2\phi_i^{[2]}+\sum B_i^2\phi_i=0.
\tag{6}
\]

Die Y-Gleichungen (5) sind konstant und bleiben unter jeder Hasse-Ordnung erhalten. Wegen des konstanten G₀ ist somit

\[
f^\sharp=(q_z\xi_0^{[1]},q_z\xi_1^{[1]},q_z\xi_2^{[1]})\in\mathscr D_0.
\tag{7}
\]

Dies ist der neue erste Lift. Die zweite Identität (6) liefert den früheren DK1-Lift:

\[
w(f)=\sum a_i^2q_z\xi_i^{[2]}\in\mathcal Q_0:=E_0+a_1^2E_0+a_2^2E_0\subset HP_2.
\tag{8}
\]

Auf Y ist die rechte Seite null nach (5), also ist die Gleichung global richtig. Wir unterscheiden hier den Auswertungsraum \(\mathcal Q_0\) ausdrücklich von der LP-Größe q.

**hergeleitet (Prosa)** — Setze \(\mathcal M=w(\mathscr D_0)\), \(r_w=\dim\mathcal M\), \(r_H=\dim(\mathcal M\cap H)\). Aus (3), (4) folgt auf Ω

\[
D w(f)=\sum B_i^2\phi_i.
\]

Da \(B_i\) und \(F_\Omega\) konstant sind, gibt Differenzieren \((Dw(f))'=Dw(f^\sharp)\). Auf Y verschwinden beide Seiten identisch. Wir erhalten daher für die Verbindung

\[
\nabla h=D^{-1}(Dh)'=h'+b_0h
\]

 die neue Stabilität

\[
\boxed{\nabla\mathcal M\subset\mathcal M.}\tag{H1}
\]

Die Verbindung ist additiv und erfüllt die Leibnizregel \(\nabla(\lambda h)=\lambda' h+\lambda\nabla h\); sie ist im Allgemeinen nicht F-linear. Wir werden sie nur auf einem geeigneten Quotienten als F-lineare Abbildung benutzen.

### 2.2 Der κ-Test modulo J

**hergeleitet (Prosa)** — Aus (Br) gilt für jedes \(j\in J\)

\[
c_i j-a_i\kappa(j)=b_i j-a_i\pi(j)\in K'.
\]

Ist \(h\in H\) und \(\kappa(h)\in J\), so liegt \(a_i\kappa(h)\in K'\) und damit \(c_i h\in K'\cap Z\). Also ist \(h=0\). Es folgt die Injektivität

\[
\boxed{H\longrightarrow F^r/J,\quad h\longmapsto[\kappa(h)].}\tag{KJ}
\]

Das ist stärker als die bloße Injektivität von κ auf H. Es benutzt die vollständigen Brent-Ausgaben und die Θ-Trennung, nicht bloß eine skalare Ableitungsrelation. Die Herleitung von KJ selbst ist charakteristikfrei.

**hergeleitet (Prosa)** — Für \(h=q_z\eta\in H\) ist in Charakteristik zwei

\[
\nabla h=q_z\eta'+\kappa(h),
\tag{9}
\]

weil \(q_z'=-p\) und \(2=0\); ohne diese Charakteristikannahme steht vor κ ein Minuszeichen. Für \(h\in\mathcal M\cap H\) liegt \(\nabla h\in\mathcal M\) nach H1. Daher ist

\[
\mathcal M\cap H\longrightarrow \mathcal M/(\mathcal M\cap J),\qquad h\longmapsto[\nabla h]
\tag{10}
\]

F-linear (der Leibniz-Zusatz liegt in \(\mathcal M\cap J\)) und injektiv (KJ). Insbesondere

\[
r_H\le\dim\bigl(\mathcal M/(\mathcal M\cap J)\bigr)\le r_w-r_H.
\tag{11}
\]

Weil \(\mathcal M\subset HP_2\), ist \(r_w-r_H\le L-n\); damit folgt \(r_w\le2(L-n)\). Schon dies schneidet die alte DK-Ecke ab: dort ist \(L=n\), so dass \(\mathcal M=0\) sein müsste. Die spätere quadratische Rückkehr liefert eine stärkere homogene Abrechnung als dieses erste Abschneiden.

### 2.3 Kettenschranken und gemeinsame Auswertung mit den tiefen ψ-Bildern

**hergeleitet (Prosa)** — Setze \(\alpha=N_0-\dim(E_0\cap W)\). Wegen \(E_0\subset E\subset H\) ist \(0\le\alpha\le N-t\le v\). Für \(f\in E_0\cap W\) liegen \(a_i f\in H\) und daher \(a_i^2 f\in J\). Weil \(E_0\subset J\), ergibt die Darstellung (8) von \(\mathcal Q_0\)

\[
\dim\bigl(\mathcal Q_0/(\mathcal Q_0\cap J)\bigr)\le2\alpha.
\tag{12}
\]

Aus (10), (12) folgt die zentrale Kappe

\[
\boxed{r_H\le2\alpha.}\tag{H2}
\]

Diese bezahlt den Rückkehrteil durch die äußere Kette, statt ausschließlich durch den Raum \(\psi(H)\cap U\). Ferner gilt \(r_H\le L-n\) und \(r_w\le L-n+2\alpha\). Für f aus dem Unterraum von \(E_0\cap W\), auf dem zusätzlich \(a_i f\in W\), liegt \(a_i^2 f\in H\). Dieser Unterraum hat Kodimension höchstens \(\alpha+v\) in E₀, daher \(\dim(\mathcal Q_0/(\mathcal Q_0\cap H))\le2\alpha+2v\), und somit auch \(r_w\le4\alpha+2v\). Keine dieser Abschätzungen addiert Ränge von Projektionen, deren Unabhängigkeit nicht kontrolliert wäre.

**übernommen (Quelle)** — DK4 und DK5 liefern bei beliebigem d_Y,g die Zeilen

\[
\dim(H\cap F^\Omega)\le\ell_0+\dim(\psi(H)\cap U),
\quad
\dim(\psi(H)\cap U)\le B-3t+3v+3R+6\nu,
\]

mit der alternativen letzten rechten Seite \(B-3t+3v+6R+3\nu\). Dabei ist \(\ell_0=g+d_\Omega+q-u=\dim O_Y\), nicht die GA-Größe η. Die drei tiefen ψ-Bilder stammen aus \(c_1h,c_2h,(a_1c_2+a_2c_1)h\) auf einem gemeinsamen Unterraum. DK5 rechnet sie bereits modulo U gemeinsam ab.

**hergeleitet (Prosa)** — Weil \(\mathcal M\subset U\subset F^\Omega\), kann man diese Kappen mit H2 auf **demselben** Rückkehrteil kombinieren:

\[
\begin{aligned}
r_H\le\min\{&2\alpha,L-n,\ell_0+B-3t+3v+3R+6\nu,\\
&\ell_0+B-3t+3v+6R+3\nu\}.
\end{aligned}
\tag{H3}
\]

Dabei wird keine Disjunktheit zwischen \(w(\mathscr D_0)\cap H\) und einem ψ-Bild postuliert. Dies ist die direkte gemeinsame Auswertung des κ-Tests, des DK1-Hasse-Lifts und der tiefen DK5-Abrechnung aus dem Auftrag. Für die endgültige Zeile genügt sogar H2; die alten DK5-Zeilen können in der vollen Relaxation erhalten bleiben. Das ist wichtig für die Einfachheit des späteren Duals.

### 2.4 Hasse-Ordnung vier: was sie zusätzlich liefert und was nicht

**hergeleitet (Prosa)** — Aus (4) folgt für jede Hasse-Ordnung j≥2 die Identität

\[
\sum A_i(z)^2\phi_i^{[j]}+\sum B_i^2\phi_i^{[j-2]}=0.
\]

Für j=4 ergibt sich deshalb, wiederum global dank (5),

\[
\nabla^{[2]} w(f):=D^{-1}(Dw(f))^{[2]}=\sum a_i^2q_z\xi_i^{[4]}\in\mathcal Q_0.
\tag{13}
\]

Das ist eine zusätzliche Zugehörigkeit zum **Auswertungsraum**, aber noch keine Stabilität von \(\mathcal M\) unter \(\nabla^{[2]}\). Denn die Eingaben \(\xi_i^{[2]}\) erfüllen im Allgemeinen nicht mehr (4), sondern die Gleichung (6) mit dem zweiten Fehler als rechter Seite. Insbesondere darf man sie nicht einfach als neues Element von \(\mathscr D_0\) behandeln.

**hergeleitet (Prosa)** — Aus dem quadratischen Rohpolynom \(Dq_z\) ergibt sich für \(h=q_z\eta\in H\) bei \(2=0\) auch

\[
\nabla^{[2]}h=q_z\eta^{[2]}+\kappa(q_z\eta^{[1]})+b_0\pi(h).
\tag{14}
\]

Die erste Ableitung der Eingabe η muss jedoch nicht in einem konstanten Eingangssystem für H liegen; man darf insbesondere \(q_z\eta^{[1]}\in H\) nicht voraussetzen. Weiter ist die iterierte gewöhnliche Verbindung \(\nabla^2\) in Charakteristik zwei null, was kein Ersatz für (13) ist. Somit liefert der Viererlift zwar (13), aber aus (13)–(14) allein keine weitere unabhängige Quotientenrichtung. Die erfolgreiche zweite Abrechnung im folgenden Abschnitt benutzt stattdessen quadratische Rückkehr innerhalb des schon gesicherten Raums \(\mathcal Q_0\).

## 3. Quadratische Rückkehr und Aufhebung des zweiten Fehlerrangs

### 3.1 Der Rückkehrunterraum

**hergeleitet (Prosa)** — Die gesamte Rechnung bleibt in Charakteristik zwei. Die Diagonalauswertung

\[
E_0^3\to\mathcal Q_0,\quad(f_i)\mapsto\sum a_i^2 f_i
\]

hat \(\mathscr D_0\) in ihrem Kern. Es folgt

\[
\dim\mathcal Q_0\le3N_0-k.
\tag{15}
\]

Wegen (8) liegen \(\mathcal M\) und \(E_0\) beide in \(\mathcal Q_0\); wegen \(E_0\subset H\) liegt E₀ im Schnitt \(\mathcal Q_0\cap H\). Die Summe \((\mathcal Q_0\cap H)+\mathcal M\) hat Dimension \(\dim(\mathcal Q_0\cap H)+r_w-r_H\), höchstens \(\dim\mathcal Q_0\). Deshalb

\[
\dim((\mathcal Q_0\cap H)/E_0)\le\dim\mathcal Q_0-N_0-r_w+r_H.
\tag{16}
\]

Gerade der Term \(-r_w+r_H\) ist der entscheidende Unterschied gegenüber einer isolierten Rangschranke für die quadratische Auswertung.

**hergeleitet (Prosa)** — Wähle einen festen Index \(i\in\{1,2\}\) und definiere

\[
F_i=\{f\in E_0\cap W:a_if\in W\},\qquad
M_i=\{f\in F_i:a_i^2 f\in E_0\}.
\]

Weil \(a_i(E_0\cap W)\subset H\), kostet die zusätzliche Bedingung \(a_i f\in W\) höchstens v Dimensionen, also \(\dim F_i\ge N_0-\alpha-v\). Für jedes \(f\in F_i\) ist \(a_i^2 f\in\mathcal Q_0\cap H\). Die lineare Abbildung \(F_i\to(\mathcal Q_0\cap H)/E_0\) mit \(f\mapsto[a_i^2 f]\) hat exakt \(M_i\) als Kern. Einsetzen von (16), (15) gibt

\[
\begin{aligned}
\dim M_i&\ge N_0-\alpha-v-(\dim\mathcal Q_0-N_0-r_w+r_H)\\
&\ge k-N_0-\alpha-v+r_w-r_H.
\end{aligned}
\tag{17}
\]

Auch wenn eine rechte Seite negativ ist, bleibt die Rang-Nullitäts-Abschätzung gültig. Es wird nicht angenommen, dass Rückkehrunterräume für unterschiedliche i disjunkt sind; ein einziger Index genügt.

### 3.2 Rückkehr erzeugt wirkliche Diagonalrelationen mit zweitem Fehler

**hergeleitet (Prosa)** — Für \(f\in M_i\) bilde das Tripel \(F(f)\) mit Komponente 0 gleich \(a_i^2 f\), Komponente i gleich f und der anderen Komponente null. Alle drei Komponenten liegen in E₀. Da \(2=0\), gilt die Diagonalrelation \(\sum a_j^2 F(f)_j=0\), und die beiden ersten Fehlerbedingungen von (2) sind erfüllt. Die zugehörige Syzygie \(j(F(f))\) liegt in \(J^3_0\). Auf Ω verschwindet \(u_B(j(F(f)))\), weil die E₀-Liftgleichungen die Ausdrücke \(\pi(a_j F(f)_j)\) zu \(b_j F(f)_j\) machen und dann die beiden Summen in \(u_B\) gleich sind.

**hergeleitet (Prosa)** — Wir erzwingen zusätzlich \(u_B(j(F(f)))|_Y=0\). Das kostet höchstens \(q_Y\), da die lineare Abbildung auf \(M_i\) durch die globale Syzygienabbildung in \(J^3_0\) und deren Y-Fehlerbild faktorisiert. Sei \(M_i^0\) der so erhaltene Unterraum, \(\dim M_i^0\ge\dim M_i-q_Y\). Für \(f\in M_i^0\) ist jetzt tatsächlich \(F(f)\in\mathscr D_0\), nicht bloß eine nackte Relation in der quadratischen Auswertung. Nach (3) gilt

\[
w(F(f))|_\Omega=(b_0^2a_i^2+b_i^2)f|_\Omega=c_i^2 f|_\Omega.
\]

Auf Y ist sowohl der zweite Fehler als auch \(c_i^2 f\) null, also ist die Gleichung global. Die Multiplikation mit \(c_i^2\) ist auf H injektiv (Abschnitt 1.1). Folglich

\[
r_w\ge\dim M_i^0\ge\dim M_i-q_Y.
\tag{18}
\]

**hergeleitet (Prosa)** — Kombiniere nun (17) und (18). Die Größe \(r_w\) steht auf beiden Seiten derselben Rechnung und hebt sich weg:

\[
 r_w\ge k-N_0-\alpha-v+r_w-r_H-q_Y
\quad\Longrightarrow\quad
\boxed{k\le N_0+\alpha+v+q_Y+r_H.}\tag{19}
\]

Mit H2 folgt

\[
\boxed{\dim\mathscr D_0\le N_0+3\alpha+v+q_Y.}\tag{RET0}
\]

Dies ist der eigentliche neue Schritt. Der bloße Ansatz aus DK1, \(k\le N_0+r_w\) (Normalenprojektion plus Rang-Nullität), würde den zusätzlichen zweiten Fehler nur positiv aufschlagen. Hier bezahlt er selbst einen Teil der quadratischen Rückkehr, und die anschließende Injektivität von \(f\mapsto c_i^2f\) zwingt die Aufhebung. RET0 verwendet keine rank-three-Aussage für \(\ker w\); diese war für DK wichtig und bleibt gültig, ist aber für die neue Zeile nicht mehr der ausschlaggebende Engpass.

### 3.3 Der Übergang zurück zu \(\mathscr D\): gemeinsames Fehlerbudget

**übernommen (Quelle)** — Setze \(r_i=\operatorname{rk}(u_i|_E)\), \(r_i^\Omega=\operatorname{rk}(u_i|_E\text{ nach Ω})\). Aus dem guten Rahmen folgen \(r_i\le R\) und \(r_i-r_i^\Omega\le\nu\). DK2/Opus kontrollieren den Übergang von \(\mathscr D\) zu \(\mathscr D_0\) durch die Komponentenprojektionen: Komponente 0 kostet höchstens \(a_*\); Komponente i liegt bereits im Nullraum des Ω-Fehlers \(u_i\) und kostet daher höchstens \(a_*-r_i^\Omega\). Zusammen

\[
\delta_T-k\le 3a_*-r_1^\Omega-r_2^\Omega.
\tag{20}
\]

**hergeleitet (Prosa)** — Wir schärfen die Fehlerkosten unter Nutzung von EE. Sei \(I_i=u_i(E)\), \(A_{12}=\{(u_1(f),u_2(f)):f\in E\}\); dann \(\dim A_{12}=a_*\), \(\dim(I_1\cap I_2)=r_1+r_2-EE\). Wähle nichtnullige Koeffizienten \(\lambda_1,\lambda_2\) einer Richtung, deren Rang auf E höchstens R ist (R ist der Maximalrang im generischen Rahmen; gegebenenfalls konstante Erweiterung wie in DK). Die lineare Abbildung

\[
A_{12}\to F^r,\quad(x,y)\mapsto\lambda_1 x+\lambda_2 y
\]

hat Rang höchstens R, und ihr Kern projiziert injektiv in \(I_1\cap I_2\), weil \(\lambda_1,\lambda_2\ne0\). Somit

\[
a_*\le R+r_1+r_2-EE.
\tag{21}
\]

Zusammen mit der alten einfachen Kappe \(a_*\le r_1+r_2\) erhält man

\[
\begin{aligned}
2a_*-r_1^\Omega-r_2^\Omega
&\le\min\{4R,2R+2\nu,4R-2EE+2\nu\}.
\end{aligned}
\tag{22}
\]

Für die letzte Kappe: \(2a_*-r_1^\Omega-r_2^\Omega\le2R+r_1+r_2-2EE+2\nu\le4R-2EE+2\nu\). Insbesondere ist diese rechte Seite nicht negativ, da \(EE\le2R\). Diese Korrektur zählt den gemeinsamen Fehlerraum und die Zahl der ausgeschlossenen Eingabedimensionen nicht als voneinander unabhängig.

**hergeleitet (Prosa)** — Setze RET0 in (20) ein, nutze \(N_0=N-a_*\) und (22):

\[
\begin{aligned}
\delta_T&\le N+3\alpha+v+q_Y+2a_*-r_1^\Omega-r_2^\Omega\\
&\le N+3\alpha+v+q_Y+4R-2EE+2\nu.
\end{aligned}
\]

Wegen \(\alpha\le N-t\le v\) folgen RET-c und RET-v wie in §0. Die ersten beiden Alternativen in (22) ergeben zusätzlich RET-c mit \(4R\) oder \(2R+2\nu\) statt \(4R-2EE+2\nu\). Alle Zeilen sind homogen. Es werden weder \(g=d_Y=0\) noch \(v=0\), \(R=0\) oder \(\nu=0\) vorausgesetzt.

**hergeleitet (Prosa)** — Eine weitere, nicht für das Hauptdual benötigte Abschätzung ergibt sich aus dem Normalenrang: DK4 auf \(E_0\cap F^\Omega\) (ψ=0, κ injektiv) liefert \(\dim(E_0\cap F^\Omega)\le\ell_0\). Also ist \(\dim(E_0\cap\mathcal M)\le\ell_0\). Wegen \(E_0+\mathcal M\subset\mathcal Q_0\) und (15) folgt \(k+r_w\le2N_0+\ell_0\). Andererseits gibt der korrigierte Normalentest \(k\le N_0+r_w\). Addition liefert \(2k\le3N_0+\ell_0\), und mit (20)

\[
2\delta_T\le3N+\ell_0+3a_*-2r_1^\Omega-2r_2^\Omega
\le3N+\ell_0+\min\{2R+4\nu,5R-3EE+4\nu\}.
\tag{SQ}
\]

Die zweite Kappe benutzt (21); die erste nur \(a_*\le r_1+r_2\). SQ ist ein unabhängiger gemeinsamer Verpackungstest. RET-v liefert bereits den stärkeren hier benötigten Steigungsschnitt; SQ wird für dessen Zertifikat nicht vorausgesetzt.

## 4. Verwertung: kurzes rationales Zertifikat ohne altes DK-Dual

**übernommen (Quelle)** — Wir übernehmen die GA-Größen und die dortigen Zeilen als Eingänge. Alle folgenden Gleichungen sind Dimensionsgleichungen oder reelle Ungleichungen, nicht Gleichungen im Rahmenkörper. Insbesondere die Faktoren 2, 5 und 78 in diesem Abschnitt sind auch für Körper der Charakteristik zwei ganzzahlige Gewichte. Mit \(a''_S\) wie GA (`aS` im Code), \(D_S\) der Paarraumdimension, \(\ell_0=g+d_\Omega+q-u\), \(\ell=g+d+q-u\) gilt \(0\le\ell_0\le\ell\), \(q_Y\le\ell_0\), \(q\le g+d\), \(D_S\le u+d+q\), \(u_S+\nu\le d+q\), \(R\le a''_S\). Ferner

\[
\begin{aligned}
&6N\le L+q_Y+3e_\Omega+\delta_T &&\text{(LPQ)},\\
&L\le n+5v,\quad e_\Omega\le EE\le2R,\\
&B+R+\nu\le2g+4d &&\text{(Q19)},\\
&2s+B+R+2a''_S\le3D_S+u_S+3\nu &&\text{(N0)},\\
&x=v+g+2d+2e+h^*,\\
&5s=3m-8x+10g+15d+15e+5h^* &&\text{(DIM1, DIM2)},\\
&n=s+v,\qquad x=5r-24m.
\end{aligned}
\]

**hergeleitet (Prosa)** — LPQ und RET-v geben zunächst

\[
5N\le L+2q_Y+3e_\Omega+4v+4R-2EE+2\nu.
\]

Setze \(3e_\Omega-2EE\le EE\le2R\), \(L\le n+5v\) und \(q_Y\le\ell\) ein. Wegen \(N=n-B\) folgt

\[
4n\le5B+9v+2\ell+6R+2\nu.\tag{A}
\]

Aus N0 mit \(R\le a''_S\) und den Paarraumkappen folgt

\[
\begin{aligned}
2s+B+2R+a''_S&\le3D_S+u_S+3\nu\\
&\le3u+4d+4q+2\nu\\
&=3g+7d+7q-3\ell+2\nu\\
&\le10g+14d-3\ell+2\nu.
\end{aligned}
\tag{B}
\]

Addition von (A) und (B) mit Umstellen gibt

\[
4n+2s+a''_S+\ell\le4B+4R+9v+10g+14d+4\nu
\le9v+18g+30d,
\]

wobei die letzte Kappe Q19 ist. Mit \(n=s+v\) ergibt sich \(6s+a''_S+\ell\le5v+18g+30d\). Multipliziere diese Zeile mit 5 und ersetze \(5s\) mittels DIM2, anschließend \(g+2d\) mittels DIM1. Ergebnis:

\[
\boxed{78x\ge18m+5v+150e+60h^*+5a''_S+5\ell.}\tag{Z63}
\]

Da alle Zusatzgrößen nichtnegativ sind, gilt \(x\ge3m/13\), also mit \(x=5r-24m\) gerade \(13r\ge63m\). Der Beweisweg verwendet weder die frühere DK-Zeile noch R43 als Eingang für dieses Dual. Die GA-Paarraumzeile N0 ist allerdings wesentlich in dieser Kombination. Damit ist klar, welche übernommene Theorie für den neuen Steigungswert tatsächlich benötigt wird.

## 5. Exaktes LP und verbleibende Ecke

**hergeleitet (Prosa)** — Anhang A enthält das vollständige ausführbare Modell und die rationalen Rekonstruktionsroutinen aus GA Anhang A (identisch zum bisherigen DK-Code, bis auf Kommentare und die neue Testliste). Es wurden keine vorhandenen Ungleichungen entfernt. Das alte DK-Blob wurde zusätzlich gegen die vorhandene lokale Kopie durch `git hash-object` abgeglichen. Der Optimierer HiGHS wählt lediglich Stützen; danach werden sowohl primal als auch dual ausschließlich rational rekonstruiert und sämtliche Nebenbedingungen, Vorzeichen und die Gleichheit der Werte exakt geprüft. Z63 wird zusätzlich durch eine explizite ganzzahlige Zeilenkombination ohne Optimierer geprüft.

| Eingabe | x/m exakt | r/m exakt |
|---|---:|---:|
| GA `all` | 27/122 | 591/122 |
| GA + DK-a,b,c,d | 63/278 | 1347/278 |
| GA + DK-a,b,c,d + H1-Kappen DKII-a,b | 387/1702 | 8247/1702 |
| GA + RET-c allein | 3/13 | 63/13 |
| GA + RET-v allein | 3/13 | 63/13 |
| GA + sämtliche vorgenannten DK-, H1- und RET-Zeilen | 3/13 | 63/13 |
| GA `odd`, unverändert | 6/25 | 606/125 |

**hergeleitet (Prosa)** — Die Zwischenzeilen DKII-a,b im Code ergeben sich aus dem alten DK2, also \(\delta_T\le N+2a_*-r_1^\Omega-r_2^\Omega+r_w\), mit \(r_w\le2(L-n)\) aus (11) und den alten Fehlerkosten \(4R\) beziehungsweise \(2R+2\nu\) aus (22). Sie lauten entsprechend \(\delta_T\le N+2(L-n)+4R\) und \(\delta_T\le N+2(L-n)+2R+2\nu\). Die Tabelle trennt den ersten Ableitungsgewinn von der späteren Rückkehrrechnung.

**hergeleitet (Prosa)** — Ein exaktes Dualzertifikat für RET-v allein ist folgendes (GA-Codeorientierung, Gleichungen addieren, linke Seiten der Ungleichungen ≤0 mit angegebenen Gewichten subtrahieren, nichtnegative Restgrößen addieren):

| Gleichung | Gewicht |
|---|---:|
| DIM1 | 30 |
| DIM2 | 6 |
| n=s+v | 20 |
| ell0 | −10 |
| ell | −5 |

| Ungleichung | abzuziehendes Gewicht |
|---|---:|
| EE-2R | 5 |
| B+R-eps-sig | 20 |
| eps-g-2d | 20 |
| nu+sig-g-2d | 20 |
| dO-d | 10 |
| q-g-d | 35 |
| us+nu-d-q | 5 |
| DS-u-d-q | 15 |
| R-aS | 5 |
| N0 | 5 |
| qY-ell0 | 10 |
| L-n-5v | 5 |
| eO-EE | 15 |
| LPQ | 5 |
| RET-v | 5 |

**hergeleitet (Prosa)** — Der Nenner des normalisierten Duals ist 78. Nichtnegative Restgewichte sind \(5v+150e+60h^*+5a''_S+5\ell\). Die rechte Seite beträgt \(18m\). Dies ist genau Z63; die Gleichheit der Koeffizienten wird im Anhang noch einmal programmatisch mit ganzzahligen/rationalen Matrizen geprüft.

**hergeleitet (Prosa)** — Ein scharfer primaler LP-Punkt (Skalierung m=26) für beide RET-Fassungen ist:

| Größe | Wert |
|---|---:|
| m, r, x | 26, 126, 6 |
| v,g,d,e,h* | 0,0,3,0,0 |
| n,s,L | 15,15,15 |
| t,N,B,δ_T | 3,3,12,3 |
| R,EE,ν,e_Ω,q_Y | 0,0,0,0,0 |
| ε,σ,κ (GA-Zahl) | 6,6,6 |
| u,u_S,d_Ω,q | 6,6,3,3 |
| D_S,a''_S,a_U | 12,0,3 |
| t_λ,p (GA-Zahl) | 3,3 |
| ell0,ell | 0,0 |

Nicht aufgeführte LP-Koordinaten sind null. Der Punkt erfüllt auch alle alten DK-Zeilen und die H1-Zeilen. Die Hauptzeilen sind scharf: LPQ lautet \(6\cdot3=15+3\), RET-v lautet \(3=3\), Z63 lautet \(78\cdot6=18\cdot26\). Damit ist der Optimalwert des erweiterten homogenen LP durch einen rationalen zulässigen Punkt nach oben und Z63 nach unten exakt zertifiziert. Der Punkt ist **kein** tatsächliches Verfahren und kein geometrisch realisiertes Defektprofil. Insbesondere ist \(v=0,s>0\) für ein nichttriviales endliches H bereits mit dem Wachstum aus K35a unvereinbar. Das homogene LP darf trotzdem solche Grenzrichtungen besitzen.

## 6. Alte Ecke, voller Brent-Test und neue Restlücke

### 6.1 Die im Auftrag verlangte Gegenprobe

**übernommen (Quelle)** — An der alten DK-Ecke auf Skala m=278: \(L=n=162\), \(N=t=36\), \(B=126\), \(R=\nu=v=\ell_0=q_Y=0\), \(\delta_T=54\). Das erste Fehlerbudget verschwindet, daher \(E_0=E\) und \(\mathscr D_0=\mathscr D\) in einer hypothetischen Realisierung des Grenzregimes. Die Differenz \(\delta_T-N=18\) müsste über den zweiten Fehlerraum bezahlt werden; dies war der Ausgangspunkt der Restlücke von DK §7.

**hergeleitet (Prosa)** — Die alte Ecke ist durch RET-v und auch unmittelbar durch die neue Ableitungsrechnung abgeschnitten: Wegen \(L=n\) liegt \(\mathcal M\subset H\), wegen H1 ist \(\nabla\mathcal M\subset\mathcal M\subset J\). Für jeden h in \(\mathcal M\) ergibt (9) also \(\kappa(h)\in J\); KJ erzwingt h=0. Somit verschwindet \(\mathcal M\). Der korrigierte Normalentest aus §1.3 liefert dann \(\delta_T\le N=36\), in Widerspruch zum erforderlichen Wert 54. RET-v liefert direkt dasselbe Resultat und quantifiziert es extensiv, ohne vorauszusetzen, dass die Kette exakt flach ist.

**hergeleitet (Prosa)** — Der volle Brent-Test für ein hypothetisches lokales Modell dieses Typs ist daher präzise: Ein nichtnulliges zurückkehrendes h, dessen Ableitung ebenfalls in \(\mathcal M\subset H\) liegt, hätte \(c_i h-a_i\kappa(h)\in K'\) und zugleich \(a_i\kappa(h)\in K'\). Somit läge \(c_i h\in Z\cap K'=0\), obwohl c-Paar-Injektivität \(h\ne0\) ausschließt. Dieser Widerspruch braucht sowohl die Null-/Ausgabeidentitäten (Br) als auch die Θ-Trennung und die Konstanz des Eingaberaums für H1. Ein bloßes lokales Modell, das nur ausgewertete quadratische Nullrelationen und deren Normalenform erfüllt, muss diese vollständigen Brent-Bedingungen oder die bewegte Rahmenbedingung verletzen, sobald es die alte Ecke mit nichttrivialem \(w(\mathscr D_0)\subset H\) realisieren möchte.

**offen** — Die bedingte Gegenmodellaufgabe des Auftrags wird damit nicht ausgelöst: Es ist ein extensiver Ausschluss der alten Ecke vorhanden. Es wurde kein weiteres rein lokales Scheinmodell konstruiert und keine echte Faktorsuche durchgeführt. Das frühere lokale Modell aus DK §8 bleibt eine Illustration dafür, warum eine Quadratik-/Normalenrechnung allein ohne vollen Brent-Ausgabekern nicht genügt; es wird hier nicht als Gegenverfahren übernommen.

### 6.2 Was nach RET-v noch fehlt

**hergeleitet (Prosa)** — Am neuen LP-Punkt ist ebenfalls \(R=\nu=v=q_Y=0\), \(\alpha=0\), \(L=n\). Der ganze zweite Fehlerraum muss dort im Grenzregime bereits verschwinden; der neue Engpass ist \(\delta_T=N\) im normalentragenden Kern, nicht \(\operatorname{rk}w\). V-Q1s Rang-drei-Kappe gilt nach §1.3 vollständig für \(\ker w\), liefert aber homogen nur \(\dim\ker w\le N_0\). Die affine Verbesserung um 2 ist nicht extensiv: Bei Skalierung des LP-Punkts beliebig hoch bleibt das Verhältnis unverändert. V-K1s alte Kettenrechnung allein stößt weiterhin auf das Problem, dass obere Wachstumsabschätzungen keine extensive untere Grenze für v erzwingen.

**offen** — Für \(606/125\) über jedem Körper muss eine zusätzliche extensive Information insbesondere die neue Richtung mit \(N=t\), \(w=0\), \(\delta_T=N\) ausschließen oder über andere Kopplungsgrößen verteuern. Ein Ansatz dafür ist, die drei Komponentenprojektionen des normalentragenden Kerns zugleich mit ihren Multiplikationen und den vollen Brent-Ausgabeidentitäten zu koppeln. Bloße getrennte Injektivität jeder Projektion reicht nicht. Insbesondere behaupten wir nicht, dass die allgemeine Kappe \(\delta_T\le N\) oder \(\delta_T\le d\) jetzt vorliegt, obwohl beide hypothetischen Zeilen in GA denselben Steigungswert liefern. Die Rückkehrzeile ist eine andere, schwächere, aber für das konkrete Dual hinreichende Aussage. Die Charakteristik-zwei-Lücke zum ungeraden Wert ist verkleinert, nicht vollständig beseitigt.

## 7. Lesestand, Abgrenzung und Prüfbedarf

**übernommen (Quelle)** — Positivliste am fixierten Commit; die Blobs dienen der reproduzierbaren Identifikation. DK wurde vollständig in den einschlägigen Teilen einschließlich Anhängen gelesen; GA nur in den verlangten Abschnitten (die lange historische Rohausgabe wurde nicht noch einmal vollständig reproduziert). Technisch lieferte der Connector die Dateien als ganze Inhalte; die Auswertung von GA blieb bei §0, §1.4, §2 und Anhang A. Der zusätzliche Bauplan wurde ausschließlich für die Fundstelle K35a geöffnet.

| Datei | Umfang | Blob |
|---|---|---|
| `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern-2.md` | ganz, zuerst | `5721dfd4d6cc28356caa26c62d0596c2f9bf3f35` |
| `CLAUDE.md` | ganz | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| `versuche/README.md` | ganz | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| `versuche/V-Q1-diagonalkern-rang-drei.md` | ganz | `0d1bbcd4139da6c8e54d14bd6955f206bdce358c` |
| `versuche/V-K1-koszul-kette-untere-schranke.md` | ganz | `1c2f5cdad0216d3f69a874498fb33dec4580fed4` |
| `erkundung/char2-allgemein/chatgpt-diagonalkern.md` | ganz | `ddfcede5f4d1b3de4813a3bbb5c1fe45addffdb8` |
| `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` | ganz, ausdrücklich freigegeben | `62b9b1231d70937a3c534fa8c24d550b8afff9d4` |
| `erkundung/char2-allgemein/chatgpt-kernungleichung.md` | ganz | `9e59c35d933c8ef5f51b64e11d6b3066d47d200e` |
| `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` | §0, §1.4, §2, Anhang A | `b17c4d415471db8a9a59327f01eabd33f6cbe950` |
| `erkundung/steigung-150-31/lean/bauplan-k52-m9.md` | optionale K35a-Fundstelle | `37749c98626f2317f5acb77e4f773b92093e5153` |

**hergeleitet (Prosa)** — Keine Datei der Sperrliste geöffnet; insbesondere keine andere Gegenlesung oder Prüferdatei, kein LOG/STATUS, keine Datei aus `pruefvermerke/`, keine Lage-/Begleitchat-Datei. Keine Lean-Implementierung, kein Commit/PR, keine Subagenten. Der einzige neue rechnerische Ansatz ist die Auswertung und exakte Zertifizierung der LP-Zeilen; die algebraischen Aussagen sind in Prosa hergeleitet. In einem explorativen Vorlauf wurde eine zwischenzeitliche, nicht im Hauptresultat verwendete Zwischenzeile falsch in LP-Koeffizienten übersetzt (n statt 2n); dieser Vorlauf wurde verworfen. Der nachstehende ausgeführte Code enthält ausschließlich die überprüfte Übersetzung der ausgewiesenen Zeilen. Alle im Ergebnistableau verwendeten Läufe sind im Anhang vollständig reproduziert.

**offen** — Für die Gegenlesung sind vor allem die Hinrichtung und Rückrichtung der konstanten Eingabebeschreibung (4)–(5), H1, KJ, die Quotientenlinearisierung (10), die gemeinsame Dimensionsrechnung (16)–(19) und die Fehlerkosten (21)–(22) zu kontrollieren. Die frühere DK-Korrektur ist übernommen; für die Rückkehrrechnung ist sie nicht allein entscheidend. Das LP ist exakt rational nachgerechnet, was die mathematische Gültigkeit seiner Eingänge nicht ersetzt. Eine formale oder unabhängige mathematische Gegenlesung steht aus. Die Arbeitsentscheidung war, nach Erreichen von 63/13 die tragende kurze Zeile RET-v und deren direktes Zertifikat in den Vordergrund zu stellen und die weitere Hasse-Ordnung vier nur so weit auszuwerten, wie sie ohne neue Annahmen trägt.

## Anhang A. Ausgeführter vollständiger Python-Code

**hergeleitet (Prosa)** — GA-Anhang-A-Modell und rationale Rekonstruktion unverändert aus DK übernommen, Treiber und expliziter Zertifikatstest neu. Ausführung mit Python, SymPy und SciPy. Alle neuen Zeilen sind in der Konvention `LHS <= 0` geschrieben; `dT=δ_T`, `n-B=N`, `h=h*`, `aS=a''_S`, `ell=ℓ`. Der unabhängige Test am Ende verifiziert Z63 durch direkte Addition der Matrixzeilen. Die folgenden Rohdaten sind die tatsächliche Ausgabe dieses Codes.

```python
from sympy import Matrix, Rational as Q, ilcm
from scipy.optimize import linprog
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell'.split()
def row(**kw):
    assert set(kw)<=set(V),kw
    return [Q(kw.get(k,0)) for k in V]
def model(char, extra=()):
    E=[]; A=[]
    def eq(name,b=0,**kw): E.append((name,row(**kw),Q(b)))
    def le(name,**kw): A.append((name,row(**kw),Q(0)))
    eq('DIM1',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
    eq('DIM2',3,s=5,x=8,g=-10,d=-15,e=-15,h=-5)
    eq('n=s+v',n=1,s=-1,v=-1)
    eq('ell0',ell0=1,g=-1,dO=-1,q=-1,u=1)
    eq('ell',ell=1,g=-1,d=-1,q=-1,u=1)
    le('s-t-B',s=1,t=-1,B=-1)
    le('2t-B-EE',t=2,B=-1,EE=-1)
    le('2t-B-2nu',t=2,B=-1,nu=-2)
    le('2t-B-2R',t=2,B=-1,R=-2)
    le('EE-d',EE=1,d=-1)
    le('EE-2R',EE=1,R=-2)
    le('R-EE',R=1,EE=-1)
    le('B+R-eps-sig',B=1,R=1,eps=-1,sig=-1)
    le('eps-g-2d',eps=1,g=-1,d=-2)
    le('nu+sig-g-2d',nu=1,sig=1,g=-1,d=-2)
    le('nu-eps',nu=1,eps=-1)
    le('t-s',t=1,s=-1)
    le('t+B-n',t=1,B=1,n=-1)
    le('B+R-n',B=1,R=1,n=-1)
    le('R-eps',R=1,eps=-1)
    le('R43',s=1,t=-1,kap=-3,nu=-4)
    le('kap-B',kap=1,B=-1)
    le('B-2t-kap',B=1,t=-2,kap=-1)
    le('kap+2t-B-EE',kap=1,t=2,B=-1,EE=-1)
    le('s-3g-6d',s=1,g=-3,d=-6)
    le('s-2pair',s=1,eps=-2,sig=-2)
    le('dO-d',dO=1,d=-1)
    le('q-g-d',q=1,g=-1,d=-1)
    le('us-u',us=1,u=-1)
    le('u-us-g',u=1,us=-1,g=-1)
    le('us+nu-d-q',us=1,nu=1,d=-1,q=-1)
    le('sig-us',sig=1,us=-1)
    le('eps-nu-us',eps=1,nu=-1,us=-1)
    le('sig-d-p',sig=1,d=-1,p=-1)
    le('sig-dO-p',sig=1,dO=-1,p=-1)
    le('p-q',p=1,q=-1)
    le('p-sig',p=1,sig=-1)
    le('aU-dO',aU=1,dO=-1)
    le('aU-us',aU=1,us=-1)
    le('d-aU-ell',d=1,aU=-1,ell=-1)
    le('p+aU-us',p=1,aU=1,us=-1)
    le('sig-p-aU',sig=1,p=-1,aU=-1)
    le('eps+sig-DS',eps=1,sig=1,DS=-1)
    le('DS-u-us-ell0',DS=1,u=-1,us=-1,ell0=-1)
    le('DS-u-d-q',DS=1,u=-1,d=-1,q=-1)
    le('u+us+qY-DS',u=1,us=1,qY=1,DS=-1)
    le('R-aS',R=1,aS=-1)
    le('aS-d',aS=1,d=-1)
    le('N0',s=2,B=1,R=1,aS=2,DS=-3,us=-1,nu=-3)
    le('nu-qY',nu=1,qY=-1)
    le('qY-ell0',qY=1,ell0=-1)
    le('Q20',qY=1,nu=-4,h=-1)
    le('Q24',qY=1,nu=-2,v=-1,h=-1)
    le('L-n-5v',L=1,n=-1,v=-5)
    le('n-L',n=1,L=-1)
    le('n-m',n=-2,x=-3,g=5,d=5,e=5)
    # dim S = (9m+x)/5-g = 3n-s? use m via DIM3: 9m=15n+9x-15g-15d-15e
    le('L-dimS',L=1,n=-3,x=-2,g=4,d=3,e=3)
    le('eO-EE',eO=1,EE=-1)
    le('eta-eO',eta=1,eO=-1)
    le('eta-2nu',eta=1,nu=-2)
    le('EE-eO-2nu',EE=1,eO=-1,nu=-2)
    le('2t-B-eO',t=2,B=-1,eO=-1)
    le('LPQ',n=6,B=-6,L=-1,qY=-1,eO=-3,dT=-1)
    le('new-kernel',n=6,B=-9,L=-1,h=-1,eta=-3,s=1)
    le('dT-h-v-B',dT=1,h=-1,v=-1,B=-1)
    le('dT-2v-B',dT=1,v=-2,B=-1)
    le('dT-2N',dT=1,n=-2,B=2)
    le('dT-2(N-t)-B',dT=1,n=-2,B=1,t=2)
    le('tl-dO-g',tl=1,dO=-1,g=-1)
    le('tl-q',tl=1,q=-1)
    le('eps-dO-tl',eps=1,dO=-1,tl=-1)
    if char=='odd':
        eq('dT=0',dT=1)
        le('sig-eps+nu',sig=1,eps=-1,nu=1)
        le('p-tl',p=1,tl=-1)
        le('global-pair',eps=1,sig=1,qY=1,dO=-2,q=-2)
        le('FPall',n=6,L=-1,dO=-12,q=-12,qY=5)
        le('FP6a',n=6,L=-1,dO=-12,tl=-12,h=-1,nu=2)
        le('FP6b',n=6,L=-1,dO=-12,tl=-6,p=-6,h=-1,nu=-4)
    for name,kw in extra: le(name,**kw)
    return E,A

def solve(char,extra=(),objective=None,verbose=True):
    E,A=model(char,extra); c=Matrix(row(x=1) if objective is None else row(**objective)); G=Matrix([r for _,r,_ in E]); H=Matrix([b for _,_,b in E]); M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A]);
    f=linprog(list(c),A_ub=M.tolist(),b_ub=list(b),A_eq=G.tolist(),b_eq=list(H),bounds=(0,None),method='highs')
    if not f.success: raise ValueError(f.message)
    J=[i for i,w in enumerate(f.x) if abs(w)>1e-8]; I=[i for i,w in enumerate(f.ineqlin.residual) if abs(w)<1e-8]
    K=G.col_join(M[I,:]); bb=H.col_join(b[I,:]); sol,pars=K[:,J].gauss_jordan_solve(bb); assert not pars
    z=Matrix.zeros(len(V),1)
    for i,w in zip(J,sol): z[i]=w
    assert G*z==H and all(w>=0 for w in z) and all(w>=0 for w in b-M*z)
    C=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
    weights=list(f.eqlin.marginals)+list(-f.ineqlin.marginals)+list(f.lower.marginals)
    J=[i for i,w in enumerate(weights) if abs(w)>1e-8]; sol,pars=C[:,J].gauss_jordan_solve(c); assert not pars
    w=Matrix.zeros(C.cols,1)
    for i,a in zip(J,sol): w[i]=a
    lam=w[:len(E),0]; y=w[len(E):len(E)+len(A),0]; rest=w[len(E)+len(A):,0]
    assert all(a>=0 for a in y) and all(a>=0 for a in rest) and C*w==c
    val=(c.T*z)[0]; assert (H.T*lam-b.T*y)[0]==val
    D=ilcm(*[a.q for a in w],1)
    if verbose:
        print(char, [name for name,_ in extra], 'objective=',val,'r/m=',(24+z[V.index('x')])/5)
        print('primal', {k:str(a) for k,a in zip(V,z) if a})
        print('tight', [name for (name,_,_),a in zip(A,b-M*z) if not a])
        print('dual denominator',D,'eq',{name:int(a*D) for (name,_,_),a in zip(E,lam) if a},'subtract',{name:int(a*D) for (name,_,_),a in zip(A,y) if a},'nonneg',{k:int(a*D) for k,a in zip(V,rest) if a})
    return val,z


if __name__=='__main__':
    DK=[('DK-a',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-7,nu=-6)),('DK-b',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-5,nu=-8)),('DK-c',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-10,nu=-3)),('DK-d',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-8,nu=-5))]
    diff=[('DKII-a',dict(dT=1,n=1,B=1,L=-2,R=-4)),('DKII-b',dict(dT=1,n=1,B=1,L=-2,R=-2,nu=-2))]
    ret=[('RET-c',dict(dT=1,n=-4,B=4,t=3,v=-1,qY=-1,R=-4,EE=2,nu=-2)),('RET-v',dict(dT=1,n=-1,B=1,v=-4,qY=-1,R=-4,EE=2,nu=-2))]
    for extra,target in [([],Q(27,122)),(DK,Q(63,278)),(DK+diff,Q(387,1702)),(ret[:1],Q(3,13)),(ret[1:],Q(3,13)),(DK+diff+ret,Q(3,13))]:
        val,z=solve('all',extra); assert val==target
    assert solve('odd')[0]==Q(6,25)
    E,A=model('all',ret[1:]); eqs={name:(Matrix(r),b) for name,r,b in E}; les={name:Matrix(r) for name,r,b in A}
    lam={'DIM1':30,'DIM2':6,'n=s+v':20,'ell0':-10,'ell':-5}
    y={'EE-2R':5,'B+R-eps-sig':20,'eps-g-2d':20,'nu+sig-g-2d':20,'dO-d':10,'q-g-d':35,'us+nu-d-q':5,'DS-u-d-q':15,'R-aS':5,'N0':5,'qY-ell0':10,'L-n-5v':5,'eO-EE':15,'LPQ':5,'RET-v':5}
    rest=dict(v=5,e=150,h=60,aS=5,ell=5)
    acc=Matrix.zeros(len(V),1); rhs=0
    for name,w in lam.items(): acc+=w*eqs[name][0]; rhs+=w*eqs[name][1]
    for name,w in y.items(): assert w>=0; acc-=w*les[name]
    assert acc+Matrix(row(**rest))==Matrix(row(x=78)) and rhs==18
    print('Independent certificate: 78*x >= 18 + 5*v + 150*e + 60*h + 5*aS + 5*ell')

```

## Anhang B. Vollständige Rohausgabe des neuen LP-Laufs

```text
all [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}
all ['DK-a', 'DK-b', 'DK-c', 'DK-d'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 80, 'ell0': -105} subtract {'s-t-B': 60, 'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 105, 'q-g-d': 245, 'us+nu-d-q': 110, 'DS-u-us-ell0': 85, 'DS-u-d-q': 30, 'u+us+qY-DS': 10, 'R-aS': 70, 'N0': 35, 'Q24': 10, 'L-n-5v': 40, 'eO-EE': 60, 'LPQ': 20, 'DK-b': 14, 'DK-c': 6} nonneg {'v': 30, 'e': 1070, 'h': 420}
all ['DK-a', 'DK-b', 'DK-c', 'DK-d', 'DKII-a', 'DKII-b'] objective= 387/1702 r/m= 8247/1702
primal {'x': '387/1702', 'v': '9/851', 'g': '33/1702', 'd': '84/851', 'n': '495/851', 's': '486/851', 't': '117/851', 'B': '369/851', 'eps': '369/1702', 'sig': '369/1702', 'dT': '216/851', 'kap': '135/851', 'u': '201/851', 'dO': '84/851', 'q': '201/1702', 'us': '369/1702', 'DS': '771/1702', 'L': '540/851', 'tl': '201/1702', 'p': '201/1702', 'aU': '84/851'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DK-a', 'DK-b', 'DK-c', 'DK-d', 'DKII-a', 'DKII-b']
dual denominator 10212 eq {'DIM1': 4020, 'DIM2': 774, 'n=s+v': 1680, 'ell0': -1935} subtract {'s-t-B': 900, 'EE-2R': 1260, 'B+R-eps-sig': 2655, 'eps-g-2d': 2655, 'nu+sig-g-2d': 2655, 'dO-d': 1935, 'q-g-d': 4515, 'us+nu-d-q': 1950, 'DS-u-us-ell0': 1635, 'DS-u-d-q': 630, 'u+us+qY-DS': 330, 'R-aS': 1290, 'N0': 645, 'Q20': 90, 'L-n-5v': 960, 'eO-EE': 1260, 'LPQ': 420, 'DK-b': 190, 'DK-d': 110, 'DKII-b': 120} nonneg {'e': 19650, 'h': 7800}
all ['RET-c'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-c']
dual denominator 286 eq {'DIM1': 110, 'DIM2': 22, 'n=s+v': 20, 'ell0': -25, 'ell': -20} subtract {'s-t-B': 60, 'EE-2R': 20, 'B+R-eps-sig': 85, 'eps-g-2d': 85, 'nu+sig-g-2d': 85, 'dO-d': 25, 'q-g-d': 105, 'DS-u-us-ell0': 25, 'DS-u-d-q': 60, 'u+us+qY-DS': 40, 'R-aS': 20, 'N0': 15, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'RET-c': 20} nonneg {'v': 10, 'g': 10, 'e': 550, 'h': 220, 'aS': 10, 'ell': 20}
all ['RET-v'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v']
dual denominator 78 eq {'DIM1': 30, 'DIM2': 6, 'n=s+v': 20, 'ell0': -10, 'ell': -5} subtract {'EE-2R': 5, 'B+R-eps-sig': 20, 'eps-g-2d': 20, 'nu+sig-g-2d': 20, 'dO-d': 10, 'q-g-d': 35, 'us+nu-d-q': 5, 'DS-u-d-q': 15, 'R-aS': 5, 'N0': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'RET-v': 5} nonneg {'v': 5, 'e': 150, 'h': 60, 'aS': 5, 'ell': 5}
all ['DK-a', 'DK-b', 'DK-c', 'DK-d', 'DKII-a', 'DKII-b', 'RET-c', 'RET-v'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'DKII-a', 'DKII-b', 'RET-c', 'RET-v']
dual denominator 78 eq {'DIM1': 30, 'DIM2': 6, 'n=s+v': 24, 'ell0': -15} subtract {'EE-2R': 6, 'B+R-eps-sig': 27, 'eps-g-2d': 27, 'nu+sig-g-2d': 27, 'dO-d': 15, 'q-g-d': 21, 'us-u': 6, 'us+nu-d-q': 2, 'DS-u-us-ell0': 15, 'DS-u-d-q': 4, 'u+us+qY-DS': 10, 'R-aS': 6, 'N0': 3, 'Q20': 2, 'L-n-5v': 6, 'eO-EE': 18, 'LPQ': 6, 'RET-v': 6} nonneg {'e': 150, 'h': 58}
odd [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
Independent certificate: 78*x >= 18 + 5*v + 150*e + 60*h + 5*aS + 5*ell

```
