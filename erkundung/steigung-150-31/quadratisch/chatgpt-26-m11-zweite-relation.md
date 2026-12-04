Außerhalb der Stufen, ungeprüft, kein Status.

# m=11, r=54: Ableitung der einzigen linearen Relation

## 0. Fehlerkontrolle und Lesestand

**hergeleitet (Prosa)** — In den hier nachgerechneten Stellen von C24, C25 und SOL2 finde ich keinen weiteren algebraischen Fehler. Insbesondere stimmen die Normierung (25.18), die Produktregel (25.2) und die Vorzeichen in (25.7)–(25.8). Der in C25 §2.3 benötigte konstante Eingaberaum C lässt sich ohne zusätzliche Annahme aus L4 gewinnen; die vollständige Rechnung steht in §1. Ein allgemeiner Schluss von einer verschwindenden z-Ableitung auf konstante Koeffizienten wird nicht benutzt. Die beiden Alternativen des Hauptprofils mit ρ=1 bleiben offen; es entstehen jedoch zusätzliche notwendige Relationen und ein neuer zweiter Koszul-Fehlerfilter. Dies ist keine vollständige unabhängige Kontrolle aller früheren Ausschlüsse in SOL2.

**übernommen (Quelle)** — Lesestand main: `0987bb3f56b425798a81536c88e4e5d5886b1ca1`. Gelesen: `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md` (C24), `erkundung/steigung-150-31/quadratisch/chatgpt-25-m11-bewegte-restprofile.md` (C25), `erkundung/sol-m11-zwei/herleitung.md` (SOL2). Ergänzend die gemeinsame Blockrechnung (1)–(8) in `erkundung/sol-m11/herleitung.md` (SOL1) sowie L4 in `erkundung/steigung-150-31/uebergabe-chatgpt.md` (Übergabe). Die übrigen Bausteine werden an den unten ausdrücklich angegebenen Fundstellen in diesen Dateien verwendet. Die ausgeschlossenen Dateien und Verzeichnisse wurden nicht aufgerufen. Derselbe Rahmen SC, FE, 2≠0, keine Änderung des Rahmens oder des Repositories, kein Lean.

