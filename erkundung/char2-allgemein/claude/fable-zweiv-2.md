Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtrag zu fable-zweiv: Schritt S, Wahl der linken Zeile und Rahmenfrage

**übernommen (Quelle)** — Nachtrag zu `erkundung/char2-allgemein/claude/fable-zweiv.md` (im Folgenden FZ). Auftrag: Folgeauftrag von Justus in derselben Sitzung (Schritt S herleiten oder ein Gegenbeispiel im generischen Rahmen; Rahmenfrage zu (G1)/(G2); Charakteristik).

## 0 Urteil

**offen** — Teilfrage (a) schließt nicht. Schritt S ist weder hergeleitet noch im generischen Rahmen durch ein Gegenbeispiel getroffen. Der Zwischenstand hat vier Teile.

**hergeleitet (Prosa)** — (1) In der Fassung von FZ §0 (Scherwert generisch, linke Zeile 0 fest) ist S falsch. Die Familie `Tri(kk;a,b)` (§5) besteht den rohen Brent-Test, und in ihrem eigenen Rahmen ist an jedem Scherwert $N=N_0=kk+1$, $t=t_0=kk$, $R=0$ und $\dim T_0(z)\cap T_0(z')=kk-1$ (für $a=b=0$). Für $kk\ge2$ ist dort $2t>N+2R$. Alle Eingänge, die FZ benutzt, gelten in dieser Familie, auch (G1) und (G2). Aus diesen Eingängen allein folgen also weder S noch die Zeile $2t\le N+2R$.

**hergeleitet (Prosa)** — (2) Nach einem Wechsel der linken Zeile 0 verschwindet der Effekt: Schon mit Zeile 0 + Zeile 1 als neuer Zeile 0, und ebenso mit einer Zeilenbasis mit Einträgen in $GF(8)$ oder $GF(16)$, ist in `Tri` $t=t_0=0$, bei unverändertem $n,s,v,N_0$ (§5.3). `Tri` ist deshalb kein Gegenbeispiel im generischen Rahmen. Der Raum $T_0$ hängt von der Zeile ab, und S ist nur als Aussage über eine generische linke Zeile sinnvoll. Diese Generizität geht über (G1), (G2) hinaus; sie ist im SC/FE-Rahmen zulässig (§2).

**hergeleitet (Prosa)** — (3) Für eine generische linke Zeile $x$ gibt die Bewegung in $x$ neue Aussagen (§6), alle in **Charakteristik 2**: $T_0(x,u)$ ist der Kern eines in $x$ linearen Netzes; es gibt darin keine Kernfamilie, deren $\omega$ in $x$ konstant ist; $a_iT_0\subseteq E_0+W$; $s\ge3t_0$; im Schnitt $T_0(x,u)\cap T_0(x,u')$ hat jede polynomiale Familie $Z(x)$ den $x$-Grad mindestens drei; S folgt aus $H(u)\cap H(u')=G_0$ (als Eingaberäume). `Tri` verletzt im eigenen Rahmen $a_iT_0\subseteq E_0+W$ und $s\ge3t_0$, die Kontrollfamilien AltS, PolyD, CopyY erfüllen beides, AltS mit Gleichheit $s=3t_0$.

**offen** — (4) Der genau fehlende Schritt steht in §8: der Ausschluss polynomialer Familien vom $x$-Grad mindestens drei im Schnitt, gleichwertig eine der dort genannten Fassungen. Einen zeilensymmetrischen Nachbau des Gegenbeispiels habe ich nicht gefunden; mein Versuch scheitert am rohen Brent-Test (§7.2), das ist kein Ausschluss.

**hergeleitet (Prosa)** — Teilfrage (b): Ja, die Zusatzgenerizität der linken Zeile ist im SC/FE-Rahmen erlaubt, und zwar jede Bedingung, die das Nichtverschwinden einer von null verschiedenen Polynomfunktion in den Einträgen des Basiswechsels ist (§2). Die Profilgrößen sind dabei die des gewählten Rahmens; $n,s,v,N_0$ hängen von der linken Zeile gar nicht ab, $N,t,t_0$ schon. Zur Charakteristik: Die Beschreibung von $H$, $W$ ist charakteristikfrei, $G_0$, $E_0$, $T_0$ und S in der vorliegenden Form sind an **Charakteristik 2** gebunden; in ungerader Charakteristik ist der entsprechende Raum konstanter Abbildungen null (§3). Der Satz in FZ §3.3, die Aussage bleibe in ungerader Charakteristik mit einem Minus bestehen, ist falsch und hiermit zurückgenommen.

**offen** — Die Schranke $h_2\le\tfrac32v+h^*$ war nur für den Fall vorgesehen, dass (a) schließt. Ich habe sie nicht bearbeitet. Die Zeile $2t\le N+2R$ bleibt unhergeleitet; die neue Zeile $3t\le s+6R$ ändert das GA-LP nicht (§9).

## 1 Lesestand, Bezeichnungen

**übernommen (Quelle)** — Gelesen für diesen Nachtrag: `erkundung/char2-allgemein/openrouter/astra-zweiv.md` (ganz, auf Anweisung des Folgeauftrags; AZ), `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1 (GA), `erkundung/steigung-bauplan/bauplan.md` §2–§4, `lean/YangBounds/K327Defs.lean`, `FamFrame.lean`, `K327LemmaA.lean`, Auszüge aus `YangN3Teil2.lean`, `YangN3Teil3.lean`, `chatgpt-zweiv.md` (ZV) §1, §3, `chatgpt-diagonalkern-2.md` (Auszüge), aus `chatgpt-gegenlesung-fable-zweiv.md` nur die Urteilstabelle §0. Nicht geöffnet: `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`, alle Dateien `pruefung-*.md`, die übrigen Dateien unter `openrouter/`. In Verzeichnislisten und Commit-Listen habe ich die Namen `claude/pruefung-fable-zweiv.md`, `claude/pruefung-chatgpt-gegenlesung-fable-zweiv.md`, `openrouter/pruefung-astra-zweiv.md` und `quadratisch/pruefung-chatgpt-grenzanalyse-steigung.md` gesehen, nicht deren Inhalt. Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben.

**übernommen (Quelle)** — Bezeichnungen wie in FZ §1 und ZV §1: rohe Zeilen $A_i,B_i$ ($i=0,1,2$) auf den Stellen, Ω die Stellen vom Roh-Rang zwei, Y die vom Roh-Rang eins mit $A_i=\alpha_iw^1$, $B_i=\alpha_iw^2$; Eingabeabbildungen $p,q$ ($q=q_{\rm raw}$); zum Scherwert $u$ ist $C_i=A_i+uB_i$, $q_u=q+up$, $J_u=\operatorname{im}q_u$, $D=C_0$, $a_i=C_i/D$. Rohe Brent-Ausgabe (FB): $W_{\rm out}(A_kp\eta)=W_{\rm out}(B_kq\eta)=e_k\otimes\eta$, $W_{\rm out}(A_kq\eta)=W_{\rm out}(B_kp\eta)=0$; daraus $W_{\rm out}(B_kq_u\eta)=e_k\otimes\eta$ für jedes $u$. $H$, $W$, $E$, $E_0$, $G_0$, $T=E\cap W$, $T_0=E_0\cap W$, $n,s,v,N,N_0,t,t_0$, $a_*=N-N_0\le2R$ wie in FZ. Ich schreibe $u,u'$ statt $z,z'$ für zwei unabhängige Scherwerte und $n_{ik}=A_kB_i-A_iB_k$ (vom Scherwert unabhängig; in **Charakteristik 2** symmetrisch in $i,k$).

## 2 Rahmenfrage (b)

**übernommen (Quelle)** — Der SC/FE-Rahmen ist in Lean so festgelegt: `K327.Scaled` verlangt $\alpha_t(e_{00})=1$ für alle $t$, `K327.FiberProp` verlangt, dass zwei Stellen mit gleichem a-Punkt gleiche Formen haben oder beide vom Rang eins sind (`lean/YangBounds/K327Defs.lean`). Die Existenz liefert `Fam.frame_gen` (`lean/YangBounds/FamFrame.lean`): Über einem unendlichen Körper gibt es zu jedem Verfahren ohne Nullformen einen Basiswechsel $(S,T)=(\texttt{matS}\,x,\texttt{matT}\,x)$, nach dem (SC), (SN2) und (FE) gelten. Der Punkt $x$ wird dort außerhalb der Nullstellenmenge eines Produkts von null verschiedener Polynomfunktionen gewählt, eine Funktion je schlechtem Stellenpaar. Der benutzte Satz `K327.lemmaA_with_factor` (`K327LemmaA.lean`) lässt ausdrücklich einen beliebigen weiteren Faktor zu: zu jeder Polynomfunktion $g\ne0$ gibt es $x$ mit $g(x)\ne0$ und stark normalisiertem Basiswechsel. Der Bauplan (§4) führt den Rahmen über $k=\operatorname{RatFunc}K$ ein und schert danach über $F=\operatorname{RatFunc}k$ mit $S=1$. GA §0 nennt denselben Rahmen und setzt hinzu, die Richtung werde für alle verwendeten Ränge gemeinsam gut gewählt.

**hergeleitet (Prosa)** — Zulässigkeit. Jede endliche Liste von Bedingungen der Form „eine von null verschiedene Polynomfunktion in den Einträgen von $(S,T)$ verschwindet nicht" kann als weiterer Faktor $g$ in die Wahl von $x$ aufgenommen werden; (SC), (SN2), (FE) bleiben erhalten, und die Länge $r$ und $m$ ändern sich nicht. Die GA-Zeilen sind Aussagen über jeden solchen Rahmen. Also darf eine Herleitung den Rahmen zusätzlich generisch wählen, ohne dass eine GA-Zeile ihre Gültigkeit verliert. Die Profilgrößen sind dann die des so gewählten Rahmens; „unverändert" im strengen Sinn sind nur die Größen, die vom Rahmen nicht abhängen (§4.1: $n,s,v$, alle $\dim J_k$, $N_0$).

**hergeleitet (Prosa)** — (G1) und (G2) sind Bedingungen dieser Art. (G2), $B_0\ne0$ an jeder Ω-Stelle: $B_0$ an der Stelle $t$ ist eine Bilinearform in der Zeile 0 von $S$ und einer Spalte von $T$ mit der Koeffizientenmatrix von $\alpha_t$; sie ist nicht identisch null, weil $\alpha_t\ne0$. Das Produkt über die Stellen ist eine von null verschiedene Polynomfunktion. (G1), nichtproportionale Formen vom Rang zwei haben verschiedene Nullstellen von $D$: Für zwei Stellen $t,t'$ und die Zeile $\lambda$ ist die Bedingung $(\lambda\cdot A)(\lambda\cdot B')-(\lambda\cdot B)(\lambda\cdot A')\ne0$. Verschwindet dieses Polynom in $\lambda$ identisch, so sind die Linearformenpaare $(\lambda\cdot A,\lambda\cdot B)$ und $(\lambda\cdot A',\lambda\cdot B')$ proportional (eindeutige Faktorisierung, beide Paare sind bei Rang zwei linear unabhängig), also die Formen proportional. Für nichtproportionale Formen ist es eine von null verschiedene Polynomfunktion.

**hergeleitet (Prosa)** — Dasselbe gilt für die stärkere Generizität, die §6 braucht: „der Rang einer Matrix, deren Einträge Polynome in der Zeile 0 von $S$ sind, ist der generische Rang" ist das Nichtverschwinden eines Minors. Die Matrix hängt zwar vom Scherwert ab, der erst nach der Rahmenwahl eingeführt wird; der Minor ist dann ein Polynom im Scherwert mit Koeffizienten, die Polynomfunktionen der Zeile sind, und es genügt, dass einer dieser Koeffizienten nicht verschwindet.

**offen** — Ich habe die Zulässigkeit an den Lean-Aussagen und am Bauplan abgelesen, nicht an jeder Quelle der GA-Tabellen einzeln. Sollte eine GA-Zeile aus einer Quelle stammen, die ihren Rahmen anders festlegt als `frame_gen`, wäre das dort nachzusehen.

## 3 Charakteristik

**hergeleitet (Prosa)** — Charakteristikfrei sind: (FB), die Räume $H$, $W$, $J_k$ in der Form von §4.1, die Formel (FN*) und die Ω-Bestimmtheit von §4.2. An **Charakteristik 2** gebunden ist die Bedingung für $E$ als konstante Bedingung. In ungerader Charakteristik ist $q_z=q-zp$ und $\kappa=\pi-b_0$ (ZV §1), und $\psi(q_z\eta)=0$ lautet auf Ω $(A_0+2zB_0)\,p\eta=B_0\,q\eta$. Diese Bedingung hängt vom Scherwert ab; ein konstanter Eingaberaum $G_0$ entsteht so nicht.

**hergeleitet (Prosa)** — Schärfer: Sei $\mathscr Z_0$ der Raum von §4.1. Für $Z\in\mathscr Z_0$ gibt (FB) in jeder Charakteristik $W_{\rm out}(0\oplus\alpha_i\alpha_k\sigma_Z)=e_k\otimes Ze_i-e_i\otimes Ze_k$ mit $\sigma_Z=w^1\theta^p-w^2\theta^q$ (§4.3). Die linke Seite ist symmetrisch in $i,k$, die rechte schiefsymmetrisch. In ungerader Charakteristik sind beide null, also $e_k\otimes Ze_i=e_i\otimes Ze_k$ für $i\ne k$ und damit $Z=0$. Der Raum $\mathscr Z_0$ ist in ungerader Charakteristik null; die konstante Beschreibung von $E_0$ durch $G_0$ gibt es dort nicht. $E_0$ bleibt definiert, hängt aber vom Scherwert ab, und S als Schnitt in einem gemeinsamen konstanten Raum hat dort keinen Inhalt. Ein Gegenstück müsste mit anderen Räumen neu angesetzt werden; das habe ich nicht getan.

**hergeleitet (Prosa)** — Korrektur. FZ §3.3 enthält den Satz, in ungerader Charakteristik stehe ein Minus und die Aussage bleibe. Er ist falsch. Die Datei FZ ist gemergt und bleibt unverändert; maßgeblich ist dieser Absatz.

## 4 Kanonische Form

### 4.1 Die Räume

**hergeleitet (Prosa)** — Für einen Scherwert $u$ setze
$$\mathscr H(u)=\{\chi\in F^r: C_i\chi\in J_u\ (i=0,1,2)\},\qquad \mathscr W(u)=\{\omega\in F^r: C_iC_j\omega\in J_u\ \text{für alle } i,j\}.$$
Auf Y ist $C_i$ der tatsächliche Wert $\alpha_i(w^1+uw^2)$. Beide Räume hängen nur vom Verfahren und von $u$ ab, nicht von der Basis der linken Zeilen. Für eine linke Zeile $x\in K^3$ sei $\lambda_x=\sum_ix_iC_i$. Im Rahmen mit Zeile 0 gleich $x$ ist $H=\lambda_x\mathscr H(u)$, $W=\lambda_x^2\mathscr W(u)$, entsprechend für alle $J_k$. Also hängen $n,s,v$ und alle $\dim J_k$ nicht von der linken Zeile ab. Als Eingaberäume $q_u^{-1}(H)$, $q_u^{-1}(W)$ hängen sie von $x$ ab. Charakteristikfrei.

**hergeleitet (Prosa)** — In **Charakteristik 2** sei
$$\mathscr Z_0=\{Z:K^3\to K^m\ \text{linear}:\ (qZe_i,pZe_i)=(A_i,B_i)\phi\ \text{auf } \Omega,\ =\alpha_i(\theta^q,\theta^p)\ \text{auf } Y\ \text{für ein Paar } (\phi,\theta)\}.$$
Das ist die Beschreibung von $G_0$ aus ZV §3.1 und AZ §2 (konstante Rohgleichungen für $\xi$ und seine Lifts), als Abbildung $Z:e_i\mapsto L_i\xi$ gelesen. $\mathscr Z_0$ ist über $F_0$ definiert und hängt nicht vom Rahmen ab; für die Zeile $x$ ist $G_{0,x}=\mathscr Z_0x$, und $Z\mapsto Zx$ ist injektiv ($x\ne0$, weil $\phi$ und $\theta$ das $Z$ bestimmen). Also $N_0=\dim\mathscr Z_0$ für jede linke Zeile. Schreibe $f_Z^u$ für die Funktion $\phi_Z$ auf Ω und $(\theta^q_Z+u\theta^p_Z)/(w^1+uw^2)$ auf Y; dann ist $q_u(Zy)=\lambda_yf^u_Z$ für jede Zeile $y$. Damit
$$T_0(x,u)=\{Z\in\mathscr Z_0\otimes K:\ f_Z^u\in\lambda_x\mathscr W(u)\}.\tag{T}$$

### 4.2 (FN*) und Ω-Bestimmtheit

**hergeleitet (Prosa)** — (FN*) Sei $\chi\in\mathscr H(u)$ und $S_\chi e_i=q_u^{-1}(C_i\chi)$. Dann gilt
$$W_{\rm out}\bigl(n_{li}\,\chi|_\Omega\oplus0\bigr)=e_l\otimes S_\chi e_i-e_i\otimes S_\chi e_l .$$
Begründung: $B_lq_u(S_\chi e_i)-B_iq_u(S_\chi e_l)=(B_lC_i-B_iC_l)\chi=n_{li}\chi$ auf Ω; auf Y ist $B_lC_i=\alpha_l\alpha_iw^2(w^1+uw^2)$ symmetrisch, die Differenz also null; und $W_{\rm out}(B_lq_u\eta)=e_l\otimes\eta$. Für $Z\in\mathscr Z_0$ ist $\chi=f_Z^u$, $S_\chi=Z$, und (FN*) ist die Formel (FN) $W_{\rm out}(n_{li}\phi_Z\oplus0)=e_l\otimes Ze_i-e_i\otimes Ze_l$. Charakteristikfrei.

**hergeleitet (Prosa)** — (ΩB) Ω-Bestimmtheit: Ist $\chi\in\mathscr H(u)$ und $\chi|_\Omega=0$, so ist $\chi=0$. Denn dann ist $e_l\otimes S_\chi e_i=e_i\otimes S_\chi e_l$ für $i\ne l$, also $S_\chi=0$ und $C_i\chi=0$ für alle $i$. In Rahmensprache: $H$ enthält keine von null verschiedene Funktion mit Träger in Y. Kontrolle: Spalte `HY` in Anhang A ist in allen Fällen 0. Ob (ΩB) in den Quellen schon steht, habe ich nicht nachgesehen.

**hergeleitet (Prosa)** — (N) Sind $Z,\tilde Z\in\mathscr Z_0\otimes K$ mit $\phi_Z=n_{01}\rho$ und $\phi_{\tilde Z}=n_{02}\rho$ für dieselbe Funktion $\rho$ auf Ω, so ist $\rho=0$, falls $n_{01}$ auf Ω nirgends verschwindet. Denn (FN) gibt $W_{\rm out}(n_{02}n_{01}\rho)=e_0\otimes Ze_2-e_2\otimes Ze_0$ und $W_{\rm out}(n_{01}n_{02}\rho)=e_0\otimes\tilde Ze_1-e_1\otimes\tilde Ze_0$. Gleichsetzen und Vergleich der Komponenten bei $e_2$ und $e_1$ gibt $Ze_0=0$, also $(A_0,B_0)\phi_Z=0$ und $\phi_Z=0$ (an einer Stelle vom Rang zwei ist $(A_0,B_0)\ne0$ für generische Zeile).

### 4.3 Injektivität der Auswertung

**hergeleitet (Prosa)** — (YI2), **Charakteristik 2**. Für $Z\in\mathscr Z_0$ ist $A_kp(Ze_i)=A_kB_i\phi\oplus\alpha_k\alpha_iw^1\theta^p$ mit Ausgabe $e_k\otimes Ze_i$ und $B_iq(Ze_k)=B_iA_k\phi\oplus\alpha_i\alpha_kw^2\theta^q$ mit Ausgabe $e_i\otimes Ze_k$. Die Summe ist $0\oplus\alpha_i\alpha_k\sigma_Z$ mit $\sigma_Z=w^1\theta^p+w^2\theta^q$, also
$$W_{\rm out}(0\oplus\alpha_i\alpha_k\sigma_Z)=e_k\otimes Ze_i+e_i\otimes Ze_k .$$

**hergeleitet (Prosa)** — (EV) Die Auswertung $\mathscr Z_0\otimes K^3\to K^m$, $Z\otimes y\mapsto Zy$, ist injektiv; insbesondere $3N_0\le m$. Begründung: Sei $\sum_iZ^{(i)}e_i=0$. Auf Y heißt das $\sum_i\alpha_i\theta_{Z^{(i)}}=0$ für beide Komponenten, also $\sum_i\alpha_i\sigma_{Z^{(i)}}=0$. Für festes $k$ gibt (YI2), über $i$ summiert, $0=W_{\rm out}(0\oplus\alpha_k\sum_i\alpha_i\sigma_{Z^{(i)}})=e_k\otimes\sum_iZ^{(i)}e_i+\sum_ie_i\otimes Z^{(i)}e_k=\sum_ie_i\otimes Z^{(i)}e_k$. Also $Z^{(i)}e_k=0$ für alle $i,k$. Kontrolle: Spalte `ev` in Anhang A ist stets $3N_0$; Beispiele AltS(1,1): $108\le126$, AltS(2,1): $198\le234$, PolyD(7): $120\le144$.

**hergeleitet (Prosa)** — Als LP-Zeile ist $3N_0\le m$ nur über $N_0\ge N-2R$ nutzbar, also als $3(N-2R)\le m$. Diese Zeile hebt den Wert nicht (§9).

## 5 Die Familie Tri

### 5.1 Bau

**hergeleitet (Prosa)** — **Charakteristik 2.** $X_i=A_i^2$, $Y_i=B_i^2$, also $C_i^2=X_i+u^2Y_i$. Für $kk\ge1$ und Monome $\nu$ vom Bigrad $(a,b)$ in den Quadraten sind die Schichtelemente $m_j=X_0^{kk-j}Y_0^j\nu$ ($j=0,\dots,kk$) und die Basen $b_j=X_0^{kk-1-j}Y_0^j\nu$ ($j=0,\dots,kk-1$), also $X_0b_j=m_j$, $Y_0b_j=m_{j+1}$. Eingaben: `L[m;i]` mit $(q,p)=(A_i,B_i)m$ auf Ω und $\alpha_i\alpha_0\cdot(\mathrm{ch}_q,\mathrm{ch}_p)$ auf einem eigenen Y-Block je Schichtelement $m$; für jedes Paar $(i,j)\in\{(1,1),(1,2),(2,2)\}$ und jede Basis $b$ zwei Eingaben `S` mit $(q,p)=(c_0,c_1)$ bzw. $(c_2,c_3)$ auf Ω, wobei $C_0C_iC_jb=c_0+uc_1+u^2c_2+u^3c_3$, und $\alpha_i\alpha_j(\mathrm{ch}_q,\mathrm{ch}_p)$ auf dem Y-Block von $X_0b$ bzw. $Y_0b$. Die Stellen sind wie in den Modellen von ZV symbolisch: Funktionen auf Ω sind Polynome in $A_i,B_i$, Funktionen auf Y Polynome in $\alpha_i,w^l$ und Kanalvariablen. Eine endliche generische Stellenmenge, auf der die Auswertung der beteiligten Polynomräume injektiv ist, gibt ein Verfahren mit denselben Relationen und demselben Profil; seine Länge ist groß gegen $m$.

**hergeleitet (Prosa)** — Rohes Brent: `badbasis=0` für Tri(1;0,0) bis Tri(5;0,0), Tri(2;1,0), Tri(2;0,1), Tri(3;1,0) (Block `brent`). Tri(2;1,1) besteht den Test nicht (`badbasis=16`); ich benutze nur die Fälle mit $a=0$ oder $b=0$.

### 5.2 Im eigenen Rahmen

**hergeleitet (Prosa)** — Die Abbildungen $Z_j:e_i\mapsto$ `L[m_j;i]` liegen in $\mathscr Z_0$ ($\phi=m_j$, $\theta=\alpha_0\cdot$ Kanalpaar). Für die Zeile $x=e_0$ sei $\tau_j(u)=Z_je_0+u^2Z_{j+1}e_0$. Dann ist $q_u\tau_j=D\,(X_0+u^2Y_0)\,b_j=D^3b_j$ auf Ω; $a_iq_u\tau_j=C_iD^2b_j=q_u(Z_je_i+u^2Z_{j+1}e_i)$; und für $i,i'\in\{1,2\}$ ist $a_ia_{i'}q_u\tau_j=C_0C_iC_{i'}b_j=q_u(S^a+u^2S^b)$ mit den beiden `S`-Eingaben zum Paar $(i,i')$ und zur Basis $b_j$. Auf Y ist $q_u\tau_j=\alpha_0^2\Theta$ mit $\Theta=(\mathrm{ch}_q+u\,\mathrm{ch}_p)(m_j)+u^2(\mathrm{ch}_q+u\,\mathrm{ch}_p)(m_{j+1})$, und die genannten Lifts haben dort die Werte $\alpha_i\alpha_0\Theta$ und $\alpha_i\alpha_{i'}\Theta$. Das sind Polynomidentitäten in $u$; sie gelten für transzendentes $u$. Also $\tau_j(u)\in T_0(e_0,u)$ und $t_0\ge kk$ bei $a=b=0$.

**hergeleitet (Prosa)** — In den Koordinaten $Z=\sum_jc_jZ_j\leftrightarrow c(y)=\sum_jc_jy^j$ ist $\operatorname{span}\{\tau_j(u)\}=(1+u^2y)\cdot\{\text{Polynome vom Grad}<kk\}$. Zwei Scherwerte geben den Schnitt $(1+u^2y)(1+u'^2y)\cdot\{\text{Grad}<kk-1\}$ der Dimension $kk-1$.

**hergeleitet (Prosa)** — Rechnung (Blöcke `profil`, `zwei`, `element`). An den Scherwerten $1$, $0$, $w\in GF(4)$, $u\in GF(8)$ ist das Profil gleich:

| Modell | $m$ | $n$ | $s$ | $v$ | $B$ | $N$ | $N_0$ | $t$ | $t_0$ | $\delta_T$ | $h^*$ | $2t-N$ | $\dim T_0(z)\cap T_0(z')$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tri(1;0,0) | 12 | 4 | 1 | 3 | 2 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| Tri(2;0,0) | 21 | 7 | 2 | 5 | 4 | 3 | 3 | 2 | 2 | 0 | 0 | +1 | 1 |
| Tri(3;0,0) | 30 | 10 | 3 | 7 | 6 | 4 | 4 | 3 | 3 | 0 | 0 | +2 | 2 |
| Tri(4;0,0) | 39 | 13 | 4 | 9 | 8 | 5 | 5 | 4 | 4 | 0 | 0 | +3 | 3 |
| Tri(2;1,0) | 63 | 21 | 6 | 15 | 12 | 9 | 9 | 6 | 6 | 0 | 0 | +3 | 3 |
| Tri(3;1,0) | 90 | 30 | 9 | 21 | 18 | 12 | 12 | 9 | 9 | 0 | 0 | +6 | nicht gerechnet |

**hergeleitet (Prosa)** — Tri(4;0,0) und Tri(3;1,0) sind nur an $1$ und $w$ gerechnet. Die Schnittspalte gilt für das Paar $(x,x^2)$ mit dem Erzeuger $x$ von $GF(8)$ und von $GF(16)$. Für alle 15 Scherwerte ungleich null in $GF(16)$ liegen die $\tau_j$ im berechneten $T_0$, und für alle 105 Paare liegt das explizite Element $Z_je_0+(z^2+z'^2)Z_{j+1}e_0+z^2z'^2Z_{j+2}e_0$ in beiden Räumen (Block `element`, Tri(2;0,0) und Tri(3;0,0)).

**hergeleitet (Prosa)** — Generischer Scherwert. Kerndimensionen sind oberhalbstetig, also generisch $N\le kk+1$ und $s\le kk$ (bei $a=b=0$). Nach unten gilt $N\ge N_0\ge kk+1$ durch die $Z_j$ und $t\ge t_0\ge kk$ durch die $\tau_j$. Also ist generisch $N=N_0=kk+1$, $t=t_0=s=kk$. Wegen $E=E_0$ verschwinden die ersten Fehler auf $E$, also $R=0$ und $EE=0$. Der Schnitt hat generisch mindestens die Dimension $kk-1$ (explizite Elemente) und höchstens die berechnete, also genau $kk-1$.

**hergeleitet (Prosa)** — Folgen im eigenen Rahmen, für $kk\ge2$: S ist verletzt; $2t_0\le N_0$ und $2t\le N+2R$ sind verletzt ($2kk>kk+1$); $H(u)\cap H(u')$ hat die Dimension $3kk-1>N_0$. Erfüllt bleiben: $E(u)\cap E(u')=G_0$ (FZ, FE), $2t\le B+2R$ mit Gleichheit ($B=2kk$), $s\le t+B$, die Kappe $\delta_T\le2v+h^*$ ($\delta_T=0$), $2s\le m$, $3N_0\le m$, und $2t\le N+2R+v$ ($v=2kk+1$). (G1) und (G2) betreffen nur die Stellenmenge und gelten für generische Stellen. Auch die Folgerung aus (FP) in FZ §3.4, dass $W$ keine konstante Eingabe enthält, gilt für transzendentes $u$: $(1+u^2y)c(y)$ hat nie alle Koeffizienten in $F_0$. An algebraischen Scherwerten kleinen Grades gibt es Ausnahmen (`Wconst` $>0$ an $w\in GF(4)$ für $kk\ge2$ und an $u\in GF(8)$ für $kk=3$), weil dort $1+u^2y$ ein Polynom kleinen Grades über $GF(2)$ teilt.

### 5.3 Nach Wechsel der linken Zeile

**hergeleitet (Prosa)** — Erwartung aus (T): $\mathscr W(u)$ ist bei `Tri` auf Ω der Raum der $Db_j$ ($s=kk$). Für eine Zeile $x$ verlangt $Z\in T_0(x,u)$, dass $\phi_Z$, ein Polynom in $X_0,Y_0$ allein, durch $\lambda_xD$ teilbar ist. Für $x\notin Ke_0$ geht das nur mit $\phi_Z=0$.

**hergeleitet (Prosa)** — Rechnung (Block `zeile`, Funktion `frame_profile`: Zeilenbasis $\text{row}'_i=\sum_jg_{ij}\,\text{row}_j$). Für Tri(2;0,0), Tri(3;0,0), Tri(2;1,0) und die Rahmen „Zeile 0 + Zeile 1" (über $GF(2)$), `G8`, `G8B` (Einträge in $GF(8)$), `G16` (Einträge in $GF(16)$) ist jeweils $n,s,v,N_0$ wie im eigenen Rahmen, aber $N=N_0$ und $t=t_0=0$; im Rahmen `G8` ist außerdem $H(u)\cap H(u')$ von der Dimension $N_0$ und $W(u)\cap W(u')=0$. Die Kontrollfamilien AltS(1,1), AltS(2,1), PolyD(7), CopyY(2) haben in allen diesen Rahmen dasselbe Profil wie im eigenen Rahmen.

**hergeleitet (Prosa)** — Einordnung. `Tri` zeichnet die Zeile 0 aus ($X_0,Y_0,\alpha_0$). Das Gegenbeispiel lebt auf einer abgeschlossenen Menge von Zeilen. Im Rahmen der Quellen wird die Zeilenbasis nach dem Verfahren generisch gewählt; dort ist `Tri` unauffällig. Der Befund trifft also FZ §0 in der dortigen Fassung und jeden Herleitungsversuch, der nur den Scherwert bewegt, nicht aber die Aussage im generischen Rahmen.

## 6 Generische linke Zeile

**hergeleitet (Prosa)** — Alles in diesem Abschnitt in **Charakteristik 2**, für festes transzendentes $u$ (und $u'$) und eine generische Zeile $x$ im Sinn von §2.

### 6.1 Das Netz

**hergeleitet (Prosa)** — Nach (T) ist $T_0(x,u)$ isomorph zum Kern der Abbildung $M_x:\mathscr W(u)\to F^r/f^u(\mathscr Z_0\otimes K)$, $\omega\mapsto\lambda_x\omega$. $M_x=\sum_ix_iM_i$ ist linear in $x$, und $\mathscr W(u)$ und $f^u(\mathscr Z_0)$ hängen nicht von $x$ ab. Der Kern hat für generisches $x$ eine Basis aus polynomialen Familien $\omega(x)$; zu jeder gehört $Z(x)$ mit $f^u_{Z(x)}=\lambda_x\omega(x)$, polynomial vom Grad $\deg\omega+1$. Zum Vergleich: Im Scherwert ist die entsprechende Beschreibung kein lineares Büschel auf einem Raum brauchbarer Größe (FZ §3.5); in der Zeile ist sie es.

**hergeleitet (Prosa)** — (K0) Keine Kernfamilie hat $\deg\omega=0$. Wäre $\omega$ konstant in $x$, so gäbe es $Z_i$ mit $f_{Z_i}=C_i\omega$. Dann ist $q_u(Z_ie_j)=C_jC_i\omega=q_u(Z_je_i)$ auf allen Stellen, also $Z_ie_j=Z_je_i$, und (EV) gibt $Z_i=Z_j=0$ für $i\ne j$. Im Bild des Büschels längs einer Geraden von Zeilen: alle rechten Minimalindizes sind mindestens eins. In AltS ist $Z(x)=\sum_ix_i^2(\dots)$, also $\deg\omega=1$.

### 6.2 Erste Ableitung

**hergeleitet (Prosa)** — (K1) Für generisches $x$ gilt im Rahmen mit Zeile 0 gleich $x$: $a_iT_0\subseteq E_0+W$. Begründung: Sei $Z\in T_0(x,u)$ und $Z(x)$ eine nahe $x$ reguläre Familie durch $Z$, $f_{Z(x)}=\lambda_x\omega(x)$, $\omega(x)\in\mathscr W(u)$. Die Ableitung in Richtung $y$ gibt $f_{\partial_yZ}=\lambda_y\omega+\lambda_x\partial_y\omega$ mit $\partial_yZ\in\mathscr Z_0\otimes K$ und $\partial_y\omega\in\mathscr W(u)$, weil $\mathscr Z_0$ und $\mathscr W(u)$ feste lineare Räume sind. Multiplikation mit $\lambda_x$: $a_y\cdot q_u(Zx)=\lambda_x\lambda_y\omega=q_u((\partial_yZ)x)+\lambda_x^2\partial_y\omega$, und die beiden Summanden liegen in $E_0$ und in $W$. Als Eingabe: $w_y(Z)=Zy+(\partial_yZ)x\in q_u^{-1}(W)$.

**hergeleitet (Prosa)** — (K2) $s\ge3t_0$. Die Eingaben $Z_0x$, $w_1(Z_1)$, $w_2(Z_2)$ mit $Z_k\in T_0$ liegen in $q_u^{-1}(W)$. Ist ihre Summe null, so ist $(Z_0+\partial_1Z_1+\partial_2Z_2)e_0+Z_1e_1+Z_2e_2=0$, und (EV) gibt $Z_1=Z_2=0$, dann $Z_0=0$. Mit $t\le t_0+a_*$ und $a_*\le2R$ folgt die Zeile $3t\le s+6R$.

**hergeleitet (Prosa)** — Kontrolle (Block `zeile`, Spalten `K1` $=\dim(a_1T_0+a_2T_0)/(E_0+W)$ und `s-3t0`): AltS(1,1) und AltS(2,1): `K1=0`, $s=3t_0$ ($27=3\cdot9$, $54=3\cdot18$); PolyD(7): `K1=0`, $s-3t_0=3$; `Tri` nach Zeilenwechsel: $t_0=0$; `Tri` im eigenen Rahmen: `K1` $=2kk$ bzw. 12 und $s-3t_0<0$. Die Zeile $x=e_0$ ist für `Tri` also nachweisbar nicht generisch.

### 6.3 Der Schnitt zweier Scherwerte

**hergeleitet (Prosa)** — Sei $I(x)=T_0(x,u)\cap T_0(x,u')$. $I(x)$ ist der Kern einer in $x$ linearen Abbildung in den Unbekannten $(\omega,\omega',Z)$ und hat für generisches $x$ eine Basis aus polynomialen Familien $(\omega(x),\omega'(x),Z(x))$ mit $f^u_{Z(x)}=\lambda_x\omega(x)$, $f^{u'}_{Z(x)}=\lambda'_x\omega'(x)$. Auf Ω ist $\phi_{Z(x)}=D_x\omega=D'_x\omega'$ mit $D_x=x\cdot C$, $D'_x=x\cdot C'$. An jeder Stelle vom Rang zwei sind $C$ und $C'$ linear unabhängig, die beiden Linearformen in $x$ also teilerfremd. Daher
$$\phi_{Z(x)}=D_xD'_x\,\rho(x),\qquad \deg_xZ=\deg_x\rho+2 .$$

**hergeleitet (Prosa)** — (K3) Es gibt keine Familie in $I(x)$ mit $\deg_x\rho=0$. Sei $\rho$ konstant in $x$ und $Z(x)=\sum_{i\le j}x_ix_jZ_{ij}$. Aus $D_xD'_x=\sum_ix_i^2C_iC_i'+(u+u')\sum_{i<j}x_ix_j\,n_{ij}$ (in **Charakteristik 2** ist $C_iC_j'+C_jC_i'=(u+u')(A_iB_j+A_jB_i)$) folgt $\phi_{Z_{01}}=(u+u')n_{01}\rho$ und $\phi_{Z_{02}}=(u+u')n_{02}\rho$. Nach (N) ist $\rho=0$; die Voraussetzung $n_{01}\ne0$ auf Ω ist eine Bedingung der Art von §2. Zusammen mit der Teilbarkeit: Jede Familie in $I(x)$ hat $\deg_xZ\ge3$.

**hergeleitet (Prosa)** — (K4) S folgt aus (HH): $q_u^{-1}(H)\cap q_{u'}^{-1}(H')=G_{0,x}\otimes K$. Denn für $Z\in I(x)$ liegt $Ze_j$ in $q_u^{-1}(H)$ und in $q_{u'}^{-1}(H')$ ($a_j$-Faches eines Elements von $W$). Mit (HH) ist $Ze_j=Z''e_0$ für ein $Z''\in\mathscr Z_0\otimes K$, und (EV) gibt $Z=0$. (HH) gibt außerdem $2n-N_0\le m$. (HH) gilt in allen gerechneten Modellen nach Zeilenwechsel und in den alten Familien (FZ §4.3), und es ist in `Tri` im eigenen Rahmen verletzt. Für $\eta$ im Schnitt mit $q_u\eta=D\chi$, $q_{u'}\eta=D'\chi'$ ist $\eta\in G_0$ genau dann, wenn $\chi=\chi'$ auf Ω (FZ, FE); (FN*) an beiden Scherwerten gibt mit $\gamma=\chi+\chi'$ und $\Delta_l=S_\chi e_l+S'_{\chi'}e_l$ die Identitäten $W_{\rm out}(n_{0l}\gamma)=e_0\otimes\Delta_l$, $W_{\rm out}(n_{12}\gamma)=e_2\otimes\Delta_1+e_1\otimes\Delta_2$. Daraus allein folgt $\gamma=0$ nicht.

**hergeleitet (Prosa)** — (K5) Zeilenfassung. $2t_0\le N_0$ folgt auch aus $T_0(x,u)\cap T_0(y,u)=0$ für zwei generische Zeilen bei festem Scherwert, weil beide Räume in $\mathscr Z_0\otimes K$ liegen. Im Büschel längs der Geraden durch $x,y$ sind das die untersten und obersten Koeffizienten der Minimalbasis; die Kronecker-Zählung gibt $N_0\ge2t_0$ genau dann, wenn diese beiden Koeffizientenräume sich trivial schneiden. Ein gemeinsames $Z$ hat $f_Z=\lambda_x\lambda_yg$ mit $\lambda_xg,\lambda_yg\in\mathscr W(u)$. Familien vom Bigrad $(1,1)$ in $(x,y)$ gibt es nicht: Dann wäre $g$ konstant, $f_{Z_{ij}}=C_iC_jg$, also $Z_{12}e_0=Z_{02}e_1$, und (EV) gibt $g=0$. Höhere Grade sind offen. AltS erfüllt die Zeilenfassung ($D_x^2\nu=D_y^2\tilde\nu$ mit bihomogenen $\nu,\tilde\nu$ erzwingt $\nu=0$), mit $2t_0/N_0\to1$.

## 7 Astras Transport und der symmetrische Versuch

### 7.1 Transport

**hergeleitet (Prosa)** — AZ §2 transportiert den Eingang $\xi$ von $f_0=q_z\xi\in E_0(z)$ zum Scherwert $z'$ und zahlt mit $\mu:f\mapsto[q_{z'}\xi]\in V(z')/I_2(z')$; der Verlust ist $\beta=\dim P(z)\cap B_2(z')$. Auf $T_0$ gelesen: $\mu_0:T_0(z)\to V(z')$, $\xi\mapsto[q_{z'}\xi]$, ist wohldefiniert ($G_0\subseteq q_{z'}^{-1}H(z')$) und hat genau den Kern $T_0(z)\cap T_0(z')$. Also $t_0-\dim I\le v$, und $B_2(z')/T_0(z')$ bettet in $I_2(z')$ ein, daher $\beta\le\dim I+\dim I_2(z')$. S gäbe $\beta\le\dim I_2(z')$. Umgekehrt zeigt `Tri` im eigenen Rahmen ($\dim I=kk-1$), dass der Kern von $\mu_0$ ohne Zeilengenerizität linear wachsen kann.

**hergeleitet (Prosa)** — Budget. Aus $\dim(T_0(z)+T_0(z'))\le N_0$ folgt $2t_0\le N_0+\dim I$. Die Zeile $2t\le N+2R+v$ übertrifft den Zielwert noch (FZ §2); für sie würde $\dim I\le v$ genügen. Der Transport gibt die umgekehrte Richtung $\dim I\ge t_0-v$. Eine obere Schranke für $\dim I$ durch $v$ habe ich nicht.

**hergeleitet (Prosa)** — Mit (K1) trägt der Transport bei generischer Zeile weiter: Für $Z\in I(x)$ ist die Ableitung $\partial_yZ$ für beide Scherwerte dieselbe, also liegt die Eingabe $w_y(Z)=Zy+(\partial_yZ)x$ in $q_u^{-1}(W)\cap q_{u'}^{-1}(W')$. Aus $I\ne0$ folgt daher $\dim(W(u)\cap W(u'))\ge3\dim I$ als Eingaberäume, mit Elementen außerhalb von $E$. Für diese Elemente ist $\gamma=(u+u')n_{0y}\rho$ in der Bezeichnung von (K4).

### 7.2 Gescheiterte Ansätze

**hergeleitet (Prosa)** — Die Ansätze kann ich nicht unter `versuche/` ablegen, weil ich nur Dateien dieses Auftrags ändern darf; sie stehen deshalb hier.

**hergeleitet (Prosa)** — (V7) Zeilensymmetrischer Nachbau. Ein Gegenbeispiel im generischen Rahmen braucht nach (K3) Familien vom Grad mindestens drei; die natürliche Wahl ist $\phi_{Z(x)}=D_x^2D_x'^2b$ mit $X_x=\sum x_i^2X_i$, also der Schichtraum aus $X_i^2$, $X_iY_i$, $X_iY_j+X_jY_i$, $Y_i^2$. Die Y-Teile sind durch die Teilbarkeit von $\theta_{Z(x)}$ durch $x\cdot\alpha$ bis auf fünf Symbole festgelegt. `model_vero` setzt das um, mit `S`-Eingaben für die Lifts $C_aC_bC_cX_l$, $C_aC_bC_cY_l$. Grund des Scheiterns: Für $b\ne l$ ist $C_aC_b^2X_l=C_a(X_bX_l)+u^2C_a(Y_bX_l)$, die zugehörigen `S`-Eingaben sind also Eingaben vom Typ `L` zu $X_bX_l$ und $Y_bX_l$, der Schichtraum wird der volle Bigradraum, und dort tötet die erzwungene Y-Zuordnung $n_{ij}^2b$, gegen (EV). Der rohe Brent-Test scheitert (`badbasis=254`, Block `vero`). Das schließt nur diese Wahl der Lifts aus; nichtkonstante oder anders aufgeteilte Lifts sind nicht untersucht.

**hergeleitet (Prosa)** — (V8) Symmetrische Fassung mit Lifts in $G_0$. Verlangt man $\theta_{X_ib}=\alpha_i^2g_b$, $\theta_{Y_ib}=\alpha_i^2g'_b$ für alle $i$ und drei benachbarte Bigrade, so hängt $\theta$ auf der mittleren Schicht nur noch vom Gesamtexponenten ab und verschwindet auf $(X_iY_j+X_jY_i)b''$. Grund des Scheiterns: Widerspruch zu (EV). Das ist die zeilensymmetrische Lesart von ZV3 und erklärt, warum AltS genau zwei Bigrade hat.

**hergeleitet (Prosa)** — (V9) Familien vom $x$-Grad eins in $H(u)\cap H(u')$. Ich wollte zeigen, dass sie in $G_0$ liegen. Die Brent-Gleichungen geben für $g=(\chi+\chi')/(u+u')$ nur $W_{\rm out}(n_{ik}g\oplus0)=0$, viermal dieselbe Aussage. Grund des Scheiterns: Kein Widerspruch, solange $n_{ik}g$ nicht anders als Zeilenfunktion mit bekannter Ausgabe dargestellt ist.

**hergeleitet (Prosa)** — (V10) Zweite Ableitung in $x$. Die gemischte Ableitung gibt $\phi_{\partial_y\partial_{y'}Z}=(u+u')\,[\,n_{yy'}\rho+n_{xy}\partial_{y'}\rho+n_{xy'}\partial_y\rho\,]+D_xD_x'\partial_y\partial_{y'}\rho$. Grund des Scheiterns: Der Term $n_{yy'}\rho$, der in (K3) den Schluss trägt, lässt sich in **Charakteristik 2** nicht durch Antisymmetrisieren in $y,y'$ isolieren; die Zusatzterme mit $\partial\rho$ bleiben.

## 8 Was genau fehlt

**offen** — Schritt S für generische linke Zeile. Gleichwertige oder hinreichende Fassungen:

1. (S-gen) Für generisches $x$ gibt es keine polynomiale Familie $Z(x)\ne0$ in $\mathscr Z_0\otimes K[x]$ mit $\phi_{Z(x)}=D_xD_x'\rho(x)$, $D'_x\rho(x)\in\mathscr W(u)|_\Omega$, $D_x\rho(x)\in\mathscr W(u')|_\Omega$ und passenden Y-Teilen, bei $\deg_x\rho\ge1$. Die Fälle $\deg_x\rho=0$ und die Unmöglichkeit von $\deg_xZ\le1$ stehen in (K3).
2. (HH) $q_u^{-1}(H)\cap q_{u'}^{-1}(H')=G_{0,x}\otimes K$ für generisches $x$; hinreichend nach (K4). Fehlend ist dort $\gamma=0$.
3. Zeilenfassung (K5): $T_0(x,u)\cap T_0(y,u)=0$ für generische $x\ne y$; hinreichend für $2t_0\le N_0$, ohne S.

**offen** — Für die LP-Zeile würde auch die schwächere Aussage $\dim I\le v$ genügen (§7.1). Ob S für generische Zeile überhaupt gilt, ist offen: Ein Schichtraum aus den Koeffizienten von $X_x^{e-j}Y_x^j$ ($j=0,\dots,e$) hätte auf Ω $t_0\ge e$ bei $N_0\ge3(e+1)$. Ein solches Modell würde, falls es (FB) erfüllt, S verletzen, die Zeile $2t_0\le N_0$ aber nicht. Die Zeilenfassung 3 zielt deshalb direkter auf die Zeile als S.

**offen** — Die Zeile $2t\le N+2R$, die Kappe $\delta_T\le\tfrac92v+h^*$ und die Schranke für $h_2$ bleiben wie in FZ §6.

## 9 LP

**hergeleitet (Prosa)** — `fable-zweiv-2-lp.py` setzt die Zeile $3t\le s+6R$ aus (K2), die Variante $3t\le s+9R-3EE$ (mit der RET-Kappe für $a_*$) und zum Vergleich $3t\le s$ in das GA-LP (Code der Quelle ZV Anhang A, über `fable-zweiv-lp.py`). Dazu kommt $3(N-2R)\le m$ aus (EV). Ergebnis: Keine dieser Zeilen hebt den Wert; er bleibt $591/122$ im GA-LP und $63/13$ mit DK und RET. Zusammen mit $2t\le N+2R$ oder $2t\le N+2R+v$ ändert sich nichts gegenüber FZ §2 (Anhang B).

## 10 Grenzen

**hergeleitet (Prosa)** — Die Herleitungen sind Prosa und nicht formal. Die Rechnungen sind exakt (Bitvektoren über $GF(2)$, Skalarrestriktion von $GF(2^k)$), jeder Block läuft unter zehn Sekunden. Die Modelle sind symbolische Koeffizientenmodelle wie in ZV und keine Verfahren kleiner Länge; `Tri` sagt nichts darüber, ob S für Verfahren nahe der Minimallänge gilt. Die Aussagen von §6 sind an AltS, PolyD, CopyY und `Tri` kontrolliert, nicht darüber hinaus. Fremden Code enthält der Nachtrag nicht; die Skripte laden `fable-zweiv-generisch.py` und `fable-zweiv-lp.py` aus demselben Ordner.

## Anhang A: Aufruf und Rohausgabe von `fable-zweiv-2-kette.py`

**hergeleitet (Prosa)** — Aufruf im Ordner `erkundung/char2-allgemein/claude/`: `python3 -I -B fable-zweiv-2-kette.py` (alle Blöcke; einzelne Blöcke mit `brent`, `profil`, `zwei`, `element`, `zeile`, `vero` als Argument). Nur Standardbibliothek. Lesehilfe: `k` ist der Grad des Koeffizientenkörpers $GF(2^k)$, `z=2` der Erzeuger, `z=4` sein Quadrat; `frame=model` ist der Rahmen des Modells, `frame=row0+row1` ersetzt Zeile 0 durch Zeile 0 + Zeile 1, `G8`, `G8B`, `G16` sind Zeilenbasen mit Einträgen in $GF(8)$ bzw. $GF(16)$. In den Zeilen mit `z=2 z'=4` stehen hinter `H:`, `W:` usw. Dimension bei $z$, Dimension bei $z'$, Schnitt. `ev` ist der Rang der Auswertung $G_0^3\to K^m$, `HY` die Dimension der Eingaben von $H$ mit Funktion null auf Ω, `K1` die Dimension von $a_1T_0+a_2T_0$ modulo $E_0+W$. Die Zeiten sind die des Laufs für diesen Anhang.

```
== block brent
Tri(1;0,0) m=12 raw Brent: brank=101 badbasis=0
Tri(2;0,0) m=21 raw Brent: brank=175 badbasis=0
Tri(3;0,0) m=30 raw Brent: brank=249 badbasis=0
Tri(4;0,0) m=39 raw Brent: brank=323 badbasis=0
Tri(2;1,0) m=63 raw Brent: brank=525 badbasis=0
Tri(2;0,1) m=63 raw Brent: brank=525 badbasis=0
Tri(3;1,0) m=90 raw Brent: brank=747 badbasis=0
Tri(5;0,0) m=48 raw Brent: brank=397 badbasis=0
Tri(2;1,1) m=189 raw Brent: brank=1558 badbasis=16
== block profil
Tri(1;0,0) k=1 z=1 m=12 n=4 s=1 n3=0 n4=0 v=3 B=2 N=2 N0=2 t=1 t0=1 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=11 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-6 2t-N=0 2s-m=-10
   time 0.0s
Tri(1;0,0) k=1 z=0 m=12 n=4 s=1 n3=0 n4=0 v=3 B=2 N=2 N0=2 t=1 t0=1 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=11 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-6 2t-N=0 2s-m=-10
   time 0.0s
Tri(1;0,0) k=2 z=w(GF4) m=12 n=4 s=1 n3=0 n4=0 v=3 B=2 N=2 N0=2 t=1 t0=1 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=11 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=2 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-6 2t-N=0 2s-m=-10
   time 0.0s
Tri(1;0,0) k=3 z=u(GF8) m=12 n=4 s=1 n3=0 n4=0 v=3 B=2 N=2 N0=2 t=1 t0=1 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=11 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=2 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-6 2t-N=0 2s-m=-10
   time 0.0s
Tri(2;0,0) k=1 z=1 m=21 n=7 s=2 n3=0 n4=0 v=5 B=4 N=3 N0=3 t=2 t0=2 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=19 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-10 2t-N=1 2s-m=-17
   time 0.0s
Tri(2;0,0) k=1 z=0 m=21 n=7 s=2 n3=0 n4=0 v=5 B=4 N=3 N0=3 t=2 t0=2 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=19 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-10 2t-N=1 2s-m=-17
   time 0.0s
Tri(2;0,0) k=2 z=w(GF4) m=21 n=7 s=2 n3=0 n4=0 v=5 B=4 N=3 N0=3 t=2 t0=2 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=19 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=5 Wconst=1 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-10 2t-N=1 2s-m=-17
   time 0.0s
Tri(2;0,0) k=3 z=u(GF8) m=21 n=7 s=2 n3=0 n4=0 v=5 B=4 N=3 N0=3 t=2 t0=2 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=19 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=3 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-10 2t-N=1 2s-m=-17
   time 0.0s
Tri(3;0,0) k=1 z=1 m=30 n=10 s=3 n3=0 n4=0 v=7 B=6 N=4 N0=4 t=3 t0=3 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=27 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-14 2t-N=2 2s-m=-24
   time 0.0s
Tri(3;0,0) k=1 z=0 m=30 n=10 s=3 n3=0 n4=0 v=7 B=6 N=4 N0=4 t=3 t0=3 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=27 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-14 2t-N=2 2s-m=-24
   time 0.0s
Tri(3;0,0) k=2 z=w(GF4) m=30 n=10 s=3 n3=0 n4=0 v=7 B=6 N=4 N0=4 t=3 t0=3 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=27 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=8 Wconst=2 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-14 2t-N=2 2s-m=-24
   time 0.0s
Tri(3;0,0) k=3 z=u(GF8) m=30 n=10 s=3 n3=0 n4=0 v=7 B=6 N=4 N0=4 t=3 t0=3 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=27 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=6 Wconst=1 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-14 2t-N=2 2s-m=-24
   time 0.0s
Tri(4;0,0) k=1 z=1 m=39 n=13 s=4 n3=0 n4=0 v=9 B=8 N=5 N0=5 t=4 t0=4 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=35 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-18 2t-N=3 2s-m=-31
   time 0.0s
Tri(4;0,0) k=2 z=w(GF4) m=39 n=13 s=4 n3=0 n4=0 v=9 B=8 N=5 N0=5 t=4 t0=4 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=35 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=11 Wconst=3 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-18 2t-N=3 2s-m=-31
   time 0.0s
Tri(2;1,0) k=1 z=1 m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;1,0) k=1 z=0 m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;1,0) k=2 z=w(GF4) m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=15 Wconst=3 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;1,0) k=3 z=u(GF8) m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=9 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;0,1) k=1 z=1 m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;0,1) k=1 z=0 m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;0,1) k=2 z=w(GF4) m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=15 Wconst=3 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(2;0,1) k=3 z=u(GF8) m=63 n=21 s=6 n3=0 n4=0 v=15 B=12 N=9 N0=9 t=6 t0=6 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=57 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=9 Wconst=0 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-30 2t-N=3 2s-m=-51
   time 0.0s
Tri(3;1,0) k=1 z=1 m=90 n=30 s=9 n3=0 n4=0 v=21 B=18 N=12 N0=12 t=9 t0=9 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=81 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=None Wconst=None cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=6 2s-m=-72
   time 0.0s
Tri(3;1,0) k=2 z=w(GF4) m=90 n=30 s=9 n3=0 n4=0 v=21 B=18 N=12 N0=12 t=9 t0=9 dT=0 dnaked=0 DK=0 kerFK=0 imFK=0 rho=81 hstar=0 p=0 p2=0 pW=0 rkD2=0 D2inD=0 h2=0 Hconst=24 Wconst=6 cap(dT<=2v+h*)=True rest(DK<=2v)=True dT-2v-h*=-42 2t-N=6 2s-m=-72
   time 0.0s
== block zwei
Tri(1;0,0) k=3 z=2 z'=4 m=12 N0=2 H:4,4,cap=2 E:2,2,cap=2 E0:2,2,cap=2 W:1,1,cap=0 J3:0,0,cap=0 T:1,1,cap=0 T0:1,1,cap=0 P:0,0,cap=0
Tri(1;0,0) k=4 z=2 z'=4 m=12 N0=2 H:4,4,cap=2 E:2,2,cap=2 E0:2,2,cap=2 W:1,1,cap=0 J3:0,0,cap=0 T:1,1,cap=0 T0:1,1,cap=0 P:0,0,cap=0
Tri(2;0,0) k=3 z=2 z'=4 m=21 N0=3 H:7,7,cap=5 E:3,3,cap=3 E0:3,3,cap=3 W:2,2,cap=1 J3:0,0,cap=0 T:2,2,cap=1 T0:2,2,cap=1 P:0,0,cap=0
Tri(2;0,0) k=4 z=2 z'=4 m=21 N0=3 H:7,7,cap=5 E:3,3,cap=3 E0:3,3,cap=3 W:2,2,cap=1 J3:0,0,cap=0 T:2,2,cap=1 T0:2,2,cap=1 P:0,0,cap=0
Tri(3;0,0) k=3 z=2 z'=4 m=30 N0=4 H:10,10,cap=8 E:4,4,cap=4 E0:4,4,cap=4 W:3,3,cap=2 J3:0,0,cap=0 T:3,3,cap=2 T0:3,3,cap=2 P:0,0,cap=0
Tri(3;0,0) k=4 z=2 z'=4 m=30 N0=4 H:10,10,cap=8 E:4,4,cap=4 E0:4,4,cap=4 W:3,3,cap=2 J3:0,0,cap=0 T:3,3,cap=2 T0:3,3,cap=2 P:0,0,cap=0
Tri(4;0,0) k=3 z=2 z'=4 m=39 N0=5 H:13,13,cap=11 E:5,5,cap=5 E0:5,5,cap=5 W:4,4,cap=3 J3:0,0,cap=0 T:4,4,cap=3 T0:4,4,cap=3 P:0,0,cap=0
Tri(4;0,0) k=4 z=2 z'=4 m=39 N0=5 H:13,13,cap=11 E:5,5,cap=5 E0:5,5,cap=5 W:4,4,cap=3 J3:0,0,cap=0 T:4,4,cap=3 T0:4,4,cap=3 P:0,0,cap=0
Tri(2;1,0) k=3 z=2 z'=4 m=63 N0=9 H:21,21,cap=15 E:9,9,cap=9 E0:9,9,cap=9 W:6,6,cap=3 J3:0,0,cap=0 T:6,6,cap=3 T0:6,6,cap=3 P:0,0,cap=0
Tri(2;1,0) k=4 z=2 z'=4 m=63 N0=9 H:21,21,cap=15 E:9,9,cap=9 E0:9,9,cap=9 W:6,6,cap=3 J3:0,0,cap=0 T:6,6,cap=3 T0:6,6,cap=3 P:0,0,cap=0
== block element
Tri(2;0,0) k=4: tau_j(z) in T0(z): 30 of 30; explicit element in T0(z) cap T0(z'): 105 of 105
Tri(3;0,0) k=4: tau_j(z) in T0(z): 45 of 45; explicit element in T0(z) cap T0(z'): 210 of 210
== block zeile
Tri(2;0,0) k=3 frame=model z=u(GF8) m=21 n=7 s=2 n3=0 v=5 B=4 N=3 N0=3 t=2 t0=2 ev=9 HY=0 K1=4 2t-N=1 s-3t0=-4 ev-3N0=0
   time 0.0s
Tri(2;0,0) k=1 frame=row0+row1 z=1 m=21 n=7 s=2 n3=0 v=5 B=4 N=3 N0=3 t=0 t0=0 ev=9 HY=0 K1=0 2t-N=-3 s-3t0=2 ev-3N0=0
   time 0.0s
Tri(2;0,0) k=3 frame=row0+row1 z=u(GF8) m=21 n=7 s=2 n3=0 v=5 B=4 N=3 N0=3 t=0 t0=0 ev=9 HY=0 K1=0 2t-N=-3 s-3t0=2 ev-3N0=0
   time 0.0s
Tri(2;0,0) k=3 frame=G8 z=u(GF8) m=21 n=7 s=2 n3=0 v=5 B=4 N=3 N0=3 t=0 t0=0 ev=9 HY=0 K1=0 2t-N=-3 s-3t0=2 ev-3N0=0
   time 0.0s
Tri(2;0,0) k=3 frame=G8B z=u^2(GF8) m=21 n=7 s=2 n3=0 v=5 B=4 N=3 N0=3 t=0 t0=0 ev=9 HY=0 K1=0 2t-N=-3 s-3t0=2 ev-3N0=0
   time 0.0s
Tri(2;0,0) k=4 frame=G16 z=x(GF16) m=21 n=7 s=2 n3=0 v=5 B=4 N=3 N0=3 t=0 t0=0 ev=9 HY=0 K1=0 2t-N=-3 s-3t0=2 ev-3N0=0
   time 0.0s
Tri(2;0,0) k=3 frame=model z=2 z'=4 H:7,7,cap=5 E0:3,3,cap=3 W:2,2,cap=1 T:2,2,cap=1 T0:2,2,cap=1
Tri(2;0,0) k=3 frame=G8 z=2 z'=4 H:7,7,cap=3 E0:3,3,cap=3 W:2,2,cap=0 T:0,0,cap=0 T0:0,0,cap=0
Tri(3;0,0) k=3 frame=model z=u(GF8) m=30 n=10 s=3 n3=0 v=7 B=6 N=4 N0=4 t=3 t0=3 ev=12 HY=0 K1=6 2t-N=2 s-3t0=-6 ev-3N0=0
   time 0.0s
Tri(3;0,0) k=1 frame=row0+row1 z=1 m=30 n=10 s=3 n3=0 v=7 B=6 N=4 N0=4 t=0 t0=0 ev=12 HY=0 K1=0 2t-N=-4 s-3t0=3 ev-3N0=0
   time 0.0s
Tri(3;0,0) k=3 frame=row0+row1 z=u(GF8) m=30 n=10 s=3 n3=0 v=7 B=6 N=4 N0=4 t=0 t0=0 ev=12 HY=0 K1=0 2t-N=-4 s-3t0=3 ev-3N0=0
   time 0.0s
Tri(3;0,0) k=3 frame=G8 z=u(GF8) m=30 n=10 s=3 n3=0 v=7 B=6 N=4 N0=4 t=0 t0=0 ev=12 HY=0 K1=0 2t-N=-4 s-3t0=3 ev-3N0=0
   time 0.0s
Tri(3;0,0) k=3 frame=G8B z=u^2(GF8) m=30 n=10 s=3 n3=0 v=7 B=6 N=4 N0=4 t=0 t0=0 ev=12 HY=0 K1=0 2t-N=-4 s-3t0=3 ev-3N0=0
   time 0.0s
Tri(3;0,0) k=4 frame=G16 z=x(GF16) m=30 n=10 s=3 n3=0 v=7 B=6 N=4 N0=4 t=0 t0=0 ev=12 HY=0 K1=0 2t-N=-4 s-3t0=3 ev-3N0=0
   time 0.0s
Tri(3;0,0) k=3 frame=model z=2 z'=4 H:10,10,cap=8 E0:4,4,cap=4 W:3,3,cap=2 T:3,3,cap=2 T0:3,3,cap=2
Tri(3;0,0) k=3 frame=G8 z=2 z'=4 H:10,10,cap=4 E0:4,4,cap=4 W:3,3,cap=0 T:0,0,cap=0 T0:0,0,cap=0
Tri(2;1,0) k=3 frame=model z=u(GF8) m=63 n=21 s=6 n3=0 v=15 B=12 N=9 N0=9 t=6 t0=6 ev=27 HY=0 K1=12 2t-N=3 s-3t0=-12 ev-3N0=0
   time 0.0s
Tri(2;1,0) k=1 frame=row0+row1 z=1 m=63 n=21 s=6 n3=0 v=15 B=12 N=9 N0=9 t=0 t0=0 ev=27 HY=0 K1=0 2t-N=-9 s-3t0=6 ev-3N0=0
   time 0.0s
Tri(2;1,0) k=3 frame=row0+row1 z=u(GF8) m=63 n=21 s=6 n3=0 v=15 B=12 N=9 N0=9 t=0 t0=0 ev=27 HY=0 K1=0 2t-N=-9 s-3t0=6 ev-3N0=0
   time 0.0s
Tri(2;1,0) k=3 frame=G8 z=u(GF8) m=63 n=21 s=6 n3=0 v=15 B=12 N=9 N0=9 t=0 t0=0 ev=27 HY=0 K1=0 2t-N=-9 s-3t0=6 ev-3N0=0
   time 0.0s
Tri(2;1,0) k=3 frame=G8B z=u^2(GF8) m=63 n=21 s=6 n3=0 v=15 B=12 N=9 N0=9 t=0 t0=0 ev=27 HY=0 K1=0 2t-N=-9 s-3t0=6 ev-3N0=0
   time 0.1s
Tri(2;1,0) k=4 frame=G16 z=x(GF16) m=63 n=21 s=6 n3=0 v=15 B=12 N=9 N0=9 t=0 t0=0 ev=27 HY=0 K1=0 2t-N=-9 s-3t0=6 ev-3N0=0
   time 0.1s
Tri(2;1,0) k=3 frame=model z=2 z'=4 H:21,21,cap=15 E0:9,9,cap=9 W:6,6,cap=3 T:6,6,cap=3 T0:6,6,cap=3
Tri(2;1,0) k=3 frame=G8 z=2 z'=4 H:21,21,cap=9 E0:9,9,cap=9 W:6,6,cap=0 T:0,0,cap=0 T0:0,0,cap=0
AltS(1,1) k=3 frame=model z=u(GF8) m=126 n=63 s=27 n3=9 v=36 B=27 N=36 N0=36 t=9 t0=9 ev=108 HY=0 K1=0 2t-N=-18 s-3t0=0 ev-3N0=0
   time 0.0s
AltS(1,1) k=1 frame=row0+row1 z=1 m=126 n=63 s=27 n3=9 v=36 B=27 N=36 N0=36 t=9 t0=9 ev=108 HY=0 K1=0 2t-N=-18 s-3t0=0 ev-3N0=0
   time 0.0s
AltS(1,1) k=3 frame=row0+row1 z=u(GF8) m=126 n=63 s=27 n3=9 v=36 B=27 N=36 N0=36 t=9 t0=9 ev=108 HY=0 K1=0 2t-N=-18 s-3t0=0 ev-3N0=0
   time 0.0s
AltS(1,1) k=3 frame=G8 z=u(GF8) m=126 n=63 s=27 n3=9 v=36 B=27 N=36 N0=36 t=9 t0=9 ev=108 HY=0 K1=0 2t-N=-18 s-3t0=0 ev-3N0=0
   time 0.2s
AltS(1,1) k=3 frame=G8B z=u^2(GF8) m=126 n=63 s=27 n3=9 v=36 B=27 N=36 N0=36 t=9 t0=9 ev=108 HY=0 K1=0 2t-N=-18 s-3t0=0 ev-3N0=0
   time 0.2s
AltS(1,1) k=3 frame=model z=2 z'=4 H:63,63,cap=36 E0:36,36,cap=36 W:27,27,cap=0 T:9,9,cap=0 T0:9,9,cap=0
AltS(1,1) k=3 frame=G8 z=2 z'=4 H:63,63,cap=36 E0:36,36,cap=36 W:27,27,cap=0 T:9,9,cap=0 T0:9,9,cap=0
AltS(2,1) k=3 frame=model z=u(GF8) m=234 n=120 s=54 n3=18 v=66 B=54 N=66 N0=66 t=18 t0=18 ev=198 HY=0 K1=0 2t-N=-30 s-3t0=0 ev-3N0=0
   time 0.1s
AltS(2,1) k=1 frame=row0+row1 z=1 m=234 n=120 s=54 n3=18 v=66 B=54 N=66 N0=66 t=18 t0=18 ev=198 HY=0 K1=0 2t-N=-30 s-3t0=0 ev-3N0=0
   time 0.0s
AltS(2,1) k=3 frame=row0+row1 z=u(GF8) m=234 n=120 s=54 n3=18 v=66 B=54 N=66 N0=66 t=18 t0=18 ev=198 HY=0 K1=0 2t-N=-30 s-3t0=0 ev-3N0=0
   time 0.1s
AltS(2,1) k=3 frame=G8 z=u(GF8) m=234 n=120 s=54 n3=18 v=66 B=54 N=66 N0=66 t=18 t0=18 ev=198 HY=0 K1=0 2t-N=-30 s-3t0=0 ev-3N0=0
   time 0.4s
AltS(2,1) k=3 frame=G8B z=u^2(GF8) m=234 n=120 s=54 n3=18 v=66 B=54 N=66 N0=66 t=18 t0=18 ev=198 HY=0 K1=0 2t-N=-30 s-3t0=0 ev-3N0=0
   time 0.4s
AltS(2,1) k=3 frame=model z=2 z'=4 H:120,120,cap=66 E0:66,66,cap=66 W:54,54,cap=0 T:18,18,cap=0 T0:18,18,cap=0
AltS(2,1) k=3 frame=G8 z=2 z'=4 H:120,120,cap=66 E0:66,66,cap=66 W:54,54,cap=0 T:18,18,cap=0 T0:18,18,cap=0
CopyY(2) k=3 frame=model z=u(GF8) m=75 n=21 s=0 n3=0 v=21 B=0 N=21 N0=21 t=0 t0=0 ev=63 HY=0 K1=0 2t-N=-21 s-3t0=0 ev-3N0=0
   time 0.0s
CopyY(2) k=1 frame=row0+row1 z=1 m=75 n=39 s=19 n3=9 v=20 B=18 N=21 N0=21 t=6 t0=6 ev=63 HY=0 K1=0 2t-N=-9 s-3t0=1 ev-3N0=0
   time 0.0s
CopyY(2) k=3 frame=row0+row1 z=u(GF8) m=75 n=21 s=0 n3=0 v=21 B=0 N=21 N0=21 t=0 t0=0 ev=63 HY=0 K1=0 2t-N=-21 s-3t0=0 ev-3N0=0
   time 0.0s
CopyY(2) k=3 frame=G8 z=u(GF8) m=75 n=21 s=0 n3=0 v=21 B=0 N=21 N0=21 t=0 t0=0 ev=63 HY=0 K1=0 2t-N=-21 s-3t0=0 ev-3N0=0
   time 0.1s
CopyY(2) k=3 frame=G8B z=u^2(GF8) m=75 n=21 s=0 n3=0 v=21 B=0 N=21 N0=21 t=0 t0=0 ev=63 HY=0 K1=0 2t-N=-21 s-3t0=0 ev-3N0=0
   time 0.1s
CopyY(2) k=4 frame=G16 z=x(GF16) m=75 n=21 s=0 n3=0 v=21 B=0 N=21 N0=21 t=0 t0=0 ev=63 HY=0 K1=0 2t-N=-21 s-3t0=0 ev-3N0=0
   time 0.1s
CopyY(2) k=3 frame=model z=2 z'=4 H:21,21,cap=21 E0:21,21,cap=21 W:0,0,cap=0 T:0,0,cap=0 T0:0,0,cap=0
CopyY(2) k=3 frame=G8 z=2 z'=4 H:21,21,cap=21 E0:21,21,cap=21 W:0,0,cap=0 T:0,0,cap=0 T0:0,0,cap=0
PolyD(7) k=3 frame=model z=u(GF8) m=144 n=67 s=30 n3=18 v=37 B=27 N=40 N0=40 t=9 t0=9 ev=120 HY=0 K1=0 2t-N=-22 s-3t0=3 ev-3N0=0
   time 0.0s
PolyD(7) k=1 frame=row0+row1 z=1 m=144 n=67 s=30 n3=18 v=37 B=27 N=40 N0=40 t=9 t0=9 ev=120 HY=0 K1=0 2t-N=-22 s-3t0=3 ev-3N0=0
   time 0.0s
PolyD(7) k=3 frame=row0+row1 z=u(GF8) m=144 n=67 s=30 n3=18 v=37 B=27 N=40 N0=40 t=9 t0=9 ev=120 HY=0 K1=0 2t-N=-22 s-3t0=3 ev-3N0=0
   time 0.1s
PolyD(7) k=3 frame=G8 z=u(GF8) m=144 n=67 s=30 n3=18 v=37 B=27 N=40 N0=40 t=9 t0=9 ev=120 HY=0 K1=0 2t-N=-22 s-3t0=3 ev-3N0=0
   time 0.2s
PolyD(7) k=3 frame=G8B z=u^2(GF8) m=144 n=67 s=30 n3=18 v=37 B=27 N=40 N0=40 t=9 t0=9 ev=120 HY=0 K1=0 2t-N=-22 s-3t0=3 ev-3N0=0
   time 0.2s
PolyD(7) k=3 frame=model z=2 z'=4 H:67,67,cap=40 E0:40,40,cap=40 W:30,30,cap=0 T:9,9,cap=0 T0:9,9,cap=0
PolyD(7) k=3 frame=G8 z=2 z'=4 H:67,67,cap=40 E0:40,40,cap=40 W:30,30,cap=0 T:9,9,cap=0 T0:9,9,cap=0
== block vero
Vero m=120 raw Brent: brank=597 badbasis=254
   relation: A0*p(S[X0;011;w0]) + A0*p(S[X1;000;w0])
   target:   e0(x)S[X0;011;w0] + e0(x)S[X1;000;w0]
   relation: A0*p(S[X0;112;w0]) + A0*p(S[X1;002;w0])
   target:   e0(x)S[X0;112;w0] + e0(x)S[X1;002;w0]
   relation: A0*p(S[X0;111;w0]) + A0*p(S[X1;001;w0])
   target:   e0(x)S[X0;111;w0] + e0(x)S[X1;001;w0]
total time 6.0s
```

## Anhang B: Aufruf und Rohausgabe von `fable-zweiv-2-lp.py`

**hergeleitet (Prosa)** — Aufruf im selben Ordner: `python3 -I -B fable-zweiv-2-lp.py`. Braucht wie der Quellcode `sympy` und `scipy` (hier 1.14.0 und 1.18.1). Das Skript lädt `fable-zweiv-lp.py`, das den LP-Code aus `chatgpt-zweiv.md` Anhang A ausführt.

```
target 606/125 = 4.848000
extra rows                   | GA                                 | GA+DK+RET                         
3t<=s+6R                     | 591/122    4.844262 <target        | 63/13      4.846154 <target       
3t<=s+9R-3EE                 | 591/122    4.844262 <target        | 63/13      4.846154 <target       
3t<=s+6R & 3t<=s+9R-3EE      | 591/122    4.844262 <target        | 63/13      4.846154 <target       
3t<=s                        | 591/122    4.844262 <target        | 63/13      4.846154 <target       
3(N-2R)<=m                   | 591/122    4.844262 <target        | 63/13      4.846154 <target       
3(N-2R)<=m & 3t<=s+6R        | 591/122    4.844262 <target        | 63/13      4.846154 <target       
2t<=N+2R                     | 1392/287   4.850174 >=target       | 1392/287   4.850174 >=target      
2t<=N+2R & 3t<=s+6R          | 1392/287   4.850174 >=target       | 1392/287   4.850174 >=target      
2t<=N+2R+v                   | 354/73     4.849315 >=target       | 354/73     4.849315 >=target      
2t<=N+2R+v & 3t<=s+6R        | 354/73     4.849315 >=target       | 354/73     4.849315 >=target      
2t<=N+2R+v & 3t<=s+6R & 3t<=s+9R-3EE | 354/73     4.849315 >=target       | 354/73     4.849315 >=target      
```
