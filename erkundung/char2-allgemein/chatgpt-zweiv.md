Außerhalb der Stufen, ungeprüft, kein Status.

# Zwei-v-Kappe: Y-Paartrennung, zweiter Scherwert und Polynommodul-Gegenprobe

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter Commit [`8b1cf6ee89f8b6d0639a08f01db5663243e162c4`](https://github.com/Justus42/matmul-rank-n2m/tree/8b1cf6ee89f8b6d0639a08f01db5663243e162c4). Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-zweiv.md`, Blob `85c62bd5630f346b21efdc0b3daa4a7294e7b188`, zuerst gelesen und am fixierten Commit abgeglichen. Dieser Bericht ist die einzige Abgabedatei; kein Schreibzugriff auf GitHub.

## 0. Urteil

**hergeleitet (Prosa)** — Die schwächere Zielkappe $\delta_T\le2v+h^*$ genügt im unveränderten GA-LP bereits für $125r\ge606m$. Dagegen reichen $\delta_T\le2v+B/2$ bzw. $\delta_T\le2v+B/3$ im GA-LP allein für $969/200$ bzw. $2859/590$, und beide ergeben zusammen mit den bisherigen DK- und RET-Zeilen weiterhin nur $63/13$. Alle Werte sind exakt rational primal-dual zertifiziert (Anhang A).

**hergeleitet (Prosa)** — In Charakteristik zwei ergeben sich zwei neue allgemeine Trennungsresultate: Die gepaarte rohe Y-Restriktion auf dem konstanten vollständig fehlerfreien Eingaberaum ist injektiv (YI). Zwei verschiedene Scherparameter erlauben daher eine gemeinsame Dimensionsrechnung für den fehlerfreien Diagonalkern und für Quadrat-Rückkehrer (ZV1–ZV3). Insbesondere verbessert sich die SQ-Kappe von DK2 zu

$$\boxed{2\delta_T\le3N+\min\{2R+4\nu,\;5R-3EE+4\nu\}.}\tag{SQY}$$

**hergeleitet (Prosa)** — Die neue Zeile liefert allein den früheren LP-Wert $1347/278$, zusammen mit RET weiterhin $63/13$. Sie ist eine echte neue Strukturinformation, aber kein neuer Steigungsgewinn gegenüber RET. Die Rechnung behandelt den Normalenkern gemeinsam mit beiden Y-Restriktionen; die einseitige Trägerbehauptung aus der Messung wird nicht ungeprüft verallgemeinert.

**hergeleitet (Prosa)** — Entscheidender neuer Test: Das volle symmetrische Quadratmodul `FullS(7)` hat in der reinen Ω-Rechnung $v=540$, $\delta_T=1134>1080=2v$. Es verletzt die vollständigen Brent-Ausgaben. Eine neue Y-Ergänzung `CopyY` mit unabhängigem festem Scherwert 1 erhält genau diese Dimensionen **am Spezialwert 1** und besteht den vollständigen polynomialen Brent-Lösbarkeitstest. Bei Scherwert 0 erhält man dagegen $n=N=v=792,s=0,\delta_T=252$. Generisch gilt $n=N=v=792$ und $s=0$; daher liegt kein Gegenverfahren zur bewegten Zielkappe vor. Dies ist ein konkreter Grund, weshalb eine Herleitung, die nur den festen Rahmen einschließlich der Brent-Identitäten benutzt, die gesuchte allgemeine Kappe nicht liefern kann. Die polynomialen Tests sind exakte GF(2)-Koeffizientenrechnungen, keine numerische Liste von ausgegebenen Gamma-Faktoren.

**offen** — Weder $\delta_T\le2v$ noch $\delta_T\le2v+h^*$ ist im generischen Rahmen allgemein hergeleitet. Auch die beiden B-Bruchteils-Kappen bleiben offen. Kein Anspruch auf $606/125$ über jedem Körper. Der bisherige Wert $63/13$ bleibt die verfügbare gemeinsame Prosaschranke. Die volle gemeinsame Abrechnung der tiefen, nicht separat liftbaren Diagonalrelationen modulo W ist die Restlücke. Die neue `CopyY`-Rechnung trennt einen tatsächlichen festen Brent-Lösbarkeitstest von einer generischen Realisierung; die zuerst erwogene Umgehung aller drei Messungshindernisse im generischen Rahmen ist nicht abgeschlossen.

## 1. Rahmen, frühere Zeilen und genaues Ziel

**übernommen (Quelle)** — Kürzel: AG = `antigravity-diagonalkern-messung.md`, KU = `chatgpt-kernungleichung.md`, DK = `chatgpt-diagonalkern.md`, RET = `chatgpt-diagonalkern-2.md`, OG = `opus-gegenlesung-diagonalkern.md`, OR = `opus-gegenlesung-ret.md`, GA = `quadratisch/chatgpt-grenzanalyse-steigung.md`, CC = `quadratisch/claudecode-606-char2.md`. Alle Räume wie dort im gemeinsamen bewegten SC/FE-Rahmen. Wir arbeiten in §§2–6 in Charakteristik zwei, über $F=F_0(z)$. Für Vergleiche zweier Scherwerte verwenden wir die gemeinsame rein transzendente Erweiterung $F_0(z,z')$ und denselben rohen Datensatz; keine Mischung der Profildimensionen verschiedener tatsächlich gewählter Rahmen.

**übernommen (Quelle)** — Rohkoeffizienten $A_i,B_i$, $D=A_0+zB_0$, $a_i=(A_i+zB_i)/D$, $b_i=B_i/D$, $c_i=b_i-a_i b_0$, $a_0=1$, $c_0=0$. Rechte konstante Eingabematrizen $p,q_{raw}$, $q_z=q_{raw}-zp$; $J=\operatorname{im}q_z$, $\pi(q_z\xi)=p\xi$. Die volle Brent-Ausgabe mit skalierter Ausgabe $\Gamma$ hat für jedes i die vier Identitäten

$$\Gamma(a_iq_z\xi)=\Gamma(b_ip\xi)=0,\qquad\Gamma(a_ip\xi)=\Gamma(b_iq_z\xi)=e_i\otimes\xi.\tag{Br}$$

**übernommen (Quelle)** — $K'=\ker\Gamma$, $S=JP_1\subset K'$, T7: $F^r=K'\oplus\bigoplus_i b_iJ$. Auf Y sind die $a_i$ konstant und $c_i=0$. Auf Ω haben die Rohformen Rang zwei. $H=\{f\in J:a_if\in J, i=1,2\}$, $W=\{f\in H:a_if\in H, i=1,2\}$, $V=H/W$, $n=\dim H,s=\dim W,v=\dim V$. $\kappa(f)=\pi(f)-b_0f$, $\psi(f)=\kappa(f)|_\Omega$ (Plus gleich Minus in Charakteristik zwei), $E=\ker(\psi|_H)$, $N=n-B$, $T=E\cap W$, $t=\dim T$. $u_i(f)=\pi(a_if)-a_i\pi(f)+c_if\in K'$; $\psi(a_if)=a_i\psi(f)+u_i(f)|_\Omega-c_if$. Globale Syzygien $J^3_0$, $\Theta(j)=\sum b_ij_i$ injektiv, $Z=\Theta(J^3_0)\subset F^\Omega$, $Z\cap K'=0$. Die c-Paar-Abbildung $(f,g)\mapsto c_1f+c_2g$ auf $H^2$ ist injektiv auch modulo $K'$. Insbesondere ist $c_i$ auf H injektiv für i=1,2. Dies ist ein Eingang aus DK/RET; die vier Br-Ausgaben liefern ihn unmittelbar über die Syzygie $(-a_1f-a_2g,f,g)$.

**übernommen (Quelle)** — Die von OG und OR kontrollierten Teile von DK und RET liefern die exakte Gestalt des Kerns des Dreieckszeugen:

$$\mathscr D=\{(f_0,f_1,f_2)\in E^3:\sum a_i^2 f_i=0,\ u_1(f_1)|_\Omega=u_2(f_2)|_\Omega=0,\ u_B(f_0,a_1f_1,a_2f_2)=0\}.\tag{D}$$

**hergeleitet (Prosa)** — Der Koszul-Anteil verschwindet, weil nach der Θ-Kopplung die gemischten Koeffizienten die Form $(a_2y,a_1y,y)$ annehmen und der zusätzliche erste Zeilenfehler $(c_1a_2+c_2a_1)y$ null ist. Die c-Paar-Injektivität liefert $a_iy=0$, K35a liefert $y=0$. K35a wird in RET §1.2 durch Ableiten der auf dem Träger verschwindenden linearen Relation und Trennung von Z und K′ abgesichert (nicht durch das fehlerhafte frühere π-Argument). Die Trägerargumentation in OG überträgt K35a auf Erweiterungen, auch für den späteren Wurzeltest. Damit ist $\delta_T=\dim\mathscr D$, nicht nur eine Nullität der nackten Diagonalauswertung.

**übernommen (Quelle)** — $w(f)=w_B(f_0,a_1f_1,a_2f_2)$ liegt in $S\cap U$, $U=K'\cap F^\Omega$, und $w(f)|_\Omega=\sum b_i^2 f_i|_\Omega$. Auf dem Kern von w gilt auf Ω punktweise $f=\gamma(a\times b)^{[2]}$. Der korrigierte Normalentest aus DK/OG/RET zeigt, dass jede einzelne Komponentenprojektion auf $\ker w$ injektiv ist: jede Komponentenrelation führt nach Quadratwurzeln auf eine Normalenrelation in $H^3$, deren Kern exakt $(h,a_1h,a_2h)$ mit $h\in W$ ist; K35a erzwingt die triviale Relation. Insbesondere $\dim(\ker w\cap E'^3)\le\dim E'$ für jeden Unterraum $E'\subset E$. Die nicht-homogene Verschärfung um 2 ist hier nicht der gesuchte extensive Gewinn.

## 2. LP-Kontrollpunkt

**hergeleitet (Prosa)** — Vollständiges GA-Modell aus Anhang A unverändert, normiert $m=1$. $x=5r-24m$. Die hypothetischen Zusatzzeilen wurden getrennt sowie gemeinsam mit DK und beiden RET-Zeilen eingesetzt. Der Optimierer liefert nur Stützen; danach werden primaler Punkt, duale Koeffizienten, Vorzeichen und Gleichheit der Werte mit SymPy Rational geprüft. Alle neuen Testläufe stehen im Anhang.

| Zusatzzeile | x/m (GA allein) | r/m (GA allein) | r/m (auch DK+RET) |
|---|---:|---:|---:|
| $\delta_T\le2v+h^*$ | 6/25 | 606/125 | 606/125 |
| $\delta_T\le2v+B/2$ | 9/40 | 969/200 | 63/13 |
| $\delta_T\le2v+B/3$ | 27/118 | 2859/590 | 63/13 |
| $\delta_T\le2v$ | 6/25 | 606/125 | 606/125 |
| SQY (hergeleitet, §3) | 63/278 | 1347/278 | 63/13 |

**hergeleitet (Prosa)** — Damit genügt die schwächere Zielkappe $2v+h^*$ vollauf. Sie ist nicht bloß eine unwesentliche Zwischenstufe. Für diese Kappe lautet ein ganzzahliges Dual (Codeorientierung GA): Addiere $9\mathrm{DIM1}+2\mathrm{DIM2}+10(n-s-v=0)$ und subtrahiere die folgenden linken Seiten der nichtpositiven Zeilen mit den angegebenen Gewichten:

| Zeile | Gewicht |
|---|---:|
| EE-2R | 6 |
| B+R-eps-sig | 12 |
| eps-g-2d | 10 |
| nu+sig-g-2d | 12 |
| q-g-d | 2 |
| eps-nu-us | 2 |
| DS-u-d-q | 2 |
| u+us+qY-DS | 2 |
| L-n-5v | 2 |
| eO-EE | 6 |
| LPQ | 2 |
| 2v+h | 2 |

**hergeleitet (Prosa)** — Die Koeffizientensumme ergibt $25x\ge6m+5v+5g+48e+17h^*+10\nu$. Das neue Ziel wäre also auch bei positivem $h^*$ für 606/125 ausreichend. Ein scharfer Punkt der Relaxation ist auf Skala m=125 gegeben durch $x=30,d=15,n=s=L=72,t=15,B=57,R=3,EE=6,\epsilon=\sigma=30,\kappa_{GA}=27,u=u_S=30,d_\Omega=q=15,D_S=60,a''_S=3,e_\Omega=6,t_\lambda=p_{GA}=a_U=15$, alle übrigen Größen null. Kein tatsächliches Verfahren.

**hergeleitet (Prosa)** — Dass beide B-Bruchteils-Kappen mit RET keinen Gewinn bringen, ist auch direkt am RET-Punkt (m=26, x=6, v=0, B=12, $\delta_T=3$) sichtbar: $3\le4\le6$. Der kritische Rest kann daher nicht mit einem bloßen Faktor 1/3 vor B entfernt werden. Die geforderte stärkste schwächere Kappe ist $2v+h^*$.

## 3. Neue allgemeine Y-Paartrennung

### 3.1 Das richtige Pendant zur Messungsobstruktion (i)

**übernommen (Quelle)** — Setze $E_0=E\cap\ker u_1\cap\ker u_2$, $a_*=N-N_0$, $N_0=\dim E_0$. DK §3.2 und OG liefern in Charakteristik zwei einen konstanten Eingaberaum $G_0$ mit $q_z(G_0\otimes F)=E_0$ und eine konstante Ω-Abbildung $\phi:G_0\to F_0^\Omega$ mit

$$p\xi=B_0\phi(\xi),\quad q_{raw}\xi=A_0\phi(\xi)\quad(\Omega).$$

**übernommen (Quelle)** — Für den eindeutigen Lift $q_z\eta_i=a_iq_z\xi$ gelten auf Ω $p\eta_i=B_i\phi(\xi), q_{raw}\eta_i=A_i\phi(\xi)$; auf Y gelten $p\eta_i=a_i p\xi$, $q_{raw}\eta_i=a_iq_{raw}\xi$. Diese konstante Systembeschreibung einschließlich der vollen Y-Fehlernullheit ist entscheidend. Wegen der c-Paar-Injektivität ist φ auf $G_0$ injektiv: aus φ=0 folgt $q_z\xi|_\Omega=0$, somit $c_1q_z\xi=0$ und $\xi=0$.

**hergeleitet (Prosa)** — Definiere die konstante gepaarte Y-Abbildung

$$\mathcal Y:G_0\longrightarrow F_0^Y\oplus F_0^Y,\qquad \xi\mapsto(p\xi|_Y,q_{raw}\xi|_Y).$$

Sie ist injektiv. Sei $\mathcal Y(\xi)=0$, und wähle den Lift $\eta_i$ für i=1. Auf Ω ist $b_iq_z\xi+\pi(q_z\eta_i)=0$. Auf Y verschwinden beide Terme ebenfalls, weil $q_z\xi|_Y=0$ und $p\eta_i|_Y=a_i p\xi|_Y=0$. Anwendung von Γ und (Br) ergibt $e_i\otimes\xi+e_0\otimes\eta_i=0$, also $\xi=0$. Somit

$$\boxed{\ker\mathcal Y=0.}\tag{YI}$$

**hergeleitet (Prosa)** — In jedem vollständig fehlerfreien Eingang gibt es folglich einen nichttrivialen rohen Y-Anteil. Das Argument trägt auch für rationale Eingaben, weil alle beteiligten Gleichungen linear sind. Es trägt bei einem einzigen voll verschwindenden gerichteten Fehler, wenn die betreffende Eingabe und ihr Lift auf Ω die oben stehenden Formeln erfüllen. AG (i) behauptet für seine spezielle Familie mehr, nämlich die Injektivität der Restriktion eines einzelnen bewegten Vektors. Allgemein darf man aus $q_z\xi|_Y=0$ nicht auf $p\xi|_Y=q_{raw}\xi|_Y=0$ schließen: $\xi$ kann von z abhängen, und außerdem kann der Y-Teil des ersten Fehlers ungleich null sein. YI vermeidet beide unbegründeten Schritte. Das gilt auch beim Vergleich mit $u_i(f)|_\Omega=0$ allein in (D).

### 3.2 Zwei Scherparameter: simultane Abrechnung des Normalenkerns

**übernommen (Quelle)** — RET §2.1: Für $\mathscr D_0=\mathscr D\cap E_0^3$ mit $k=\dim\mathscr D_0$ gilt in konstanten Eingaben $(\xi_0,\xi_1,\xi_2)\in G_0^3\otimes F$ die äquivalente Beschreibung

$$\sum_i(A_i+zB_i)^2\phi(\xi_i)=0\quad(\Omega),\qquad \sum_i a_i^2\mathcal Y(\xi_i)=0\quad(Y).\tag{Z0}$$

**hergeleitet (Prosa)** — Die Y-Gleichungen sind konstant, wobei die Multiplikation mit $a_i^2|_Y$ auf beiden Koordinaten der Paarabbildung gemeint ist. Sei $C_Y$ ihr gemeinsamer Kern in $G_0^3$. Die Projektion auf die Komponenten 1,2 ist auf $C_Y$ injektiv: bei beiden gleich null folgt $\mathcal Y(\xi_0)=0$ und YI. Also $\dim C_Y\le2N_0$. Bezeichne den Lösungsraum von (Z0) im konstanten Eingabekoordinatenraum mit $D(z)$; sein Rang ist k. Über $F_0(z,z')$ hat auch $D(z')$ Dimension k (Umbenennen der Transzendenten). Beide liegen im selben erweiterten $C_Y$.

**hergeleitet (Prosa)** — In Charakteristik zwei gilt $(A_i+zB_i)^2=A_i^2+z^2B_i^2$. Für einen Vektor des Schnittes $D(z)\cap D(z')$ subtrahiere die beiden Ω-Gleichungen; $z^2-z'^2\ne0$ liefert $\sum B_i^2\phi(\xi_i)=0$ und danach auch $\sum A_i^2\phi(\xi_i)=0$. Umgekehrt genügen diese zwei konstanten Gleichungen und die Y-Gleichung für die Zugehörigkeit zu beiden Räumen. Mit $D w(f)=\sum B_i^2\phi(\xi_i)$ (RET) ist der Schnitt daher exakt der erweiterte Kern des zweiten Fehlers auf $\mathscr D_0$. Sei dessen Dimension $k_0=k-r_w$, $r_w=\dim w(\mathscr D_0)$. Dimensionsformel in $C_Y$ ergibt

$$\boxed{2k-k_0=k+r_w\le2N_0.}\tag{ZV1}$$

**hergeleitet (Prosa)** — Dies ist die gemeinsame Verpackung, die in DK2 (SQ) noch den Zusatz $\ell_0$ enthielt. Der Normalentest liefert $k_0\le N_0$, somit

$$\boxed{2k\le3N_0.}\tag{ZV2}$$

**hergeleitet (Prosa)** — Der Übergang zurück zu $\mathscr D$ kostet wie in DK2/OR höchstens $3a_*-r_1^\Omega-r_2^\Omega$, mit $r_i=\operatorname{rk}(u_i|_E)$, $r_i^\Omega\ge r_i-\nu$. Folglich $2\delta_T\le3N+3a_*-2r_1^\Omega-2r_2^\Omega$. Wegen $a_*\le r_1+r_2\le2R$ gilt $3a_*-2r_1^\Omega-2r_2^\Omega\le2R+4\nu$. Wegen der gemeinsam gegengelesenen RET-Kappe $a_*\le R+r_1+r_2-EE$ ist dieselbe Größe höchstens $3R+r_1+r_2-3EE+4\nu\le5R-3EE+4\nu$. Das ergibt SQY. Alle Dimensionen sind über dem gleichen generischen Rahmen bestimmt, die zweite Transzendente dient ausschließlich dem Vergleich der konstanten Eingabesysteme. Ein algebraischer Abschluss ist nur im übernommenen Normalentest nötig. Kein Teilen durch 2 im Rahmenkörper; alle Faktoren vor Dimensionen sind ganze Zahlen.

**offen** — ZV1/ZV2 allein liefern nicht die Zielkappe. Am RET-Optimalpunkt $v=R=\nu=h^*=0$, $k=N_0=N$ und $r_w=0$ bleibt die Kappe strikt zulässig. Der Kern des zweiten Fehlers muss extensiv an den Rand $H/W$ oder an die Koszul-Kodimension gekoppelt werden. Ein verbessertes rein affines Normalenrangargument kann diesen homogenen Grenzpunkt nicht beseitigen.

### 3.3 Quadrat-Rückkehr und allgemeine Form von (ii)

**hergeleitet (Prosa)** — Für i=1 oder 2 sei $P_i(z)$ der Raum von $\xi\in G_0\otimes F$, für die ein $\eta\in G_0\otimes F$ existiert mit

$$\phi(\eta)=a_i(z)^2\phi(\xi)\quad(\Omega),\qquad \mathcal Y(\eta)=a_i^2\mathcal Y(\xi)\quad(Y).\tag{P}$$

Der Lift ist eindeutig nach YI (oder φ-Injektivität). Genau dies beschreibt die vollständig fehlerfreie Quadrat-Rückkehr, sofern sowohl $f=q_z\xi$ als auch $a_i^2f=q_z\eta$ in $E_0$ liegen und das zugehörige Zweikomponententripel in (D) liegt: auf Ω folgt (P) aus $q_z=D\phi$; auf Y folgt der p-Teil aus $u_B=0$ und der q-Teil aus der Diagonalrelation. Dies ist dieselbe Y-Korrektur wie in RET §3.2, nicht eine neue Forderung ohne Kosten.

**hergeleitet (Prosa)** — Vergleiche $P_i(z)$ und $P_i(z')$ im konstanten Eingaberaum nach Erweiterung. Für einen gemeinsamen Eingang stimmen beide Lifts durch YI überein, denn die rechte Y-Multiplikation ist unabhängig vom Scherparameter. Somit $(a_i(z)^2-a_i(z')^2)\phi(\xi)=0$ auf Ω. Der Zähler der Differenz $a_i(z)-a_i(z')$ ist $(z-z')(A_0 B_i-A_i B_0)$ bis auf Vorzeichen, die Nenner sind SC-nichtnull. Deshalb $c_i(z)q_z\xi=0$, und die c-Injektivität auf H erzwingt $\xi=0$. Der Schnitt ist null. Beide Räume haben durch Umbenennung der Variablen dieselbe Dimension. Also

$$\boxed{2\dim P_i(z)\le N_0.}\tag{ZV3}$$

**hergeleitet (Prosa)** — Stärker strukturierter Spezialfall: Wenn ein konstanter Modulraum G zwei getrennte Liftfamilien $X_i,Y_i:G\to G_0$ mit $\phi(X_i g)=A_i^2g$, $\phi(Y_i g)=B_i^2g$ und $\mathcal Y(X_i g)=a_i^2\mathcal Y(X_0g)$, $\mathcal Y(Y_i g)=a_i^2\mathcal Y(Y_0g)$ besitzt, so sind die beiden Bilder $X_0G,Y_0G$ disjunkt. Denn aus $X_0g=Y_0h$ folgt nach YI $X_i g=Y_i h$ für i=1,2, daher $A_i^2g=B_i^2h$ für alle drei i. Auf Ω sind A,B unabhängig, also g=h=0 punktweise. Unter der zusätzlichen Voraussetzung, dass $X_0,Y_0$ injektiv sind, gilt $2\dim G\le N_0$. Dies abstrahiert die Trennung der beiden Bigrad-Lifts in AG, ohne eine spezielle Monombasis vorauszusetzen. Es ist keine Behauptung, dass beliebige bewegte Quadratmodule solche separaten konstanten Lifts besitzen. Insbesondere ersetzt es nicht den Nachweis, dass die volle Diagonalnullität aus solchen Modulen kommt.

**hergeleitet (Prosa)** — Setzt man ZV3 in RET ein, erhält man für den vollständig fehlerfreien Rückkehrraum $M_i^0$ aus RET §3.2 ($\alpha=N_0-\dim(E_0\cap W)$) die Kette

$$k-N_0-\alpha-v+r_w-r_H-q_Y\le\dim M_i^0\le N_0/2,$$

also $k\le 3N_0/2+\alpha+v+q_Y-r_w+r_H$. Da $r_H\le r_w$ und $\alpha,v,q_Y\ge0$, ist dies kein Ersatz für die stärkere allgemeine ZV2. Es erklärt aber, weshalb ein Versuch, alle tiefen Rückkehrer ohne Randkosten in E₀ zu lassen, nicht funktionieren kann. RET liefert weiterhin $r_H\le2\alpha$ aus der Ableitungsstabilität. Die neuen Zeilen zahlen den w-Anteil teilweise; der normalentragende Kern $\ker w$ kann groß bleiben.

## 4. Direkte V⊕V-Abbildung und genaue Restlücke

**hergeleitet (Prosa)** — Die erste naheliegende Abbildung ist $\mathscr D\to V\oplus V,\ f\mapsto([f_1],[f_2])$. Ihr Kern ist exakt $\mathscr D^{(W)}$. AG liefert dort bereits für `AltS(0,0)` Dimension 2, allgemein nach geschlossener Formel $2t$. Eine Injektivität dieser konkreten Abbildung ist also ausgeschlossen. Rang-Nullität liefert nur $\delta_T\le2v+\delta_B^{(W)}$. Die Injektivität von $c_1f_1+c_2f_2$ in $\psi(H)$ auf diesem Kern ist DK §2.2, nicht dessen Verschwinden.

**hergeleitet (Prosa)** — Die zweite Abbildung nutzt die Koszul-Kodimension. Sei $j(f)=(f_0,a_1f_1,a_2f_2)$ und $\Delta(x,y,k)=(a_1x+a_2y,x+a_2k,y+a_1k)$ in Charakteristik zwei. Auf $\mathscr D_K=j^{-1}(\operatorname{im}\Delta)$ (Kodimension höchstens $h^*$) ist die Klasse der dritten Koszulkoordinate $[k]\in H/W$ eindeutig. Setze

$$F_K:\mathscr D_K\to V\oplus V,\qquad f\mapsto([f_0],[k]).$$

Die gewünschte schwächere Kappe wäre durch Injektivität von $F_K$ hinreichend. Aber für $[k]=0$ kann k zu null gewählt werden, dann liegen $a_1f_1,a_2f_2$ in H. Der Zusatz $[f_0]=0$ fordert lediglich $f_0\in W$. Die Relation $f_0=a_1^2f_1+a_2^2f_2$ in H lässt gerade gemeinsame Rückkehr beider Summanden zu, ohne dass die einzelnen Summanden zurückkehren. Die Gleichung $\psi(a_1f_1+a_2f_2)=c_1f_1+c_2f_2$ (DK (5)) misst einen nichttrivialen B-Anteil, nicht einen zusätzlichen ersten Fehler. Selbst $R=\nu=0$ erzwingt nicht $c_1f_1+c_2f_2=0$. Insbesondere darf die RET-Identität $w=c_i^2 f$ für ein Zweikomponententripel nicht für eine beliebige gemeinsame Rückkehr behauptet werden.

**hergeleitet (Prosa)** — Eine präzise hinreichende allgemeine Restbedingung ist

$$\dim\ker F_K\le 2v-\dim\operatorname{im}F_K.\tag{Rest}$$

Das ist die gemeinsame Zahlung des tiefen Kerns durch *ungenutzte* Randkoordinaten, keine Injektivitätsannahme. Äquivalent ist $\dim\mathscr D_K\le2v$; zusammen mit der Kodimension $h^*$ folgt die ausreichende Kappe. Für die strengere Kappe $2v$ muss auch die Quotientendomäne $\mathscr D/\mathscr D_K$ bezahlt werden. Die bereits verfügbaren getrennten Rangschranken über B leisten diese gemeinsame Zahlung nicht.

**offen** — Der im vorherigen Arbeitszwischenstand erwogene explizite Normalenpolynom-Kern von $F_K$ für alle $a,b\ge1$ wurde nicht abschließend rekonstruiert und ist hier nicht als allgemeines Resultat aufgenommen. Die sichere Nichtinjektivität der ersten Abbildung und die genaue Restform für die zweite sind die belastbaren Aussagen. Es wäre irreführend, aus der bloßen Nullität von w oder aus YI auf die Injektivität von $F_K$ zu schließen. Eine weitere Verknüpfung der drei Normalenkomponenten mit dem Quotienten $H/W$ wäre erforderlich.

## 5. Kontrollen an AltS und PolyD5

**übernommen (Quelle)** — Die AG-Messung umfasst 81 Verfahren einschließlich ungerader Kontrollen. Die geschlossene `AltS(a,b)`-Formel ist direkt für (0,0),(1,0),(2,0) kontrolliert; größere Werte sind Formelwerte, insbesondere (4,3) kein numerisch ausgegebener Brent-Zeuge. Mit $t=\binom{a+2}{2}\binom{b+2}{2}$ gilt nach AG

$$N=v=t\left(2+\frac{2}{a+1}+\frac{2}{b+1}\right),\quad B=s=\delta_T=3t,\quad h^*=0,\quad \delta_B^{(W)}=\delta_B^{(H)}=2t.$$

**hergeleitet (Prosa)** — Alle drei hypothetischen Kappen und die Zielkappe sind in dieser Familie unmittelbar verträglich: $2v>4t>3t$. Insbesondere $2v+h^*$ ist nicht schärfer als $2v$ bei $h^*=0$. Dagegen ist $\delta_T\le N$ nicht allgemein mit der geschlossenen Formel verträglich, ab (4,3) gilt $450>435$. Dasselbe gilt für $h^*+v$. Die Zielkappe sollte nicht durch diese beiden unbedingten Kappen ersetzt werden.

**hergeleitet (Prosa)** — SQY ist an der ganzen Familie verträglich, denn $2\delta_T=6t<3N$, und beide Fehlerzusätze sind nichtnegativ ($EE\le2R$). Auch RET-v ist wegen $N+4v=5N$ erfüllt. Für ZV1 gilt unabhängig vom tatsächlichen zweiten Fehlerrang $k\le\delta_T=3t$ und $r_w\le k$; die gröbere obere Kappe $6t$ für $k+r_w$ genügt bei kleinen (a,b), aber nicht für beliebig große a,b. Für die ganze Familie ist die strukturelle Kontrolle deshalb die direkte ZV1-Herleitung auf den konstanten Eingaben mit der injektiven Y-Paarabbildung, nicht eine numerische Behauptung über den nicht angegebenen zweiten Fehlerrang. In der AG-Bauvorschrift stehen die beiden Bigrade getrennt in den Y-Kanälen, ihre Polynomvariablen sind unabhängig. Für ZV3 gilt: wenn die zwei getrennten Roh-Lifts vorliegen, sind ihre Referenzbilder disjunkt, wie in §3.3; die geschlossene Dimension $N>2t$ ist genau mit dieser Zahlung verträglich. Die konkreten Ränge von $P_i$ und $r_w$ sind für größere (a,b) in AG nicht angegeben und wurden nicht geschätzt. Die homogenen Folgerungen sind damit für alle Formelwerte kontrolliert, die Hilfsraumränge nicht neu gemessen.

**übernommen (Quelle)** — `PolyD5`, AG §4: $m=54,r=480,n=18,s=1,v=17,B=3,N=15,t=0,h^*=0,d=109,\nu=0,q_Y=0,e_\Omega=0,K_2=\delta_T=2,\delta_B^{(W)}=\delta_B^{(H)}=0$. Drei projektive Punkte von Komponentenrang zwei, 4094 von Rang drei über GF($2^{12}$). Keine pauschale Rang-zwei-Behauptung.

**hergeleitet (Prosa)** — Für PolyD5 liefern die verlangten Ziel-/Testkappen 34, 34, 35.5, 35 als rechte Seiten (in der Reihenfolge $2v,2v+h^*,2v+B/2,2v+B/3$). SQY hat schon ohne Fehlerzusatz rechte Seite 45 für $2\delta_T=4$. ZV1 gilt wegen $k+r_w\le2k\le4$ sofern $N_0\ge2$; falls $N_0<2$ folgt es aus der allgemeinen gemeinsamen Rechnung, nicht aus diesem Zahlenvergleich. Die konkrete $N_0$-Dimension steht nicht in AG §4. Für RET gilt $N+4v=83$ vor den nichtnegativen Zusatzkosten. Die separat ausgeführte symbolische PolyD5-Rechnung (Anhang B) reproduziert exakt $n,s,v,B,N,\delta_T=(18,1,17,3,15,2)$ und liefert einen vollständigen polynomialen Brent-Lösbarkeitstest mit `badbasis=0`. Sie berechnet keine konkrete Gamma-Lösung und ist keine Wiederholung der ursprünglichen 81 Faktorenprüfungen. Auch die größere PolyD-Reihe wird nur als exakter Koeffiziententest am Scherwert 1 ausgewiesen.

## 6. Verfahrensmuster, das die drei Hindernisse testet

### 6.1 Voller symmetrischer Quadratmodul ohne Y: konkreter Fehlschlag

**hergeleitet (Prosa)** — Verwende sechs unabhängige Rohvariablen $A_0,A_1,A_2,B_0,B_1,B_2$ und $x_i=A_i^2,y_i=B_i^2$. In Charakteristik zwei setze $V_d=\operatorname{Sym}^d(x,y)$, $G_d=\operatorname{Sym}^{d-1}(x,y)$. Auf Ω nehme für jedes Monom M von V drei Eingabespalten mit $(q_{raw},p)=(MA_i,MB_i)$. Für jedes Monom g von G nehme die beiden Paare der geraden/ungeraden Koeffizienten von $g\prod_i(A_i+zB_i)$ (also Koeffizienten 0/1 und 2/3). Das sind $m=3\binom{d+5}{5}+2\binom{d+4}{5}$ Eingabespalten. Keine Gleichungen zwischen x und y, keine Kegelschnitt- oder Punktrestriktion. Der reine Ω-Auswertungsraum liefert große Diagonalsyzygien, ist aber nicht Brent-realisierbar.

**hergeleitet (Prosa)** — Die exakte monomiale Rechnung in Anhang B liefert bei d=7 $m=3300,n=2178,s=1638,v=540,B=1386,N=792,\delta_T=1134$ am Scherwert 1. Sie prüft nicht nur die quadratischen Relationen, sondern sämtliche polynomialen Roh-Brent-Ausgabebedingungen: Für jede lineare Relation der Zeilenfunktionen $A_i p_j,A_i q_j,B_i p_j,B_i q_j$ muss dieselbe Relation unter den gewünschten Ausgabebasisvektoren gelten. Gauß-Elimination über GF(2) liefert `brank=17325`, `badbasis=4752` (Anzahl verletzender Basisrelationen in der konkreten Elimination, nicht der Rang eines invariant definierten Fehlerraums). Dies schließt eine Ausgabeabbildung aus. Genau die fehlenden Y-Kanäle sind der wesentliche Defekt. Damit ist `FullS(7)` ein konkretes arithmetisches Gegenmuster, nicht ein Gegenverfahren.

### 6.2 Neue Y-Ergänzung CopyY: alle Roh-Brent-Ausgaben am festen Scherwert möglich

**hergeleitet (Prosa)** — Der folgende Versuch ist konkreter als die bloße Forderung nach einem größeren Y. Für die Ω-Rohdaten aus §6.1 ergänze einen Y-Träger mit sechs *neuen unabhängigen* Variablen $\widetilde A_i,\widetilde B_i$ und zwei unabhängigen Variablen $w_0,w_1$. Definiere $v_i=\widetilde A_i+\widetilde B_i$ und rohe linke Form auf Y durch die Rang-eins-Matrix $v(w_0,w_1)$. Für jede Eingabespalte j definiere auf Y

$$p_{Y,j}=0,\qquad q_{raw,Y,j}=q_{\Omega,j}(\widetilde A,\widetilde B)+p_{\Omega,j}(\widetilde A,\widetilde B).\tag{Copy}$$

**hergeleitet (Prosa)** — Bei z=1 bildet der bewegte Y-Eingang exakt eine unabhängige Kopie des bewegten Ω-Eingangs, und die auf Y verwendeten $a_i=v_i/v_0$ sind dieselben rationalen Funktionen in den neuen Variablen wie auf Ω bei diesem Scherwert. Die H- und W-Gleichungen sowie die nackte quadratische Relation haben daher exakt dieselben Kerne wie auf Ω allein. ψ und die Ω-Fehler sind unverändert; der Y-Teil von $u_B$ verschwindet, weil p auf Y null ist. Somit bleiben die Zahlen aus §6.1 an diesem Scherwert erhalten. Der Y-Eingang ist dort injektiv, da der Ω-Eingang injektiv ist; jedes nichtnullige e hat also einen Y-Anteil. Das umgeht (i) am festen Wert. Für (ii) ist nicht gleichzeitig x- und y-Proportionalität verlangt: auf Y ist für V-Spalten die Eingabe $M(\widetilde x,\widetilde y)v_i$, die sechs Variablen sind unabhängig. Insbesondere bleiben die Minoren $\widetilde x_i\widetilde y_j+\widetilde x_j\widetilde y_i$ als Polynome ungleich null. Hindernis (iii) wird ebenfalls nicht ausgelöst; weder auf Ω noch auf den sechs freien Y-Parametern wird eine algebraische Restriktion zwischen x und y eingeführt.

**hergeleitet (Prosa)** — Der vollständige Roh-Brent-Test ist nun positiv: bei d=1,2,7 ergibt die ausgeführte exakte Polynomkoeffizientenrechnung `brank=168,606,24912`, jeweils `badbasis=0`. Damit liegen die gewünschten Zielzeilen im Bild der durch die Koeffizientenmatrix beschriebenen Ausgabegleichungen. Dies ist eine *Lösbarkeitsaussage* für die ganze Brent-Tensoridentität, keine Prüfung bloßer Nullrelationen. Die Zeilenfunktionen sind polynomiale Funktionen auf zwei disjunkten affinen Parameterräumen. Über einem hinreichend großen unendlichen Körper der Charakteristik zwei kann man endlich viele Auswertungspunkte wählen, deren Auswertungen den Koeffizientenraum aufspannen: wäre die Spanne aller zulässigen Auswertungen kleiner, gäbe es ein nichtnulliges Polynom, das auf einer nichtleeren Zariski-offenen Menge verschwindet. Durch sukzessive Wahl können SC und Rang zwei auf Ω, Rang eins auf Y sowie paarweise verschiedene a-Punkte bei z=1 verlangt werden; jede verbotene Gleichheit mit einem bereits gewählten a-Punkt ist eine echte algebraische Bedingung, die das offene Auswahlgebiet nicht leer macht. Der Koeffiziententest liefert damit Existenz einer endlichen Brent-Ausgabekonstruktion im festen Rahmen über einem geeigneten Körper. Die Vektorraumränge des polynomialen Modells bleiben bei einer Auswertung erhalten, die zusätzlich die endlich vielen für H/W/D verwendeten Polynome injektiv auswertet. Eine konkrete endliche Punktliste samt Gamma-Matrix ist nicht ausgegeben.

**hergeleitet (Prosa)** — Bei d=7 ist somit an z=1 tatsächlich die Diagonalkern-Dimensionsungleichung $1134>2\cdot540$ mit vollständigen Roh-Brent-Ausgaben kompatibel. Die Aussage betrifft **nicht** das generische bewegte Profil. Insbesondere darf man hier nicht RET, H1 oder SQY auf die Dimensionen des Spezialwerts anwenden; sie benutzen rational bewegte Räume. Die in der Arbeit zunächst vermutete weitere Brent-Obstruktion liegt bei `CopyY` nicht vor: der Test ist positiv. Der wirkliche Engpass ist die Stabilität des hohen Diagonalkerns bei Variation des Scherparameters. Dieser Unterschied ist eine wichtige Gegenprobe für den Ansatz der Folgearbeit.

### 6.3 Warum der generische Gegenversuch trotzdem scheitert

**hergeleitet (Prosa)** — Bei allgemeinem z bleibt die Copy-Y-Seite in (Copy) an den festen Parameter 1 gebunden. Auf Ω bewegen sich die Verhältnisse $a_i(z)$; die Y-Verhältnisse bleiben $v_i/v_0$. Ein V-Monom M liefert dennoch einen konstanten Lift: der Eingang der Spalte (M,0) ist auf Ω $M(A_0+zB_0)$ und auf Y $M(\widetilde x,\widetilde y)v_0$, die beiden gerichteten Lifts sind die Spalten (M,1),(M,2). Die $N=\dim V_d$ derartigen Eingaben liegen in H und E₀ für jeden generischen z. Somit $n\ge N$. Die exakte Koeffizientenrechnung bei z=0 liefert für d=7 $n=792=N$, $s=0$, $B=0$, $\delta_T=252$ (Anhang C). Bei d=1,2 lauten die entsprechenden Werte $(n,s,v,B,N,\delta_T)=(6,0,6,0,6,0),(21,0,21,0,21,1)$.

**hergeleitet (Prosa)** — Die H-Dimension ist generisch höchstens die bei einer Spezialisierung mit injektivem $q_z$ und nichtnulligem D, denn sie ist die Nullität des gemeinsamen Liftgleichungssystems mit polynomialen Koeffizienten (eindeutige Lifts). Bei z=0 ist der Eingang injektiv (im Code kontrolliert). Daher $n=N$ generisch. Die N konstanten V-Eingaben sind somit der ganze H-Eingaberaum. Der zusätzliche W-Test auf diesem konstanten Raum ist wieder ein polynomiales lineares Liftgleichungssystem; die Nullität s ist generisch höchstens s(0)=0. Folglich $s=0,v=N$ und generisch greift bereits $\delta_T\le2N=2v$. Das Argument benötigt keine Annahme, dass der gesamte Diagonalkern von z=0 nach z generisch fortgesetzt wird. Es reicht die gesicherte obere Dimensionsschranke für H/W. Die Auswertungswahl kann gleichzeitig alle bei den zwei Spezialwerten benutzten endlich vielen Polynomräume injektiv halten, wie in §6.2.

**offen** — Ein generisches Gegenverfahren müsste hohe Überlappungen wie `FullS(7)` zulassen und eine Y-Ergänzung finden, welche (Copy) nicht nur an einem festen Scherwert, sondern auf einem großen *bewegten* Eingaberaum ersetzt, ohne die ganze Kette H/W zu verkleinern. Die Y-Paartrennung aus §3 verbietet separate proportionale Roh-Lifts auf dem ganzen Überlappungsraum. Denkbar wären z-abhängige Liftkombinationen aus einem erweiterten konstanten Eingaberaum, bei denen Y-Korrekturspalten nur über gemeinsame Nullrelationen wirken; ihre neuen Eingabedimensionen und die induzierte Änderung von v müssten gleichzeitig kontrolliert werden. Hier liegt weder eine Bauvorschrift mit gesichertem generischem $\delta_T>2v$ noch eine allgemeine Ausschlussschranke vor. Das feste CopyY-Modell umgeht die drei aufgezählten AG-Hindernisse, aber nicht die zusätzliche bewegte Anforderung. Die volle, generische Gegenmusteraufgabe ist daher ausdrücklich offen.

## 7. Abschluss, Lesestand und Abgabegrenzen

**übernommen (Quelle)** — Auftragsdatei am oben genannten Commit; die folgenden Blobs sind am fixierten Stand abgeglichen. Die längeren Quellen wurden in der vorliegenden Sitzung teilweise mit dem früheren, blob-identischen Lesestand und Abschnittsabrufen abgeglichen. Bei der umfangreichen AG-Rohausgabe war eine erste Toolausgabe abgeschnitten; die mathematischen §§2–7 wurden separat nachgeladen, die entscheidenden Anhangwerte sind im sichtbaren Quellenstand enthalten. Kein Anspruch, dass jede Zeile der alten Rohprotokolle erneut einzeln kontrolliert wurde. Aus dem AG-Skript wurde der für die Modellkonstruktion nötige Teil gelesen, keine nicht freigegebenen importierten Dateien geöffnet.

| Datei | Blob |
|---|---|
| Auftrag zweiv | `85c62bd5630f346b21efdc0b3daa4a7294e7b188` |
| CLAUDE.md | `a50ce44b9114b81d01f26ba003c4298376d18aed` |
| versuche/README.md | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` |
| versuche/V-Q1-diagonalkern-rang-drei.md | `0d1bbcd4139da6c8e54d14bd6955f206bdce358c` |
| AG | `205dd9d5b42e81e9769916153d832242f815cea7` |
| KU | `9e59c35d933c8ef5f51b64e11d6b3066d47d200e` |
| DK | `ddfcede5f4d1b3de4813a3bbb5c1fe45addffdb8` |
| RET | `b6e601de27077ed8a4542b0765b27a37b2eb5695` |
| OG | `62b9b1231d70937a3c534fa8c24d550b8afff9d4` |
| OR | `283abb7902e550bdd59929778411da328dda17c2` |
| GA (§0, §1.4, §2, Anhang A) | `b17c4d415471db8a9a59327f01eabd33f6cbe950` |
| CC | `f6d3a792981934cba0f227ae0be8dda1a798f5d9` |
| AG-Skript block2-polynommodul.py (Konstruktionsabschnitt) | `6776b0fac2b360a0030a1ace3923e0f8c46f0680` |

**hergeleitet (Prosa)** — Keine Datei der Sperrliste geöffnet, keine weiteren Lean-Dateien, kein Fremdmodell, keine Subagenten, kein Repository-Commit. Die Auswertung des neuen LP und der symbolischen Polynomrechnungen wurde für die Abgabe erneut ausgeführt, weil die temporären Dateien der vorangegangenen Arbeit nicht mehr vorlagen. Die vollständigen ausgeführten Codes und Ausgaben stehen nachfolgend. Bei den symbolischen Modellen wird ausdrücklich zwischen einer Koeffizientenrechnung bei festem Scherwert, einer vollständigen Roh-Brent-Lösbarkeitsrechnung und einem generischen Profil unterschieden. Die frühere 81-Verfahren-Messung wurde nicht erneut ausgeführt. Die bisherigen mathematischen Eingänge aus DK, RET und GA gelten hier als übernommene, nicht formal neu geprüfte Voraussetzungen.

**offen** — Zielkappe nicht erreicht. Die nächste Forschung sollte gezielt die in §4 formulierte gemeinsame Zahlung des tiefen Diagonalkerns untersuchen, insbesondere die generische Bewegung der H/W-Kette als zusätzliche Information; die feste Brent-Rechnung reicht nach CopyY nicht. Die 63/13-Zeile ist von diesem offenen Ziel logisch unabhängig. Für eine Entscheidung über Lean ist nicht nötig, eine hypothetische Verbesserung als bereits verfügbar zu behandeln. Die neuen Resultate YI, ZV1–ZV3 und die CopyY-Konstruktion benötigen unabhängige Gegenlesung. Kein formaler Lauf in diesem Auftrag.

## Anhang A. Vollständiger LP-Code und rationale Rohausgaben

**hergeleitet (Prosa)** — Das GA-Modell und die rationale Rekonstruktion aus dem blob-identischen früheren DK2-Code sind unverändert; der Treiber ergänzt die im Auftrag verlangten hypothetischen Kappen und SQY. Alle Gewichte und primalen Koordinaten folgen aus dem erneuten Lauf.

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
 DK=[('DK',dict(dT=1,L=-1,ell0=-1,t=3,v=-3,R=-6,nu=-7))]
 RET=[('RET-c',dict(dT=1,n=-4,B=4,t=3,v=-1,qY=-1,R=-4,EE=2,nu=-2)),('RET-v',dict(dT=1,n=-1,B=1,v=-4,qY=-1,R=-4,EE=2,nu=-2))]
 caps=[('2v+h',dict(dT=1,v=-2,h=-1)),('2v+B/2',dict(dT=1,v=-2,B=-Q(1,2))),('2v+B/3',dict(dT=1,v=-2,B=-Q(1,3))),('2v',dict(dT=1,v=-2))]
 for name,cap in caps:
  solve('all',[(name,cap)])
  solve('all',DK+RET+[(name,cap)])
 SQ=[('SQ-pair-a',dict(dT=2,n=-3,B=3,R=-2,nu=-4)),('SQ-pair-b',dict(dT=2,n=-3,B=3,R=-5,EE=3,nu=-4))]
 solve('all',SQ)
 solve('all',DK+RET+SQ)
 solve('odd')

```

**hergeleitet (Prosa)** — Rohausgabe:

```text
all ['2v+h'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v+h']
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'nu+sig-g-2d': 12, 'q-g-d': 2, 'eps-nu-us': 2, 'DS-u-d-q': 2, 'u+us+qY-DS': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, '2v+h': 2} nonneg {'v': 5, 'g': 5, 'e': 48, 'h': 17, 'nu': 10}
all ['DK', 'RET-c', 'RET-v', '2v+h'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v+h']
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'ell0': -2} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'dO-d': 2, 'q-g-d': 14, 'sig-d-p': 10, 'p-q': 10, 'eps+sig-DS': 2, 'DS-u-us-ell0': 2, 'DS-u-d-q': 2, 'u+us+qY-DS': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, '2v+h': 2} nonneg {'v': 5, 'g': 3, 'e': 48, 'h': 17}
all ['2v+B/2'] objective= 9/40 r/m= 969/200
primal {'x': '9/40', 'g': '3/200', 'd': '21/200', 'n': '117/200', 's': '117/200', 't': '27/200', 'B': '9/20', 'eps': '9/40', 'sig': '9/40', 'dT': '9/40', 'kap': '9/50', 'u': '6/25', 'dO': '21/200', 'q': '3/25', 'us': '9/40', 'DS': '93/200', 'L': '117/200', 'tl': '3/25', 'p': '3/25', 'aU': '21/200'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v+B/2']
dual denominator 80 eq {'DIM1': 32, 'DIM2': 6, 'n=s+v': 20, 'ell': -15} subtract {'EE-2R': 12, 'B+R-eps-sig': 21, 'eps-g-2d': 21, 'nu+sig-g-2d': 21, 'q-g-d': 35, 'us+nu-d-q': 1, 'DS-u-d-q': 19, 'u+us+qY-DS': 4, 'N0': 5, 'L-n-5v': 4, 'eO-EE': 12, 'LPQ': 4, '2v+B/2': 4} nonneg {'v': 24, 'e': 154, 'h': 62, 'R': 2, 'nu': 7, 'aS': 10, 'ell': 15}
all ['DK', 'RET-c', 'RET-v', '2v+B/2'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-c', 'RET-v']
dual denominator 286 eq {'DIM1': 110, 'DIM2': 22, 'n=s+v': 80, 'ell0': -25, 'ell': -20} subtract {'EE-2R': 20, 'B+R-eps-sig': 85, 'eps-g-2d': 85, 'nu+sig-g-2d': 85, 'dO-d': 25, 'q-g-d': 105, 'DS-u-us-ell0': 25, 'DS-u-d-q': 60, 'u+us+qY-DS': 40, 'R-aS': 20, 'N0': 15, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'RET-v': 20} nonneg {'v': 10, 'g': 10, 'e': 550, 'h': 220, 'aS': 10, 'ell': 20}
all ['2v+B/3'] objective= 27/118 r/m= 2859/590
primal {'x': '27/118', 'g': '3/590', 'd': '33/295', 'n': '171/295', 's': '171/295', 't': '36/295', 'B': '27/59', 'eps': '27/118', 'sig': '27/118', 'dT': '9/59', 'kap': '63/295', 'u': '69/295', 'dO': '33/295', 'q': '69/590', 'us': '27/118', 'DS': '273/590', 'L': '171/295', 'tl': '69/590', 'p': '69/590', 'aU': '33/295'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v+B/3']
dual denominator 236 eq {'DIM1': 92, 'DIM2': 18, 'n=s+v': 60, 'ell0': -12, 'ell': -33} subtract {'EE-2R': 36, 'B+R-eps-sig': 61, 'eps-g-2d': 61, 'nu+sig-g-2d': 61, 'dO-d': 12, 'q-g-d': 105, 'us+nu-d-q': 15, 'DS-u-d-q': 45, 'N0': 15, 'qY-ell0': 12, 'L-n-5v': 12, 'eO-EE': 36, 'LPQ': 12, '2v+B/3': 12} nonneg {'v': 68, 'e': 454, 'h': 182, 'R': 4, 'nu': 31, 'aS': 30, 'ell': 33}
all ['DK', 'RET-c', 'RET-v', '2v+B/3'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-c', 'RET-v']
dual denominator 26 eq {'DIM1': 10, 'DIM2': 2, 'n=s+v': 8, 'ell0': -3} subtract {'EE-2R': 2, 'B+R-eps-sig': 9, 'eps-g-2d': 9, 'nu+sig-g-2d': 9, 'dO-d': 3, 'q-g-d': 7, 'DS-u-us-ell0': 3, 'DS-u-d-q': 4, 'u+us+qY-DS': 4, 'R-aS': 2, 'N0': 1, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'RET-v': 2} nonneg {'g': 2, 'e': 50, 'h': 20, 'nu': 2}
all ['2v'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v']
dual denominator 125 eq {'DIM1': 45, 'DIM2': 10, 'n=s+v': 50, 'ell': -25} subtract {'EE-2R': 30, 'B+R-eps-sig': 60, 'nu+sig-g-2d': 20, 'dO-d': 70, 'q-g-d': 65, 'sig-d-p': 15, 'p-q': 15, 'eps+sig-DS': 25, 'DS-u-d-q': 25, 'Q24': 10, 'L-n-5v': 13, 'n-L': 3, 'eO-EE': 30, 'LPQ': 10, 'tl-dO-g': 35, 'eps-dO-tl': 35, '2v': 10} nonneg {'e': 240, 'h': 85, 'ell': 25}
all ['DK', 'RET-c', 'RET-v', '2v'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', '2v']
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'ell0': -2} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'dO-d': 2, 'q-g-d': 14, 'sig-d-p': 10, 'p-q': 10, 'eps+sig-DS': 2, 'DS-u-us-ell0': 2, 'DS-u-d-q': 2, 'u+us+qY-DS': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, '2v': 2} nonneg {'v': 5, 'g': 3, 'e': 48, 'h': 19}
all ['SQ-pair-a', 'SQ-pair-b'] objective= 63/278 r/m= 1347/278
primal {'x': '63/278', 'g': '3/278', 'd': '15/139', 'n': '81/139', 's': '81/139', 't': '18/139', 'B': '63/139', 'eps': '63/278', 'sig': '63/278', 'dT': '27/139', 'kap': '27/139', 'u': '33/139', 'dO': '15/139', 'q': '33/278', 'us': '63/278', 'DS': '129/278', 'L': '81/139', 'tl': '33/278', 'p': '33/278', 'aU': '15/139'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'SQ-pair-a', 'SQ-pair-b']
dual denominator 556 eq {'DIM1': 220, 'DIM2': 42, 'n=s+v': 140, 'ell0': -45, 'ell': -60} subtract {'EE-2R': 60, 'B+R-eps-sig': 145, 'eps-g-2d': 145, 'nu+sig-g-2d': 145, 'dO-d': 45, 'q-g-d': 245, 'us+nu-d-q': 40, 'DS-u-us-ell0': 5, 'DS-u-d-q': 100, 'R-aS': 40, 'N0': 35, 'qY-ell0': 40, 'L-n-5v': 40, 'eO-EE': 120, 'LPQ': 40, 'SQ-pair-b': 20} nonneg {'v': 160, 'e': 1070, 'h': 430, 'aS': 30, 'ell': 60}
all ['DK', 'RET-c', 'RET-v', 'SQ-pair-a', 'SQ-pair-b'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-c', 'RET-v']
dual denominator 286 eq {'DIM1': 110, 'DIM2': 22, 'n=s+v': 80, 'ell0': -25, 'ell': -20} subtract {'EE-2R': 20, 'B+R-eps-sig': 85, 'eps-g-2d': 85, 'nu+sig-g-2d': 85, 'dO-d': 25, 'q-g-d': 105, 'DS-u-us-ell0': 25, 'DS-u-d-q': 60, 'u+us+qY-DS': 40, 'R-aS': 20, 'N0': 15, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'RET-v': 20} nonneg {'v': 10, 'g': 10, 'e': 550, 'h': 220, 'aS': 10, 'ell': 20}
odd [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}

```

## Anhang B. Symbolische GF(2)-Koeffizientenrechnung für PolyD und FullS

**hergeleitet (Prosa)** — Die Implementierung arbeitet mit bitcodierten Monomen und exakter XOR-Elimination. Die Raumränge sind am festen Scherwert 1 berechnet; die Roh-Brent-Relationen sind unabhängig von der Wahl des Scherwerts. `badbasis` zählt verletzende Relationen der konkret erzeugten Kernbasis. Auf Y werden bei PolyD die Koeffizientenfunktionen des unabhängigen Polynoms $g$ als zusätzliche lineare Variablen modelliert. Bei FullS bleibt Y leer.

```python
# GF(2) polynomial coefficient linear algebra, z=1. Not generic rank.
from math import comb
from itertools import product

def mon3(d): return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def xors(items):
 r=0
 for x in items:r^=x
 return r
def elim(cols):
 basis={}; ker=[]
 for i,c in enumerate(cols):
  b=1<<i
  while c:
   k=c.bit_length()-1
   if k not in basis: basis[k]=(c,b);break
   v,u=basis[k];c^=v;b^=u
  if not c:ker.append(b)
 return basis,ker
def bits(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def apply(cols,b):return xors(cols[i] for i in bits(b))
def coords(cols):
 basis,_=elim(cols)
 def f(v):
  b=0
  while v:
   k=v.bit_length()-1
   if k not in basis:return None
   x,y=basis[k];v^=x;b^=y
  return b
 return f
class Ring:
 def __init__(self):self.ind={};self.mon=[]
 def bit(self,e):
  if e not in self.ind:self.ind[e]=len(self.mon);self.mon.append(e)
  return 1<<self.ind[e]
 def mul(self,p,i):
  r=0
  for k in bits(p):
   tag,*e=self.mon[k];e[i%3 if tag else i]+=1
   r^=self.bit((tag,*e))
  return r
 def raw(self,p,i):
  r=0
  for k in bits(p):
   tag,*e=self.mon[k];e[i%3 if tag else i]+=1
   if tag:e[4+i//3]+=1
   r^=self.bit((tag,*e))
  return r
 def part(self,p,tag):return xors(1<<k for k in bits(p) if self.mon[k][0]==tag)
def poly(d,full=False):
 ring=Ring();q=[];p=[]
 if not full:
  for mo in mon3(d):
   co=[0]*(d+1)
   for b in product(*(range(i+1) for i in mo)):
    if all(comb(a,k)%2 for a,k in zip(mo,b)):
     co[sum(b)]^=ring.bit((0,*(a-k for a,k in zip(mo,b)),*b))
   for j in range((d+1)//2):
    if co[2*j] or co[2*j+1]:
     q.append(co[2*j]^ring.bit((1,*mo,2*j,0,0)))
     p.append(co[2*j+1]^ring.bit((1,*mo,2*j+1,0,0)))
 else:
  def mon6(d):
   for b in range(d+1):
    for ma in mon3(d-b):
     for mb in mon3(b):yield (*ma,*mb)
  def atom(m,i):
   e=list(m);e[i]+=1;return ring.bit((0,*e))
  for mo in mon6(d):
   mo=tuple(2*i for i in mo)
   for i in range(3):q.append(atom(mo,i));p.append(atom(mo,i+3))
  for mo in mon6(d-1):
   mo=tuple(2*i for i in mo)
   co=[0]*4
   for b in product(range(2),repeat=3):
    e=list(mo)
    for i in range(3):e[i+3*b[i]]+=1
    co[sum(b)]^=ring.bit((0,*e))
   q.extend([co[0],co[2]]);p.extend([co[1],co[3]])
 m=len(q)
 A=lambda c,i:ring.mul(c,i)
 Q=[x^y for x,y in zip(q,p)]
 def L(c,i):return A(ring.part(c,0),i)^A(ring.part(c,0),i+3)^A(ring.part(c,1),i)
 qA=[[L(c,i) for c in Q] for i in range(3)]
 bas0,ker0=elim(qA[0]);assert not ker0
 def inner(basis):
  hq=[[apply(qA[i],h) for h in basis] for i in range(3)]
  bb,_=elim(hq[0]);
  def proj(x):
   r=0
   while x:
    k=x.bit_length()-1
    if k in bb:x^=bb[k][0]
    else:r^=1<<k;x^=1<<k
   return r
  shift=len(ring.mon)+1
  cols=[proj(hq[1][j])^(proj(hq[2][j])<<shift) for j in range(len(basis))]
  return [apply(basis,h) for h in elim(cols)[1]]
 H=inner([1<<j for j in range(m)]);W=inner(H)
 psi=[ring.part(A(pj,0)^A(qj,3),0) for pj,qj in zip(p,q)]
 E=[apply(H,h) for h in elim([apply(psi,h) for h in H])[1]]
 n=len(H);s=len(W);v=n-s;N=len(E)
 toq=coords(qA[0]);lift=[[toq(apply(qA[i],h)) for h in E] for i in range(3)]
 assert all(x is not None for arr in lift for x in arr)
 qE=[apply(Q,h) for h in E]
 dat=[]
 for i in range(3):
  for j in range(N):
   qi=qE[j];pi=apply(p,lift[i][j]);rel=L(L(qi,i),i)
   row=ring.part(L(pi,0)^A(qi,i+3),0) if i else 0
   ub=ring.part(A(pi,i),1)
   dat.append((rel,row if i==1 else 0,row if i==2 else 0,ub))
 sh=len(ring.mon)+1
 cols=[xors(c<<(j*sh) for j,c in enumerate(t)) for t in dat]
 dT=len(elim(cols)[1])
 raw=[];target=[]
 for i in range(3):
  for l in range(2):
   for k,arr in enumerate([p,q]):
    for j,c in enumerate(arr):
     raw.append(ring.raw(c,i+3*l));target.append((1<<(i*m+j)) if l==k else 0)
 br,ker=elim(raw); bad=sum(bool(apply(target,b)) for b in ker)
 print('FullS' if full else 'PolyD',d,'m',m,'n,s,v,B,N,dT',n,s,v,n-N,N,dT,'brank',len(br),'badbasis',bad,'ratio',dT/(2*v) if v else None,flush=True)
if __name__=='__main__':
 for d in [1,3,5,7,9,11,13,15]:poly(d)
 for d in range(1,8):poly(d,True)

```

**hergeleitet (Prosa)** — Rohausgabe:

```text
PolyD 1 m 3 n,s,v,B,N,dT 1 0 1 0 1 0 brank 27 badbasis 0 ratio 0.0
PolyD 3 m 20 n,s,v,B,N,dT 9 3 6 3 6 3 brank 156 badbasis 0 ratio 0.25
PolyD 5 m 54 n,s,v,B,N,dT 18 1 17 3 15 2 brank 421 badbasis 0 ratio 0.058823529411764705
PolyD 7 m 144 n,s,v,B,N,dT 67 30 37 27 40 24 brank 1053 badbasis 0 ratio 0.32432432432432434
PolyD 9 m 230 n,s,v,B,N,dT 72 6 66 12 60 9 brank 1779 badbasis 0 ratio 0.06818181818181818
PolyD 11 m 408 n,s,v,B,N,dT 168 61 107 60 108 53 brank 2977 badbasis 0 ratio 0.24766355140186916
PolyD 13 m 609 n,s,v,B,N,dT 187 9 178 30 157 21 brank 4632 badbasis 0 ratio 0.05898876404494382
PolyD 15 m 1088 n,s,v,B,N,dT 489 231 258 201 288 171 brank 7740 badbasis 0 ratio 0.3313953488372093
FullS 1 m 20 n,s,v,B,N,dT 9 3 6 3 6 3 brank 120 badbasis 36 ratio 0.25
FullS 2 m 75 n,s,v,B,N,dT 39 19 20 18 21 17 brank 425 badbasis 126 ratio 0.425
FullS 3 m 210 n,s,v,B,N,dT 119 69 50 63 56 57 brank 1155 badbasis 336 ratio 0.57
FullS 4 m 490 n,s,v,B,N,dT 294 189 105 168 126 147 brank 2646 badbasis 756 ratio 0.7
FullS 5 m 1008 n,s,v,B,N,dT 630 434 196 378 252 322 brank 5376 badbasis 1512 ratio 0.8214285714285714
FullS 6 m 1890 n,s,v,B,N,dT 1218 882 336 756 462 630 brank 9990 badbasis 2772 ratio 0.9375
FullS 7 m 3300 n,s,v,B,N,dT 2178 1638 540 1386 792 1134 brank 17325 badbasis 4752 ratio 1.05

```

## Anhang C. CopyY: vollständiger Code für Scherwert 1 und Änderung für Scherwert 0

**hergeleitet (Prosa)** — Der Code ergänzt den reinen Ω-Raum um die in (Copy) beschriebene Y-Kopie. Die Roh-Brent-Koeffizientenmatrix bleibt bei beiden Scherwerten dieselbe. Alle Ränge exakt über GF(2).

```python
# GF(2) polynomial coefficient linear algebra, z=1. Not generic rank.
from math import comb
from itertools import product

def mon3(d): return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def xors(items):
 r=0
 for x in items:r^=x
 return r
def elim(cols):
 basis={}; ker=[]
 for i,c in enumerate(cols):
  b=1<<i
  while c:
   k=c.bit_length()-1
   if k not in basis: basis[k]=(c,b);break
   v,u=basis[k];c^=v;b^=u
  if not c:ker.append(b)
 return basis,ker
def bits(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def apply(cols,b):return xors(cols[i] for i in bits(b))
def coords(cols):
 basis,_=elim(cols)
 def f(v):
  b=0
  while v:
   k=v.bit_length()-1
   if k not in basis:return None
   x,y=basis[k];v^=x;b^=y
  return b
 return f
class Ring:
 def __init__(self):self.ind={};self.mon=[]
 def bit(self,e):
  if e not in self.ind:self.ind[e]=len(self.mon);self.mon.append(e)
  return 1<<self.ind[e]
 def mul(self,p,i):
  r=0
  for k in bits(p):
   tag,*e=self.mon[k];e[i]+=1
   r^=self.bit((tag,*e))
  return r
 def raw(self,p,i):
  r=0
  for k in bits(p):
   tag,*e=self.mon[k]
   if not tag:
    e[i]+=1;r^=self.bit((tag,*e))
   else:
    e[6+i//3]+=1
    for j in [i%3,i%3+3]:
     e[j]+=1;r^=self.bit((tag,*e));e[j]-=1
  return r
 def part(self,p,tag):return xors(1<<k for k in bits(p) if self.mon[k][0]==tag)
def poly(d,full=False,copyY=False):
 ring=Ring();q=[];p=[]
 if not full:
  for mo in mon3(d):
   co=[0]*(d+1)
   for b in product(*(range(i+1) for i in mo)):
    if all(comb(a,k)%2 for a,k in zip(mo,b)):
     co[sum(b)]^=ring.bit((0,*(a-k for a,k in zip(mo,b)),*b))
   for j in range((d+1)//2):
    if co[2*j] or co[2*j+1]:
     q.append(co[2*j]^ring.bit((1,*mo,2*j,0,0)))
     p.append(co[2*j+1]^ring.bit((1,*mo,2*j+1,0,0)))
 else:
  def mon6(d):
   for b in range(d+1):
    for ma in mon3(d-b):
     for mb in mon3(b):yield (*ma,*mb)
  def atom(m,i):
   e=list(m);e[i]+=1;return ring.bit((0,*e))
  for mo in mon6(d):
   mo=tuple(2*i for i in mo)
   for i in range(3):q.append(atom(mo,i));p.append(atom(mo,i+3))
  for mo in mon6(d-1):
   mo=tuple(2*i for i in mo)
   co=[0]*4
   for b in product(range(2),repeat=3):
    e=list(mo)
    for i in range(3):e[i+3*b[i]]+=1
    co[sum(b)]^=ring.bit((0,*e))
   q.extend([co[0],co[2]]);p.extend([co[1],co[3]])
 if copyY:
  def cp(f):return xors(ring.bit((1,*ring.mon[k][1:],0,0)) for k in bits(f))
  q=[qj^cp(qj^pj) for qj,pj in zip(q,p)]
 m=len(q)
 A=lambda c,i:ring.mul(c,i)
 Q=[x^y for x,y in zip(q,p)]
 def L(c,i):return A(c,i)^A(c,i+3)
 qA=[[L(c,i) for c in Q] for i in range(3)]
 bas0,ker0=elim(qA[0]);assert not ker0
 def inner(basis):
  hq=[[apply(qA[i],h) for h in basis] for i in range(3)]
  bb,_=elim(hq[0]);
  def proj(x):
   r=0
   while x:
    k=x.bit_length()-1
    if k in bb:x^=bb[k][0]
    else:r^=1<<k;x^=1<<k
   return r
  shift=len(ring.mon)+1
  cols=[proj(hq[1][j])^(proj(hq[2][j])<<shift) for j in range(len(basis))]
  return [apply(basis,h) for h in elim(cols)[1]]
 H=inner([1<<j for j in range(m)]);W=inner(H)
 psi=[ring.part(A(pj,0)^A(qj,3),0) for pj,qj in zip(p,q)]
 E=[apply(H,h) for h in elim([apply(psi,h) for h in H])[1]]
 n=len(H);s=len(W);v=n-s;N=len(E)
 toq=coords(qA[0]);lift=[[toq(apply(qA[i],h)) for h in E] for i in range(3)]
 assert all(x is not None for arr in lift for x in arr)
 qE=[apply(Q,h) for h in E]
 dat=[]
 for i in range(3):
  for j in range(N):
   qi=qE[j];pi=apply(p,lift[i][j]);rel=L(L(qi,i),i)
   row=ring.part(L(pi,0)^A(qi,i+3),0) if i else 0
   ub=ring.part(L(pi,i),1)
   dat.append((rel,row if i==1 else 0,row if i==2 else 0,ub))
 sh=len(ring.mon)+1
 cols=[xors(c<<(j*sh) for j,c in enumerate(t)) for t in dat]
 dT=len(elim(cols)[1])
 raw=[];target=[]
 for i in range(3):
  for l in range(2):
   for k,arr in enumerate([p,q]):
    for j,c in enumerate(arr):
     raw.append(ring.raw(c,i+3*l));target.append((1<<(i*m+j)) if l==k else 0)
 br,ker=elim(raw); bad=sum(bool(apply(target,b)) for b in ker)
 print('CopyY' if copyY else 'FullS',d,'m',m,'n,s,v,B,N,dT',n,s,v,n-N,N,dT,'brank',len(br),'badbasis',bad,'ratio',dT/(2*v) if v else None,flush=True)
if __name__=='__main__':
 for d in [1,2,7]:poly(d,True,True)

```

**hergeleitet (Prosa)** — Rohausgabe für z=1:

```text
CopyY 1 m 20 n,s,v,B,N,dT 9 3 6 3 6 3 brank 168 badbasis 0 ratio 0.25
CopyY 2 m 75 n,s,v,B,N,dT 39 19 20 18 21 17 brank 606 badbasis 0 ratio 0.425
CopyY 7 m 3300 n,s,v,B,N,dT 2178 1638 540 1386 792 1134 brank 24912 badbasis 0 ratio 1.05

```

**hergeleitet (Prosa)** — Für z=0 wurden ausschließlich die folgenden beiden Codezeilen geändert (der rohe Y-Datensatz bleibt unverändert):

```diff
--- /tmp/zv_copy.py	2026-12-07 19:16:21.118224616 +0000
+++ /tmp/zv_copy0.py	2026-12-07 19:16:35.596889124 +0000
@@ -89,8 +89,8 @@
   q=[qj^cp(qj^pj) for qj,pj in zip(q,p)]
  m=len(q)
  A=lambda c,i:ring.mul(c,i)
- Q=[x^y for x,y in zip(q,p)]
- def L(c,i):return A(c,i)^A(c,i+3)
+ Q=q
+ def L(c,i):return A(c,i)^A(ring.part(c,1),i+3)
  qA=[[L(c,i) for c in Q] for i in range(3)]
  bas0,ker0=elim(qA[0]);assert not ker0
  def inner(basis):

```

**hergeleitet (Prosa)** — Rohausgabe für z=0:

```text
CopyY 1 m 20 n,s,v,B,N,dT 6 0 6 0 6 0 brank 168 badbasis 0 ratio 0.0
CopyY 2 m 75 n,s,v,B,N,dT 21 0 21 0 21 1 brank 606 badbasis 0 ratio 0.023809523809523808
CopyY 7 m 3300 n,s,v,B,N,dT 792 0 792 0 792 252 brank 24912 badbasis 0 ratio 0.1590909090909091

```