**übernommen (Quelle)** — Notation aus C24 §0, C25 §0 und SOL2, „Rahmen und Richtungsabschlüsse“ / „Bewegte Rohnormale“: $K'=S=JP_1$, $\dim K'=21$, $\dim K''=34$, $\dim J=11$, $\dim H=4$, $V_0=0$, $e=h_*=0$, $\dim Z=12$, $d=d_\Omega=R=1$. $P$ ist die Quotientenprojektion modulo $K''$, $B(x)=P(b_0x)$, $L=Fv_0=\ker(B|_{K'})$, $U=K'\cap F^\Omega$, $M=K''\cap F^\Omega$, $N=U\oplus Z$. $K''=K'+M$, $\dim M/N=1$, $\Xi(M)=L$, $\ker\Xi=K'\oplus Z$. Auf dem Ausnahmeblock $B_*$ ist $m_0=a_\mu=t_*$; $m_0M\subseteq M$. $\ell=a_\lambda$ mit generischer, bezüglich z konstanter Richtung $\lambda=(1,T)$. Auf den übrigen Blöcken ist $M_B=N_B$ unter den Fasermultiplikatoren invariant. Es gilt $L\cap J=L\cap U=0$, $\Xi(b_0v_0)=v_0$, $c_\lambda v_0\in M$ und $P(\ell y)=q\zeta$ für $y\in K''$ mit $\Xi(y)=qv_0$, wobei $\zeta\ne0$. (SOL1 (1)–(5); C24 (24.1)–(24.2); C25 §0.)

**übernommen (Quelle)** — Die Rohnormale des bewegten Blocks ist $n(z)=n^{(0)}+zn^{(1)}=(-t_*,\mu_1,\mu_2)$, mit unabhängigen konstanten Koeffizienten. Für $\mu'=\alpha_d\mu+\beta_d\lambda$ gilt $\beta_d\ne0$, und auf $B_*$ gilt $c_\mu\ne0$ sowie $b_0c_\mu=\alpha_d c_\mu+\beta_d c_\lambda$. $b_0$ ist auf $B_*$ nicht affin in den a-Koordinaten. (SOL1, „Gemeinsame Blockrechnung“, „Projektion in der Nullrichtung“, (3)–(4); SOL2, „Positiver Projektionsrang“.)

## 1. Teil 0: Konstanz des Eingaberaums C und Fortbestand des früheren Ausschlusses

**übernommen (Quelle)** — In den beiden bewegten Profilen gilt $u_\mu|_H=\varphi v_0$, $u_\lambda|_H=\varphi p$ mit $p\ne0$ (im Profil $t_\lambda=0$ liegt p in L). Der gemeinsame Kern der beiden gerichteten ersten Fehler auf H ist also $C=\ker\varphi$, $\dim C=3$. Wegen der Unabhängigkeit von λ und μ ist dies auch der gemeinsame Kern von $u_1,u_2$ auf H. Für $c\in C$ liefert SOL1 (8) $w_\mu(c)\in L\cap U=0$. (SOL2, „Bewegte Rohnormale“, „Verbleibende Zweige“.)

**hergeleitet (Prosa)** — Zunächst leite ich alle zweiten Fehler auf C ohne Annahme seiner Konstanz her. Für $c=q_z\xi\in C$ seien $a_i c=q_z\eta_i$ ($i=1,2$) die eindeutigen Fortsetzungen. Hier ist $q_z=q-zp_\beta$. Mit festgehaltenen Eingabekoeffizienten definiere

$$R_i(X;\xi,\eta_i)=A_0(X)q_X\eta_i-A_i(X)q_X\xi,\qquad A_i(X)=A_i+XB_i,$$

**hergeleitet (Prosa)** — wobei die Rohzeilen als Diagonalmultiplikatoren gelesen werden. Setze $D_z=A_0(z)$. Nach L4 gelten $R_i(z)=0$, $R_i'(z)=-D_zu_i(c)=0$, $R_i''(z)=-2D_zw_i(c)$. Totale Ableitung der ersten beiden Nullgleichungen, noch ohne Kenntnis der zweiten Fehler, ergibt

$$R_i(z;\dot\xi,\dot\eta_i)=0,\qquad R_i'(z;\dot\xi,\dot\eta_i)=-R_i''(z;\xi,\eta_i).$$

**hergeleitet (Prosa)** — Somit liegt $c^d=q_z\dot\xi$ in H, mit den beiden Fortsetzungen $q_z\dot\eta_i$, und $2w_i(c)=-u_i(c^d)$. Erst nach diesen zwei Rechnungen in den ursprünglichen festen Richtungen kombiniere ich mit μ. Es folgt $0=2w_\mu(c)=-u_\mu(c^d)=-\varphi(c^d)v_0$, also $c^d\in C$. Damit $w_1(c)=w_2(c)=0$. Insbesondere verschwinden auch $w_\lambda,w_\mu$ auf C. Diese Ableitung differenziert μ nicht; sie kombiniert zwei bereits hergeleitete Gleichungen. (Übergabe L4; SOL1 (8).)

**hergeleitet (Prosa)** — Aus D2* und $u_i(c)=w_i(c)=0$ folgt $c_i\psi(c)=0$; da $c_1,c_2$ auf Ω nicht gleichzeitig verschwinden, ist $\psi(c)=0$. Umgekehrt gilt für $h\in H_e$ nach D2* $b_0u_\mu(h)=w_\mu(h)\in K'$. Anwenden von Ξ und $\Xi(b_0v_0)=v_0$ liefert $\varphi(h)v_0=0$. Also ist $H_e=C$. Dieser Schluss gilt für beide bewegten Profile. Insbesondere bezeichnet C im Hauptprofil tatsächlich denselben strukturell definierten Raum (gemeinsamer Fehlerkern und ψ-Kern), nicht einen zusätzlich gewählten Unterraum.

**hergeleitet (Prosa)** — Nun die stärkere Konstanzaussage. Das Polynom $R_i(X)$ hat Grad höchstens zwei in der unabhängigen formalen Variablen X. Taylorentwicklung um z bei eingefrorenen Koeffizienten ergibt

$$R_i(X)=R_i(z)+(X-z)R_i'(z)+\tfrac12(X-z)^2R_i''(z).$$

**hergeleitet (Prosa)** — Alle drei Taylorwerte verschwinden auf C. Somit ist $R_i(X)\equiv0$ für i=1,2. Insbesondere sind die sechs folgenden Vektorgleichungen äquivalent zu den beiden identisch verschwindenden Rohpolynomen:

```text
A₀ q η_i − A_i q ξ = 0,
B₀ q η_i − A₀ p_β η_i − B_i q ξ + A_i p_β ξ = 0,
−B₀ p_β η_i + B_i p_β ξ = 0,       i=1,2.       (26.1)
```

**hergeleitet (Prosa)** — Dies ist ein gemeinsames lineares System mit z-unabhängigen Koeffizienten für das Tripel $(\xi,\eta_1,\eta_2)$. Sei $\mathcal K^0$ sein Kern über dem Koeffizientenkörper vor Adjunktion von z (und gegebenenfalls T). Die Kernbildung vertauscht mit der Körpererweiterung. Die Projektion auf ξ ist auf diesem Kern injektiv: Für ξ=0 liefern $R_i(z)=D_zq_z\eta_i=0$ die Gleichungen $\eta_i=0$, da $D_z$ punktweise invertierbar und $q_z$ injektiv ist. Das projizierte Bild über F ist genau $q_z^{-1}C$: Jede Lösung von (26.1) ergibt bei X=z die beiden Abschlüsse, über $R_i'(z)=0$ die beiden verschwindenden ersten Fehler und liegt daher in C. Die umgekehrte Inklusion wurde oben hergeleitet. Damit

$$\dim\mathcal K^0=3,\qquad C=q_z\bigl(\operatorname{pr}_\xi\mathcal K^0\otimes F\bigr).\tag{26.2}$$

**hergeleitet (Prosa)** — Insbesondere kann man drei bezüglich z konstante Eingabebasisvektoren $\xi_1,\xi_2,\xi_3$ samt ihren konstanten Fortsetzungen wählen. Für die dadurch gegebenen Basisvektoren $c_i=q_z\xi_i$ von C gilt $\nabla c_i=0$, wobei $\nabla(q_z\xi)=q_z\dot\xi$. Die Leibnizregel liefert $\nabla C\subseteq C$. Ebenso besitzt $CP_1$ eine konstante Eingabebasis, weil auch die Fortsetzungskoeffizienten in (26.1) konstant gewählt werden können. Der Beweis über den konstanten Kern ist stärker als eine bloße Ableitungsstabilität; in positiver Charakteristik wird keine unzulässige Umkehrung einer solchen Stabilität benutzt. (Übergabe L4; SOL2, „Verbleibende Zweige“.)

**hergeleitet (Prosa)** — Der Ausschluss in C25 §2.3 ist damit gesichert. Im Profil $(1,1,0,1,1)$ sind nach (25.19)–(25.21) $0\ne k\in D_{d_\delta}(H)$, $a_k=\varphi(k)\ne0$, $h^d=y+m_0k$ und $0\ne x=(d_\delta-s_\delta)k\in C$. Für $\delta'=a_d\delta+b_d\mu$ ergibt (25.2), mit $\nabla k=a_k m_0k+y_1$, $y_1\in H$,

$$\nabla x=(d_\delta-s_\delta)y_1+m_0(a_k x+b_d k)+(a_d d_\delta-s_\delta')k.$$

**hergeleitet (Prosa)** — Da $\nabla x\in C$, ergibt dies genau die formale Relationsspalte (25.22) auf H. Der $X_\mu$-Koeffizient $a_k x+b_dk$ ist nichtnull (Anwendung von φ würde sonst zunächst $b_d=0$ ergeben, dann $x=0$). Die Spalte (25.21) besitzt keinen $X_\mu$-Koeffizienten. Also liegen zwei unabhängige lineare Relationen auf H vor, entgegen ρ=1. Dieser Ausschluss bleibt bestehen. (C25 §2.3.)

## 2. Hauptprofil (1,1,1,1,1): allgemeine Ableitungsrechnung

**übernommen (Quelle)** — In diesem Profil sind $E=\langle p,v_0\rangle$, $B(p)=b\zeta\ne0$, $u_\lambda=\varphi p$, $u_\mu=\varphi v_0$ auf H, $p,v_0\notin J$. Setze $\sigma=t_*-1/b$, $D=X_\mu-\sigma X_0$, $F_L=X_\lambda+\tau_0X_0$ und $P_c=(1,-\tau_0,\sigma)$ in den Koordinaten $(X_0,X_\lambda,X_\mu)$. Es gilt $D(a)p=F_L(a)v_0$. Bei ρ=1 ist $J=HP_1$, und der einzige lineare Relationsraum auf H hat Dimension eins; auf C gibt es keine lineare oder quadratische Relation. (C24 §3, (24.13)–(24.16); C25 §1; SOL2, „Rahmen und Richtungsabschlüsse“, „Verbleibende Zweige“.)

**hergeleitet (Prosa)** — Im Folgenden sind Punkte über Linearformen ihre Koeffizientenableitungen in den ursprünglichen festen Variablen $X_0,X_1,X_2$. Insbesondere $\dot F_L=\tau_0'X_0$, $\dot D=X_{\mu'}-\sigma'X_0$. Formale Auswertung und totale Ableitung werden nicht verwechselt. Für eine beliebige homogene Linearform $A$ und $x\in H$ gilt (25.2) in der allgemeinen Fassung

$$\nabla(A(a)x)=A(a)\nabla x+\dot A(a)x+u_A(x),\tag{26.3}$$

**hergeleitet (Prosa)** — wobei $u_A$ nur aus den räumlichen Koeffizienten von A gebildet wird. Die Formel folgt durch Leibnizregel aus (25.2) für die zwei festen Koordinatenrichtungen; insbesondere berücksichtigt sie auch Ableitungen der Skalare in A. Sie benutzt die Zugehörigkeit $A(a)x\in J$, die für $x\in H$ gilt.

**hergeleitet (Prosa)** — Wähle $h\in H$ mit $\varphi(h)=1$ und die aus §1 erhaltene konstante Eingabebasis $c_1,c_2,c_3$ von C. Dann $\nabla c_i=0$. Schreibe eine nichtnullige lineare Relationsspalte als

$$r_1=h f+\sum_{i=1}^3 c_i R_i,\qquad f=\varphi(r_1)\ne0,\quad f,R_i\in\mathcal P_1.\tag{26.4}$$

**hergeleitet (Prosa)** — Das Nichtverschwinden von f folgt daraus, dass auf C keine lineare Relation existiert. Für beide Normalformen aus C25 (25.5)–(25.6) ist $k_H=h^d+j\in H$, mit $h^d=\nabla h$ und $j\in HP_1=J$. Schreibe $k_H=\alpha h+\sum_i d_i c_i$.

### 2.1 Reiner Lift: genaue zweite Relationsspalte und ihr Hindernis

**übernommen (Quelle)** — In dieser Lage $p=F_L(a)j$, $v_0=D(a)j$. Der Punkt $P_c$ ist ein tatsächlicher Y-Faserpunkt, konstant in den ursprünglichen a-Koordinaten, und $B(j)$ ist ein Nichtnull-σ-Eigenvektor des von $m_0$ induzierten Quotientenoperators. Seine Y-Quotientenklasse ist auf $P_c$ getragen und nichtnull. (C25 (25.9)–(25.14).) Die vollen Quotienten- und Nichtüberlappungsbedingungen werden hier beibehalten, nicht aus der bloßen Existenz von j abgeleitet.

**hergeleitet (Prosa)** — Auf h gilt für jede feste oder bewegte Linearform A in dieser Liftlage die Fehleridentität $u_A(h)=[A(a)-A(P_c)]j$. Denn sie gilt für die räumlich unabhängigen Richtungen λ,μ, und der X₀-Koeffizient hebt sich in der Differenz weg. Auf C sind sämtliche $u_A=0$. Wende (26.3) auf die Nullauswertung von (26.4) an:

$$\begin{aligned}
0&=f(a)h^d+\dot f(a)h+u_f(h)+\sum_i\dot R_i(a)c_i\\
 &=f(a)k_H+\dot f(a)h+\sum_i\dot R_i(a)c_i-f(P_c)j.
\end{aligned}\tag{26.5}$$

**hergeleitet (Prosa)** — Wähle einen formalen linearen Vertreter $Q_j=h g+\sum_i c_i G_i$ von j in $H\otimes\mathcal P_1$. Dies ist möglich wegen $J=HP_1$. Die tatsächlich erhaltene zweite formale Relation lautet

$$r_\nabla=h(\dot f+\alpha f)+\sum_i c_i(\dot R_i+d_i f)-f(P_c)Q_j.\tag{26.6}$$

**hergeleitet (Prosa)** — Ihre Unabhängigkeit von $r_1$ ist genau die Verletzung des folgenden expliziten Gleichungssystems für einen Skalar χ:

$$\dot f+(\alpha-\chi)f=f(P_c)g,\qquad \dot R_i-\chi R_i+d_i f=f(P_c)G_i\quad(i=1,2,3).\tag{26.7}$$

**hergeleitet (Prosa)** — Dies beantwortet den Unabhängigkeitsvergleich zunächst für $f(P_c)\ne0$: Gerade der Term $-f(P_c)Q_j$ verhindert den Schluss aus C25 §2.3. Tatsächlich kann man den Vertreter

$$Q_j=\frac{h(\dot f+\alpha f)+\sum_i c_i(\dot R_i+d_i f)}{f(P_c)}$$

**hergeleitet (Prosa)** — wählen. Nach (26.5) wertet dieser genau zu j aus, und (26.6) wird mit dieser Wahl die formale Nullspalte. Andere Vertreter unterscheiden sich bei ρ=1 um ein Vielfaches von $r_1$. Damit liefert die einmalige Ableitung in diesem Unterfall keine von $r_1$ unabhängige Relation, solange man nur die bisherige Zugehörigkeit $j\in HP_1$ kennt. Dies ist keine konstruierte Brent-Zerlegung; es ist die exakte Auflösung des formalen Ableitungsterms.

**hergeleitet (Prosa)** — Bei $f(P_c)=0$ verschwindet der j-Term. Nun wäre eine zweite Relation vorhanden, falls die folgenden Gleichungen verletzt sind:

$$\dot f=(\chi-\alpha)f,\qquad \dot R_i=\chi R_i-d_i f.\tag{26.8}$$

**hergeleitet (Prosa)** — Folglich müssen im noch möglichen ρ=1-Zweig die projizierte Form f und die Klassen der $R_i$ modulo f die in (26.8) vorgegebene Ableitungsstabilität besitzen. Durch Normierung eines Nichtnullkoeffizienten von f auf 1 erhält man $\dot f=0$, $\chi=\alpha$ und $\dot R_i=\alpha R_i-d_i f$. In positiver Charakteristik folgt aus $\dot f=0$ allein keine Konstanz über dem ursprünglichen Koeffizientenkörper. Die Gleichungen zeigen zugleich, welcher Term bei $f(P_c)=0$ noch die Unabhängigkeit verhindern kann: Die Ableitungsanteile in H und die Ableitungen der Relationskoeffizienten können genau ein Vielfaches der alten Relationsspalte ergeben. Die bloße Konstanz der Eingabebasis von C verbietet dies nicht.

**offen** — Der reine Lift bleibt in beiden Unterfällen offen. Bei $f(P_c)\ne0$ ist (26.7) mit der formalen Freiheit des Vertreters von j verträglich; gebraucht wird ein zusätzlicher Widerspruch zu den Quotienten-/Faserbedingungen (25.9)–(25.13), nicht bloß ein erneutes Anwenden von ∇ auf (26.4). Bei $f(P_c)=0$ genügte beispielsweise die Unvereinbarkeit der expliziten Ableitungsstabilität (26.8) mit diesen Bedingungen. Eine solche Unvereinbarkeit wird hier nicht hergeleitet.

### 2.2 Echter Rangabfall: die Proportionalitätsalternative von (25.7)

**übernommen (Quelle)** — Hier gelten (25.4)–(25.8) mit $a_c\ne0$:

$$r_1=D x-F_L y,\qquad p=F_L(a)j+a_c x,\qquad v_0=D(a)j+a_c y,$$

**übernommen (Quelle)** — mit unabhängigen $x,y\in H$, $j\in HP_1$, $h^d+j\in H$. Schreibe $a_x=\varphi(x)$ und $a_y=\varphi(y)$, nicht beide null. C25 (25.8) besagt unter der ρ=1-Proportionalitätsannahme

$$\lambda(P_c')=-a_c a_x,\qquad \mu(P_c')=-a_c a_y.\tag{26.9}$$

**hergeleitet (Prosa)** — Hier folgt die Proportionalität bereits aus ρ=1; ihre Folgen müssen gegen die übrige Struktur geführt werden. In den festen Variablen ist $\varphi(r_1)=a_xD-a_yF_L$. Es gilt $a_x\ne0$: Andernfalls wäre diese nichtnullige projizierte Form proportional zu $F_L$, insbesondere ihre räumliche Richtung proportional zur generischen Richtung $\lambda=(1,T)$. Die projektive Linie der projizierten Relationsform ist aber vor Adjunktion von T definiert: Der lineare Relationsraum auf H ist eindimensional und durch die ursprünglichen festen Koordinatenmultiplikatoren bestimmt, C ist der gemeinsame Kern von $u_1,u_2$, und die Projektion nach $H/C$ (eindimensional) definiert die Linie unabhängig von der Wahl des Skalars φ. Deren räumlicher Koeffizientenquotient kann daher nicht der transzendente T sein. Diese Argumentation betrifft nur die Projektivklasse von f, nicht die Konstanz ihrer gewählten Koeffizienten in z.

**hergeleitet (Prosa)** — Wähle nun $h=x/a_x$, also $\varphi(h)=1$, und $k_c=y-a_yh\in C\setminus\{0\}$. Die Wahl von h ändert die Gültigkeit von $h^d+j\in H$ nicht, denn die Differenz zweier normalisierter h liegt in C und §1 gibt $\nabla C\subseteq C$. Schreibe $f=a_xD-a_yF_L$. Die Relation und Fehlerbilder lauten

$$r_1=f h-F_L k_c,\qquad u_f(h)=a_xv_0-a_yp=f(a)j+a_c a_x k_c.\tag{26.10}$$

**hergeleitet (Prosa)** — Wende (26.3) an. Weil $u_{F_L}(k_c)=0$, ist die Ableitung der Nullauswertung exakt die Auswertung der folgenden formalen Spalte:

$$r_\nabla=f(h^d+j)+\dot f\,h-F_L\nabla k_c+(a_c a_x-\tau_0')X_0 k_c.\tag{26.11}$$

**hergeleitet (Prosa)** — Dies ist (25.7), nun in der Basis aus h und C geschrieben, einschließlich der Koeffizientenableitungen von $a_x,a_y$ in $\dot f$. Angenommen, diese Spalte ist $\chi r_1$. Das ist die notwendige Alternative bei ρ=1. Ihre Auswertung als **formale Koeffizientenspalte am Punkt** $P_c$ (nicht als Vektor der Verfahrenkoordinaten) liefert

$$\dot f(P_c)h+(a_c a_x-\tau_0')k_c=0.$$

**hergeleitet (Prosa)** — Wegen der Unabhängigkeit von h und $k_c$ folgt $\tau_0'=a_c a_x$ und $\dot f(P_c)=0$. Schreibe $h^d+j=\alpha h+c$ mit $c\in C$. Vergleich der Komponenten in $H=Fh\oplus C$ von (26.11) mit $\chi r_1$ ergibt

$$\dot f=(\chi-\alpha)f,\qquad f c-F_L(\nabla k_c-\chi k_c)=0.$$

**hergeleitet (Prosa)** — Weil f und $F_L$ unabhängige Linearformen sind ($a_x\ne0$), und die beiden H-Koeffizienten in der zweiten Gleichung nicht von den formalen Variablen abhängen, ist $c=0$ und $\nabla k_c=\chi k_c$. Damit ergibt sich die folgende Verschärfung der Proportionalitätsalternative:

$$\boxed{h^d+j=\alpha h,\quad \nabla k_c=\chi k_c,\quad \dot f=(\chi-\alpha)f,\quad \tau_0'=a_c a_x.}\tag{26.12}$$

**hergeleitet (Prosa)** — Insbesondere ist $Fk_c$ eine unter ∇ stabile Eingabelinie innerhalb des konstanten Raums C, und die projizierte Linearform f besitzt eine stabile projektive Ableitungsrichtung. Weiter ist $\tau_0'\ne0$. Aus $\dot f(P_c)=0$ und $f(P_c)=0$ folgt $a_x\mu(P_c')-a_y\lambda(P_c')=0$; mit $\lambda(P_c')=-\tau_0'$ erhält man genau das zweite Vorzeichen aus (26.9). Diese Herleitung liefert also keine Unabhängigkeit von (25.7); sie charakterisiert genauer, was deren Abhängigkeit verlangt. Weder $\nabla k_c\in C$ noch die Konstanz der Eingabebasis von C erzwingen $k_c=0$.

## 3. Neuer Filter: zweiter Fehler der verschobenen dritten Koszul-Syzygie

**hergeleitet (Prosa)** — Die einmalige Ableitung liefert in beiden Lagen noch keinen vollständigen Ausschluss. Es gibt jedoch eine zusätzliche Rechnung aus L4, die im Hauptprofil keinen weiteren Relationsrang benötigt. Für Linearformen A,B (hier B als formale Linearform, nicht als Quotientenabbildung) bezeichne $\operatorname{coeff}(A),\operatorname{coeff}(B)$ ihre drei Koeffizienten in den ursprünglichen festen Variablen. Für $h\in H$ definiere das Syzygientripel

$$s_{A,B}(h)=\operatorname{coeff}(B)A(a)h-\operatorname{coeff}(A)B(a)h\in J^3_0.$$

**hergeleitet (Prosa)** — Seine erste und zweite Fehlerformel folgen direkt durch Ausmultiplizieren (Übergabe §2.2, L4; C24 (24.10) für die linearen Relationen):

$$u(s_{A,B}(h))=B(a)u_A(h)-A(a)u_B(h),\qquad Q(s_{A,B}(h))=B(b)\pi(A(a)h)-A(b)\pi(B(a)h).\tag{26.13}$$

**hergeleitet (Prosa)** — Setze $s=s_{F_L,D}(h)$ mit $\varphi(h)=1$. Die gekoppelte Fehlergleichung $D(a)p=F_L(a)v_0$ gibt $u(s)=0$. Für beide Normalformen schreibe $a_c=0$ im reinen Lift, sonst $a_c\ne0$ wie in §2.2. Die Produktregel (26.3) ergibt

$$\nabla(F_L(a)h)=F_L(a)(h^d+j)+\dot F_L(a)h+a_c x,$$
$$\nabla(D(a)h)=D(a)(h^d+j)+\dot D(a)h+a_c y.$$

**hergeleitet (Prosa)** — Im reinen Lift werden die letzten Terme als null gelesen, also ohne Wahl von x,y. Die totale Ableitung der Eingabekoeffizienten aller drei Komponenten von s, in denselben festen Variablen, ergibt im echten Rangabfall

$$\nabla s=s_{F_L,D}(h^d+j)+s_{F_L,\dot D}(h)+s_{\dot F_L,D}(h)+a_c r_1.\tag{26.14}$$

**hergeleitet (Prosa)** — Im reinen Lift fehlt lediglich der letzte Summand. Die Terme sind sämtlich Syzygien. Der erste hat ersten Fehler null, weil $h^d+j\in H$ und die Kopplung auf ganz H über φ gilt. Da $P_c$ im reinen Lift konstant ist, liegt $\dot D$ in $\langle D,F_L\rangle$, und $\dot F_L=0$. Somit haben auch die beiden anderen Terme ersten Fehler null. L4 für das gesamte Tripel liefert daher $Q(s)=-u(\nabla s)/2=0$ im reinen Lift.

### 3.1 Echter Rangabfall bei ρ=1: genaue Berechnung von Q(s)

**hergeleitet (Prosa)** — Im echten Rangabfall gilt nach (26.9) und der Rohbewegung von μ:

$$\dot D=\alpha_d D+\beta_d F_L+a_c a_y X_0,\qquad \dot F_L=a_c a_x X_0.\tag{26.15}$$

**hergeleitet (Prosa)** — Für die erste Gleichung ist der konstante Restkoeffizient $\dot D(P_c)=-\mu(P_c')=a_c a_y$. Da (26.13) für eine konstante X₀-Komponente keinen gerichteten ersten Fehler enthält, erhält man einzeln

$$u(s_{F_L,\dot D}(h))=a_c a_y p,\qquad u(s_{\dot F_L,D}(h))=-a_c a_x v_0.$$

**hergeleitet (Prosa)** — Der erste Fehler der linearen Relation $r_1=D x-F_L y$ ist $u(r_1)=-u_\mu(x)+u_\lambda(y)=-a_xv_0+a_y p$. Dies folgt aus Anwendung von π auf ihre Nullauswertung: $\sum a_i\pi(r_{1,i})-\sum c_i r_{1,i}=-\sum u_i(r_{1,i})$. Damit liefert (26.14)

$$u(\nabla s)=2a_c(a_y p-a_xv_0).$$

**hergeleitet (Prosa)** — L4 für $u(s)=0$ ergibt die neue exakte Formel

$$\boxed{Q(s)=a_c(a_xv_0-a_y p)\in U.}\tag{26.16}$$

**hergeleitet (Prosa)** — Da $a_c\ne0$, folgt $a_xv_0-a_y p\in U$. Wäre $a_y=0$, so läge der Nichtnullvektor $a_xv_0$ in $L\cap U=0$, ein Widerspruch. Somit $a_y\ne0$. Wegen $B(p)\ne0$ und $v_0|_Y\ne0$ gilt folglich zwingend

$$\boxed{q_Y=1,\quad E\cap U=F(a_xv_0-a_y p),\quad B(a_xv_0-a_y p)=-a_y b\zeta\ne0.}\tag{26.17}$$

**hergeleitet (Prosa)** — Damit entfällt im echten Rangabfall der gesamte Unterfall $q_Y=2$ sowie die Alternative $\varphi(y)=0$. Dies ist ein zusätzlicher Ausschluss innerhalb des Hauptprofils, nicht der Ausschluss seiner gesamten Rangabfallalternative. Die Rechnung benötigt (26.9), also die Proportionalitätsfolge bei ρ=1; sie ist nicht pauschal für ρ=2 gültig.

### 3.2 Punktweise Ω-Gleichung und Vorzeichenkontrolle

**hergeleitet (Prosa)** — Definiere $g=F_L(a)c_\mu-D(a)c_\lambda$. Die zweite Gleichung von (26.13) ergibt mittels $D(b)=b_0D(a)+c_\mu$, $F_L(b)=b_0F_L(a)+c_\lambda$ sowie der beiden gerichteten ersten Fehler

$$Q(s)=g(\pi(h)+b_0h)+c_\mu p-c_\lambda v_0.\tag{26.18}$$

**hergeleitet (Prosa)** — Im reinen Lift ist $c_\mu p-c_\lambda v_0=g j$. Zusammen mit $Q(s)=0$ folgt auf Ω

$$g(\psi(h)+j|_\Omega)=0.\tag{26.19}$$

**hergeleitet (Prosa)** — Im echten Rangabfall liefert die Normalform dagegen $c_\mu p-c_\lambda v_0=g j+a_c(c_\mu x-c_\lambda y)$. Die Anwendung von π auf $D(a)x=F_L(a)y$ ergibt auf Ω genau

$$c_\mu x-c_\lambda y=D(a)\pi(x)-F_L(a)\pi(y)+a_xv_0-a_y p=f(a)\psi(h)+a_xv_0-a_y p.$$

**hergeleitet (Prosa)** — Dabei benutzt die letzte Gleichheit $\psi(x)=a_x\psi(h)$, $\psi(y)=a_y\psi(h)$ und die ursprüngliche Nullrelation. Vergleich von (26.16) mit (26.18) ergibt daher die genaue, davon verschiedene Gleichung

$$\boxed{g(\psi(h)+j|_\Omega)+a_c f(a)\psi(h)=0\quad\text{auf Ω}.}\tag{26.20}$$

**hergeleitet (Prosa)** — Der Term $a_cf(a)\psi(h)$ darf nicht gestrichen werden. Ohne ihn ergäbe sich im echten Rangabfall ein scheinbarer Rohgeradenträgerwiderspruch, weil der bewegte Punkt $P_c$ nicht auf zwei verschiedenen konstanten Rohgeraden liegen kann. Genau dieser Widerspruch ist mit der korrekten Formel nicht verfügbar. Auf Y liefert (26.17) zusammen mit (26.10) die zusätzliche Relation $f(a)j+a_ca_x k_c=0$ nach Einschränkung auf Y. Global ist dieser Vektor dagegen nichtnull und in U; er darf nicht als Nullrelation auf H behandelt werden. Weil $J=HP_1$ und $f(a)h=F_L(a)k_c$, gehört er sogar zu $CP_2\cap U$: Schreibt man $j=G(a)h+R_C(a)$ mit $R_C\in C\otimes\mathcal P_1$, wird er zu $G(a)F_L(a)k_c+f(a)R_C(a)+a_ca_x k_c$. Damit lautet eine zusätzliche kleine fehlende Aussage für den Rangabfall, dass gerade dieser aus der Ableitung gewonnene Vektor aus $CP_2\cap U$ keinen nichtnulligen B-Wert besitzen kann. Eine solche Inklusion ist bisher nicht hergeleitet.

### 3.3 Reiner Lift: neuer Rohgeradenträgerfilter

**hergeleitet (Prosa)** — Im reinen Lift lässt (26.19) einen echten Trägerschluss zu. Setze die Produkte mit ψ auf Y durch null fort und definiere

$$r=c_\mu\psi(h)=b_0v_0-w_\mu(h),\qquad w=r+c_\mu j.$$

**hergeleitet (Prosa)** — Nach D2* und $v_0\in L$ liegt $r\in M$; es gilt $\Xi(r)=v_0$. Für $j\in J$ gilt $c_\mu j,c_\lambda j\in M$ nach T17. Außerdem $P(\ell c_\mu j)=P(m_0c_\lambda j)=0$ (T17, $m_0M\subseteq M$). SOL1 (1) liefert deshalb $\Xi(c_\mu j)=0$. Insgesamt

$$w\in M,\qquad \Xi(w)=v_0,\qquad P(\ell w)=\zeta\ne0.\tag{26.21}$$

**hergeleitet (Prosa)** — Aus (26.19) folgt $g w=0$. Die Gleichung $g(\omega)=0$ bedeutet für eine Ω-Stelle ω genau, dass $P_c$ auf ihrer festen projektiven Rohgeraden liegt: In den affinen Richtungskoordinaten (λ,μ) ist der Differenzvektor zwischen $a^\omega$ und $P_c$ gerade $(F_L(a)^\omega,D(a)^\omega)$, und $g$ ist seine Determinante mit $(c_\lambda^\omega,c_\mu^\omega)$. Letzteres Paar ist auf Ω nicht gleichzeitig null. Die projektive Ebene $\operatorname{span}(a^\omega,b^\omega)$ ist dieselbe wie $\operatorname{span}(A^\omega,B^\omega)$ im rohen Rahmen. Hier ist der Punkt $P_c$ konstant nach (25.13).

**hergeleitet (Prosa)** — Auf allen Stabilisatorblöcken außer $B_*$ verschwindet der Beitrag zu $P(\ell w)$ durch die Blockinvarianz. Die Einschränkung $w|_{B_*}$ muss daher mindestens zwei verschiedene a-Fasern treffen: Auf nur einer Faser würde ℓ skalar wirken, und da $w|_{B_*}\in M_{B_*}$, wäre auch ihr Beitrag null. Auf $B_*$ liegt jede generische a-Faser in der bewegten Geraden $m_0=t_*$. Eine feste Rohgerade kann nicht mit dieser über F identisch sein (die Rohnormale ist echt bewegt); sie schneidet sie also in höchstens einem projektiven Punkt. Daraus folgt:

**hergeleitet (Prosa)** — Mindestens zwei verschiedene Ω-Fasern des Ausnahmeblocks müssen auf zwei verschiedenen festen Rohgeraden durch den tatsächlichen Y-Punkt $P_c$ liegen; auf ihnen ist $c_\mu(\psi(h)+j|_\Omega)$ nichtnull. Zugleich muss mindestens eine weitere Rohgerade im Ausnahmeblock $P_c$ verfehlen. Denn lägen alle Rohgeraden dort durch $P_c$, wäre $g=0$ auf dem ganzen Block. Da $D(a)=t_*-\sigma\ne0$ und $c_\mu\ne0$ dort, würde SOL1 (3) liefern

$$b_0=\alpha_d+\beta_d\frac{c_\lambda}{c_\mu}=\alpha_d+\frac{\beta_d}{t_*-\sigma}F_L(a)\quad\text{auf } B_*,$$

**hergeleitet (Prosa)** — entgegen der Nichtaffinität von $b_0$ auf dem Ausnahmeblock. Dies ist ein konkreter zusätzlicher Inzidenzfilter für den reinen Lift. Er verlangt nicht, dass die beiden genannten Ω-Fasern mit der Y-Faser selbst zusammenfallen; FE verbietet gerade diese Gleichsetzung im generischen Rahmen.

**offen** — Der neue Trägerfilter (26.19),(26.21) verbietet den reinen Lift noch nicht: Es fehlt ein Ausschluss zweier solcher fester Rohgeraden durch den wirklichen Y-Punkt $P_c$ zusammen mit der Nichtüberlappungsbedingung (25.13). Im echten Rangabfall kann derselbe Trägerfilter wegen des zusätzlichen Terms in (26.20) nicht angewandt werden. Dort bleiben (26.12),(26.17),(26.20) und die Blockkopplung gemeinsam zu kontrollieren.

## 4. Teil 2 und Status

**offen** — Der vollständige Ausschluss des Hauptprofils mit ρ=1 gelingt in keiner der beiden Normalformen. Entsprechend der Vorgabe, Teil 2 nur bei tragendem Teil 1 zu vertiefen, wird für ρ=2 keine neue Ausschlussrechnung beansprucht. Die allgemeine formale Produkt- und Relationsableitung (26.3)–(26.6) ist zwar auch dort verfügbar (C25 §1.4 liefert j in $HP_1$), aber die Folgerungen (26.9),(26.12),(26.15)–(26.17) verwenden ausdrücklich die eindimensionale Relationslage. Bei ρ=2 kann eine abgeleitete Spalte einen Beitrag der zweiten Spalte besitzen; dessen Q17-Zeuge muss dann mitgeführt werden. Für $t_\lambda=0,\rho=2$ verbleiben die Basis (25.21),(25.22), der Nichtnullzeuge (25.24)–(25.25) und (25.26)–(25.27). Eine dritte unabhängige Relation wird hier nicht hergeleitet.

**hergeleitet (Prosa)** — Gesichert im Sinne der vorliegenden Prosarechnung ist der konstante Eingabekern C durch (26.1)–(26.2) und damit der bereits vorliegende Ausschluss des Profils $(1,1,0,1,1)$. Neu für $(1,1,1,1,1)$ sind die vollständigen Ableitungs-Proportionalitätsgleichungen (26.7)–(26.8), die stabile C-Linie und der engere H-Abschluss (26.12), der exakte zweite Fehler (26.16) mit dem Ausschluss $q_Y=2$ im echten Rangabfall, und der Rohgeradenträgerfilter im reinen Lift. Der während der Rechnung erwogene Rangabfallausschluss aus (26.19) ist ausdrücklich nicht gültig: (26.20) enthält einen zusätzlichen Term. Es folgt kein vollständiger Ausschluss des Tupels.

**übernommen (Quelle)** — Quellen am in §0 festgelegten Main-Commit: C24 `erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md`, §§0–3, insbesondere (24.1)–(24.2), (24.5)–(24.10), (24.13)–(24.19); C25 `erkundung/steigung-150-31/quadratisch/chatgpt-25-m11-bewegte-restprofile.md`, §§0–2, insbesondere (25.1)–(25.18), (25.19)–(25.27); SOL2 `erkundung/sol-m11-zwei/herleitung.md`, „Rahmen und Richtungsabschlüsse“, „Positiver Projektionsrang“, „Bewegte Rohnormale“, „Verbleibende Zweige“; SOL1 `erkundung/sol-m11/herleitung.md`, „Gemeinsame Blockrechnung“ (1)–(8); Übergabe `erkundung/steigung-150-31/uebergabe-chatgpt.md`, L4, und die dort/in SOL1–2 bezeichneten Bausteine D2*, T7, T17 und K1. Q17 und die Präsentation werden in der Fassung von SOL2, „Verbleibende Zweige“ bzw. „Rahmen und Richtungsabschlüsse“, verwendet. K35a wird in der dort und in C25 ausdrücklich angegebenen Fassung benutzt. Keine ausgeschlossenen Dateien aufgerufen.

| Marke | Profil und Fall | Ergebnis bzw. kleinste fehlende Aussage |
|---|---|---|
| **hergeleitet (Prosa)** | (1,1,0,1,1) | Früherer Ausschluss bleibt bestehen: konstanter Eingaberaum C aus (26.1)–(26.2), dann zwei unabhängige Spalten (25.21),(25.22). |
| **offen** | (1,1,1,1,1), reiner Lift, f(P_c)≠0 | Der j-Term in (26.6) kann genau aufgenommen werden. Es fehlt ein Widerspruch zwischen (25.13) und dem durch (26.19),(26.21) erzwungenen Rohgeradenträger. |
| **offen** | (1,1,1,1,1), reiner Lift, f(P_c)=0 | Zusätzlich (26.8); deren Unvereinbarkeit mit der Quotientenklasse und dem Rohgeradenträger fehlt. |
| **hergeleitet (Prosa)** | (1,1,1,1,1), echter Rangabfall, q_Y=2 oder a_y=0 | Ausgeschlossen durch (26.16)–(26.17). |
| **offen** | (1,1,1,1,1), echter Rangabfall, q_Y=1 | (26.12),(26.16),(26.20), a_x a_y≠0. Hinreichend wäre B(a_xv₀−a_yp)=0 aus der speziellen Darstellung in CP₂∩U; dies widerspräche (26.17). |
| **offen** | (1,1,1,1,2) | Nicht vertieft nach Vorgabe. Lift-/Rangabfallalternative und Q17-Zeuge aus C25 §1.4; dritte Relation oder Zeugenwiderspruch fehlen. |
| **offen** | (1,1,0,1,2) | Nicht vertieft nach Vorgabe. C25 (25.21)–(25.27); es genügte dort b_d=0 oder b₀(v₀|Ω)∈M unter den Zusatzbedingungen. |
